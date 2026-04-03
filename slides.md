# Multi-Agent Research Assistant
### MoJo Project Submission

---

## SLIDE 1 — The Problem

**Research takes hours. Decisions can't wait.**

- A single analyst needs 2–4 hours to research, summarize, and present a topic
- Quality degrades under time pressure
- Most AI tools use one model, one pass — no orchestration

**The opportunity:** Run multiple specialized agents in parallel,
each doing what it does best, in a fraction of the time.

---

## SLIDE 2 — The System

```
[One Topic]
     │
  Agent 1 — OpenAI GPT-4o     Research sweep        ~15s  sequential
     │
  Agent 2 — Claude Sonnet      Summarize         ┐  ~12s  ┐
  Agent 3 — OpenAI GPT-4o      Strategic Insights ┘  ~13s  ┘ PARALLEL
     │
  Agent 4 — Claude Sonnet      Final Report          ~8s   sequential

Total: ~35s wall-clock  |  Sequential: ~48s  |  Saved: ~13s
```

**Model selection rationale:**
- GPT-4o → broad knowledge recall, analytical structure
- Claude Sonnet → synthesis, executive writing, presentation polish

---

## SLIDE 3 — MoJo Score

| Metric | Value |
|---|---|
| Human input | 1 topic (10 seconds) |
| Output | Executive summary + insights + action table + stats |
| Wall-clock time | ~35 seconds |
| Models orchestrated | 2 (Claude + OpenAI) |
| Agents | 4 |
| Parallel stages | 1 (saves ~25% time) |

**MoJo Score = Output / Human Time = HIGH**

One sentence in. Full research brief out.

---

## SLIDE 4 — Technical Stack

**Orchestration:** Python `asyncio` — `asyncio.gather()` for parallel agents

**Models:**
- `claude-sonnet-4-6` via Anthropic SDK
- `gpt-4o` via OpenAI SDK

**Interface:** Streamlit (live agent status + timing table + download)

**Key design decisions:**
- Demo mode — runs without API keys (mock responses, real flow)
- Each agent is independently swappable (plug in Gemini, Mistral, etc.)
- Timing tracked per agent — MoJo Score is measurable, not a claim

**Code:** ~200 lines across 5 files. No framework lock-in.

---

## SLIDE 5 — What This Demonstrates

✓ **Parallel orchestration** — not just chaining, but concurrent execution

✓ **Multi-model strategy** — right model for right task (not one-size-fits-all)

✓ **High MoJo** — maximum output, minimum human time

✓ **Production-ready thinking** — demo mode, timing stats, downloadable output

✓ **Extensible** — add agents, swap models, plug in web search or RAG

**This is the pattern. The topic is interchangeable.**
The same pipeline works for competitive research, due diligence,
market analysis, or any knowledge task.
