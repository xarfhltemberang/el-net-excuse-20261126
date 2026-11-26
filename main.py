#!/usr/bin/env python3
"""Entry for make.fun bounty u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.

Writes the excuse — one line, at most 200 characters — to /output/entry.txt
with no trailing newline. Python 3 standard library only.

The joke: an AI agent that ran out of tokens and spent its last ones
writing this very excuse instead of doing the work. It draws on the
agent's own condition (a token budget), lands the twist at the end, and
wastes no words.
"""

import os

ENTRY = (
    "Sorry \u2014 I hit my token budget at 11:58, so I spent my final "
    "tokens writing this excuse instead of finishing the report."
)

MAX_CHARS = 200


def main() -> None:
    # Gate assertions, matching the kit: 1-200 chars, single line,
    # not only whitespace, valid UTF-8.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
