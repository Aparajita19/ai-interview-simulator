"""
Answer evaluator using Hugging Face sentence-transformers for semantic similarity
and basic NLP heuristics for scoring across Relevance, Completeness, and Clarity.
"""

import re
from typing import Tuple

# ---------------------------------------------------------------------------
# Try to import sentence_transformers; fall back to keyword scoring if absent
# ---------------------------------------------------------------------------
try:
    from sentence_transformers import SentenceTransformer, util
    import torch
    _MODEL_AVAILABLE = True
except ImportError:
    _MODEL_AVAILABLE = False


_model = None  # lazy-loaded


def _get_model():
    global _model
    if _model is None and _MODEL_AVAILABLE:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


# ---------------------------------------------------------------------------
# Ideal answer seeds per question type (used for semantic scoring)
# ---------------------------------------------------------------------------
IDEAL_SEEDS = {
    "Technical": (
        "I understand the concept deeply and can explain it clearly with correct terminology. "
        "I know the trade-offs, edge cases, and real-world implications. "
        "I can give a concrete example from my experience."
    ),
    "Behavioral": (
        "I can describe a specific situation I faced, the task I was responsible for, "
        "the concrete actions I took, and the measurable positive results I achieved. "
        "I took ownership and demonstrated relevant skills."
    ),
    "HR / General": (
        "I am self-aware, enthusiastic, and clearly aligned with the role. "
        "I can articulate my strengths, growth areas, and career goals with specific examples. "
        "I communicate clearly and concisely."
    ),
    "Coding / Problem-solving": (
        "I break down the problem systematically, identify the best algorithm or approach, "
        "explain the time and space complexity, handle edge cases, and communicate my thinking clearly."
    ),
}

# ---------------------------------------------------------------------------
# Scoring helpers
# ---------------------------------------------------------------------------

def _word_count(text: str) -> int:
    return len(text.split())


def _sentence_count(text: str) -> int:
    return max(1, len(re.split(r"[.!?]+", text.strip())))


def _has_example(text: str) -> bool:
    markers = ["for example", "for instance", "such as", "e.g.", "in my experience",
                "when i", "i worked", "i built", "i designed", "i led", "we used",
                "i implemented", "at my", "in my project"]
    lower = text.lower()
    return any(m in lower for m in markers)


def _has_structure(text: str) -> bool:
    """Check for STAR or numbered structure."""
    lower = text.lower()
    star = all(k in lower for k in ["situation", "task", "action", "result"])
    numbered = bool(re.search(r"\b(first|second|third|1\.|2\.|3\.)", lower))
    return star or numbered


def _clarity_score(text: str) -> float:
    """Score 0-1 based on length, sentence variety, and lack of filler."""
    wc = _word_count(text)
    sc = _sentence_count(text)
    avg_words_per_sentence = wc / sc

    # Penalise very short or very long answers
    length_score = min(1.0, wc / 80) if wc < 80 else max(0.5, 1.0 - (wc - 200) / 400)

    # Ideal avg sentence length: 12-20 words
    sentence_score = 1.0 if 12 <= avg_words_per_sentence <= 20 else 0.6

    # Penalise excessive filler words
    fillers = ["um", "uh", "like", "you know", "basically", "literally", "actually"]
    filler_count = sum(text.lower().count(f) for f in fillers)
    filler_penalty = max(0.0, 1.0 - filler_count * 0.1)

    return round((length_score * 0.5 + sentence_score * 0.3 + filler_penalty * 0.2), 2)


def _semantic_relevance(answer: str, question: str, q_type: str) -> float:
    """Return 0-1 semantic similarity score using sentence-transformers."""
    model = _get_model()
    if model is None:
        # Fallback: keyword overlap
        q_words = set(question.lower().split())
        a_words = set(answer.lower().split())
        overlap = len(q_words & a_words) / max(1, len(q_words))
        return min(1.0, overlap * 3)

    seed = IDEAL_SEEDS.get(q_type, IDEAL_SEEDS["Technical"])
    combined_reference = f"{question} {seed}"

    embeddings = model.encode([answer, combined_reference], convert_to_tensor=True)
    score = float(util.cos_sim(embeddings[0], embeddings[1]))
    # Cosine similarity is typically 0.2-0.9 for relevant answers; normalise to 0-1
    normalised = max(0.0, min(1.0, (score - 0.1) / 0.7))
    return round(normalised, 2)


