# 🎯 AI-Powered Interview Simulation Platform

A Streamlit web app that simulates real job interviews using Hugging Face's
`sentence-transformers` model to evaluate your answers in real time.

---

## 📁 Project Structure

```
interview_simulator/
├── app.py           ← Main Streamlit application
├── evaluator.py     ← AI answer scoring engine (HuggingFace)
├── questions.py     ← Question bank (4 roles × 4 types)
├── requirements.txt ← Python dependencies
└── README.md
```

---

## 🚀 Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** First run will auto-download the `all-MiniLM-L6-v2` model (~80MB) from Hugging Face.
> Subsequent runs use the cached model and are instant.

### 2. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## ☁️ Deploy to Streamlit Cloud (Free)

1. Push this folder to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set **Main file path** to `app.py`
5. Click **Deploy** — done!

---

## 🎓 How It Works

### Question Generation
- Curated question bank: **4 job roles × 4 question types × 5–10 questions each**
- Questions are randomly sampled each session for variety
- Roles: **Software Developer, Data Analyst, Product Manager, HR/Marketing**
- Default types: **Technical, Coding/Problem-solving** (Behavioral & HR/General also available)

### Answer Evaluation (AI Scoring)
Uses **Hugging Face `all-MiniLM-L6-v2`** sentence-transformers model:

| Dimension | Weight | Method |
|-----------|--------|--------|
| Relevance | 40% | Cosine similarity between your answer and ideal response embeddings |
| Completeness | 30% | Word count, example detection, STAR structure heuristics |
| Clarity | 30% | Sentence length analysis, filler word detection |

### Scoring
| Grade | Range |
|-------|-------|
| 🟢 Excellent | 80–100 |
| 🔵 Good | 60–79 |
| 🟠 Needs Improvement | 40–59 |
| 🔴 Poor | 0–39 |

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| UI | Streamlit |
| NLP Model | Hugging Face `sentence-transformers` |
| Embeddings | `all-MiniLM-L6-v2` |
| Similarity | Cosine similarity (`sentence_transformers.util`) |
| Language | Python 3.9+ |
