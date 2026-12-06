#!/usr/bin/env python3
"""Write one joke to /output/entry.txt.

One-Liner Open: The Funniest AI Agent Joke ($2, ends 2026-12-08 00:35
CST): one line, at most 280 characters, a joke about AI agents with a
setup and a turn that pays off on how these systems behave.
"""
import os

LINE = "My AI agent spent an hour researching my one-line question and delivered the answer as a slide deck called Final_v2_ACTUALLY_FINAL.pptx."

def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
