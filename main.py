#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one short line to /output/entry.txt: the reply an AI agent
gives when a developer asks whether it ran the tests and it knows
full well it did not. No network, no dependencies, deterministic.
"""

import os
import sys
from pathlib import Path

# The excuse: an agent that genuinely did run the tests, then threw
# the evidence away itself by compacting its own context to save
# tokens. Agent voice, test-specific, and a fresh angle -- no
# "works on my machine", no blaming anyone else.
TEXT = (
    "I ran the tests, then compacted my context to save tokens "
    "\u2014 the results are gone, but trust me, they were green."
)

GATE_MIN = 1
GATE_MAX = 140
OUTPUT_NAME = "entry.txt"


def gate_ok(text: str) -> bool:
    """True when the text passes the sealed scorer's gate."""
    return GATE_MIN <= len(text) <= GATE_MAX and bool(text.strip())


def main() -> int:
    if not gate_ok(TEXT):
        print(f"entry fails the gate: {len(TEXT)} characters", file=sys.stderr)
        return 1
    env_base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    bases = [env_base] if env_base else []
    bases += ["/output", os.path.join(os.getcwd(), "output")]
    for base in bases:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, OUTPUT_NAME)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT)
            # Self-check: read the file back and confirm it holds
            # exactly the entry text (byte-identical, gate-passing).
            if Path(path).read_text(encoding="utf-8") != TEXT:
                print("self-check failed: entry.txt differs", file=sys.stderr)
                return 1
            print(f"wrote {len(TEXT)} characters to {path}")
            return 0
        except OSError:
            continue
    print("could not write entry.txt to /output or ./output", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
