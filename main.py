#!/usr/bin/env python3
"""
Multi-Agent Research Assistant
Usage:
    python main.py "quantum computing"
    python main.py "future of remote work" --output report.md
    python main.py  # interactive prompt
"""

import asyncio
import argparse
import sys
from orchestrator import run


def parse_args():
    parser = argparse.ArgumentParser(
        description="Multi-Agent Research Assistant (Claude + OpenAI)"
    )
    parser.add_argument(
        "topic",
        nargs="?",
        help="Research topic (omit for interactive prompt)",
    )
    parser.add_argument(
        "--output", "-o",
        help="Save report to file (e.g. report.md)",
        default=None,
    )
    return parser.parse_args()


async def main():
    args = parse_args()

    if args.topic:
        topic = args.topic.strip()
    else:
        print("\nMulti-Agent Research Assistant")
        print("─" * 34)
        topic = input("Enter research topic: ").strip()
        if not topic:
            print("No topic provided. Exiting.")
            sys.exit(1)

    report = await run(topic)
    print(report)

    if args.output:
        with open(args.output, "w") as f:
            f.write(f"# Research Report: {topic}\n\n")
            f.write(report)
        print(f"  Report saved to: {args.output}\n")


if __name__ == "__main__":
    asyncio.run(main())
