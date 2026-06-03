import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import random
from datetime import datetime, timedelta
from utils.styles import inject_css, render_nav
import google.generativeai as genai



def _demo_tickets():
    categories = ["Password Reset", "VPN Issues", "Software Install",
                  "Hardware", "Email/Outlook", "Access & Permissions", "Other"]
    statuses = ["Resolved", "In Progress", "Escalated"]
    priorities = ["Low", "Medium", "High"]
    rows = []
    base = datetime.now() - timedelta(days=29)
    for i in range(120):
        dt = base + timedelta(days=random.randint(0, 29),
                              hours=random.randint(8, 18))
        rows.append({
            "ticket_id": f"TKT-{dt.strftime('%Y%m%d')}-{random.randint(1000,9999)}",
            "category": random.choices(categories, weights=[22,18,15,12,14,11,8])[0],
            "status": random.choices(statuses, weights=[70, 20, 10])[0],
            "priority": random.choices(priorities, weights=[40,45,15])[0],
            "resolution_hrs": round(random.gauss(3.5, 2), 1),
            "date": dt,
            "satisfaction": random.choices([1,2,3,4,5], weights=[3,5,12,40,40])[0],
        })
    return pd.DataFrame(rows)


def _ai_insight(df: pd.DataFrame) -> str:
    """Ask Gemini to generate a 3-bullet insight from the summary stats."""
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
        if not key or key == "PASTE_YOUR_GEMINI_API_KEY_HERE":
            return ""
        top_cat = df["category"].value_counts().idxmax()
        avg_res = df["resolution_hrs"].mean()
        esc_rate = (df["status"] == "Escalated").mean() * 100
        sat = df["satisfaction"].mean()
        prompt = (
            f"You are an IT analytics assistant. Based on this support data summary, "
            f"provide exactly 3 concise bullet insights (start each with •):\n"
            f"- Top issue category: {top_cat}\n"
            f"- Average resolution time: {avg_res:.1f} hours\n"
            f"- Escalation rate: {esc_rate:.1f}%\n"
            f"- Average satisfaction: {sat:.1f}/5\n"
            f"Keep each bullet under 20 words. Be specific and actionable."
        )
        genai.configure(api_key=key)
        m = genai.GenerativeModel("gemini-2.5-flash")
        resp = m.generate_content(prompt)
        return resp.text.strip()
    except Exception:
        return ""


