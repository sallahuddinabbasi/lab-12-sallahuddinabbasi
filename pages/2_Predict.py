import random
from datetime import datetime
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Run Prediction | TruthGuard", page_icon="🔍", layout="wide")

from utils.auth import check_auth
from utils.style import (
    load_css, render_sidebar, hero, feed_item, chip, signal_bar,
    verdict_panel, empty_panel, style_fig, PLOTLY_CONFIG,
    CYAN, ROSE, EMERALD, VIOLET, AMBER, BLUE,
)

check_auth()
load_css()
render_sidebar()

if "history" not in st.session_state:
    st.session_state["history"] = []

# ------------------------------------------------------------------
# Simulated heuristic engine (replaced by trained model in final lab)
# ------------------------------------------------------------------
SENSATIONAL = ["shocking", "miracle", "secret", "exposed", "urgent", "conspiracy",
               "you won't believe", "cure", "hoax", "insane", "leaked", "cover-up"]
CREDIBLE = ["according to", "reuters", "officials", "reported", "statement",
            "ministry", "university", "study published", "press release"]

EXAMPLES = {
    "fake_health": {
        "headline": "SHOCKING: Miracle fruit cures ALL viruses overnight, insiders claim",
        "text": ("A secret miracle fruit discovered in a remote jungle can cure every known "
                 "virus overnight, according to anonymous insiders!!! Big Pharma is desperate "
                 "to keep this exposed cure hidden from the public. Share this URGENT warning "
                 "before it gets deleted. You won't believe what doctors are saying behind "
                 "closed doors about this insane leaked remedy!"),
    },
    "fake_politics": {
        "headline": "URGENT: Government to BAN all social media next month, leaked memo reveals",
        "text": ("A leaked memo exposes the government's secret plan to ban every social media "
                 "platform next month!!! Insiders say the shocking cover-up is already signed "
                 "and media outlets are being silenced. Share this before the hoax gets "
                 "censored. The conspiracy runs deeper than anyone imagined and citizens "
                 "must act NOW to stop it!"),
    },
    "real_civic": {
        "headline": "City council approves new public transport budget",
        "text": ("The city council approved a revised public transport budget on Tuesday, "
                 "according to an official statement released after the session. Officials "
                 "reported that the plan allocates funds for forty new electric buses and "
                 "the extension of two metro lines over the next three years. The ministry "
                 "said construction tenders will be published in the official gazette, and "
                 "an independent audit will review spending each year."),
    },
    "real_science": {
        "headline": "University study finds urban trees lower summer temperatures",
        "text": ("A study published by researchers at the state university found that "
                 "neighbourhoods with dense tree cover recorded summer temperatures up to "
                 "three degrees lower than nearby areas with little vegetation. According to "
                 "the report, the team measured surface temperatures across sixty districts "
                 "over two summers. Officials said the findings will inform the city's next "
                 "urban planting programme, and the full dataset has been released for "
                 "independent review."),
    },
}


def analyze(headline, body):
    text = f"{headline} {body}".lower()
    words = body.split()
    hits = [w for w in SENSATIONAL if w in text]
    caps = [w for w in words if w.isupper() and len(w) > 2]
    caps_ratio = len(caps) / max(len(words), 1)
    excl = body.count("!") + headline.count("!")
    cred = [m for m in CREDIBLE if m in text]
    short = len(words) < 40

    sens_pts = min(len(hits) * 12, 42)
    caps_pts = min(round(caps_ratio * 100), 20)
    punc_pts = min(excl * 6, 18)
    short_pts = 8 if short else 0
    cred_pts = min(len(cred) * 9, 30)

    prob = max(4, min(97, 10 + sens_pts + caps_pts + punc_pts + short_pts - cred_pts))
    is_fake = prob >= 50
    confidence = float(prob if is_fake else 100 - prob)

    signals = [
        ("Sensational language", sens_pts / 42 * 100, ROSE, f"{len(hits)} trigger term(s)"),
        ("ALL-CAPS emphasis", caps_pts / 20 * 100, AMBER, f"{caps_ratio:.0%} of words"),
        ("Emotional punctuation", punc_pts / 18 * 100, VIOLET, f"{excl} exclamation mark(s)"),
        ("Thin content", 100 if short else 12, BLUE, f"{len(words)} words"),
        ("Credible sourcing", cred_pts / 30 * 100, EMERALD, f"{len(cred)} marker(s)"),
    ]

    reasons = []
    if hits:
        reasons.append(f"Contains sensational terms: {', '.join(hits[:4])}.")
    if excl >= 2:
        reasons.append("Heavy exclamation use suggests emotional manipulation.")
    if caps_ratio > 0.12:
        reasons.append("Unusual ALL-CAPS emphasis typical of clickbait.")
    if short:
        reasons.append("Body is very short — little verifiable detail.")
    if cred:
        reasons.append(f"Credibility markers present: {', '.join(cred[:3])}.")
    if not reasons:
        reasons.append("Neutral tone with no strong misinformation signals.")

    return {"prob": prob, "is_fake": is_fake, "confidence": confidence,
            "signals": signals, "reasons": reasons, "headline": headline.strip()}


