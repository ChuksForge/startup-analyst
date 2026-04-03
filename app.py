"""
startup_analyst/app.py

Streamlit UI for the Startup Analyst multi-agent system.
Run: streamlit run app.py
"""

import streamlit as st
import json
import time
import threading
from engine import orchestrate

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Startup Analyst — AI VC System",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: #0a0a0f;
    color: #e8e4dc;
}

.stApp { background-color: #0a0a0f; }

.main-title {
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -1px;
    background: linear-gradient(135deg, #f5c842 0%, #ff6b35 50%, #e84393 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.2rem;
}

.subtitle {
    font-family: 'Space Mono', monospace;
    color: #666;
    font-size: 0.85rem;
    margin-bottom: 2rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.agent-card {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin: 0.4rem 0;
    font-family: 'Space Mono', monospace;
    font-size: 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

.agent-card.active {
    border-color: #f5c842;
    box-shadow: 0 0 12px rgba(245, 200, 66, 0.15);
}

.agent-card.complete {
    border-color: #2ecc71;
    color: #2ecc71;
}

.agent-card.pending {
    color: #333;
}

.rec-badge {
    display: inline-block;
    padding: 0.4rem 1.2rem;
    border-radius: 4px;
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    font-size: 1.1rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin: 1rem 0;
}

.rec-INVEST { background: #0d3320; color: #2ecc71; border: 1px solid #2ecc71; }
.rec-WATCH  { background: #332200; color: #f5c842; border: 1px solid #f5c842; }
.rec-PASS   { background: #330d0d; color: #e74c3c; border: 1px solid #e74c3c; }

.score-bar-container {
    background: #1a1a24;
    border-radius: 4px;
    height: 6px;
    margin: 4px 0 12px;
}

.score-bar {
    height: 6px;
    border-radius: 4px;
    background: linear-gradient(90deg, #f5c842, #ff6b35);
}

.metric-tile {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 1rem;
    text-align: center;
}

.metric-value {
    font-family: 'Space Mono', monospace;
    font-size: 1.6rem;
    font-weight: 700;
    color: #f5c842;
}

.metric-label {
    font-size: 0.7rem;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 0.3rem;
}

.stTextInput > div > div > input {
    background: #12121a;
    border: 1px solid #2a2a3a;
    border-radius: 6px;
    color: #e8e4dc;
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    padding: 0.7rem 1rem;
}

.stButton > button {
    background: linear-gradient(135deg, #f5c842, #ff6b35);
    color: #0a0a0f;
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 2px;
    border: none;
    border-radius: 6px;
    padding: 0.6rem 2rem;
    text-transform: uppercase;
    cursor: pointer;
    transition: opacity 0.2s;
    width: 100%;
}

.stButton > button:hover { opacity: 0.9; }

.memo-container {
    background: #0e0e18;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 2rem;
    font-size: 0.92rem;
    line-height: 1.7;
}

.section-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 0.5rem;
    padding-bottom: 0.4rem;
    border-bottom: 1px solid #1e1e2e;
}

hr { border-color: #1a1a24; }

.risk-high   { color: #e74c3c; }
.risk-medium { color: #f5c842; }
.risk-low    { color: #2ecc71; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown('<div class="main-title">Startup Analyst</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Autonomous Multi-Agent VC Intelligence System</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# INPUT
# ─────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1])
with col_input:
    idea = st.text_input(
        "",
        placeholder="Describe your startup idea... e.g. 'AI-powered legal contract review for SMBs'",
        label_visibility="collapsed",
    )
with col_btn:
    st.markdown("<br>", unsafe_allow_html=True)
    run = st.button("ANALYZE →")

# Example ideas
st.markdown(
    '<span style="font-size:0.75rem; color:#333; font-family:Space Mono;">Examples: &nbsp;</span>'
    '<span style="font-size:0.75rem; color:#444;">'
    '"B2B SaaS for restaurant inventory management using computer vision" &nbsp;|&nbsp; '
    '"Peer-to-peer battery storage marketplace for EV owners" &nbsp;|&nbsp; '
    '"AI tax advisor for freelancers and gig economy workers"'
    '</span>',
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# MAIN ANALYSIS
# ─────────────────────────────────────────────
if run and idea:
    st.markdown("---")

    col_pipeline, col_results = st.columns([1, 2])

    with col_pipeline:
        st.markdown('<div class="section-label">Agent Pipeline</div>', unsafe_allow_html=True)

        AGENTS = [
            ("🔎", "Research Agent", "Scanning markets & competitors..."),
            ("📊", "Data Analyst", "Building financial models..."),
            ("🧠", "Strategy Agent", "Evaluating business model..."),
            ("⚖️", "Critic Agent", "Tearing it apart..."),
            ("📝", "Report Agent", "Writing investment memo..."),
        ]

        agent_placeholders = []
        for icon, name, desc in AGENTS:
            ph = st.empty()
            ph.markdown(
                f'<div class="agent-card pending">{icon} {name}</div>',
                unsafe_allow_html=True,
            )
            agent_placeholders.append((ph, icon, name, desc))

        st.markdown("<br>", unsafe_allow_html=True)
        revision_ph = st.empty()
        rec_ph = st.empty()

    with col_results:
        st.markdown('<div class="section-label">Live Output</div>', unsafe_allow_html=True)
        status_ph = st.empty()
        results_ph = st.empty()

    # ── Run orchestration
    step_map = {
        "research_complete":  0,
        "research_revised":   0,
        "analysis_complete":  1,
        "analysis_revised":   1,
        "strategy_complete":  2,
        "strategy_revised":   2,
        "critique_complete":  3,
        "report_complete":    4,
        "complete":           4,
    }
    current_step = [-1]

    def on_progress(step, state):
        idx = step_map.get(step, -1)

        # Update agent cards
        for i, (ph, icon, name, desc) in enumerate(agent_placeholders):
            if i < idx:
                ph.markdown(
                    f'<div class="agent-card complete">✓ {name}</div>',
                    unsafe_allow_html=True,
                )
            elif i == idx:
                ph.markdown(
                    f'<div class="agent-card active">⟳ {name} — {desc}</div>',
                    unsafe_allow_html=True,
                )
            else:
                ph.markdown(
                    f'<div class="agent-card pending">{icon} {name}</div>',
                    unsafe_allow_html=True,
                )

        if state["revision_count"] > 0:
            revision_ph.markdown(
                f'<div style="font-family:Space Mono;font-size:0.75rem;color:#f5c842;">'
                f'↻ Revision loop {state["revision_count"]}/{2}</div>',
                unsafe_allow_html=True,
            )

        # Show intermediate JSON
        if step == "strategy_complete" and state.get("strategy"):
            s = state["strategy"]
            rec = s.get("strategic_recommendation", "—")
            moat = s.get("moat_analysis", {}).get("moat_strength", "—")
            model_v = s.get("business_model_verdict", "—")

            results_ph.markdown(f"""
<div class="metric-tile" style="text-align:left; margin-bottom:1rem;">
  <div class="section-label">Strategy Preview</div>
  <div style="margin-top:0.8rem;">
    <span style="color:#555; font-size:0.8rem; font-family:Space Mono;">Business Model</span><br>
    <span style="color:#e8e4dc; font-size:1rem; font-weight:700;">{model_v.upper()}</span>
  </div>
  <div style="margin-top:0.8rem;">
    <span style="color:#555; font-size:0.8rem; font-family:Space Mono;">Moat Strength</span><br>
    <span style="color:#e8e4dc; font-size:1rem; font-weight:700;">{moat.upper()}</span>
  </div>
  <div style="margin-top:0.8rem;">
    <span style="color:#555; font-size:0.8rem; font-family:Space Mono;">Early Signal</span><br>
    <span class="rec-badge rec-{rec.split('_')[-1] if '_' in rec else rec}">{rec}</span>
  </div>
</div>
""", unsafe_allow_html=True)

    # Run synchronously (Streamlit doesn't support async natively)
    with st.spinner(""):
        result = orchestrate(idea, progress_callback=on_progress)

    # ── Mark all complete
    for ph, icon, name, desc in agent_placeholders:
        ph.markdown(
            f'<div class="agent-card complete">✓ {name}</div>',
            unsafe_allow_html=True,
        )

    final_rec = result.get("final_recommendation", "WATCH")
    rec_color_map = {"INVEST": "#2ecc71", "WATCH": "#f5c842", "PASS": "#e74c3c"}
    rec_ph.markdown(
        f'<div class="rec-badge rec-{final_rec}">⟹ {final_rec}</div>',
        unsafe_allow_html=True,
    )

    # ── Results tabs
    tab_memo, tab_data, tab_critique, tab_json = col_results.tabs([
        "📄 Investment Memo", "📊 Data & Analysis", "⚖️ Critic Review", "🗂 Raw JSON"
    ])

    with tab_memo:
        st.markdown(
            f'<div class="memo-container">{result["report"]}</div>',
            unsafe_allow_html=True,
        )
        st.download_button(
            "⬇ Download Memo (.md)",
            result["report"],
            file_name="investment_memo.md",
            mime="text/markdown",
        )

    with tab_data:
        research = result.get("research", {})
        analysis = result.get("analysis", {})

        st.markdown('<div class="section-label">Market Size</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            tam = research.get("tam_usd_billions", "N/A")
            st.markdown(f'<div class="metric-tile"><div class="metric-value">${tam}B</div><div class="metric-label">TAM</div></div>', unsafe_allow_html=True)
        with c2:
            sam = research.get("sam_usd_billions", "N/A")
            st.markdown(f'<div class="metric-tile"><div class="metric-value">${sam}B</div><div class="metric-label">SAM</div></div>', unsafe_allow_html=True)
        with c3:
            som = research.get("som_usd_millions", "N/A")
            st.markdown(f'<div class="metric-tile"><div class="metric-value">${som}M</div><div class="metric-label">SOM</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Unit Economics</div>', unsafe_allow_html=True)
        ue = analysis.get("unit_economics", {})
        c1, c2, c3, c4 = st.columns(4)
        metrics = [
            (c1, f"${ue.get('estimated_ltv_usd', 'N/A')}", "Est. LTV"),
            (c2, f"${ue.get('estimated_cac_usd', 'N/A')}", "Est. CAC"),
            (c3, f"{ue.get('ltv_cac_ratio', 'N/A')}x", "LTV:CAC"),
            (c4, f"{ue.get('payback_months', 'N/A')}mo", "Payback"),
        ]
        for col, val, label in metrics:
            with col:
                st.markdown(f'<div class="metric-tile"><div class="metric-value">{val}</div><div class="metric-label">{label}</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Competitive Landscape</div>', unsafe_allow_html=True)
        competitors = research.get("competitors", [])
        if competitors:
            for comp in competitors:
                funding = comp.get("funding_usd_millions")
                funding_str = f"${funding}M raised" if funding else "Funding unknown"
                st.markdown(
                    f'<div class="agent-card" style="justify-content: space-between;">'
                    f'<span><b>{comp.get("name", "Unknown")}</b> — {comp.get("positioning", "")}</span>'
                    f'<span style="color:#555; font-size:0.75rem;">{funding_str}</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Risk Matrix</div>', unsafe_allow_html=True)
        risks = result.get("strategy", {}).get("risk_matrix", [])
        for risk in risks:
            prob = risk.get("probability", "medium")
            impact = risk.get("impact", "medium")
            cls = f"risk-{prob}"
            st.markdown(
                f'<div class="agent-card">'
                f'<span class="{cls}">●</span>&nbsp;'
                f'<span><b>{risk.get("risk", "")}</b> — Prob: {prob} | Impact: {impact}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with tab_critique:
        critique = result.get("critique", {})

        scores = {
            "Research": critique.get("research_score", 0),
            "Analysis": critique.get("analyst_score", 0),
            "Strategy": critique.get("strategy_score", 0),
        }
        st.markdown('<div class="section-label">Agent Scores (0–10)</div>', unsafe_allow_html=True)
        for agent_name, score in scores.items():
            pct = score * 10
            color = "#2ecc71" if score >= 7 else "#f5c842" if score >= 5 else "#e74c3c"
            st.markdown(
                f'<div style="display:flex; justify-content:space-between; margin-bottom:2px;">'
                f'<span style="font-family:Space Mono; font-size:0.8rem;">{agent_name}</span>'
                f'<span style="font-family:Space Mono; font-size:0.8rem; color:{color};">{score}/10</span>'
                f'</div>'
                f'<div class="score-bar-container"><div class="score-bar" style="width:{pct}%; background:{color};"></div></div>',
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)
        fatal = critique.get("fatal_flaws", [])
        if fatal:
            st.markdown('<div class="section-label">Fatal Flaws</div>', unsafe_allow_html=True)
            for f in fatal:
                st.markdown(f'<div style="color:#e74c3c; font-size:0.85rem; margin:0.3rem 0;">✕ {f}</div>', unsafe_allow_html=True)

        bear = critique.get("steelman_bear_case", "")
        if bear:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-label">Steelman Bear Case</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="color:#999; font-size:0.88rem; line-height:1.6;">{bear}</div>', unsafe_allow_html=True)

        blind_spots = critique.get("critical_blind_spots", [])
        if blind_spots:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-label">Critical Blind Spots</div>', unsafe_allow_html=True)
            for b in blind_spots:
                st.markdown(f'<div style="color:#f5c842; font-size:0.85rem; margin:0.3rem 0;">⚠ {b}</div>', unsafe_allow_html=True)

    with tab_json:
        state_copy = {k: v for k, v in result.items() if k != "report"}
        st.json(state_copy)
        st.download_button(
            "⬇ Download Full State (.json)",
            json.dumps(state_copy, indent=2),
            file_name="analysis_state.json",
            mime="application/json",
        )

elif run and not idea:
    st.warning("Please enter a startup idea to analyze.")


# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown(
    '<div style="font-family:Space Mono; font-size:0.7rem; color:#333; text-align:center;">'
    'STARTUP ANALYST · CHUKSFORGE · MULTI-AGENT VC INTELLIGENCE'
    '</div>',
    unsafe_allow_html=True,
)
