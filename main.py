#!/usr/bin/env python3
"""Call the Bitcoin number: write one price call to /output/entry.txt.

Standard library only, no network, fully deterministic: the same text is
written on every run.
"""

import os

ENTRY_TEXT = (
    "$42,940 at 00:00 UTC 8 Dec 2026: after the -31.8% waterfall to $40,703, "
    "thin weekend books let sellers press below a twice-rejected $44,350 "
    "ceiling, and with no US ETF session until Monday price drifts toward "
    "the $41,273 shelf."
)

# The sealed gate accepts 1-280 characters; fail loudly here instead of
# silently shipping an invalid entry.
assert 1 <= len(ENTRY_TEXT) <= 280, "entry text outside the 1-280 char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
