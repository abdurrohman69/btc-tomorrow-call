#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins -- upgraded entry.

Anchor verified 2026-12-08T18:13Z: BTC $47,543.38 (Finnhub/Binance),
day high $48,266.67, day low $46,191.05; 7 Dec high $48,766.96;
5 Dec low $40,832.87. Fed 9 Dec: 25bp hike fully priced, so the new
information is the dot plot / 2027 path, not the hike itself.
Call: fade the relief bounce to an exact $45,800 close; invalidation
is a close above the double-stall level $48,767.
"""

import os
import sys

LINE = (
    "Tomorrow BTC closes at $45,800: the relief bounce from $40,833 "
    "has stalled twice under $48,767, and a Fed dot plot signalling "
    "another January hike gives sellers the catalyst to fade it. "
    "Wrong on a close above $48,767; that opens $50,000."
)


def validate(call: str) -> list[str]:
    problems = []
    if not (1 <= len(call) <= 400):
        problems.append(f"call is {len(call)} chars (gate needs 1-400)")
    sentences = [s for s in call.split(". ") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        problems.append(f"call has {len(sentences)} sentences (needs 1-2)")
    for needle in ("BTC", "$45,800", "$48,767"):
        if needle not in call:
            problems.append(f"call is missing {needle!r}")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
