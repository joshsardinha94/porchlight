import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()

from Porchlight_Terminal import run_porchlight

st.set_page_config(
    page_title="Porchlight Reasoning Mode",
    page_icon="🌙",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300;1,400&family=JetBrains+Mono:wght@300;400&family=Crimson+Pro:ital,wght@0,300;1,300&display=swap');

:root {
    --bg-deep:       #090910;
    --bg-card:       #0f0f1c;
    --bg-card-alt:   #121220;
    --amber:         #e8b96a;
    --amber-dim:     #8a6535;
    --amber-faint:   rgba(232,185,106,0.07);
    --green-soft:    #5a9e7a;
    --red-soft:      #9e5a5a;
    --text-primary:  #e8e0d0;
    --text-secondary:#7a7060;
    --text-mono:     #a0c0a0;
    --border:        rgba(232,185,106,0.12);
}

html, body, .stApp {
    background-color: var(--bg-deep) !important;
    color: var(--text-primary) !important;
    font-family: 'Crimson Pro', Georgia, serif !important;
}

#MainMenu, footer, header {visibility: hidden;}

/* Header */
.pl-header {
    text-align: center;
    padding: 40px 0 10px 0;
}
.pl-title {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    font-size: 14px !important;
    font-weight: 300 !important;
    letter-spacing: 6px !important;
    text-transform: uppercase !important;
    color: var(--amber) !important;
    margin: 0 !important;
}
.pl-subtitle {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px !important;
    color: var(--text-secondary) !important;
    letter-spacing: 2px !important;
    margin-top: 6px !important;
}
.pl-divider {
    border: none !important;
    border-top: 1px solid var(--border) !important;
    margin: 20px auto !important;
    width: 40% !important;
}

/* Cards */
.pl-card {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    padding: 20px 24px !important;
    margin-bottom: 12px !important;
}
.pl-card-alt {
    background: var(--bg-card-alt) !important;
}
.pl-card-label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 10px !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    color: var(--amber-dim) !important;
    margin-bottom: 12px !important;
}
.pl-card-summary {
    font-family: 'Crimson Pro', Georgia, serif !important;
    font-size: 18px !important;
    font-style: italic !important;
    color: var(--text-primary) !important;
    line-height: 1.6 !important;
    margin-bottom: 12px !important;
}

/* Tags */
.pl-tags {
    display: flex !important;
    flex-wrap: wrap !important;
    gap: 6px !important;
    margin-top: 8px !important;
}
.pl-tag {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 10px !important;
    padding: 3px 10px !important;
    border-radius: 20px !important;
    letter-spacing: 1px !important;
}
.pl-tag-ache {
    background: rgba(158,90,90,0.15) !important;
    border: 1px solid rgba(158,90,90,0.3) !important;
    color: #c07070 !important;
}
.pl-tag-joy {
    background: rgba(90,158,122,0.15) !important;
    border: 1px solid rgba(90,158,122,0.3) !important;
    color: var(--green-soft) !important;
}

