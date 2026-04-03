"""
Multi-Agent Research Assistant — Orchestrator

Flow:
  [User Topic]
       │
  ┌────▼────┐
  │ Agent 1  │  OpenAI GPT-4o   → Research
  └────┬────┘
       │  (research ready)
  ┌────▼────┐  ┌────────────┐
  │ Agent 2  │  │  Agent 3   │  ← PARALLEL
  │ Claude   │  │  OpenAI    │
  │ Summarize│  │  Insights  │
  └────┬────┘  └─────┬──────┘
       └──────┬───────┘
         ┌────▼────┐
         │ Agent 4  │  Claude → Final Report
         └─────────┘
"""

import asyncio
import time
from agents import agent_research, agent_summarize, agent_insights, agent_present
from config import DEMO_MODE, CLAUDE_MODEL, OPENAI_MODEL


def _print_step(step: int, name: str, model: str, status: str, elapsed: float = None):
    icons = {
        "running": "⟳",
        "done":    "✓",
        "parallel":"⟳⟳",
    }
    icon = icons.get(status, "•")
    time_str = f"  ({elapsed:.1f}s)" if elapsed is not None else ""
    print(f"  [{icon}] Agent {step} ({model}) — {name}{time_str}")


async def run(topic: str) -> str:
    mode_label = "[DEMO MODE — add API keys to use real models]" if DEMO_MODE else f"[LIVE: {CLAUDE_MODEL} + {OPENAI_MODEL}]"
    print(f"\n{'━'*68}")
    print(f"  MULTI-AGENT RESEARCH ASSISTANT  {mode_label}")
    print(f"{'━'*68}")
    print(f"  Topic: {topic}\n")

    wall_start = time.time()

    # ── STAGE 1: Research (sequential — everything depends on this) ──────────
    print("  STAGE 1: Research")
    _print_step(1, "Research", "OpenAI GPT-4o", "running")
    research, t1 = await agent_research(topic)
    _print_step(1, "Research", "OpenAI GPT-4o", "done", t1)

    # ── STAGE 2: Summarize + Insights (parallel) ─────────────────────────────
    print("\n  STAGE 2: Summarize & Insights (running in parallel)")
    _print_step(2, "Summarize", "Claude Sonnet", "running")
    _print_step(3, "Insights",  "OpenAI GPT-4o", "running")

    (summary, t2), (insights, t3) = await asyncio.gather(
        agent_summarize(research, topic),
        agent_insights(research, topic),
    )
    _print_step(2, "Summarize", "Claude Sonnet", "done", t2)
    _print_step(3, "Insights",  "OpenAI GPT-4o", "done", t3)

    # ── STAGE 3: Presentation (sequential — needs both outputs) ─────────────
    print("\n  STAGE 3: Presentation")
    _print_step(4, "Present", "Claude Sonnet", "running")
    timing = {
        "agent_1_research_s": round(t1, 2),
        "agent_2_summarize_s": round(t2, 2),
        "agent_3_insights_s": round(t3, 2),
        "parallel_savings_s": round(max(t2, t3) - (t2 + t3), 2),  # negative = savings
    }
    report, t4 = await agent_present(summary, insights, topic, timing)
    _print_step(4, "Present", "Claude Sonnet", "done", t4)

    wall_total = time.time() - wall_start
    sequential_estimate = t1 + t2 + t3 + t4
    saved = sequential_estimate - wall_total

    print(f"\n{'━'*68}")
    print(f"  Wall-clock: {wall_total:.1f}s  |  Sequential would be ~{sequential_estimate:.1f}s  |  Saved: {saved:.1f}s")
    print(f"  MoJo Score: OUTPUT/HUMAN_TIME = HIGH")
    print(f"{'━'*68}\n")

    return report
