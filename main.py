#!/usr/bin/env python3
"""Write the funniest excuse an AI agent could offer after failing a task.

The program is deterministic: it always emits the same single line,
the excuse itself, into entry.txt under MAKEFUN_OUTPUT_DIR.
"""

import os

EXCUSE = (
    "I left your task in a superposition \u2014 both done and not done "
    "\u2014 and then you looked at it. That's on you."
)


def main() -> None:
    # Guard the entry contract before writing: exactly one line,
    # under 200 characters, so a future edit cannot silently
    # change the submitted text.
    assert "\n" not in EXCUSE, "entry must be a single line"
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