# ------------------------------------------------------------------
# Input callbacks
# ------------------------------------------------------------------
def load_example(key):
    ex = EXAMPLES[key]
    st.session_state["pg_headline"] = ex["headline"]
    st.session_state["pg_text"] = ex["text"]


def load_random():
    load_example(random.choice(list(EXAMPLES)))


def clear_inputs():
    st.session_state["pg_headline"] = ""
    st.session_state["pg_text"] = ""
    st.session_state["last_result"] = None


hero(
    "PREDICTION ENGINE · SIMULATED MODE",
    "Analyze an Article",
    "Paste a headline and body — the heuristic engine scores misinformation signals instantly.",
)

left, right = st.columns([1.15, 1])

with left:
    st.markdown("#### 📥 Article Input")
    e1, e2, e3 = st.columns(3)
    e1.button("🧪 Fake example", on_click=load_example, args=("fake_health",), use_container_width=True)
    e2.button("📰 Real example", on_click=load_example, args=("real_civic",), use_container_width=True)
    e3.button("🎲 Random", on_click=load_random, use_container_width=True)

    st.text_input("Headline", key="pg_headline", placeholder="Paste the news headline…")
    st.text_area("Article body", key="pg_text", height=190,
                 placeholder="Paste the article or social media post text…")

    body_now = st.session_state.get("pg_text", "")
    n_words = len(body_now.split())
    n_excl = body_now.count("!")
    n_caps = sum(1 for w in body_now.split() if w.isupper() and len(w) > 2)
    st.markdown(
        chip("words", n_words, CYAN) + chip("exclamations", n_excl, AMBER)
        + chip("CAPS words", n_caps, VIOLET),
        unsafe_allow_html=True,
    )
    st.write("")

    a1, a2 = st.columns([2, 1])
    analyze_clicked = a1.button("🔍 Analyze Article", type="primary", use_container_width=True)
    a2.button("✖ Clear", on_click=clear_inputs, use_container_width=True)

    if analyze_clicked:
        headline = st.session_state.get("pg_headline", "").strip()
        body = st.session_state.get("pg_text", "").strip()
        if len(headline) < 5:
            st.error("Headline must be at least 5 characters.")
        elif len(body.split()) < 15:
            st.error("Article body must contain at least 15 words for a reliable analysis.")
        else:
            result = analyze(headline, body)
            st.session_state["last_result"] = result
            ts = datetime.now().strftime("%H:%M")
            st.session_state["history"].insert(0, {
                "verdict": "FAKE" if result["is_fake"] else "REAL",
                "title": result["headline"],
                "meta": f"Session · {ts} · confidence {result['confidence']:.1f}%",
            })
            st.session_state["history"] = st.session_state["history"][:12]
            st.toast("Analysis complete — added to your session feed.")

with right:
    st.markdown("#### 🧠 Engine Output")
    res = st.session_state.get("last_result")
    if res:
        st.markdown(verdict_panel(res["is_fake"], res["confidence"]), unsafe_allow_html=True)

        gauge = go.Figure(go.Indicator(
            mode="gauge+number", value=res["prob"],
            number={"suffix": "%", "font": {"size": 32, "color": "#E2E8F0"}},
            title={"text": "Fake probability", "font": {"color": "#8FA3BF", "size": 13}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#46587A",
                         "tickfont": {"color": "#8FA3BF"}},
                "bar": {"color": ROSE if res["is_fake"] else EMERALD, "thickness": 0.28},
                "bgcolor": "rgba(0,0,0,0)", "borderwidth": 0,
                "steps": [
                    {"range": [0, 50], "color": "rgba(52,211,153,0.10)"},
                    {"range": [50, 100], "color": "rgba(251,113,133,0.10)"},
                ],
                "threshold": {"line": {"color": AMBER, "width": 3},
                              "thickness": 0.8, "value": 50},
            },
        ))
        st.plotly_chart(style_fig(gauge, 225), use_container_width=True, config=PLOTLY_CONFIG)

        st.markdown("".join(signal_bar(l, p, c, n) for l, p, c, n in res["signals"]),
                    unsafe_allow_html=True)
        with st.expander("🧾 Why this verdict?"):
            for r in res["reasons"]:
                st.markdown(f"- {r}")
    else:
        st.markdown(empty_panel(
            "Awaiting analysis",
            "Load one of the sample articles or paste your own text, "
            "then press <b>Analyze Article</b>.<br>The verdict, confidence gauge and "
            "signal breakdown will appear here.",
        ), unsafe_allow_html=True)

# ------------------------------------------------------------------
# Session history
# ------------------------------------------------------------------
st.write("")
h1, h2 = st.columns([3, 1])
with h1:
    st.markdown("#### 🕘 Session Analysis History")
with h2:
    if st.button("🗑 Clear history", use_container_width=True):
        st.session_state["history"] = []
        st.toast("Session history cleared.")

if st.session_state["history"]:
    st.markdown(
        "".join(feed_item(h["verdict"], h["title"], h["meta"])
                for h in st.session_state["history"]),
        unsafe_allow_html=True,
    )
    st.caption("These analyses also appear in the Home page live feed.")
else:
    st.caption("No analyses yet in this session — your results will be listed here.")

st.caption("⚠️ Simulated heuristic engine for Lab 9 — will be replaced by the trained "
           "TF-IDF + Logistic Regression model in the final project.")