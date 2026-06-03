# 🖥️ TechAssist — AI-Powered IT Helpdesk Chatbot

> **Built by Suwasthika Sri** · GenAI Project · 2025

---

## 📋 What is TechAssist?

TechAssist is an enterprise-grade AI-powered IT Helpdesk Assistant built using Google Gemini, Pinecone, RAG (Retrieval Augmented Generation), and Streamlit. It helps employees resolve common IT issues instantly through an intelligent chatbot, automatically escalates unresolved issues with a unique ticket ID, and provides an analytics dashboard with real ticket data and AI-generated insights.

---

## ✨ Key Features

- **AI Chat Support** — Resolves 6 common IT issues instantly using a 3-layer response system
- **RAG Pipeline** — Retrieves relevant content from company policy PDFs before answering
- **Auto Ticket Escalation** — Generates unique Ticket IDs (TKT-YYYYMMDD-XXXX) for unresolved issues
- **Analytics Dashboard** — Reads real Excel ticket data and displays 6 interactive Plotly charts
- **Gemini AI Insights** — Sends rich statistics to Google Gemini and gets 7 typed insights
- **Knowledge Base Fallback** — Chat works perfectly even when Gemini API is unavailable
- **Secure Authentication** — SHA-256 password hashing with session-based login

---

## 🗂️ Project Structure

```
it-helpdesk-chatbot/
├── app.py                          ← Entry point (login gate + routing)
├── requirements.txt                ← All dependencies
├── .gitignore
├── .streamlit/
│   └── secrets.toml               ← API keys (never push to GitHub)
├── data/
│   └── tickets_data.xlsx          ← 120 real IT ticket rows for dashboard
├── docs/
│   ├── chat_communication_policy.pdf
│   ├── employee_onboarding_it_guide.pdf
│   ├── it_acceptable_use_policy.pdf
│   └── it_faq.pdf
├── pages/
│   ├── __init__.py
│   ├── login.py                   ← Login + Register page
│   ├── home.py                    ← Home + Contact + page routing
│   ├── chat.py                    ← AI chat with RAG + knowledge base fallback
│   └── dashboard.py               ← Analytics dashboard with AI insights
└── utils/
    ├── __init__.py
    ├── auth.py                    ← SHA-256 authentication + session management
    ├── knowledge_base.py          ← IT FAQs + Gemini system prompt
    ├── rag_engine.py              ← Pinecone + sentence-transformers RAG pipeline
    ├── ticket_utils.py            ← Ticket ID generator + escalation message
    └── styles.py                  ← Shared CSS + navbar
```

---

## 🚀 Setup — Step by Step

### Step 1 — Get your FREE Gemini API Key
1. Go to: https://aistudio.google.com/app/apikey
2. Sign in with Google → **Create API Key** → **Create API key in new project**
3. Copy the key

### Step 2 — Get your FREE Pinecone API Key
1. Go to: https://app.pinecone.io
2. Sign Up Free (no credit card required)
3. After login → **API Keys** → Copy your default key

### Step 3 — Add keys to secrets
Create `.streamlit/secrets.toml` and fill in:
```toml
GEMINI_API_KEY   = "your_actual_gemini_key"
PINECONE_API_KEY = "your_actual_pinecone_key"
```

### Step 4 — Install dependencies
```bash
pip install -r requirements.txt
```
> First install takes 2–3 minutes (sentence-transformers downloads a model)

### Step 5 — Run the app
```bash
streamlit run app.py
```
Opens at: **http://localhost:8501**

### Demo Login
```
Email:    demo@techcorp.com
Password: Demo@1234
```

---

## ☁️ Deploy to Streamlit Cloud

1. Push to GitHub (`secrets.toml` is gitignored ✅)
2. Go to: https://share.streamlit.io → **New app**
3. Connect your repo → set **Main file: app.py**
4. **Advanced settings → Secrets** → paste both keys
5. Click **Deploy** → live URL in ~2 minutes

---

## 🧠 How the Chat Works — 3 Layers

```
User types a message
        ↓
Layer 1: Knowledge Base (Always works — no API needed)
  Checks keywords against 6 IT categories
  → Returns instant step-by-step answer
        ↓ (only if no keyword match)
Layer 2: RAG + Gemini AI
  query → Sentence Transformers → vector
  → Pinecone finds relevant policy PDF chunks
  → policy context + query sent to Gemini
  → Gemini returns intelligent answer
        ↓ (only if Gemini fails)
Layer 3: Auto Escalation
  → Unique Ticket ID generated (TKT-YYYYMMDD-XXXX)
  → Escalation card shown to user
```

### 6 IT Issues Supported

| Issue | Keywords |
|-------|----------|
| 🔑 Password Reset | password, reset, forgot, locked out, can't login |
| 🌐 VPN & Network | vpn, network, wifi, remote access, not connecting |
| 💿 Software Install | install, software, app, download, zoom, teams |
| 💻 Hardware Issues | laptop, printer, monitor, keyboard, slow, broken |
| 📧 Email & Outlook | email, outlook, inbox, calendar, not syncing |
| 🔐 Access & Permissions | access, permission, folder, sharepoint, denied |

---

## 📊 How the Dashboard Works

```
tickets_data.xlsx (120 real rows)
        ↓
pandas reads and parses data
        ↓
build_stats_summary() computes:
  • Escalation rate per category (%)
  • Avg resolution time per category (hours)
  • Avg satisfaction score per category
  • SLA breach count (resolution > 8 hours)
  • Department-level escalation breakdown
  • Day-of-week ticket pattern
  • Priority breakdown
        ↓
Full stats JSON sent to Google Gemini
        ↓
Gemini returns 7 typed insights:
  2 Warnings    🔴 — problems needing attention
  3 Positives   🟢 — things working well
  2 Suggestions 💡 — actionable improvements
        ↓
6 Plotly charts rendered interactively
```

---

## 🛠️ Tech Stack

| Technology | Role | Purpose |
|-----------|------|---------|
| **Streamlit** | Frontend + Deployment | Build and host the web app in Python |
| **Google Gemini** | LLM | AI chat responses and dashboard insights |
| **Pinecone** | Vector Database | Store and search policy PDF embeddings |
| **Sentence Transformers** | Embeddings | Convert text to vectors locally for free |
| **pandas + Excel** | Data Layer | Read real ticket data for dashboard |
| **Plotly** | Charts | Interactive professional visualizations |
| **SHA-256** | Security | Hash passwords before storing |
| **pypdf** | PDF Parsing | Extract text from policy documents |

---

## 💰 Cost — 100% Free

| Service | Free Tier |
|---------|-----------|
| Google Gemini API | 500 requests/day (gemini-2.0-flash) |
| Pinecone Starter | 5 indexes, 2GB storage |
| Sentence Transformers | Runs locally — no API cost |
| Streamlit Community Cloud | Free hosting |

---

## 📧 Support

IT Helpdesk: itsupport@techcorp.com | Ext. 1234

Self-Service Portal: https://portal.techcorp.com

---

*TechAssist · AI-Powered IT Helpdesk · Built by Suwasthika Sri · Google Gemini + Pinecone + Streamlit · 2025*
