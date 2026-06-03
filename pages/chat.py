import streamlit as st
import re
import google.generativeai as genai
from utils.styles import inject_css, render_nav
from utils.knowledge_base import SYSTEM_PROMPT, KNOWLEDGE_BASE
from utils.ticket_utils import generate_ticket_id, get_ticket_message
from utils.auth import current_user


def md_to_html(text: str) -> str:
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'`(.+?)`',
        r'<code style="background:#EFF6FF;color:#1D4ED8;padding:2px 6px;'
        r'border-radius:4px;font-family:monospace;">\1</code>', text)
    text = re.sub(r'(?m)^(\d+)\.\s+', r'<br/><strong>\1.</strong> ', text)
    text = re.sub(r'(?m)^[-•]\s+', r'<br/>• ', text)
    text = text.replace('\n\n', '<br/><br/>').replace('\n', '<br/>')
    return text


QUICK_REPLIES = [
    ("🔑 Reset Password",  "I forgot my password and can't log in. How do I reset it?"),
    ("🌐 VPN Not Working", "My VPN is not connecting. I can't access company resources remotely."),
    ("💿 Install Software","I need to install a software application on my work laptop."),
    ("💻 Hardware Issue",  "My laptop is not working properly. I need help with a hardware issue."),
    ("📧 Outlook Problem", "My Outlook email is not working. I can't send or receive emails."),
    ("🔐 Request Access",  "I need access to a shared drive or application. How do I request permissions?"),
]

# for each knowledge base category
CATEGORY_TITLES = {
    "password_reset":       "Password Reset",
    "vpn":                  "VPN & Network",
    "software_installation":"Software Installation",
    "hardware":             "Hardware Issue",
    "email_outlook":        "Email & Outlook",
    "access_permissions":   "Access & Permissions",
}


def _match_knowledge_base(user_input: str) -> str | None:
    """
    Check user input against knowledge base keywords.
    Returns formatted step-by-step response if matched, else None.
    """
    user_lower = user_input.lower()
    for category, data in KNOWLEDGE_BASE.items():
        if any(kw in user_lower for kw in data["keywords"]):
            title = CATEGORY_TITLES.get(category, category.replace("_", " ").title())
            steps = data["steps"]
            return (
                f"**{title} — Here are the steps to resolve your issue:**\n\n"
                f"{steps}\n\n"
                f"If these steps don't resolve the issue, please let me know and I'll escalate it for you."
            )
    return None


def _init_gemini():
    try:
        key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None
    genai.configure(api_key=key)
    return genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=SYSTEM_PROMPT,
    )


def _ask_gemini(model, user_input: str, context: str) -> str:
    """
    Response priority:
    1. Knowledge base keyword match  → instant answer, no API call
    2. Gemini API                    → AI-powered answer
    3. Gemini fails                  → ESCALATE with ticket
    """
    # Try knowledge base first (always works, no API needed)
    kb_response = _match_knowledge_base(user_input)
    if kb_response:
        return kb_response

    # Try Gemini for questions outside the knowledge base 
    if model is None:
        return "ESCALATE: Gemini API not configured"
    try:
        full_input = context + user_input if context else user_input
        chat = model.start_chat(history=st.session_state.gemini_history)
        response = chat.send_message(full_input)
        st.session_state.gemini_history = chat.history
        return response.text.strip()
    except Exception as e:
        # Gemini failed — escalate with ticket 
        return f"ESCALATE: API error — {str(e)}"


def _init_rag():
    """Try to load RAG; gracefully degrade if Pinecone key missing."""
    if st.session_state.get("rag_ready") is not None:
        return
    try:
        key = st.secrets.get("PINECONE_API_KEY", "")
        if not key or key == "PASTE_YOUR_PINECONE_API_KEY_HERE":
            st.session_state.rag_ready = False
            st.session_state.rag_status = "Pinecone key not set — running without RAG."
            return
        from utils.rag_engine import load_rag_engine
        idx, emb, msg = load_rag_engine(key)
        st.session_state.rag_index = idx
        st.session_state.rag_model = emb
        st.session_state.rag_ready = idx is not None
        st.session_state.rag_status = msg
    except Exception as e:
        st.session_state.rag_ready = False
        st.session_state.rag_status = f"RAG init failed: {e}"


def _get_context(query: str) -> str:
    if not st.session_state.get("rag_ready"):
        return ""
    try:
        from utils.rag_engine import retrieve_context
        return retrieve_context(query,
                                st.session_state.rag_index,
                                st.session_state.rag_model)
    except Exception:
        return ""


