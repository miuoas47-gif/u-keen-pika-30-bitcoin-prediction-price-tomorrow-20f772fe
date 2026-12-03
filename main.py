#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 2026-12-06.

Entry for make.fun bounty u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Grounded at BUILD time (2026-12-03 ~19:49 UTC, CoinGecko simple price API):
  BTC = $51,587, down 13.68% in 24h.
  7-day daily closes before the drop: ~$60,510 / $59,872 / $59,331 / $59,963 /
  $59,552 / $59,633, then a capitulation leg to ~$51,556 on 2026-12-03.

Forecast logic (revised 2nd pass): BTC spent a week pinned near $59,500, then
broke down 13.7% in a single day. The breakdown leg ran $59,633 (2 Dec close)
-> $51,587, a drop of $8,046. Its 38.2% Fibonacci retracement - the first
standard bounce target after a capitulation leg - sits at $54,661, so the call
is $54,660: a bounce, not a full recovery, since it stays well below the
broken $59,500 support (now resistance). Invalidation: a daily close under
$50,000 breaks the bounce thesis and opens $47,000; a reclaim of $56,000+
would mean the drop was a wick, not a break.

Deterministic, stdlib only, no network at run time. Writes entry.txt.
"""

import os
import sys

ENTRY = (
    "Bitcoin closes 6 Dec at $54,660. After a week pinned near $59,500, BTC "
    "capitulated 13.7% to $51,587 today. The $8,046 drop's 38.2% retracement "
    "sits at $54,660, a first bounce target still below broken $59,500 "
    "support. Wrong if BTC closes under $50,000 - then $47,000 is next."
)

# Self-check: the headline price must be the number the reasoning derives
# (38.2% retracement of the $8,046 leg from $51,587), so the cause-to-price
# chain cannot drift apart from the call.
HEADLINE_PRICE = "$54,660"
RET_BASE, RET_DROP = 51587, 8046


def _self_check(text: str) -> None:
    assert 1 <= len(text) <= 280 and text.strip(), "length gate failed"
    assert text.count(HEADLINE_PRICE) == 2, "headline price must appear in call and reasoning"
    derived = RET_BASE + 0.382 * RET_DROP
    assert abs(derived - 54660) < 5, f"retracement arithmetic drifted: {derived:.0f}"


def main() -> int:
    text = ENTRY
    try:
        _self_check(text)
    except AssertionError as exc:
        print(f"self-check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
