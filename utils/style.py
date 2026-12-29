"""TruthGuard shared visual language: palette, CSS, HTML components, sidebar."""
import streamlit as st

# ---- Palette -------------------------------------------------------
CYAN = "#22D3EE"
VIOLET = "#A78BFA"
ROSE = "#FB7185"
EMERALD = "#34D399"
AMBER = "#FBBF24"
BLUE = "#60A5FA"
INK = "#0B1120"
SURFACE = "#121B30"
TEXT = "#E2E8F0"
MUTED = "#8FA3BF"
LINE = "rgba(148,163,184,0.14)"

CHART_SEQUENCE = [CYAN, ROSE, EMERALD, VIOLET, AMBER, BLUE]

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
#MainMenu, footer { visibility: hidden; }
[data-testid="stHeader"] { background: transparent; }

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(1100px 550px at 85% -10%, rgba(34,211,238,0.07), transparent 60%),
        radial-gradient(900px 500px at -10% 110%, rgba(129,140,248,0.07), transparent 60%),
        #0B1120;
}
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px; }

/* Scrollbars in-theme */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #0E1628; }
::-webkit-scrollbar-thumb { background: #22314F; border-radius: 8px; border: 2px solid #0E1628; }
::-webkit-scrollbar-thumb:hover { background: #22D3EE; }
::selection { background: rgba(34,211,238,0.28); }

/* Motion */
@keyframes fadeUp { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
@keyframes pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(34,211,238,0.45); } 50% { box-shadow: 0 0 0 7px rgba(34,211,238,0); } }
.hero, .kpi-card, .mini-card, .feed-item, .verdict-panel { animation: fadeUp .4s ease both; }

/* Sidebar */
[data-testid="stSidebar"] { background: #0E1628; border-right: 1px solid rgba(148,163,184,0.12); }
[data-testid="stSidebarNav"] { display: none; }
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] { border-radius: 10px; padding: 0.35rem 0.6rem; }
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover { background: rgba(34,211,238,0.08); }
[data-testid="stSidebar"] a[aria-current="page"] {
    background: rgba(34,211,238,0.12); border: 1px solid rgba(34,211,238,0.35); border-radius: 10px;
}

/* Hero */
.hero {
    padding: 2rem 2.4rem; border-radius: 18px;
    background: linear-gradient(120deg, rgba(34,211,238,0.12), rgba(129,140,248,0.12));
    border: 1px solid rgba(34,211,238,0.22); margin-bottom: 1.6rem;
}
.hero-eyebrow { color: #22D3EE; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.22em; margin-bottom: 0.5rem; }
.hero-title {
    font-size: 2.4rem; font-weight: 800; line-height: 1.15;
    background: linear-gradient(90deg, #67E8F9, #A5B4FC);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-sub { color: #94A3B8; margin-top: 0.6rem; font-size: 1rem; }

/* KPI cards */
.kpi-card {
    background: #121B30; border: 1px solid rgba(148,163,184,0.14);
    border-top: 3px solid #22D3EE; border-radius: 14px; padding: 1rem 1.2rem; height: 100%;
}
.kpi-label { color: #8FA3BF; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.14em; }
.kpi-value { color: #F1F5F9; font-size: 1.85rem; font-weight: 800; margin-top: 0.15rem; }
.kpi-delta { font-size: 0.78rem; font-weight: 600; margin-top: 0.2rem; }

/* Feed */
.feed-item {
    display: flex; gap: 0.8rem; align-items: flex-start;
    background: #121B30; border: 1px solid rgba(148,163,184,0.12);
    border-radius: 12px; padding: 0.75rem 1rem; margin-bottom: 0.55rem;
}
.badge { padding: 0.18rem 0.6rem; border-radius: 999px; font-size: 0.68rem; font-weight: 800; letter-spacing: 0.06em; white-space: nowrap; margin-top: 0.15rem; }
.badge-fake { background: rgba(251,113,133,0.12); color: #FB7185; border: 1px solid rgba(251,113,133,0.45); }
.badge-real { background: rgba(52,211,153,0.12); color: #34D399; border: 1px solid rgba(52,211,153,0.45); }
.feed-title { color: #E2E8F0; font-weight: 600; font-size: 0.92rem; overflow-wrap: anywhere; }
.feed-meta { color: #7C8DB0; font-size: 0.76rem; margin-top: 0.15rem; }

/* Mini cards */
.mini-card { background: #121B30; border: 1px solid rgba(148,163,184,0.12); border-radius: 14px; padding: 1.1rem 1.2rem; height: 100%; }
.mini-card h4 { color: #E2E8F0; margin: 0 0 0.35rem 0; font-size: 0.95rem; }
.mini-card p { color: #8FA3BF; font-size: 0.82rem; margin: 0; line-height: 1.55; }

/* User card */
.user-card { display: flex; align-items: center; gap: 0.7rem; background: #121B30; border: 1px solid rgba(34,211,238,0.25); border-radius: 12px; padding: 0.7rem 0.9rem; margin: 0.8rem 0 1rem 0; }
.avatar { width: 38px; height: 38px; border-radius: 50%; background: linear-gradient(135deg, #22D3EE, #818CF8); color: #0B1120; display: flex; align-items: center; justify-content: center; font-weight: 800; }
.user-name { color: #F1F5F9; font-weight: 700; font-size: 0.9rem; }
.user-role { color: #34D399; font-size: 0.72rem; }

/* Forms & inputs */
[data-testid="stForm"] { background: #101A2E; border: 1px solid rgba(34,211,238,0.22); border-radius: 16px; padding: 1.4rem 1.5rem; }
.stTextInput input, .stTextArea textarea {
    background: #0E1628 !important; border: 1px solid rgba(148,163,184,0.25) !important;
    border-radius: 10px !important; color: #E2E8F0 !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #22D3EE !important; box-shadow: 0 0 0 2px rgba(34,211,238,0.18) !important;
}

/* Buttons: ghost secondary, gradient primary */
.stButton > button {
    background: #121B30; color: #C7D2E4; border: 1px solid rgba(148,163,184,0.25);
    border-radius: 10px; font-weight: 600; padding: 0.55rem 1.2rem; transition: all .2s ease;
}
.stButton > button:hover { border-color: #22D3EE; color: #22D3EE; transform: translateY(-1px); }
.stButton > button[kind="primary"],
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #0891B2, #6366F1); color: #FFFFFF; border: none;
    border-radius: 10px; font-weight: 700; padding: 0.55rem 1.2rem; transition: all .2s ease;
}
.stButton > button[kind="primary"]:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-1px); box-shadow: 0 8px 20px rgba(34,211,238,0.25); color: #FFFFFF; border: none;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] { gap: 6px; justify-content: center; }
.stTabs [data-baseweb="tab"] { background: #121B30; border-radius: 10px 10px 0 0; color: #8FA3BF; font-weight: 600; }
.stTabs [aria-selected="true"] { color: #22D3EE !important; }

/* Verdict panel */
.verdict-panel { background: #121B30; border: 1px solid; border-radius: 16px; padding: 1.4rem 1.6rem; margin-bottom: 0.8rem; }
.verdict-eyebrow { font-size: 0.68rem; font-weight: 800; letter-spacing: 0.22em; }
.verdict-label { font-size: 1.9rem; font-weight: 800; margin-top: 0.3rem; }
.verdict-conf { color: #C7D2E4; font-size: 0.95rem; margin-top: 0.4rem; }
.verdict-sub { color: #8FA3BF; font-size: 0.82rem; margin-top: 0.4rem; line-height: 1.5; }

/* Signal bars */
.signal-row { margin-bottom: 0.7rem; }
.signal-head { display: flex; justify-content: space-between; color: #C7D2E4; font-size: 0.8rem; font-weight: 600; margin-bottom: 0.25rem; }
.signal-track { height: 8px; background: #0E1628; border: 1px solid rgba(148,163,184,0.15); border-radius: 999px; overflow: hidden; }
.signal-fill { height: 100%; border-radius: 999px; transition: width .5s ease; }

/* Chips */
.chip { display: inline-block; background: #121B30; border: 1px solid rgba(148,163,184,0.2); border-radius: 999px; padding: 0.25rem 0.75rem; font-size: 0.76rem; color: #8FA3BF; margin-right: 0.4rem; }

/* Empty state */
.empty-panel { background: rgba(18,27,48,0.6); border: 1px dashed rgba(148,163,184,0.35); border-radius: 16px; padding: 2rem 1.6rem; text-align: center; }
.empty-title { color: #C7D2E4; font-weight: 700; font-size: 1.05rem; }
.empty-body { color: #7C8DB0; font-size: 0.85rem; margin-top: 0.4rem; line-height: 1.6; }

/* Timeline */
.t-item { display: flex; gap: 1rem; position: relative; padding-bottom: 1.4rem; }
.t-item::before { content: ""; position: absolute; left: 7px; top: 20px; bottom: -2px; width: 2px; background: rgba(148,163,184,0.15); }
.t-item:last-child::before { display: none; }
.t-dot { width: 16px; height: 16px; border-radius: 50%; margin-top: 3px; flex-shrink: 0; }
.t-item.done .t-dot { background: #34D399; box-shadow: 0 0 10px rgba(52,211,153,0.4); }
.t-item.active .t-dot { background: #22D3EE; animation: pulse 1.6s infinite; }
.t-item.pending .t-dot { background: #2A3A57; border: 2px solid #46587A; }
.t-title { color: #E2E8F0; font-weight: 700; font-size: 0.95rem; }
.t-status { font-size: 0.6rem; letter-spacing: 0.12em; font-weight: 800; margin-left: 0.6rem; padding: 0.14rem 0.55rem; border-radius: 999px; vertical-align: middle; }
.t-item.done .t-status { color: #34D399; background: rgba(52,211,153,0.1); }
.t-item.active .t-status { color: #22D3EE; background: rgba(34,211,238,0.1); }
.t-item.pending .t-status { color: #8FA3BF; background: rgba(148,163,184,0.1); }
.t-desc { color: #8FA3BF; font-size: 0.82rem; margin-top: 0.25rem; line-height: 1.55; }

/* Expander & dataframe */
[data-testid="stExpander"] { background: #121B30; border: 1px solid rgba(148,163,184,0.14); border-radius: 12px; }
[data-testid="stDataFrame"] { border: 1px solid rgba(148,163,184,0.14); border-radius: 12px; overflow: hidden; }
</style>
"""


def load_css():
    st.markdown(_CSS, unsafe_allow_html=True)
    if not st.session_state.get("authenticated"):
        st.markdown(
            "<style>[data-testid='stSidebar'],[data-testid='stSidebarCollapsedControl']{display:none;}</style>",
            unsafe_allow_html=True,
        )


# ---- HTML components ----------------------------------------------
def hero(eyebrow, title, subtitle):
    st.markdown(
        f'<div class="hero"><div class="hero-eyebrow">{eyebrow}</div>'
        f'<div class="hero-title">{title}</div>'
        f'<div class="hero-sub">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )


def kpi_card(label, value, delta, accent):
    return (
        f'<div class="kpi-card" style="border-top-color:{accent};">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="kpi-delta" style="color:{accent};">{delta}</div></div>'
    )


def mini_card(title, body):
    return f'<div class="mini-card"><h4>{title}</h4><p>{body}</p></div>'


def feed_item(verdict, title, meta):
    badge = "badge-fake" if verdict == "FAKE" else "badge-real"
    if len(title) > 90:
        title = title[:87] + "…"
    return (
        f'<div class="feed-item"><span class="badge {badge}">{verdict}</span>'
        f'<div><div class="feed-title">{title}</div>'
        f'<div class="feed-meta">{meta}</div></div></div>'
    )


def chip(label, value, color=CYAN):
    return f'<span class="chip"><b style="color:{color};">{value}</b> {label}</span>'


def signal_bar(label, pct, color, note=""):
    pct = max(0.0, min(100.0, float(pct)))
    note = note or f"{pct:.0f}%"
    return (
        f'<div class="signal-row">'
        f'<div class="signal-head"><span>{label}</span><span style="color:{color};">{note}</span></div>'
        f'<div class="signal-track"><div class="signal-fill" style="width:{pct}%;background:{color};"></div></div>'
        f'</div>'
    )


def verdict_panel(is_fake, confidence):
    color = ROSE if is_fake else EMERALD
    label = "🚨 FAKE NEWS" if is_fake else "✅ REAL NEWS"
    sub = ("High misinformation risk — verify sources before sharing."
           if is_fake else
           "Credibility signals detected — consistent with verified reporting.")
    return (
        f'<div class="verdict-panel" style="border-color:{color}55;box-shadow:0 0 34px {color}22;">'
        f'<div class="verdict-eyebrow" style="color:{color};">ENGINE VERDICT</div>'
        f'<div class="verdict-label" style="color:{color};">{label}</div>'
        f'<div class="verdict-conf">Confidence <b style="color:{color};">{confidence:.1f}%</b></div>'
        f'<div class="verdict-sub">{sub}</div></div>'
    )


def empty_panel(title, body):
    return f'<div class="empty-panel"><div class="empty-title">{title}</div><div class="empty-body">{body}</div></div>'


def timeline_item(status, title, desc):
    label = {"done": "COMPLETE", "active": "IN PROGRESS", "pending": "UPCOMING"}[status]
    return (
        f'<div class="t-item {status}"><div class="t-dot"></div>'
        f'<div><div class="t-title">{title}<span class="t-status">{label}</span></div>'
        f'<div class="t-desc">{desc}</div></div></div>'
    )


# ---- Plotly theming -------------------------------------------------
def style_fig(fig, height=340):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#C7D2E4", size=12),
        margin=dict(l=10, r=10, t=30, b=10),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=MUTED)),
        hoverlabel=dict(bgcolor=SURFACE, bordercolor="rgba(34,211,238,0.4)",
                        font=dict(color=TEXT)),
    )
    return fig


def grid_axes(fig):
    fig.update_xaxes(gridcolor="rgba(148,163,184,0.10)", zerolinecolor="rgba(148,163,184,0.18)")
    fig.update_yaxes(gridcolor="rgba(148,163,184,0.10)", zerolinecolor="rgba(148,163,184,0.18)")
    return fig


PLOTLY_CONFIG = {"displayModeBar": False}


# ---- Shared sidebar ---------------------------------------------------
def render_sidebar():
    with st.sidebar:
        st.markdown("### 🛡️ TruthGuard")
        st.caption("Fake News Intelligence")

        username = st.session_state.get("username") or "Analyst"
        initial = username[0].upper()
        st.markdown(
            f'<div class="user-card"><div class="avatar">{initial}</div>'
            f'<div><div class="user-name">{username}</div>'
            f'<div class="user-role">● Analyst · Online</div></div></div>',
            unsafe_allow_html=True,
        )

        st.markdown("**NAVIGATION**")
        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/1_Dashboard.py", label="Analytics", icon="📊")
        st.page_link("pages/2_Predict.py", label="Run Prediction", icon="🔍")
        st.page_link("pages/3_About.py", label="About Project", icon="ℹ️")

        st.divider()
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state["authenticated"] = False
            st.session_state["username"] = None
            st.rerun()

        st.caption("🟢 Engine online · simulated mode")
        st.caption("TruthGuard v0.9 · Lab 9 Prototype")