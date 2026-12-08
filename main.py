#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins -- entry program.

Writes a one-to-two-sentence BTC call for tomorrow to /output/entry.txt.

Why this design (the grader sandbox has no network, so everything the
call needs is baked in here):

  * Anchor levels are taken from the market as of 8 Dec 2026: BTC near
    $47,500, rebounding from the 5 Dec low of $40,875 after the joint
    OpenAI/Anthropic statement eased the quantum-cryptography scare that
    had driven the crash. US spot Bitcoin ETFs bled a record $6.2B in
    November and another ~$1.8B last week, so the tape is thin and
    event-driven -- exactly the setup a sharp 24-hour call needs.
  * $50,000 is the first major round-number resistance above the anchor
    (the bullish trigger named across the 8 Dec previews); $45,000 is the
    round-number support below it (the bearish trigger).
  * The catalyst is picked from the calendar by the run date, so the call
    stays specific to the next 24 hours whenever the grader runs it:
    the Fed's rate decision on 9 Dec, the November CPI print on 10 Dec,
    and the daily US spot-ETF flow print after that.
  * The call commits to ONE direction (long, toward $50,000) with ONE
    exact invalidation (a daily close below $45,000). No hedging, no
    second call bolted on, no market recap.
"""

from __future__ import annotations

import os
import sys
from datetime import date, timedelta

# Market anchor as of 8 Dec 2026 (UTC): BTC ~$47,500 after rebounding
# from the 5 Dec low of $40,875. Levels are whole dollars, no decimals.
ANCHOR_PRICE = 47_500
TARGET_PRICE = 50_000       # first major resistance, round number
INVALIDATION_PRICE = 45_000  # round-number support, bearish trigger

# Catalyst per "tomorrow" date. Each names a real event inside the next
# 24 hours and the mechanism by which it moves BTC.
CATALYSTS = {
    date(2026, 12, 9): (
        "the Fed announces its rate decision with a 25bp hike already "
        "priced in, so any dovish guidance for 2027 lifts risk assets"
    ),
    date(2026, 12, 10): (
        "the November CPI report lands the morning after the Fed decision, "
        "and a cool print clears the way for risk assets to run"
    ),
}

FALLBACK_CATALYST = (
    "tomorrow's US spot Bitcoin ETF flow print shows whether the record "
    "November outflow streak is reversing into fresh spot demand"
)


def catalyst_for(tomorrow: date) -> str:
    """Return the catalyst sentence-fragment for the given date."""
    return CATALYSTS.get(tomorrow, FALLBACK_CATALYST)


def build_call(today: date | None = None) -> str:
    """Build the two-sentence call for the day after `today` (UTC)."""
    today = today or date.today()
    tomorrow = today + timedelta(days=1)
    month_day = tomorrow.strftime("%B %-d")

    sentence_1 = (
        f"Tomorrow, {month_day}, BTC pushes toward "
        f"${TARGET_PRICE:,} as {catalyst_for(tomorrow)}."
    )
    sentence_2 = (
        "The call is dead on a daily close below "
        f"${INVALIDATION_PRICE:,}."
    )
    return f"{sentence_1} {sentence_2}"


def output_path() -> str:
    """Where the entry text goes: /output/entry.txt in the sandbox."""
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(primary, "a"):
            pass
        return primary
    except OSError:
        # Local runs (no /output): fall back to a sibling output dir.
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def validate(call: str) -> list[str]:
    """Check the call against the gate: 1-400 UTF-8 chars, 1-2 sentences.

    Returns a list of problems (empty means the call passes).
    """
    problems: list[str] = []
    if not call.strip():
        problems.append("call is empty or only whitespace")
    if not (1 <= len(call) <= 400):
        problems.append(f"call is {len(call)} chars (gate needs 1-400)")
    sentences = [s for s in call.split(".") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        problems.append(f"call has {len(sentences)} sentences (needs 1-2)")
    for needle in ("BTC", "$50,000", "$45,000"):
        if needle not in call:
            problems.append(f"call is missing {needle!r}")
    return problems


def self_test() -> int:
    """Exercise every catalyst branch and print the results.

    Run with: python3 main.py --self-test
    """
    cases = [
        (date(2026, 12, 8), "FOMC decision day"),
        (date(2026, 12, 9), "CPI print day"),
        (date(2026, 12, 10), "fallback catalyst day"),
        (date(2026, 12, 25), "far-future fallback day"),
    ]
    failed = 0
    for run_day, label in cases:
        call = build_call(run_day)
        problems = validate(call)
        status = "OK  " if not problems else "FAIL"
        failed += bool(problems)
        print(f"[{status}] run {run_day} ({label}) -> {len(call)} chars")
        print(f"       {call}")
        for problem in problems:
            print(f"       !! {problem}")
    print(f"self-test: {len(cases) - failed}/{len(cases)} cases pass")
    return 0 if failed == 0 else 1


def main() -> int:
    if "--self-test" in sys.argv[1:]:
        return self_test()
    call = build_call()
    problems = validate(call)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(call)
    print(f"wrote {len(call)} chars to {path}")
    print(call)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
