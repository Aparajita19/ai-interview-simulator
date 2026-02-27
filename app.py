"""
AI-Powered Interview Simulation Platform
Built with Streamlit + Hugging Face sentence-transformers
"""

import random
import time
import streamlit as st
from questions import QUESTION_BANK, IDEAL_ANSWER_HINTS
from evaluator import evaluate_answer, get_grade_color

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Global ── */
[data-testid="stAppViewContainer"] {
    background: #f0f4f8;
}
.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 960px;
}

/* ── Header banner ── */
.header-banner {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    color: white;
}
.header-banner h1 {
    font-size: 2rem;
    font-weight: 800;
    margin: 0 0 0.3rem 0;
    color: white;
}
.header-banner p {
    font-size: 1rem;
    color: #a8c5e8;
    margin: 0;
}

/* ── Cards ── */
.card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.07);
    margin-bottom: 1rem;
}
.question-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 12px;
    padding: 1.5rem 2rem;
    color: white;
    margin-bottom: 1rem;
}
.question-card .q-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    opacity: 0.8;
    margin-bottom: 0.5rem;
}
.question-card .q-text {
    font-size: 1.15rem;
    font-weight: 600;
    line-height: 1.5;
}

/* ── Score pill ── */
.score-pill {
    display: inline-block;
    padding: 0.25rem 0.8rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 0.85rem;
    color: white;
}

/* ── Metric blocks ── */
.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1rem 0;
}
.metric-block {
    flex: 1;
    background: #f8fafc;
    border-radius: 10px;
    padding: 1rem;
    text-align: center;
    border: 1px solid #e2e8f0;
}
.metric-block .metric-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #64748b;
    margin-bottom: 0.3rem;
}
.metric-block .metric-value {
    font-size: 1.8rem;
    font-weight: 800;
}

