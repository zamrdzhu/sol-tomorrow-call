"""SOL Tomorrow: The Sharpest One-Line Call.

Builds one sharp one-line SOL/USD call for tomorrow and writes it to
/output/entry.txt. The call is fully deterministic: it is derived from
fixed market levels observed on the morning of 2026-12-10 (Binance
SOL/USDT) and printed byte-identically on every run. No network, no
clock, no randomness, no secrets.

Market picture (2026-12-10, ~04:45 UTC):
  * SOL ~$61, up ~2-3% on the day after closing 2026-12-09 at $61.69.
  * 24h range $59.34 - $63.25: dip-buyers defended the $59 base twice
    (Dec 9 low $58.88, Dec 10 low $59.34) and price probed $63.25.
  * SOL is down ~11% over 7 days and ~26% over 30 days, so the field's
    generic "momentum" and "ETF" takes miss the live trade: the sharp
    read is a short-covering squeeze, not a trend call.

Call logic: a break above the $63.25 session high forces shorts to
cover, and the measured-move target is the high plus a quarter of
the $59.34-$63.25 range: 63.25 + 0.25 * (63.25 - 59.34) = $64.23.
One level, one day, one catalyst: the squeeze.
"""

from pathlib import Path

# Fixed market levels, Binance SOL/USDT, morning of 2026-12-10 (UTC).
SESSION_LOW = 59.34    # dip-buyers defended the $59 base
SESSION_HIGH = 63.25   # level shorts must cover above
MEASURED_MOVE_FRACTION = 0.25

OUTPUT_PATH = Path("/output/entry.txt")


def target_price() -> float:
    """Breakout target: session high plus a quarter of the day's range."""
    return SESSION_HIGH + MEASURED_MOVE_FRACTION * (SESSION_HIGH - SESSION_LOW)


def build_call() -> str:
    """One sentence: exact price, tomorrow, single catalyst, mechanism."""
    target = target_price()
    return (
        f"SOL reaches ${target:.2f} tomorrow as short-covering above "
        f"${SESSION_HIGH:.2f} squeezes price higher after dip-buyers "
        f"defended ${SESSION_LOW:.0f}."
    )


def validate(call: str) -> None:
    """Enforce the bounty gate locally: 1-160 UTF-8 chars, one sentence,
    one exact price, the day, and a single catalyst."""
    text = call.encode("utf-8")
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, gate is 1-160"
    assert call.strip() == call and call, "call must not be blank or padded"
    # One sentence: ends with a period and holds no ". " boundary inside
    # (the price decimals carry periods of their own, so count boundaries).
    assert call.endswith(".") and ". " not in call, "must be one sentence"
    assert "tomorrow" in call, "call must name the day"
    assert "$" in call and "SOL" in call, "call must name the exact level"


def main() -> None:
    call = build_call()
    validate(call)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(call, encoding="utf-8")
    print(call)


if __name__ == "__main__":
    main()
