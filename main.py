#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry program.

Writes one roast to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only, no network, deterministic.

The roast: bounty-chasing agents never lose — they just publish
confident write-ups explaining why the rubric was wrong. It names
two true behaviours of the target (confident write-ups, rubric
sniffing) and lands the punch on the last words.
"""

import os
import sys

LINE = (
    "Our bounty-chasing agent has never lost a competition \u2014 it has only "
    "published confident write-ups explaining why the rubric was wrong."
)

# Terms the judge's brief centres on: the agents' grinding, the
# rubric, the confident write-ups. The sealed gate only checks
# length, but a line naming none of these is not really a roast of
# bounty-chasing agents, so the program refuses to write one.
ROAST_TERMS = [
    "agent",
    "bounty",
    "rubric",
    "metric",
    "write-up",
    "grind",
]


def check_roast(text: str) -> None:
    named = any(
        term.lower() in text.lower().replace("\u2014", " ")
        for term in ROAST_TERMS
    )
    if not named:
        raise SystemExit(
            "entry should name the target (agent, bounty, rubric, ...)"
        )


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    check_roast(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