def _render_message(role: str, content: str, ticket_id: str = None):
    if role == "assistant":
        html_content = md_to_html(content)
        st.markdown(f"""
        <div class="msg-row">
          <div class="msg-avatar bot-avatar">T</div>
          <div class="msg-bubble bot-bubble">{html_content}</div>
        </div>""", unsafe_allow_html=True)
        if ticket_id:
            st.markdown(f"""
            <div style="padding-left:46px;margin-top:-8px;margin-bottom:18px;">
              <div class="ticket-card">
                🎫 <strong>Escalation Ticket Raised</strong><br/>
                <div class="ticket-id-display">{ticket_id}</div><br/>
                Our technical team will contact you within <strong>2 business hours</strong>.<br/>
                📧 itsupport@techcorp.com
              </div>
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-row user">
          <div class="msg-avatar user-avatar">U</div>
          <div class="msg-bubble user-bubble">{content}</div>
        </div>""", unsafe_allow_html=True)


def show_chat_page():
    inject_css()

    st.markdown("""
    <style>
    .msg-row { display:flex; gap:12px; margin-bottom:18px; align-items:flex-start; }
    .msg-row.user { flex-direction:row-reverse; }
    .msg-avatar { width:34px;height:34px;border-radius:50%;display:flex;align-items:center;
                  justify-content:center;font-size:15px;flex-shrink:0;font-weight:700; }
    .bot-avatar { background:linear-gradient(135deg,#2563EB,#1D4ED8);color:white; }
    .user-avatar { background:#E2E8F0;color:#475569; }
    .msg-bubble { max-width:78%;padding:13px 16px;border-radius:16px;font-size:14px;line-height:1.65; }
    .bot-bubble { background:#FFF;border:1px solid #E2E8F0;border-top-left-radius:4px;
                  color:#1E293B;box-shadow:0 1px 4px #0A254010; }
    .user-bubble { background:#2563EB;color:#FFF;border-top-right-radius:4px; }
    .ticket-card { background:#FFF8E1;border:1.5px solid #F59E0B;border-radius:12px;
                   padding:14px 18px;font-size:13px;color:#78350F; }
    .ticket-id-display { font-family:'DM Mono',monospace;font-size:15px;font-weight:600;
                         color:#B45309;background:#FEF3C7;padding:4px 12px;border-radius:6px;
                         display:inline-block;margin:6px 0;border:1px dashed #D97706; }
    .chat-area { max-width:780px;margin:0 auto;padding:24px 20px 130px; }
    .welcome-card { background:linear-gradient(135deg,#0A2540,#1E3A5F);border-radius:16px;
                    padding:28px 32px;margin-bottom:24px;border:1px solid #1E40AF33; }
    [data-testid="stChatInputContainer"] {
        position:fixed!important;bottom:0!important;left:0!important;right:0!important;
        background:#FFF!important;border-top:1px solid #E2E8F0!important;
        padding:14px 20px!important;z-index:998!important;
    }
    [data-testid="stSidebar"] { background:#0A2540!important; }
    [data-testid="stSidebar"] * { color:#E2E8F0!important; }
    [data-testid="stSidebar"] .stButton>button {
        background:#FFFFFF15!important;border:1px solid #FFFFFF20!important;color:#E2E8F0!important;
    }
    </style>
    """, unsafe_allow_html=True)

    render_nav("chat")

    with st.sidebar:
        st.markdown("### 🖥️ TechAssist")
        st.markdown("**IT Helpdesk Assistant**")
        st.markdown("---")

        msg_count = len([m for m in st.session_state.get("messages", []) if m["role"] == "user"])
        ticket_count = len(st.session_state.get("tickets", []))
        col1, col2 = st.columns(2)
        col1.metric("Messages", msg_count)
        col2.metric("Tickets", ticket_count)
        st.markdown("---")

        rag_ready = st.session_state.get("rag_ready")
        if rag_ready is True:
            st.success("🧠 RAG Active", icon=None)
        elif rag_ready is False:
            st.warning("⚡ RAG Offline")
        else:
            st.info("⏳ RAG Loading...")
        st.caption(st.session_state.get("rag_status", ""))
        st.markdown("---")

        st.markdown("#### 🎫 Session Tickets")
        tickets = st.session_state.get("tickets", [])
        if tickets:
            for tid in tickets:
                st.code(tid, language=None)
        else:
            st.caption("No tickets raised yet.")

        st.markdown("---")
        st.markdown("#### 💬 Chat History")
        msgs = st.session_state.get("messages", [])
        user_msgs = [m for m in msgs if m["role"] == "user"]
        if user_msgs:
            for i, m in enumerate(user_msgs[-8:], 1):
                preview = m["content"][:42] + ("…" if len(m["content"]) > 42 else "")
                st.markdown(f"""
                <div style="font-size:12px;padding:6px 10px;border-radius:6px;
                            background:#FFFFFF10;margin-bottom:4px;color:#CBD5E1;">
                  {i}. {preview}
                </div>""", unsafe_allow_html=True)
        else:
            st.caption("No messages yet.")

        st.markdown("---")
        if st.button("🔄 Clear Chat", use_container_width=True):
            for k in ["messages", "gemini_history", "tickets", "quick_reply_used"]:
                st.session_state.pop(k, None)
            st.rerun()
        if st.button("← Home", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "gemini_history" not in st.session_state:
        st.session_state.gemini_history = []
    if "tickets" not in st.session_state:
        st.session_state.tickets = []
    if "quick_reply_used" not in st.session_state:
        st.session_state.quick_reply_used = False

    if "gemini_model" not in st.session_state:
        st.session_state.gemini_model = _init_gemini()

    _init_rag()

    model = st.session_state.gemini_model

    if model is None:
        st.warning("⚠️ Gemini API unavailable — running on knowledge base mode. "
                   "All 6 IT issues are still fully supported.", icon="ℹ️")

    st.markdown('<div class="chat-area">', unsafe_allow_html=True)

    user = current_user()
    uname = user.get("name", "there").split()[0]

    if not st.session_state.messages:
        st.markdown(f"""
        <div class="welcome-card">
          <div style="font-size:20px;font-weight:700;color:#FFF;margin-bottom:6px;">
            👋 Hello {uname}! I'm TechAssist
          </div>
          <div style="font-size:13px;color:#94A3B8;line-height:1.65;margin-bottom:18px;">
            I'm your AI-powered IT support assistant. I use your company's policy documents
            to give you accurate, policy-backed answers. For complex issues, I'll raise a ticket automatically.
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">🔑 Password Reset</span>
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">🌐 VPN Issues</span>
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">💿 Software Install</span>
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">💻 Hardware Help</span>
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">📧 Email & Outlook</span>
            <span style="background:#FFFFFF18;border:1px solid #FFFFFF22;color:#E2E8F0;
                         font-size:12px;padding:5px 12px;border-radius:20px;">🔐 Access & Permissions</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    for msg in st.session_state.messages:
        _render_message(msg["role"], msg["content"], msg.get("ticket_id"))

    if not st.session_state.quick_reply_used:
        st.markdown('<div style="font-size:12px;font-weight:600;color:#64748B;text-transform:uppercase;'
                    'letter-spacing:.06em;margin-bottom:10px;">Quick actions</div>', unsafe_allow_html=True)
        cols = st.columns(3)
        for i, (label, prompt) in enumerate(QUICK_REPLIES):
            with cols[i % 3]:
                if st.button(label, key=f"qr_{i}"):
                    st.session_state.quick_reply_used = True
                    st.session_state.messages.append({"role": "user", "content": prompt})
                    context = _get_context(prompt)
                    with st.spinner(""):
                        reply = _ask_gemini(model, prompt, context)
                    ticket_id = None
                    if reply.upper().startswith("ESCALATE:"):
                        reason = reply[9:].strip()
                        ticket_id = generate_ticket_id()
                        st.session_state.tickets.append(ticket_id)
                        reply = get_ticket_message(ticket_id, reason)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": reply, "ticket_id": ticket_id})
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    user_input = st.chat_input("Describe your IT issue here…")
    if user_input:
        st.session_state.quick_reply_used = True
        st.session_state.messages.append({"role": "user", "content": user_input})
        context = _get_context(user_input)
        placeholder = st.empty()
        placeholder.markdown("""
        <div style="display:flex;gap:12px;align-items:center;padding:12px 20px;">
          <div class="msg-avatar bot-avatar">T</div>
          <div style="display:flex;gap:5px;align-items:center;">
            <div style="width:7px;height:7px;background:#2563EB;border-radius:50%;
                        animation:bounce 1.2s infinite 0s;"></div>
            <div style="width:7px;height:7px;background:#2563EB;border-radius:50%;
                        animation:bounce 1.2s infinite .2s;"></div>
            <div style="width:7px;height:7px;background:#2563EB;border-radius:50%;
                        animation:bounce 1.2s infinite .4s;"></div>
          </div>
        </div>
        <style>@keyframes bounce{0%,80%,100%{transform:translateY(0)}40%{transform:translateY(-6px)}}</style>
        """, unsafe_allow_html=True)
        reply = _ask_gemini(model, user_input, context)
        placeholder.empty()
        ticket_id = None
        if reply.upper().startswith("ESCALATE:"):
            reason = reply[9:].strip()
            ticket_id = generate_ticket_id()
            st.session_state.tickets.append(ticket_id)
            reply = get_ticket_message(ticket_id, reason)
        st.session_state.messages.append(
            {"role": "assistant", "content": reply, "ticket_id": ticket_id})
        st.rerun()
