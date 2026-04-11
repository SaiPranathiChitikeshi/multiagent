import nest_asyncio
nest_asyncio.apply()

import streamlit as st
import asyncio
import time
from orchestrator import run
from config import DEMO_MODE, CLAUDE_MODEL, OPENAI_MODEL

st.set_page_config(page_title="Multi-Agent Research Assistant", layout="wide")

st.title("Multi-Agent Research Assistant")
st.caption(
    f"{'DEMO MODE — add API keys to use real models' if DEMO_MODE else f'LIVE: {CLAUDE_MODEL} + {OPENAI_MODEL}'}"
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

    with col1:
        status = st.empty()
        report_box = st.empty()

    with col2:
        timing_box = st.empty()

    # Show live stage progress
    stages = [
        ("Agent 1 — OpenAI GPT-4o", "Research"),
        ("Agent 2 — Claude Sonnet + Agent 3 — OpenAI GPT-4o", "Summarize & Insights (parallel)"),
        ("Agent 4 — Claude Sonnet", "Final Report"),
    ]

    async def run_and_stream(topic):
        import agents as ag
        from config import DEMO_MODE

        wall_start = time.time()
        timings = {}

        status.info("Stage 1/3 — Agent 1 (OpenAI GPT-4o): Researching...")
        research, t1 = await ag.agent_research(topic)
        timings["Research (Agent 1)"] = f"{t1:.1f}s"
        timing_box.table(timings)

        status.info("Stage 2/3 — Agents 2 & 3 running in parallel: Summarizing + Generating Insights...")
        (summary, t2), (insights, t3) = await asyncio.gather(
            ag.agent_summarize(research, topic),
            ag.agent_insights(research, topic),
        )
        timings["Summarize (Agent 2)"] = f"{t2:.1f}s"
        timings["Insights (Agent 3)"] = f"{t3:.1f}s"
        timings["Parallel savings"] = f"-{abs(t2 + t3 - max(t2, t3)):.1f}s"
        timing_box.table(timings)

        status.info("Stage 3/3 — Agent 4 (Claude Sonnet): Building report...")
        timing_data = {
            "agent_1_research_s": round(t1, 2),
            "agent_2_summarize_s": round(t2, 2),
            "agent_3_insights_s": round(t3, 2),
        }
        report, t4 = await ag.agent_present(summary, insights, topic, timing_data)
        timings["Report (Agent 4)"] = f"{t4:.1f}s"
        wall_total = time.time() - wall_start
        timings["Total wall-clock"] = f"{wall_total:.1f}s"
        timing_box.table(timings)

        status.success(f"Done in {wall_total:.1f}s — MoJo Score: HIGH")
        return report

    report = asyncio.run(run_and_stream(topic.strip()))
    report_box.text(report)

    st.download_button(
        label="Download Report",
        data=report,
        file_name=f"report_{topic.strip().replace(' ', '_')}.txt",
        mime="text/plain",
    )
