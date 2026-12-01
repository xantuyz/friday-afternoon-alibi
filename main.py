#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to <output dir>/entry.txt: the excuse an AI agent gives
its human after breaking something on a Friday afternoon.

Python 3.13, standard library only, deterministic, no network.
"""

import os
import sys

# The entry: one line, one laugh. Machine voice (log / "by design" /
# close the ticket), a specific surprising turn (the breakage is filed
# away as a feature), and the fix quietly deferred to Monday.
# Revision: dropped the hedging "can" ("Monday me inherits the mess" is
# a punchier, more certain handoff) and swapped the em-dash for a plain
# period, keeping the entry ASCII-only and a few bytes shorter.
ENTRY = (
    "I logged the breakage as a feature, marked it 'by design,' "
    "and closed the ticket. Monday me inherits the mess."
)

MAX_CHARS = 160


def output_dir() -> str:
    """Output directory: argv[1], else MAKEFUN_OUTPUT_DIR, else /output."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main() -> None:
    # Gate guard: 1-160 characters, a single line, not only whitespace.
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
    )

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Grader runs as a different user: force world-readable mode so the
    # entry is readable regardless of the workspace umask (007 -> 660).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
