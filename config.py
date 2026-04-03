import os

# Set these env vars to use real APIs, otherwise runs in DEMO mode
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

DEMO_MODE = not (ANTHROPIC_API_KEY and OPENAI_API_KEY)

CLAUDE_MODEL = "claude-sonnet-4-6"
OPENAI_MODEL = "gpt-4o"