/* ── Progress bar custom ── */
.stProgress > div > div > div {
    border-radius: 8px;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #1a1a2e;
}
section[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stRadio label {
    color: #a8c5e8 !important;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

/* ── Feedback items ── */
.feedback-item {
    padding: 0.6rem 1rem;
    border-radius: 8px;
    margin: 0.4rem 0;
    font-size: 0.92rem;
}
.feedback-strength  { background: #f0fdf4; border-left: 4px solid #22c55e; }
.feedback-improve   { background: #fff7ed; border-left: 4px solid #f97316; }

/* ── Session summary ── */
.summary-header {
    background: linear-gradient(135deg, #0f3460 0%, #533483 100%);
    border-radius: 12px;
    padding: 1.5rem 2rem;
    color: white;
    text-align: center;
    margin-bottom: 1rem;
}
.summary-header h2 { color: white; margin: 0; font-size: 1.6rem; }
.summary-header p  { color: #c5d8f0; margin: 0.3rem 0 0 0; }

/* ── Buttons ── */
.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.2s;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Session state initialisation
# ─────────────────────────────────────────────
DEFAULTS = {
    "screen":          "home",       # home | interview | results
    "role":            None,
    "q_types":         [],
    "questions":       [],
    "q_index":         0,
    "answers":         [],
    "scores":          [],
    "start_time":      None,
    "q_start_time":    None,
    "time_per_q":      [],
    "show_feedback":   False,
    "last_result":     None,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────
def reset_session():
    for k, v in DEFAULTS.items():
        st.session_state[k] = v


def build_question_list(role: str, q_types: list, n_per_type: int = 3):
    pool = []
    bank = QUESTION_BANK.get(role, {})
    for qt in q_types:
        qs = bank.get(qt, [])
        chosen = random.sample(qs, min(n_per_type, len(qs)))
        for q in chosen:
            pool.append({"question": q, "type": qt})
    random.shuffle(pool)
    return pool


def color_for_score(score: int) -> str:
    if score >= 80: return "#22c55e"
    if score >= 60: return "#3b82f6"
    if score >= 40: return "#f97316"
    return "#ef4444"


def score_bar(label: str, value: int):
    color = color_for_score(value)
    st.markdown(f"""
    <div style="margin-bottom:0.6rem;">
      <div style="display:flex;justify-content:space-between;margin-bottom:3px;">
        <span style="font-size:0.85rem;color:#475569;font-weight:500;">{label}</span>
        <span style="font-size:0.85rem;font-weight:700;color:{color};">{value}%</span>
      </div>
      <div style="background:#e2e8f0;border-radius:6px;height:8px;">
        <div style="background:{color};width:{value}%;height:8px;border-radius:6px;transition:width 0.4s;"></div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎯 Interview Setup")
    st.markdown("---")

    if st.session_state.screen == "home":
        st.markdown("### Configure your session")
        st.caption("Select role and question types below, then start.")
    else:
        # Progress info during interview
        if st.session_state.screen == "interview":
            total = len(st.session_state.questions)
            done  = st.session_state.q_index
            st.markdown(f"### Question {done + 1} of {total}")
            st.progress(done / total if total else 0)
            st.markdown(f"**Role:** {st.session_state.role}")
            st.markdown(f"**Types:** {', '.join(st.session_state.q_types)}")
            st.markdown("---")
            if st.button("🚪 End Session", use_container_width=True):
                # Force into results with what we have
                st.session_state.screen = "results"
                st.rerun()
        else:
            if st.button("🔄 New Session", use_container_width=True):
                reset_session()
                st.rerun()

    st.markdown("---")
    st.markdown("#### 📌 Tips")
    st.markdown("""
- **Define** the concept clearly before elaborating
- **Explain trade-offs** — pros, cons, when to use
- For coding: walk through your **algorithm step-by-step**
- Mention **time & space complexity**
- Use **real examples** from experience or projects
    """)

    st.markdown("---")
    st.caption("Powered by 🤗 Hugging Face · all-MiniLM-L6-v2")


# ═══════════════════════════════════════════════════════════
# SCREEN: HOME
# ═══════════════════════════════════════════════════════════
if st.session_state.screen == "home":

    st.markdown("""
    <div class="header-banner">
        <h1>🎯 AI Interview Simulator</h1>
        <p>Practice real interview questions · Get instant AI-powered feedback · Track your performance</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.1, 0.9], gap="large")

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### ⚙️ Configure Your Session")

        role = st.selectbox(
            "**Job Role**",
            ["Software Developer", "Data Analyst", "Product Manager", "HR / Marketing"],
            help="Choose the role you're preparing for."
        )

        q_types = st.multiselect(
            "**Question Types**",
            ["Technical", "Coding / Problem-solving", "Behavioral", "HR / General"],
            default=["Technical", "Coding / Problem-solving"],
            help="Select one or more question categories."
        )

        n_per_type = st.slider(
            "**Questions per type**", min_value=1, max_value=5, value=3,
            help="How many questions to draw from each selected category."
        )

        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("🚀 Start Interview", use_container_width=True, type="primary"):
            if not q_types:
                st.error("Please select at least one question type.")
            else:
                st.session_state.role      = role
                st.session_state.q_types   = q_types
                st.session_state.questions = build_question_list(role, q_types, n_per_type)
                st.session_state.q_index   = 0
                st.session_state.answers   = []
                st.session_state.scores    = []
                st.session_state.time_per_q = []
                st.session_state.start_time = time.time()
                st.session_state.screen    = "interview"
                st.rerun()

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📊 How It Works")
        st.markdown("""
**1. Configure** your target role and question types

**2. Answer** each question as you would in a real interview

**3. Get scored** on three dimensions:
- 🎯 **Relevance** (40%) — how well you addressed the question
- 📋 **Completeness** (30%) — depth and coverage
- 💬 **Clarity** (30%) — structure and communication

**4. Review** detailed AI feedback and improvement tips

**5. Track** your overall session score
        """)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🏅 Scoring Guide")
        for label, color, rng in [
            ("Excellent",         "#22c55e", "80 – 100"),
            ("Good",              "#3b82f6", "60 – 79"),
            ("Needs Improvement", "#f97316", "40 – 59"),
            ("Poor",              "#ef4444", "0 – 39"),
        ]:
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:10px;margin:0.35rem 0;">
              <span class="score-pill" style="background:{color};">{label}</span>
              <span style="color:#64748b;font-size:0.88rem;">{rng} points</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
# SCREEN: INTERVIEW
# ═══════════════════════════════════════════════════════════
elif st.session_state.screen == "interview":

    questions = st.session_state.questions
    idx       = st.session_state.q_index
    total     = len(questions)

    # Initialise question timer
    if st.session_state.q_start_time is None:
        st.session_state.q_start_time = time.time()

    # ── Header ──
    st.markdown(f"""
    <div class="header-banner" style="padding:1.2rem 2rem;">
        <h1 style="font-size:1.4rem;">🎯 {st.session_state.role} Interview</h1>
        <p>Question {idx + 1} of {total} &nbsp;·&nbsp; {st.session_state.q_types[0] if len(st.session_state.q_types)==1 else "Mixed Types"}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Progress ──
    progress_pct = idx / total
    st.progress(progress_pct)

    current_q = questions[idx]

    # ── Question card ──
    st.markdown(f"""
    <div class="question-card">
        <div class="q-label">Question {idx + 1} &nbsp;·&nbsp; {current_q['type']}</div>
        <div class="q-text">{current_q['question']}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── If showing feedback after submission ──
    if st.session_state.show_feedback and st.session_state.last_result:
        result = st.session_state.last_result

        grade_color = get_grade_color(result["grade"])

        st.markdown(f"""
        <div class="card">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem;">
                <h4 style="margin:0;color:#1e293b;">📊 Your Score</h4>
                <span class="score-pill" style="background:{grade_color};font-size:1rem;padding:0.4rem 1.2rem;">
                    {result['grade']} &nbsp; {result['overall']}%
                </span>
            </div>
        """, unsafe_allow_html=True)

        score_bar("🎯 Relevance",    result["relevance"])
        score_bar("📋 Completeness", result["completeness"])
        score_bar("💬 Clarity",      result["clarity"])

        st.markdown("</div>", unsafe_allow_html=True)

        # Feedback
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 💡 Feedback")
        for item in result["strengths"]:
            st.markdown(f'<div class="feedback-item feedback-strength">{item}</div>', unsafe_allow_html=True)
        for item in result["improvements"]:
            st.markdown(f'<div class="feedback-item feedback-improve">{item}</div>', unsafe_allow_html=True)

        hint = IDEAL_ANSWER_HINTS.get(st.session_state.role, {}).get(current_q["type"], "")
        if hint:
            st.markdown(f"""
            <div style="background:#f1f5f9;border-radius:8px;padding:0.8rem 1rem;margin-top:0.8rem;font-size:0.88rem;color:#475569;">
                <strong>💬 Evaluator hint:</strong> {hint}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # Navigation
        col_a, col_b = st.columns(2)
        with col_a:
            if idx + 1 < total:
                if st.button("➡️ Next Question", use_container_width=True, type="primary"):
                    st.session_state.q_index       += 1
                    st.session_state.show_feedback  = False
                    st.session_state.last_result    = None
                    st.session_state.q_start_time   = time.time()
                    st.rerun()
            else:
                if st.button("🏁 View Results", use_container_width=True, type="primary"):
                    st.session_state.screen        = "results"
                    st.session_state.show_feedback = False
                    st.rerun()
        with col_b:
            if st.button("🏁 Finish Session", use_container_width=True):
                st.session_state.screen        = "results"
                st.session_state.show_feedback = False
                st.rerun()

    else:
        # ── Answer input ──
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### ✍️ Your Answer")
        st.caption("Write as you would speak — clear, structured, and specific.")

        answer = st.text_area(
            label="answer_input",
            label_visibility="collapsed",
            placeholder="Type your answer here...",
            height=180,
            key=f"answer_{idx}",
        )

        word_count = len(answer.split()) if answer.strip() else 0
        wc_color   = "#22c55e" if word_count >= 60 else ("#f97316" if word_count >= 20 else "#ef4444")
        st.markdown(f'<p style="text-align:right;font-size:0.8rem;color:{wc_color};">{word_count} words</p>',
                    unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            submitted = st.button("✅ Submit Answer", use_container_width=True, type="primary")
        with col2:
            skipped   = st.button("⏭️ Skip Question", use_container_width=True)

        if submitted:
            if not answer.strip():
                st.warning("Please write an answer before submitting.")
            else:
                with st.spinner("🤖 Evaluating your answer..."):
                    result = evaluate_answer(answer, current_q["question"], current_q["type"])

                elapsed = time.time() - (st.session_state.q_start_time or time.time())
                st.session_state.answers.append(answer)
                st.session_state.scores.append(result)
                st.session_state.time_per_q.append(round(elapsed))
                st.session_state.show_feedback = True
                st.session_state.last_result   = result
                st.rerun()

        if skipped:
            elapsed = time.time() - (st.session_state.q_start_time or time.time())
            st.session_state.answers.append("")
            st.session_state.scores.append({
                "relevance": 0, "completeness": 0, "clarity": 0, "overall": 0,
                "grade": "Poor", "feedback": ["Skipped"], "strengths": [], "improvements": [],
            })
            st.session_state.time_per_q.append(round(elapsed))
            st.session_state.q_index      += 1
            st.session_state.q_start_time  = time.time()
            if st.session_state.q_index >= total:
                st.session_state.screen = "results"
            st.rerun()


# ═══════════════════════════════════════════════════════════
# SCREEN: RESULTS
# ═══════════════════════════════════════════════════════════
elif st.session_state.screen == "results":

    questions = st.session_state.questions
    scores    = st.session_state.scores
    answers   = st.session_state.answers

    answered = [s for s in scores if s["overall"] > 0]
    skipped  = len(scores) - len(answered)

    avg_overall      = round(sum(s["overall"]      for s in answered) / max(1, len(answered)))
    avg_relevance    = round(sum(s["relevance"]    for s in answered) / max(1, len(answered)))
    avg_completeness = round(sum(s["completeness"] for s in answered) / max(1, len(answered)))
    avg_clarity      = round(sum(s["clarity"]      for s in answered) / max(1, len(answered)))

    total_time = sum(st.session_state.time_per_q)
    mins, secs = divmod(total_time, 60)

    if avg_overall >= 80:
        summary_grade = "Excellent Session! 🌟"
        summary_sub   = "Outstanding performance — you're interview-ready!"
    elif avg_overall >= 60:
        summary_grade = "Good Performance! 👍"
        summary_sub   = "Solid answers overall — a few areas to polish."
    elif avg_overall >= 40:
        summary_grade = "Keep Practising! 💪"
        summary_sub   = "You're on the right track — focus on the feedback below."
    else:
        summary_grade = "More Practice Needed 📚"
        summary_sub   = "Review the tips and try again — you'll improve!"

    # ── Summary banner ──
    grade_color = color_for_score(avg_overall)
    st.markdown(f"""
    <div class="summary-header">
        <h2>{summary_grade}</h2>
        <p>{summary_sub}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Top metrics ──
    c1, c2, c3, c4 = st.columns(4)
    for col, label, val, icon in [
        (c1, "Overall Score",  avg_overall,      "🏆"),
        (c2, "Relevance",      avg_relevance,     "🎯"),
        (c3, "Completeness",   avg_completeness,  "📋"),
        (c4, "Clarity",        avg_clarity,       "💬"),
    ]:
        color = color_for_score(val)
        col.markdown(f"""
        <div class="metric-block">
            <div class="metric-label">{icon} {label}</div>
            <div class="metric-value" style="color:{color};">{val}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    # ── Stats row ──
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("📝 Questions Answered", len(answered))
    col_b.metric("⏭️ Skipped",            skipped)
    col_c.metric("⏱️ Total Time",          f"{mins}m {secs:02d}s")

    st.markdown("---")

    # ── Per-question breakdown ──
    st.markdown("### 📋 Question-by-Question Breakdown")

    for i, (q, s, a) in enumerate(zip(questions, scores, answers)):
        grade_c = get_grade_color(s["grade"])
        with st.expander(f"**Q{i+1}** · {q['type']} · {s['grade']} ({s['overall']}%)", expanded=False):
            st.markdown(f"""
            <div class="question-card" style="padding:1rem 1.5rem;margin-bottom:0.8rem;">
                <div class="q-label">{q['type']}</div>
                <div class="q-text" style="font-size:1rem;">{q['question']}</div>
            </div>
            """, unsafe_allow_html=True)

            if a:
                st.markdown("**Your answer:**")
                st.markdown(f"> {a}")
            else:
                st.markdown("*Question was skipped.*")

            if a:
                col1, col2, col3 = st.columns(3)
                col1.metric("Relevance",    f"{s['relevance']}%")
                col2.metric("Completeness", f"{s['completeness']}%")
                col3.metric("Clarity",      f"{s['clarity']}%")

                if s.get("strengths"):
                    for item in s["strengths"]:
                        st.markdown(f'<div class="feedback-item feedback-strength">{item}</div>', unsafe_allow_html=True)
                if s.get("improvements"):
                    for item in s["improvements"]:
                        st.markdown(f'<div class="feedback-item feedback-improve">{item}</div>', unsafe_allow_html=True)

    st.markdown("---")

    # ── Action buttons ──
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Try Again (Same Role)", use_container_width=True, type="primary"):
            role    = st.session_state.role
            q_types = st.session_state.q_types
            st.session_state.questions  = build_question_list(role, q_types, 3)
            st.session_state.q_index    = 0
            st.session_state.answers    = []
            st.session_state.scores     = []
            st.session_state.time_per_q = []
            st.session_state.show_feedback = False
            st.session_state.last_result   = None
            st.session_state.q_start_time  = None
            st.session_state.screen     = "interview"
            st.rerun()
    with col2:
        if st.button("🏠 New Session", use_container_width=True):
            reset_session()
            st.rerun()
