import streamlit as st
from utils.auth import login_user, register_user
from utils.styles import inject_css


def show_login_page():
    inject_css()

    # Full-page background
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #0A2540 0%, #1E3A5F 50%, #0A2540 100%) !important; }
    .stTabs [data-baseweb="tab-list"] { gap: 0; background: #FFFFFF18; border-radius: 10px; padding: 4px; }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px; color: #94A3B8; font-weight: 500;
        padding: 8px 24px; font-size: 14px;
    }
    .stTabs [aria-selected="true"] { background: #2563EB !important; color: white !important; }
    .stTextInput label { color: #E2E8F0 !important; font-size: 13px !important; }
    .stSelectbox label { color: #E2E8F0 !important; font-size: 13px !important; }
    .stTextInput input { background: #FFFFFF12 !important; color: #F1F5F9 !important; border-color: #FFFFFF25 !important; }
    .stTextInput input:focus { border-color: #2563EB !important; background: #FFFFFF18 !important; }
    .stSelectbox > div > div { background: #FFFFFF12 !important; color: #F1F5F9 !important; }
    div[data-testid="stForm"] { background: transparent !important; border: none !important; }
    </style>
    """, unsafe_allow_html=True)

    # Centered login card
    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.markdown("""
        <div style="text-align:center; padding: 40px 0 28px;">
          <div style="width:60px;height:60px;background:linear-gradient(135deg,#2563EB,#1D4ED8);
                      border-radius:18px;margin:0 auto 16px;display:flex;align-items:center;
                      justify-content:center;font-size:28px;">🖥️</div>
          <div style="font-size:26px;font-weight:700;color:#FFFFFF;letter-spacing:-0.5px;">TechAssist</div>
          <div style="font-size:13px;color:#94A3B8;margin-top:6px;">AI-Powered IT Helpdesk · TechCorp IT Services</div>
        </div>
        """, unsafe_allow_html=True)

        login_tab, register_tab = st.tabs(["  Sign In  ", "  Create Account  "])

        # Login Tab 
        with login_tab:
            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            with st.form("login_form"):
                email = st.text_input("Work Email", placeholder="you@techcorp.com")
                password = st.text_input("Password", type="password", placeholder="••••••••")
                st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
                submitted = st.form_submit_button("Sign In →", use_container_width=True, type="primary")

            if submitted:
                if not email or not password:
                    st.error("Please enter both email and password.")
                else:
                    ok, msg = login_user(email, password)
                    if ok:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

            st.markdown("""
            <div style="margin-top:16px; padding:14px 16px; background:#FFFFFF12;
                        border-radius:10px; border:1px solid #FFFFFF20;">
              <div style="font-size:12px; color:#94A3B8; margin-bottom:8px;">
                🔑 <strong style="color:#E2E8F0;">Demo credentials (for evaluators)</strong>
              </div>
              <div style="font-family:monospace; font-size:12px; color:#60A5FA;">
                Email: demo@techcorp.com<br>Password: Demo@1234
              </div>
            </div>
            """, unsafe_allow_html=True)

        # ── Register Tab ──────────────────────────────────────────────────────
        with register_tab:
            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            with st.form("register_form"):
                name = st.text_input("Full Name", placeholder="John Smith")
                reg_email = st.text_input("Work Email", placeholder="you@techcorp.com")
                department = st.selectbox("Department",
                    ["IT", "Engineering", "Finance", "HR", "Operations", "Sales", "Marketing", "Other"])
                reg_password = st.text_input("Password", type="password",
                    placeholder="Min 8 chars, 1 uppercase, 1 number")
                confirm = st.text_input("Confirm Password", type="password", placeholder="Re-enter password")
                st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
                reg_submitted = st.form_submit_button("Create Account →", use_container_width=True, type="primary")

            if reg_submitted:
                if not all([name, reg_email, reg_password, confirm]):
                    st.error("Please fill in all fields.")
                elif reg_password != confirm:
                    st.error("Passwords do not match.")
                else:
                    ok, msg = register_user(name, reg_email, department, reg_password)
                    if ok:
                        st.success(f"✅ {msg} Please sign in.")
                    else:
                        st.error(msg)

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align:center; font-size:11px; color:#475569; padding-top:12px;">
          Secure IT Support Platform · TechCorp IT Services · 2025
        </div>
        """, unsafe_allow_html=True)
