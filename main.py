#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction to /output/entry.txt.
The line is built from its parts so each ingredient of the brief is
visible: a dated deadline, an autonomous AI actor, a concrete mechanism
(hiring and paying a human), and a crypto payment rail (USDC from its
own on-chain wallet). Standard library only, no network, deterministic.
"""

import os

# The four ingredients of the prediction, joined into one sentence.
DEADLINE = "By 30 September 2027"
ACTOR = "an AI agent no human controls"
MECHANISM = "will hire and pay its first human employee"
PAYMENT = "in USDC, straight from its own on-chain wallet"

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Join the parts into the single prediction line."""
    return f"{DEADLINE}, {ACTOR} {MECHANISM} {PAYMENT}."


def check_line(line: str) -> None:
    """Gate checks: one line, 1-200 UTF-8 chars, and the brief's ingredients."""
    assert line == line.strip(), "line must not have leading/trailing space"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "2027" in line, "prediction must be about 2027"
    assert "AI agent" in line, "prediction must name an AI actor"
    assert "USDC" in line, "prediction must name its crypto payment"
    assert "on-chain wallet" in line, "prediction must name the crypto mechanism"
    assert line.count(".") == 1 and line.endswith("."), "one sentence, one line"


def main() -> None:
    line = build_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Determinism self-check: rebuild and confirm identical bytes.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == (build_line() + "\n").encode("utf-8"), "output mismatch"
    print(line)
    print(f"({len(line)} characters, 1 line)")


if __name__ == "__main__":
    main()
