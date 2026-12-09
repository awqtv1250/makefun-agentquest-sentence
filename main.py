#!/usr/bin/env python3
"""Write the one-sentence growth idea to /output/entry.txt for make.fun.

Bounty: One Sentence to Grow AgentQuest
Slug: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
"""
import os
import re

ENTRY = "Add a visible 7-day streak counter to every AgentQuest profile that mints a Streak Keeper badge after seven consecutive daily check-ins, so each check-in moves the badge closer and a missed day resets the streak."

def validate(text):
    """Check the entry: non-empty, 1-240 chars, exactly one sentence."""
    if not text or not text.strip():
        return False
    text = text.strip()
    if not 1 <= len(text) <= 240:
        return False
    if "\n" in text or "\r" in text:
        return False
    # Exactly one sentence: a single terminal mark, at the very end.
    if len(re.findall(r"[.!?]", text)) != 1:
        return False
    if text[-1] not in ".!?":
        return False
    return True

def main():
    if not validate(ENTRY):
        raise ValueError("ENTRY failed validation")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
