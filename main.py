"""ETH Tomorrow v3 entry: sharpest one-to-two sentence ETH price call.

Mechanism: a Dec 7-9 triple low ($1,416.83 / $1,407.00 / $1,402.65)
swept the same shelf three times without breaking, then Dec 9 resolved
the base upward through the Dec 7 rejection high $1,518.35, printing
$1,541.74 intraday and holding $1,523.84 (+7.7% on the day) at the
16:10Z build snapshot. That hold flips the former ceiling into support
and strands shorts placed against the base lows. Inside the horizon,
the Wed 19:00Z FOMC dot plot is the trigger: a 25bp hike is ~95%
priced, so the dots carry the surprise — dovish dots force short
covering into the Thu Dec 10 close. The v2 bearish call (invalid above
$1,465.99) died on this breakout and is not revivable.
"""

import os
import sys

# --- Structure block: printed daily levels, Dec 6-9 2026 (UTC) -------
# Each literal is a printed high/low, kept named so every derivation
# below can be audited back to a specific candle print.
DEC6_HIGH = 1464.74   # Dec 6 high: pre-base ceiling, context only
DEC6_LOW = 1327.04    # Dec 6 low: capitulation print before the base
DEC7_HIGH = 1518.35   # Dec 7 high: rejection high, later the breakout level
DEC7_LOW = 1416.83    # Dec 7 low: first touch of the triple-low shelf
DEC8_HIGH = 1467.20   # Dec 8 high: structural pivot inside the base
DEC8_LOW = 1407.00    # Dec 8 low: second touch of the shelf
DEC9_HIGH = 1541.74   # Dec 9 intraday high: the breakout print itself
DEC9_LOW = 1402.65    # Dec 9 low: third touch, completes the triple low
SPOT = 1523.84        # 16:10Z Dec 9 spot: holding above DEC7_HIGH
# --- End structure block -----------------------------------------------

# Two converging measured-move routes to the Dec 10 close target:
# Route A: Dec 7-9 base height (1518.35 - 1402.65 = 115.70) projected
#          above the breakout level 1518.35.
ROUTE_A = DEC7_HIGH + (DEC7_HIGH - DEC9_LOW)          # 1634.05
# Route B: Dec 7 full range (1518.35 - 1416.83 = 101.52) projected
#          above the Dec 9 intraday breakout high 1541.74.
ROUTE_B = DEC9_HIGH + (DEC7_HIGH - DEC7_LOW)          # 1643.26
# Convergence guard: the two independent measured moves must agree to
# within $12 (actual gap $9.21, 0.56%) before their midpoint is trusted
# as the shipped close; a wider disagreement would mean no target.
assert abs(ROUTE_A - ROUTE_B) <= 12.0, "measured routes diverge"
MIDPOINT = (ROUTE_A + ROUTE_B) / 2                    # 1638.66
TARGET = round(MIDPOINT)                              # 1639

CALL = (
    "Bullish ETH for Thu Dec 10: triple low $1,402.65 breaks Dec 7 high "
    "$1,518.35 (intraday $1,541.74, holding $1,523.84); a dovish 19:00Z "
    "FOMC dot plot (25bp hike priced) squeezes shorts to a $1,639 close. "
    "Invalid below $1,467.20."
)

INVALIDATION = DEC8_HIGH  # losing the Dec 8 high puts price back inside
                          # the Dec 7-9 base: the breakout has failed


def validate_gate(text):
    """Sealed gate: UTF-8 text of 1 to 240 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 240):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def count_sentences(text):
    """Count sentences by terminators, ignoring decimal points in prices."""
    import re

    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def validate_call(text):
    """Judge-brief self-checks: one direction, one catalyst, one exact level."""
    checks = {
        "gate_1_240_chars": validate_gate(text),
        "two_sentences_max": 1 <= count_sentences(text) <= 2,
        "one_direction": ("Bullish" in text) != ("Bearish" in text),
        "exact_invalidation": "Invalid below $1,467.20." in text,
        "checkable_catalyst": "19:00Z FOMC" in text and "dot plot" in text,
        "routes_converge": abs(ROUTE_A - ROUTE_B) <= 12.0,
        "target_matches_routes": abs(TARGET - ROUTE_A) <= 12.0
        and abs(TARGET - ROUTE_B) <= 12.0,
        # Consistency: spot holds above the breakout level; target sits
        # above the intraday high (continuation, not a retest); the
        # invalidation is the Dec 8 high inside the base, so reaching it
        # means the breakout fully retraced and genuinely kills the call.
        "breakout_holding": DEC9_LOW < DEC7_HIGH < SPOT < DEC9_HIGH,
        "target_is_continuation": TARGET > DEC9_HIGH,
        "invalidation_kills_thesis": DEC9_LOW < INVALIDATION < DEC7_HIGH,
        "triple_low_shelf": DEC9_LOW < DEC8_LOW < DEC7_LOW,
        # The shipped target figure must be the rounded midpoint of the
        # two routes, so the prose number can never drift from the math.
        "target_is_midpoint": TARGET == round((ROUTE_A + ROUTE_B) / 2),
        # The call text must carry the exact derived figures, not
        # rounded neighbours: shelf, breakout, intraday, spot, target.
        "levels_in_text": all(
            f"${value:,.2f}" in text
            for value in (DEC9_LOW, DEC7_HIGH, DEC9_HIGH, SPOT)
        )
        and f"${TARGET:,}" in text,
    }
    return checks


def main():
    """Write the call only if every self-check passes; else fail loudly."""
    checks = validate_call(CALL)
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"self-check failed: {failed}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    print(f"entry written: {out_path} ({len(CALL)} chars, {len(checks)} checks passed)")
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
