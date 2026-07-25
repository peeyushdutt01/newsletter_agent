"""
Streamlit frontend for the Newsletter Agent
Run: streamlit run app.py
"""

import streamlit as st
import time
import os
from agent import run_agent

# ── Page config ───────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Draftify: Newsletter on your Fingertips",
    page_icon="",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Source+Sans+3:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Source Sans 3', sans-serif;
}

.main { background: #0f0f0f; }

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
}

.masthead {
    text-align: center;
    padding: 3rem 0 1.5rem;
    border-bottom: 3px double #c9a84c;
    margin-bottom: 2rem;
}

.masthead h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3.5rem;
    font-weight: 900;
    color: #f5f0e8;
    letter-spacing: -1px;
    margin-bottom: 0.2rem;
}

.masthead .tagline {
    color: #c9a84c;
    font-size: 0.85rem;
    letter-spacing: 4px;
    text-transform: uppercase;
}

.step-card {
    background: #1a1a1a;
    border-left: 3px solid #c9a84c;
    padding: 0.7rem 1rem;
    margin: 0.4rem 0;
    border-radius: 0 4px 4px 0;
    font-size: 0.9rem;
    color: #d4d0c8;
}

.newsletter-output {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 8px;
    padding: 2rem;
    color: #e8e4dc;
    font-family: 'Source Sans 3', sans-serif;
    line-height: 1.7;
    max-height: 600px;
    overflow-y: auto;
}

.mode-badge {
    display: inline-block;
    padding: 0.2rem 0.8rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.mode-auto { background: #1a3a2a; color: #4caf80; border: 1px solid #4caf80; }
.mode-human { background: #3a2a1a; color: #c9a84c; border: 1px solid #c9a84c; }

div[data-testid="stTextArea"] textarea {
    background: #1a1a1a;
    border: 1px solid #333;
    color: #e8e4dc;
    border-radius: 6px;
}

div[data-testid="stTextInput"] input {
    background: #1a1a1a;
    border: 1px solid #333;
    color: #e8e4dc;
}

.stButton > button {
    background: #c9a84c;
    color: #0f0f0f;
    font-family: 'Playfair Display', serif;
    font-weight: 700;
    font-size: 1rem;
    border: none;
    border-radius: 4px;
    padding: 0.6rem 2rem;
    width: 100%;
    transition: all 0.2s;
}

.stButton > button:hover {
    background: #e8c96c;
    transform: translateY(-1px);
}

.stToggle label { color: #d4d0c8 !important; }

.pdf-download {
    background: #1a2a1a;
    border: 1px solid #4caf80;
    border-radius: 6px;
    padding: 1rem;
    text-align: center;
    margin-top: 1rem;
}
</style>
""",
    unsafe_allow_html=True,
)

# ── Header ────────────────────────────────────────────────────────────────────

st.markdown(
    """
<div class="masthead">
    <h1>Draftify</h1>
    <p class="tagline">Autonomous · Researched · Delivered</p>
</div>
""",
    unsafe_allow_html=True,
)

# ── Layout ────────────────────────────────────────────────────────────────────

left, right = st.columns([1, 1.6], gap="large")

with left:
    st.markdown("### Your Goal")
    goal = st.text_area(
        "What should the newsletter cover?",
        value="Create a weekly newsletter on latest AI agent news and send it to our subscribers.",
        height=100,
        label_visibility="collapsed",
    )

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        human_in_loop = st.toggle("Human-in-the-Loop", value=False)
    with col2:
        mode_label = "human" if human_in_loop else "auto"
        mode_text = "Manual Review" if human_in_loop else "Fully Autonomous"
        st.markdown(
            f'<br><span class="mode-badge mode-{mode_label}">{mode_text}</span>',
            unsafe_allow_html=True,
        )

    human_feedback = ""
    if human_in_loop:
        st.markdown(
            "**Your editorial feedback** _(applied instead of AI self-critique)_"
        )
        human_feedback = st.text_area(
            "Feedback",
            placeholder="e.g. Focus more on open-source projects, make it shorter, add a tools section...",
            height=80,
            label_visibility="collapsed",
        )

    st.markdown("")
    run_btn = st.button("🗞 Generate Newsletter")

# ── Execution ─────────────────────────────────────────────────────────────────

with right:
    st.markdown("### Output")

    if run_btn:
        if not goal.strip():
            st.warning("Please enter a goal first.")
            st.stop()

        with st.spinner("Agent is running... this may take 1-2 minutes with local LLM"):
            try:
                result = run_agent(goal)
            except Exception as e:
                st.error(f"Agent error: {e}")
                st.stop()

        if not result.get("success"):
            st.error(f"Agent error: {result.get('error')}")
            st.stop()

        content = result.get("content", "")
        st.success("Newsletter generation success !")

        st.markdown("#### Newsletter Preview")
        with st.container():
            st.markdown('<div class="newsletter-output">', unsafe_allow_html=True)
            st.markdown(content)
            st.markdown("</div>", unsafe_allow_html=True)

        # Simulated email
        with st.expander(" Simulated Email Send"):
            import re

            subject_match = re.search(r"\*\*Subject:\*\*\s*(.+)", content)
            subject = (
                subject_match.group(1).strip() if subject_match else "Weekly Newsletter"
            )
            st.code(f"""
TO:      subscribers@yourcompany.com
FROM:    newsletter-agent@yourcompany.com
SUBJECT: {subject}

[Newsletter content attached as PDF]
[Inline HTML body would go here in production]
""")

    else:
        st.markdown(
            """
<div style="color:#555; text-align:center; padding: 4rem 0; font-style:italic;">
    Configure your goal on the left and click Generate.
</div>
""",
            unsafe_allow_html=True,
        )
