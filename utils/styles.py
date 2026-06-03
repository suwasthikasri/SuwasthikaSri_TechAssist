
"""Shared CSS for the TechAssist corporate theme — v2 enhanced."""

SHARED_CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, .stApp {
    font-family: 'DM Sans', sans-serif !important;
    background: #E8EEF7 !important;
    color: #0D1B2A !important;
    font-size: 15px !important;
}

.stApp { padding: 0 !important; }
#MainMenu, footer, header { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── Top Nav Bar ── */
.ta-nav-bar {
    background: #0A2540;
    padding: 0 40px;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 3px solid #2563EB;
}

/* ── Page Wrapper ── */
.page-wrapper {
    max-width: 1100px;
    margin: 0 auto;
    padding: 40px 28px 80px;
}
.page-wrapper-narrow {
    max-width: 560px;
    margin: 0 auto;
    padding: 48px 28px 80px;
}

/* ── Card ── */
.card {
    background: #FFFFFF;
    border-radius: 16px;
    border: 1px solid #C7D7F0;
    padding: 28px 32px;
    margin-bottom: 20px;
    box-shadow: 0 2px 12px rgba(37,99,235,0.08);
}

/* ── Global text size boosts ── */
p, div, span, li {
    font-size: 15px !important;
}
h1 { font-size: 28px !important; font-weight: 700 !important; color: #0A2540 !important; }
h2 { font-size: 22px !important; font-weight: 700 !important; color: #0A2540 !important; }
h3 { font-size: 18px !important; font-weight: 600 !important; color: #1E3A5F !important; }

/* ── Streamlit markdown text ── */
.stMarkdown p { font-size: 15px !important; color: #1E3A5F !important; line-height: 1.7 !important; }
.stMarkdown h3 { font-size: 20px !important; color: #0A2540 !important; margin: 20px 0 12px !important; }

/* ── Metric labels & values ── */
[data-testid="stMetricLabel"] { font-size: 13px !important; color: #2563EB !important; font-weight: 600 !important; }
[data-testid="stMetricValue"] { font-size: 28px !important; color: #0A2540 !important; font-weight: 700 !important; }

/* ── Buttons ── */
.stButton > button {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    transition: all 0.15s !important;
    padding: 10px 20px !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #2563EB, #1D4ED8) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 2px 8px rgba(37,99,235,0.3) !important;
}
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1D4ED8, #1E40AF) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(37,99,235,0.4) !important;
}
.stButton > button[kind="secondary"], .stButton > button:not([kind]) {
    background: #FFFFFF !important;
    border: 2px solid #2563EB !important;
    color: #2563EB !important;
}
.stButton > button[kind="secondary"]:hover, .stButton > button:not([kind]):hover {
    background: #EFF6FF !important;
    border-color: #1D4ED8 !important;
    color: #1D4ED8 !important;
}

/* ── Inputs ── */
.stTextInput input {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    border-radius: 10px !important;
    border: 2px solid #C7D7F0 !important;
    background: #F5F8FF !important;
    color: #0A2540 !important;
    padding: 10px 14px !important;
}
.stTextInput input:focus {
    border-color: #2563EB !important;
    background: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.15) !important;
}
.stTextInput label {
    font-size: 14px !important;
    font-weight: 600 !important;
    color: #1E3A5F !important;
}
.stSelectbox > div > div {
    font-size: 15px !important;
    border-radius: 10px !important;
    border: 2px solid #C7D7F0 !important;
    background: #F5F8FF !important;
    color: #0A2540 !important;
}
.stSelectbox label {
    font-size: 14px !important;
    font-weight: 600 !important;
    color: #1E3A5F !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    background: rgba(255,255,255,0.15);
    border-radius: 12px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 9px;
    color: #94A3B8;
    font-weight: 600;
    font-size: 14px !important;
    padding: 9px 28px;
}
.stTabs [aria-selected="true"] {
    background: #2563EB !important;
    color: white !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0A2540 !important;
}
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown div,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #CBD5E1 !important;
    font-size: 14px !important;
}
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] strong {
    color: #E2E8F0 !important;
    font-size: 16px !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.1) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    color: #E2E8F0 !important;
    font-size: 13px !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255,255,255,0.2) !important;
}
[data-testid="stSidebar"] [data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
    font-size: 12px !important;
}
[data-testid="stSidebar"] [data-testid="stMetricValue"] {
    color: #60A5FA !important;
    font-size: 22px !important;
}

/* ── Stat cards ── */
.stat-card {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #C7D7F0;
    padding: 22px 26px;
    text-align: center;
    box-shadow: 0 2px 10px rgba(37,99,235,0.08);
}
.stat-value { font-size: 34px !important; font-weight: 700; color: #2563EB; }
.stat-label { font-size: 13px !important; color: #1E3A5F; font-weight: 600; margin-top: 5px;
              text-transform: uppercase; letter-spacing: 0.06em; }

/* ── Alerts & success ── */
.stSuccess { font-size: 14px !important; }
.stError   { font-size: 14px !important; }
.stWarning { font-size: 14px !important; }
.stInfo    { font-size: 14px !important; }

/* ── Caption / small text ── */
.stCaption, [data-testid="stCaptionContainer"] {
    font-size: 13px !important;
    color: #3B5A8A !important;
}

/* ── Code blocks ── */
code {
    background: #EFF6FF !important;
    color: #1D4ED8 !important;
    padding: 2px 7px !important;
    border-radius: 5px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
}
"""

NAV_LOGO_HTML = """
<div style="background:linear-gradient(90deg,#0A2540,#0F3460);padding:0 40px;height:64px;
            display:flex;align-items:center;justify-content:space-between;
            border-bottom:3px solid #2563EB;box-shadow:0 2px 12px rgba(0,0,0,0.25);">
  <div style="display:flex;align-items:center;gap:14px;">
    <div style="width:40px;height:40px;background:linear-gradient(135deg,#2563EB,#1D4ED8);
                border-radius:11px;display:flex;align-items:center;justify-content:center;
                font-size:20px;box-shadow:0 2px 8px rgba(37,99,235,0.4);">🖥️</div>
    <div>
      <div style="font-size:18px;font-weight:700;color:#FFFFFF;letter-spacing:-0.3px;">TechAssist</div>
      <div style="font-size:11px;color:#7DD3FC;margin-top:1px;font-weight:500;">IT Helpdesk · Powered by AI</div>
    </div>
  </div>
  <div style="display:flex;align-items:center;gap:12px;">
    <div style="width:36px;height:36px;background:linear-gradient(135deg,#2563EB,#7C3AED);
                border-radius:50%;display:flex;align-items:center;justify-content:center;
                font-size:15px;font-weight:700;color:white;box-shadow:0 2px 6px rgba(124,58,237,0.4);">{initial}</div>
    <div style="font-size:15px;color:#E2E8F0;font-weight:600;">{username}</div>
  </div>
</div>
"""


def inject_css():
    import streamlit as st
    st.markdown(f"<style>{SHARED_CSS}</style>", unsafe_allow_html=True)


def render_nav(page: str = "home"):
    import streamlit as st
    from utils.auth import current_user

    user = current_user()
    name = user.get("name", "User")
    initial = name[0].upper() if name else "U"

    st.markdown(NAV_LOGO_HTML.format(initial=initial, username=name), unsafe_allow_html=True)

    # Nav button strip
    st.markdown("""
    <style>
    div.ta-nav-strip > div[data-testid="stHorizontalBlock"] {
        background: #0F2D4A;
        padding: 6px 32px 8px;
        gap: 4px;
        border-bottom: 1px solid #1E3A5F;
        margin-bottom: 0 !important;
    }
    div.ta-nav-strip .stButton > button {
        background: transparent !important;
        border: none !important;
        color: #7DD3FC !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        padding: 7px 20px !important;
        border-radius: 8px !important;
        min-height: 36px !important;
        letter-spacing: 0.01em !important;
    }
    div.ta-nav-strip .stButton > button:hover {
        color: #FFFFFF !important;
        background: rgba(37,99,235,0.3) !important;
    }
    </style>
    <div class="ta-nav-strip">
    """, unsafe_allow_html=True)

    cols = st.columns([1, 1, 1, 1, 5])
    nav_items = [
        ("🏠  Home",       "home"),
        ("💬  Chat",       "chat"),
        ("📊  Dashboard",  "dashboard"),
        ("📞  Contact",    "contact"),
    ]
    for i, (label, target) in enumerate(nav_items):
        with cols[i]:
            btn_label = f"▶ {label}" if page == target else label
            if st.button(btn_label, key=f"nav_{target}"):
                st.session_state.page = target
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
