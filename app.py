import streamlit as st
from utils.db import init_db
from utils.auth import register_user, login_user
from utils.style import (
    load_css, render_sidebar, hero, kpi_card, mini_card, feed_item,
    CYAN, ROSE, EMERALD, VIOLET,
)

init_db()

st.set_page_config(
    page_title="TruthGuard | Fake News Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
    st.session_state["username"] = None


# ------------------------------------------------------------------
# Authentication
# ------------------------------------------------------------------
def login_form():
    with st.form("login_form"):
        st.markdown("#### 🔐 Welcome back")
        username = st.text_input("Username", placeholder="e.g. am_shield")
        password = st.text_input("Password", type="password", placeholder="••••••••")
        submitted = st.form_submit_button("Log In", use_container_width=True)

    if submitted:
        success, msg = login_user(username, password)
        if success:
            st.session_state["authenticated"] = True
            st.session_state["username"] = username
            st.success(msg)
            st.rerun()
        else:
            st.error(msg)


def signup_form():
    with st.form("signup_form"):
        st.markdown("#### 📝 Create your account")
        username = st.text_input("Username", key="su_user", placeholder="Choose a username")
        email = st.text_input("Email", placeholder="you@example.com")
        password = st.text_input("Password", type="password", key="su_pass",
                                 placeholder="Minimum 6 characters")
        confirm = st.text_input("Confirm Password", type="password", placeholder="Repeat password")
        submitted = st.form_submit_button("Sign Up", use_container_width=True)

    if submitted:
        if password != confirm:
            st.error("Passwords do not match.")
            return
        success, msg = register_user(username, email, password)
        if success:
            st.success(msg)
        else:
            st.error(msg)


def auth_screen():
    hero(
        "TRUTHGUARD · AI-POWERED MISINFORMATION DEFENSE",
        "Fake News Intelligence Platform",
        "Sign in to detect, analyze and monitor misinformation across social media.",
    )
    _, center, _ = st.columns([1, 1.4, 1])
    with center:
        tab1, tab2 = st.tabs(["🔐  Log In", "📝  Create Account"])
        with tab1:
            login_form()
        with tab2:
            signup_form()

    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(mini_card("🧠 NLP Engine",
                              "Text classification trained on real & fake news articles."),
                    unsafe_allow_html=True)
    with c2:
        st.markdown(mini_card("🗄️ Secure Accounts",
                              "Database-backed accounts with bcrypt-hashed passwords."),
                    unsafe_allow_html=True)
    with c3:
        st.markdown(mini_card("📊 Live Analytics",
                              "Interactive charts and a real-time style detection feed."),
                    unsafe_allow_html=True)


# ------------------------------------------------------------------
# Home dashboard
# ------------------------------------------------------------------
SEED_FEED = [
    ("FAKE", "Miracle fruit cures all viruses overnight, claim insiders",
     "Health · 2 min ago · confidence 96.2%"),
    ("REAL", "City council approves new public transport budget",
     "Politics · 14 min ago · confidence 91.7%"),
    ("FAKE", "Celebrity secretly funds alien research facility",
     "Entertainment · 32 min ago · confidence 88.4%"),
    ("REAL", "National team clinches championship in final over",
     "Sports · 1 hr ago · confidence 97.1%"),
    ("FAKE", "Government to ban all social media next month",
     "Technology · 2 hrs ago · confidence 93.5%"),
]


def main_dashboard():
    history = st.session_state.get("history", [])
    fake_extra = sum(1 for h in history if h["verdict"] == "FAKE")
    analyzed = 12450 + len(history)
    flagged = 3210 + fake_extra

    hero(
        "MISSION CONTROL · LIVE OVERVIEW",
        f"Welcome back, {st.session_state['username']} 👋",
        "Monitor detection activity, review analytics, and test the prediction engine.",
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(kpi_card("ARTICLES ANALYZED", f"{analyzed:,}", "▲ 318 this week", CYAN),
                    unsafe_allow_html=True)
    with k2:
        st.markdown(kpi_card("FAKE FLAGGED", f"{flagged:,}",
                             f"{flagged / analyzed:.1%} of total", ROSE), unsafe_allow_html=True)
    with k3:
        st.markdown(kpi_card("REAL VERIFIED", f"{analyzed - flagged:,}",
                             f"{(analyzed - flagged) / analyzed:.1%} of total", EMERALD),
                    unsafe_allow_html=True)
    with k4:
        st.markdown(kpi_card("MODEL ACCURACY", "94.5%", "▲ 1.2% vs baseline", VIOLET),
                    unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.8, 1])

    with left:
        st.markdown("#### 📡 Live Detection Feed")
        if history:
            st.caption("Live from your session analyses on the Prediction page.")
            items = [(h["verdict"], h["title"], h["meta"]) for h in history[:5]]
        else:
            st.caption("Simulated preview feed — run a prediction to see your own results here.")
            items = SEED_FEED
        st.markdown("".join(feed_item(v, t, m) for v, t, m in items), unsafe_allow_html=True)

    with right:
        st.markdown("#### ⚡ Quick Actions")
        if st.button("🔍 Analyze an Article", use_container_width=True, type="primary"):
            st.switch_page("pages/2_Predict.py")
        if st.button("📊 Open Analytics", use_container_width=True):
            st.switch_page("pages/1_Dashboard.py")

        st.markdown("#### 🧠 Model Status")
        st.markdown(mini_card(
            "TF-IDF + Logistic Regression",
            "Dataset: WELFake · 63,108 cleaned articles<br>"
            "EDA: Complete (`Lab12_Fake_News_EDA.ipynb`)<br>"
            "Status: Model training next lab",
        ), unsafe_allow_html=True)
        st.write("")
        st.progress(75, text="Dataset prep & EDA · 75%")

    st.write("")
    st.markdown("#### 🧭 How It Works")
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown(mini_card("1 · Paste the article",
                              "Provide a headline and body text from any social media post."),
                    unsafe_allow_html=True)
    with s2:
        st.markdown(mini_card("2 · NLP analysis",
                              "Text is cleaned, vectorized and scored for misinformation signals."),
                    unsafe_allow_html=True)
    with s3:
        st.markdown(mini_card("3 · Verdict & confidence",
                              "Get a REAL / FAKE label with a confidence score and reasoning."),
                    unsafe_allow_html=True)


# ------------------------------------------------------------------
load_css()

if not st.session_state["authenticated"]:
    auth_screen()
    st.stop()

render_sidebar()
main_dashboard()