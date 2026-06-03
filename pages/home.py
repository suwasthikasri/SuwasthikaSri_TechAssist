import streamlit as st
from utils.styles import inject_css, render_nav
from utils.auth import logout_user, current_user


def show_home_page():
    inject_css()

    page = st.session_state.get("page", "home")

    if page == "chat":
        from pages.chat import show_chat_page
        show_chat_page()
        return
    if page == "dashboard":
        from pages.dashboard import show_dashboard_page
        show_dashboard_page()
        return
    if page == "contact":
        _show_contact_page()
        return

    #  Default: Home 
    render_nav("home")
    user = current_user()
    name = user.get("name", "there")

    st.markdown('<div class="page-wrapper">', unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#0A2540 0%,#1E3A5F 100%);
                border-radius:20px;padding:44px 48px;margin-bottom:32px;
                border:1px solid #1E40AF33;position:relative;overflow:hidden;">
      <div style="position:absolute;top:-60px;right:-60px;width:220px;height:220px;
                  background:radial-gradient(circle,#2563EB22,transparent 70%);border-radius:50%;"></div>
      <div style="font-size:13px;color:#60A5FA;font-weight:600;letter-spacing:0.08em;
                  text-transform:uppercase;margin-bottom:10px;">Welcome back</div>
      <div style="font-size:30px;font-weight:700;color:#FFFFFF;margin-bottom:10px;">
        Hello, {name.split()[0]}! 👋
      </div>
      <div style="font-size:15px;color:#94A3B8;line-height:1.7;max-width:560px;margin-bottom:28px;">
        TechAssist is your AI-powered IT support assistant. Get instant help for common IT issues,
        track your support tickets, and explore analytics — all in one place.
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <span style="background:#2563EB;color:white;padding:7px 18px;border-radius:20px;
                     font-size:13px;font-weight:600;">● Online & Ready</span>
        <span style="background:#FFFFFF18;color:#E2E8F0;padding:7px 18px;border-radius:20px;
                     font-size:13px;font-weight:500;">🧠 RAG-Powered</span>
        <span style="background:#FFFFFF18;color:#E2E8F0;padding:7px 18px;border-radius:20px;
                     font-size:13px;font-weight:500;">🎫 Auto Ticketing</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Quick Access")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="card" style="text-align:center;padding:28px 20px;">
          <div style="font-size:36px;margin-bottom:12px;">💬</div>
          <div style="font-size:16px;font-weight:700;color:#0A2540;margin-bottom:6px;">IT Chat Support</div>
          <div style="font-size:13px;color:#64748B;line-height:1.6;">
            Get instant AI-powered help for password resets, VPN, email, and more.
          </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Chat →", key="go_chat", use_container_width=True, type="primary"):
            st.session_state.page = "chat"
            st.rerun()

    with c2:
        st.markdown("""
        <div class="card" style="text-align:center;padding:28px 20px;">
          <div style="font-size:36px;margin-bottom:12px;">📊</div>
          <div style="font-size:16px;font-weight:700;color:#0A2540;margin-bottom:6px;">Analytics Dashboard</div>
          <div style="font-size:13px;color:#64748B;line-height:1.6;">
            View ticket trends, resolution stats, and AI-generated support insights.
          </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("View Dashboard →", key="go_dash", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

    with c3:
        st.markdown("""
        <div class="card" style="text-align:center;padding:28px 20px;">
          <div style="font-size:36px;margin-bottom:12px;">📞</div>
          <div style="font-size:16px;font-weight:700;color:#0A2540;margin-bottom:6px;">Contact IT Team</div>
          <div style="font-size:13px;color:#64748B;line-height:1.6;">
            Reach the IT helpdesk directly via email, phone, or raise a priority ticket.
          </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Contact Us →", key="go_contact", use_container_width=True):
            st.session_state.page = "contact"
            st.rerun()

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    st.markdown("### What TechAssist Can Help With")
    issues = [
        ("🔑", "Password Reset",       "Forgot password, account locked, MFA issues"),
        ("🌐", "VPN & Network",         "VPN not connecting, slow network, remote access"),
        ("💿", "Software Install",      "Request apps, license issues, installation errors"),
        ("💻", "Hardware Issues",       "Laptop faults, printer problems, peripheral issues"),
        ("📧", "Email & Outlook",       "Not syncing, calendar issues, Outlook crashes"),
        ("🔐", "Access & Permissions",  "Shared drive access, SharePoint, role changes"),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(issues):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="card" style="padding:18px 20px;margin-bottom:12px;">
              <div style="font-size:22px;margin-bottom:8px;">{icon}</div>
              <div style="font-size:14px;font-weight:600;color:#0A2540;margin-bottom:4px;">{title}</div>
              <div style="font-size:12px;color:#64748B;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    _, btn_col, _ = st.columns([3, 1, 3])
    with btn_col:
        if st.button("Sign Out", use_container_width=True):
            logout_user()
            st.session_state.page = "home"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


def _show_contact_page():
    inject_css()
    render_nav("contact")
    st.markdown('<div class="page-wrapper-narrow">', unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-bottom:28px;">
      <div style="font-size:26px;font-weight:700;color:#0A2540;margin-bottom:6px;">Contact IT Support</div>
      <div style="font-size:14px;color:#64748B;">Reach us through any of the channels below.
      We're here Monday–Friday, 8 AM – 8 PM IST.</div>
    </div>
    """, unsafe_allow_html=True)

    contacts = [
        ("📧", "IT Helpdesk Email",   "itsupport@techcorp.com",       "Response within 2 business hours"),
        ("📞", "Helpdesk Phone",      "Ext. 1234 · +91-44-12345678",  "Available 8 AM – 8 PM IST"),
        ("🔒", "IT Security",         "itsecurity@techcorp.com",       "For security incidents and policy queries"),
        ("💻", "Hardware Support",    "hardware@techcorp.com",         "For physical device replacements"),
        ("🌐", "Self-Service Portal", "https://portal.techcorp.com",   "Password reset, software requests"),
    ]
    for icon, title, value, note in contacts:
        st.markdown(f"""
        <div class="card" style="display:flex;gap:16px;align-items:flex-start;">
          <div style="font-size:26px;flex-shrink:0;">{icon}</div>
          <div>
            <div style="font-size:14px;font-weight:600;color:#0A2540;">{title}</div>
            <div style="font-size:13px;color:#2563EB;margin:3px 0;">{value}</div>
            <div style="font-size:12px;color:#64748B;">{note}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    if st.button("← Back to Home", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