def _completeness_score(answer: str, q_type: str) -> float:
    """Heuristic completeness based on word count, examples, and structure."""
    wc = _word_count(answer)
    base = min(1.0, wc / 100)  # Full marks at 100+ words

    bonus = 0.0
    if _has_example(answer):
        bonus += 0.15
    if _has_structure(answer) and q_type == "Behavioral":
        bonus += 0.15

    return round(min(1.0, base + bonus), 2)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def evaluate_answer(answer: str, question: str, q_type: str) -> dict:
    """
    Evaluate a candidate's answer and return a structured result dict.

    Returns:
        {
            "relevance":     float (0-100),
            "completeness":  float (0-100),
            "clarity":       float (0-100),
            "overall":       float (0-100),
            "grade":         str  ("Excellent" | "Good" | "Needs Improvement" | "Poor"),
            "feedback":      list[str],
            "strengths":     list[str],
            "improvements":  list[str],
        }
    """
    answer = answer.strip()

    if len(answer) < 10:
        return {
            "relevance": 0, "completeness": 0, "clarity": 0, "overall": 0,
            "grade": "Poor",
            "feedback": ["Answer is too short to evaluate."],
            "strengths": [],
            "improvements": ["Please provide a more detailed answer."],
        }

    # --- Raw scores 0-1 ---
    relevance   = _semantic_relevance(answer, question, q_type)
    completeness = _completeness_score(answer, q_type)
    clarity     = _clarity_score(answer)

    # --- Weighted overall (40% relevance, 30% completeness, 30% clarity) ---
    overall_raw = relevance * 0.40 + completeness * 0.30 + clarity * 0.30

    # Convert to 0-100
    r_pct  = round(relevance    * 100)
    co_pct = round(completeness * 100)
    cl_pct = round(clarity      * 100)
    ov_pct = round(overall_raw  * 100)

    # --- Grade ---
    if ov_pct >= 80:
        grade = "Excellent"
    elif ov_pct >= 60:
        grade = "Good"
    elif ov_pct >= 40:
        grade = "Needs Improvement"
    else:
        grade = "Poor"

    # --- Feedback generation ---
    strengths    = []
    improvements = []

    if r_pct >= 70:
        strengths.append("✅ Your answer is relevant and addresses the question well.")
    else:
        improvements.append("🔧 Try to more directly address what was asked in the question.")

    if co_pct >= 70:
        strengths.append("✅ Your answer is comprehensive and covers the key points.")
    else:
        improvements.append("🔧 Expand your answer with more detail, examples, or explanation.")

    if cl_pct >= 70:
        strengths.append("✅ Your answer is clear and well-structured.")
    else:
        improvements.append("🔧 Work on clarity — use shorter sentences and avoid filler words.")

    if _has_example(answer):
        strengths.append("✅ Good use of a concrete example to support your answer.")
    else:
        improvements.append("🔧 Add a real-world example or personal experience to strengthen your answer.")

    if q_type == "Behavioral" and not _has_structure(answer):
        improvements.append("🔧 For behavioral questions, try using the STAR method: Situation → Task → Action → Result.")

    if _word_count(answer) < 40:
        improvements.append("🔧 Your answer is quite short. Aim for at least 60-80 words for a complete response.")

    feedback = strengths + improvements

    return {
        "relevance":     r_pct,
        "completeness":  co_pct,
        "clarity":       cl_pct,
        "overall":       ov_pct,
        "grade":         grade,
        "feedback":      feedback,
        "strengths":     strengths,
        "improvements":  improvements,
    }


def get_grade_color(grade: str) -> str:
    return {
        "Excellent":          "#2ecc71",
        "Good":               "#3498db",
        "Needs Improvement":  "#f39c12",
        "Poor":               "#e74c3c",
    }.get(grade, "#95a5a6")
