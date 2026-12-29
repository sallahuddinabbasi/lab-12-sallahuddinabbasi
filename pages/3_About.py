import streamlit as st

st.set_page_config(page_title="About Project | TruthGuard", page_icon="ℹ️", layout="wide")

from utils.auth import check_auth
from utils.style import (
    load_css, render_sidebar, hero, kpi_card, mini_card, signal_bar, timeline_item,
    CYAN, ROSE, EMERALD, VIOLET, AMBER,
)

check_auth()
load_css()
render_sidebar()

hero(
    "PROJECT DOSSIER · LAB 9 → FINAL COURSE PROJECT",
    "About TruthGuard",
    "A machine learning system for detecting fake news on social media — problem, dataset, pipeline and security.",
)

# ------------------------------------------------------------------
# Mission
# ------------------------------------------------------------------
m1, m2 = st.columns(2)
with m1:
    st.markdown(mini_card(
        "🌍 The Problem",
        "Misinformation spreads faster than corrections on social platforms, shaping "
        "public opinion on health, politics and safety. Manual fact-checking cannot "
        "scale to the volume of posts published every minute — automated triage is "
        "essential to flag high-risk content for review.",
    ), unsafe_allow_html=True)
with m2:
    st.markdown(mini_card(
        "🎯 Our Approach",
        "TruthGuard treats fake news detection as a binary text classification problem. "
        "Headlines and article bodies are cleaned, vectorized with TF-IDF, and scored "
        "by a supervised model. This dashboard is the working front end: authenticated "
        "access, live analytics and an explainable prediction interface.",
    ), unsafe_allow_html=True)

st.write("")

# ------------------------------------------------------------------
# Dataset
# ------------------------------------------------------------------
st.markdown("#### 📦 Dataset · WELFake")
d1, d2, d3, d4 = st.columns(4)
with d1:
    st.markdown(kpi_card("ARTICLES (CLEANED)", "63,108", "from 72,134 raw rows", CYAN), unsafe_allow_html=True)
with d2:
    st.markdown(kpi_card("CLASSES", "2", "Real · Fake", VIOLET), unsafe_allow_html=True)
with d3:
    st.markdown(kpi_card("FEATURES (PLANNED)", "TF-IDF 5k", "unigrams + bigrams", AMBER), unsafe_allow_html=True)
with d4:
    st.markdown(kpi_card("TARGET METRIC", "F1 ≥ 0.92", "macro-averaged", EMERALD), unsafe_allow_html=True)

st.write("")
left, right = st.columns([1.4, 1])
with left:
    st.markdown(mini_card(
        "📚 Source & Citation",
        "WELFake — Verma, Mittal & Agarwal (2021): a merged corpus of Kaggle, McIntire, "
        "Reuters and BuzzFeed political news, deduplicated and balanced. Fields used: "
        "<b>title</b>, <b>text</b>, <b>label</b> (0 = real, 1 = fake). Publicly available "
        "on Kaggle for research use.",
    ), unsafe_allow_html=True)
    st.write("")
    st.link_button("🔗 View dataset on Kaggle",
                   "https://www.kaggle.com/datasets/saurabhshahane/fake-news-classification",
                   use_container_width=True)
with right:
    st.markdown(mini_card("⚖️ Class Balance", ""), unsafe_allow_html=True)
    st.markdown(
        signal_bar("Real · 34,789 articles (cleaned)", 55.1, EMERALD, "55.1%")
        + signal_bar("Fake · 28,319 articles (cleaned)", 44.9, ROSE, "44.9%"),
        unsafe_allow_html=True,
    )
    st.caption("Near-balanced classes after deduplicating 8,243 duplicates and 783 empty-text rows.")

st.write("")

# ------------------------------------------------------------------
# Pipeline timeline
# ------------------------------------------------------------------
st.markdown("#### 🛤️ Project Pipeline")
st.markdown(
    timeline_item("done", "Topic & dataset selection",
                  "Fake news classification selected; WELFake corpus identified and reviewed.")
    + timeline_item("done", "Lab 9 · Interactive prototype",
                    "Streamlit dashboard, SQLite authentication with bcrypt hashing, "
                    "simulated prediction engine and analytics — this submission.")
    + timeline_item("done", "Lab 12 · Preprocessing & EDA",
                    "Full Pandas EDA in `Lab12_Fake_News_EDA.ipynb`: missing values, deduplication "
                    "(8,243 removed), feature engineering, groupby summaries, correlations, and 8 plots.")
    + timeline_item("active", "Model training",
                    "Baseline TF-IDF + Logistic Regression, then Random Forest and a "
                    "fine-tuned transformer as a stretch goal.")
    + timeline_item("pending", "Evaluation",
                    "Accuracy, precision, recall, macro-F1, ROC-AUC and confusion matrix "
                    "on a held-out test split.")
    + timeline_item("pending", "Live model integration",
                    "Replace the heuristic engine with the trained model and deploy the "
                    "final dashboard.") ,
    unsafe_allow_html=True,
)

st.write("")

# ------------------------------------------------------------------
# Stack & security
# ------------------------------------------------------------------
st.markdown("#### 🧰 Technology Stack")
s1, s2, s3 = st.columns(3)
with s1:
    st.markdown(mini_card("🖥️ Streamlit", "Multipage dashboard, session state, live widgets and custom theming."), unsafe_allow_html=True)
with s2:
    st.markdown(mini_card("🗄️ SQLite + bcrypt", "User records in a local database; passwords salted and hashed, never stored in plain text."), unsafe_allow_html=True)
with s3:
    st.markdown(mini_card("📊 Plotly + pandas", "Interactive dark-themed charts and dataframe filtering for EDA previews."), unsafe_allow_html=True)
st.write("")
s4, s5, s6 = st.columns(3)
with s4:
    st.markdown(mini_card("🤖 scikit-learn (planned)", "TF-IDF vectorization, Logistic Regression and Random Forest baselines."), unsafe_allow_html=True)
with s5:
    st.markdown(mini_card("🧠 Transformers (stretch)", "Fine-tuned BERT-style classifier for the final evaluation round."), unsafe_allow_html=True)
with s6:
    st.markdown(mini_card("🐙 GitHub", "Public repository with requirements.txt, README and .gitignore excluding secrets."), unsafe_allow_html=True)

st.write("")
st.markdown("#### 🔐 Security & Integrity")
sec1, sec2 = st.columns(2)
with sec1:
    st.markdown(mini_card(
        "🛡️ Implemented Controls",
        "· bcrypt password hashing with per-user salts<br>"
        "· Parameterized SQL queries (no injection surface)<br>"
        "· Session-guarded pages — every route checks authentication<br>"
        "· Input validation on signup, login and prediction forms",
    ), unsafe_allow_html=True)
with sec2:
    st.markdown(mini_card(
        "🚫 Never Committed to GitHub",
        "· <b>venv/</b> — virtual environment<br>"
        "· <b>.env</b> — environment configuration<br>"
        "· <b>*.db</b> — database with real user records<br>"
        "· <b>__pycache__/</b> and IDE/OS artifacts",
    ), unsafe_allow_html=True)

st.caption("TruthGuard · Lab 9 prototype · predictions are simulated until the trained model is integrated.")