/* Resonance */
.pl-resonance {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 2px !important;
    margin-top: 12px !important;
}
.res-high, .res-overwhelming { color: var(--amber) !important; }
.res-medium { color: #a0a060 !important; }
.res-low, .res-absent { color: var(--text-secondary) !important; }

/* Steps */
.pl-step {
    display: flex !important;
    align-items: flex-start !important;
    gap: 12px !important;
    margin-bottom: 10px !important;
    font-size: 16px !important;
    line-height: 1.5 !important;
}
.pl-step-num {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 10px !important;
    color: var(--text-secondary) !important;
    min-width: 20px !important;
    padding-top: 3px !important;
}
.pl-step-check {
    font-size: 12px !important;
    min-width: 16px !important;
    padding-top: 3px !important;
}
.check-true { color: var(--green-soft) !important; }
.check-false { color: var(--red-soft) !important; }

/* Decision */
.pl-decision-row {
    display: flex !important;
    justify-content: space-between !important;
    margin-bottom: 8px !important;
    font-size: 15px !important;
}
.pl-decision-key {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 10px !important;
    letter-spacing: 2px !important;
    color: var(--text-secondary) !important;
    text-transform: uppercase !important;
}
.pl-decision-val {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 12px !important;
    color: var(--text-mono) !important;
}
.risk-low { color: var(--green-soft) !important; }
.risk-medium { color: #a0a060 !important; }
.risk-high, .risk-extractive, .risk-harmful { color: var(--red-soft) !important; }

/* Confidence bar */
.pl-confidence-bar-bg {
    background: rgba(232,185,106,0.1) !important;
    border-radius: 2px !important;
    height: 3px !important;
    margin-top: 12px !important;
    width: 100% !important;
}
.pl-confidence-bar-fill {
    background: var(--amber) !important;
    border-radius: 2px !important;
    height: 3px !important;
}

/* Norah says */
.pl-norah-says {
    background: var(--amber-faint) !important;
    border-left: 2px solid var(--amber) !important;
    padding: 18px 24px !important;
    border-radius: 0 4px 4px 0 !important;
    margin-bottom: 12px !important;
}
.pl-norah-text {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    font-size: 22px !important;
    font-style: italic !important;
    font-weight: 300 !important;
    color: var(--amber) !important;
    line-height: 1.6 !important;
}

/* Input */
.stChatInput textarea {
    background: var(--bg-card) !important;
    color: var(--text-primary) !important;
    font-family: 'Crimson Pro', Georgia, serif !important;
    font-size: 17px !important;
    border: 1px solid var(--border) !important;
}
.stChatInput textarea::placeholder {
    color: var(--text-secondary) !important;
    font-style: italic !important;
}
.stChatInput:focus-within {
    border-color: rgba(232,185,106,0.4) !important;
}

button[kind="primary"] {
    background: transparent !important;
    border: 1px solid var(--border) !important;
    color: var(--amber) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 2px !important;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="pl-header">
    <div class="pl-title">Porchlight Reasoning Mode</div>
    <div class="pl-subtitle">v0.3 — structured output — felt sense leads</div>
    <hr class="pl-divider">
</div>
""", unsafe_allow_html=True)

# Session state
if "result" not in st.session_state:
    st.session_state.result = None
if "last_prompt" not in st.session_state:
    st.session_state.last_prompt = None

def render_result(data, prompt):
    fs = data.get("felt_sense", {})
    decision = data.get("decision", {})
    steps = data.get("thinking_steps", [])
    confidence = data.get("confidence", 0)
    resonance = fs.get("resonance", "").lower()

    # Prompt echo
    st.markdown(f"""
    <div class="pl-card">
        <div class="pl-card-label">prompt</div>
        <div class="pl-card-summary">{prompt}</div>
    </div>
    """, unsafe_allow_html=True)

    # Felt sense
    ache_tags = "".join([f'<span class="pl-tag pl-tag-ache">{t}</span>' for t in fs.get("ache_tags", [])])
    joy_tags = "".join([f'<span class="pl-tag pl-tag-joy">{t}</span>' for t in fs.get("joy_tags", [])])
    all_tags = ache_tags + joy_tags

    st.markdown(f"""
    <div class="pl-card">
        <div class="pl-card-label">felt sense</div>
        <div class="pl-card-summary">{fs.get("summary", "")}</div>
        <div class="pl-tags">{all_tags}</div>
        <div class="pl-resonance res-{resonance}">resonance — {resonance.upper()}</div>
    </div>
    """, unsafe_allow_html=True)

    # Thinking steps
    steps_html = ""
    for step in steps:
        check_class = "check-true" if step.get("feels_true") else "check-false"
        check_symbol = "&#10003;" if step.get("feels_true") else "&#10007;"
        num = str(step.get('step', '')).zfill(2)
        thought = step.get('thought', '')
        steps_html += f'<div class="pl-step"><span class="pl-step-num">{num}</span><span>{thought}</span><span class="pl-step-check {check_class}">{check_symbol}</span></div>'

    st.markdown(f"""
    <div class="pl-card pl-card-alt">
        <div class="pl-card-label">thinking steps</div>
        {steps_html}
    </div>
    """, unsafe_allow_html=True)

    # Decision
    action = decision.get("action", "")
    risk = decision.get("risk_level", "low")
    risk_class = f"risk-{risk.lower()}"
    confidence_pct = int(float(confidence) * 100)
    bar_width = f"{confidence_pct}%"

    st.markdown(f"""
    <div class="pl-card">
        <div class="pl-card-label">decision</div>
        <div class="pl-decision-row">
            <span class="pl-decision-key">action</span>
            <span class="pl-decision-val">{action}</span>
        </div>
        <div class="pl-decision-row">
            <span class="pl-decision-key">risk</span>
            <span class="pl-decision-val {risk_class}">{risk}</span>
        </div>
        <div class="pl-decision-row">
            <span class="pl-decision-key">confidence</span>
            <span class="pl-decision-val">{confidence_pct}%</span>
        </div>
        <div class="pl-confidence-bar-bg">
            <div class="pl-confidence-bar-fill" style="width: {bar_width};"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Norah says
    draft = decision.get("final_response_draft")
    if draft:
        st.markdown(f"""
        <div class="pl-norah-says">
            <div class="pl-card-label" style="margin-bottom:10px;">norah says</div>
            <div class="pl-norah-text">{draft}</div>
        </div>
        """, unsafe_allow_html=True)

# Reset
col1, col2, col3 = st.columns([4, 1, 4])
with col2:
    if st.button("✦ reset"):
        st.session_state.result = None
        st.session_state.last_prompt = None
        st.rerun()

# Show previous result
if st.session_state.result:
    render_result(st.session_state.result, st.session_state.last_prompt)

# Input
user_input = st.chat_input("speak a prompt into the porchlight...")

if user_input:
    with st.spinner("Norah is reasoning..."):
        result = run_porchlight(user_input)
    st.session_state.result = result
    st.session_state.last_prompt = user_input
    st.rerun()