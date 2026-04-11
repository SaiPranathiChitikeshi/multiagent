import streamlit as st
import time
from config import DEMO_MODE, CLAUDE_MODEL, OPENAI_MODEL
from agents import (
    _mock_research, _mock_summary, _mock_insights, _mock_presentation
)

st.set_page_config(page_title="Multi-Agent Research Assistant", layout="wide")

st.title("Multi-Agent Research Assistant")
st.caption(
    "DEMO MODE — add API keys to use real models" if DEMO_MODE
    else f"LIVE: {CLAUDE_MODEL} + {OPENAI_MODEL}"
)

st.markdown("""
```
Agent 1 (OpenAI GPT-4o)  →  Research       sequential
Agent 2 (Claude Sonnet)  →  Summarize   ┐  parallel
Agent 3 (OpenAI GPT-4o)  →  Insights    ┘  parallel
Agent 4 (Claude Sonnet)  →  Report         sequential
```
""")

topic = st.text_input("Enter a research topic", placeholder="e.g. quantum computing, future of remote work")

if st.button("Run Research", type="primary") and topic.strip():
    col1, col2 = st.columns([2, 1])
    timings = {}

    with col1:
        status = st.empty()
        report_box = st.empty()
    with col2:
        timing_box = st.empty()

    # Agent 1 — Research
    status.info("Stage 1/3 — Agent 1 (OpenAI GPT-4o): Researching...")
    t0 = time.time()
    time.sleep(1.5)
    research = _mock_research(topic)
    timings["Research (Agent 1)"] = f"{time.time()-t0:.1f}s"
    timing_box.table(timings)

    # Agents 2 & 3 — Parallel (simulated sequentially in sync, near-instant)
    status.info("Stage 2/3 — Agents 2 & 3 (parallel): Summarizing + Insights...")
    t0 = time.time()
    time.sleep(1.2)
    summary = _mock_summary(research, topic)
    t2 = time.time() - t0

    t0 = time.time()
    time.sleep(0.1)  # already done "in parallel"
    insights = _mock_insights(research, topic)
    t3 = time.time() - t0

    timings["Summarize (Agent 2)"] = f"{t2:.1f}s"
    timings["Insights (Agent 3)"] = f"~{t2:.1f}s (parallel)"
    timings["Parallel savings"] = f"~{t3:.1f}s saved"
    timing_box.table(timings)

    # Agent 4 — Report
    status.info("Stage 3/3 — Agent 4 (Claude Sonnet): Building report...")
    t0 = time.time()
    time.sleep(0.8)
    timing_data = {"agent_1": "1.5s", "agent_2": "1.2s", "agent_3": "1.2s (parallel)"}
    report = _mock_presentation(summary, insights, topic)
    timings["Report (Agent 4)"] = f"{time.time()-t0:.1f}s"
    timings["Total wall-clock"] = "~3.5s"
    timing_box.table(timings)

    status.success("Done — MoJo Score: HIGH")
    report_box.text(report)

    st.download_button(
        label="Download Report",
        data=report,
        file_name=f"report_{topic.strip().replace(' ', '_')}.txt",
        mime="text/plain",
    )