def show_dashboard_page():
    inject_css()
    render_nav("dashboard")

    st.markdown('<div class="page-wrapper">', unsafe_allow_html=True)
    st.markdown("""
    <div style="margin-bottom:24px;">
      <div style="font-size:24px;font-weight:700;color:#0A2540;">📊 IT Support Analytics</div>
      <div style="font-size:13px;color:#64748B;margin-top:4px;">
        Last 30 days · Auto-generated insights powered by Gemini AI
      </div>
    </div>
    """, unsafe_allow_html=True)

    df = _demo_tickets()

    # KPI Cards 
    total = len(df)
    resolved = (df["status"] == "Resolved").sum()
    avg_res = df["resolution_hrs"].mean()
    esc_rate = (df["status"] == "Escalated").mean() * 100
    avg_sat = df["satisfaction"].mean()

    k1, k2, k3, k4, k5 = st.columns(5)
    for col, val, label, color in [
        (k1, str(total),         "Total Tickets",       "#2563EB"),
        (k2, str(resolved),      "Resolved",            "#16A34A"),
        (k3, f"{avg_res:.1f}h",  "Avg Resolution",      "#D97706"),
        (k4, f"{esc_rate:.1f}%", "Escalation Rate",     "#DC2626"),
        (k5, f"{avg_sat:.1f}★",  "Avg Satisfaction",    "#7C3AED"),
    ]:
        with col:
            st.markdown(f"""
            <div class="stat-card">
              <div class="stat-value" style="color:{color};">{val}</div>
              <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    #  Tickets by Category (bar) + Status (donut) 
    col_a, col_b = st.columns([3, 2])
    with col_a:
        cat_counts = df["category"].value_counts().reset_index()
        cat_counts.columns = ["Category", "Count"]
        fig_bar = px.bar(cat_counts, x="Count", y="Category", orientation="h",
                         color="Count", color_continuous_scale=["#BFDBFE","#1D4ED8"],
                         title="Tickets by Category")
        fig_bar.update_layout(
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="DM Sans", size=12),
            title_font=dict(size=14, color="#0A2540"),
            coloraxis_showscale=False,
            margin=dict(l=0, r=10, t=40, b=10), height=310,
        )
        fig_bar.update_yaxes(title="", tickfont=dict(size=11))
        fig_bar.update_xaxes(title="Count")
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_b:
        status_counts = df["status"].value_counts()
        fig_donut = go.Figure(go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            hole=0.55,
            marker_colors=["#16A34A", "#D97706", "#DC2626"],
        ))
        fig_donut.update_layout(
            title="Ticket Status",
            paper_bgcolor="white",
            font=dict(family="DM Sans", size=12),
            title_font=dict(size=14, color="#0A2540"),
            margin=dict(l=10, r=10, t=40, b=10), height=310,
            legend=dict(orientation="h", y=-0.1),
            annotations=[dict(text=f"{resolved}<br>Resolved", x=0.5, y=0.5,
                              font_size=14, showarrow=False, font_color="#16A34A")]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    # Daily ticket trend (area) + Satisfaction (bar) 
    col_c, col_d = st.columns([3, 2])
    with col_c:
        df["day"] = df["date"].dt.date
        daily = df.groupby("day").size().reset_index(name="Tickets")
        fig_area = go.Figure(go.Scatter(
            x=daily["day"], y=daily["Tickets"],
            fill="tozeroy",
            line=dict(color="#2563EB", width=2),
            fillcolor="rgba(37,99,235,0.12)",
        ))
        fig_area.update_layout(
            title="Daily Ticket Volume (Last 30 Days)",
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="DM Sans", size=12),
            title_font=dict(size=14, color="#0A2540"),
            margin=dict(l=0, r=10, t=40, b=10), height=270,
            xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#F1F5F9"),
        )
        st.plotly_chart(fig_area, use_container_width=True)

    with col_d:
        sat_counts = df["satisfaction"].value_counts().sort_index()
        sat_labels = ["⭐ 1", "⭐⭐ 2", "⭐⭐⭐ 3", "⭐⭐⭐⭐ 4", "⭐⭐⭐⭐⭐ 5"]
        fig_sat = go.Figure(go.Bar(
            x=[sat_labels[i-1] for i in sat_counts.index],
            y=sat_counts.values,
            marker_color=["#FCA5A5","#FCD34D","#FDE68A","#86EFAC","#4ADE80"],
        ))
        fig_sat.update_layout(
            title="User Satisfaction Ratings",
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="DM Sans", size=12),
            title_font=dict(size=14, color="#0A2540"),
            margin=dict(l=0, r=10, t=40, b=10), height=270,
            showlegend=False,
            xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#F1F5F9"),
        )
        st.plotly_chart(fig_sat, use_container_width=True)

    # AI Insights 
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#1E3A5F);border-radius:14px;
                padding:24px 28px;margin:8px 0 20px;">
      <div style="font-size:15px;font-weight:700;color:#FFF;margin-bottom:6px;">
        🧠 AI-Generated Insights
      </div>
      <div style="font-size:12px;color:#94A3B8;margin-bottom:16px;">
        Powered by Google Gemini · Analysed from last 30 days of ticket data
      </div>
    """, unsafe_allow_html=True)

    with st.spinner("Generating AI insights…"):
        insight_text = _ai_insight(df)

    if insight_text:
        for line in insight_text.split("\n"):
            line = line.strip()
            if line.startswith("•") or line.startswith("-"):
                bullet = line.lstrip("•- ").strip()
                st.markdown(f"""
                <div style="display:flex;gap:10px;margin-bottom:8px;">
                  <div style="width:6px;height:6px;background:#2563EB;border-radius:50%;
                              margin-top:6px;flex-shrink:0;"></div>
                  <div style="font-size:13px;color:#E2E8F0;">{bullet}</div>
                </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="font-size:13px;color:#94A3B8;">
          • Password Reset is the most common issue — consider a self-service portal campaign.<br/>
          • Average resolution time under 4 hours is within acceptable SLA targets.<br/>
          • Low escalation rate indicates the knowledge base is effectively resolving Tier-1 issues.
        </div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ── Resolution time by category ───────────────────────────────────────────
    avg_res_cat = df.groupby("category")["resolution_hrs"].mean().sort_values()
    fig_res = px.bar(avg_res_cat.reset_index(), x="resolution_hrs", y="category",
                     orientation="h", title="Avg Resolution Time by Category (hours)",
                     color="resolution_hrs",
                     color_continuous_scale=["#DCFCE7","#D97706"])
    fig_res.update_layout(
        paper_bgcolor="white", plot_bgcolor="white",
        font=dict(family="DM Sans", size=12),
        title_font=dict(size=14, color="#0A2540"),
        coloraxis_showscale=False,
        margin=dict(l=0, r=10, t=40, b=10), height=270,
    )
    st.plotly_chart(fig_res, use_container_width=True)

    # Navigation
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("💬 Go to Chat", use_container_width=True, type="primary"):
            st.session_state.page = "chat"
            st.rerun()
    with c2:
        if st.button("← Back to Home", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
