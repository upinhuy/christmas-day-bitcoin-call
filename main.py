#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun bounty entry.

Writes a tight, evidence-based Bitcoin outlook to /output/entry.txt:
where BTC stands now, the drivers that matter into the end of 2026,
and one Christmas Day 2026 price call with a range and confidence.
The entry is 796 characters, inside the gate's 1-800 range.
"""

import os

ENTRY = (
    "Bitcoin is near $47,000 on 7 December 2026 after a brutal week: "
    "it closed 3 December near $58,900, fell to a low of $40,953 "
    "\u2014 lowest since January 2024 \u2014 then bounced ~7%, "
    "down ~21% in a week.\n"
    "\n"
    "Three drivers decide it. First, ETF flows: $1.38bn left US spot "
    "ETFs in December's first four sessions after a record $5.78bn "
    "November outflow; IBIT alone lost $1.13bn. Second, the trigger "
    "was fear AI advances threaten encryption; the call hinges on "
    "that fear fading. Third, supply is tight: ~450 new BTC mined "
    "daily since the April 2024 halving, 20.12m of 21m issued. "
    "A pause in selling lets price recover fast; thin December "
    "liquidity cuts both ways.\n"
    "\n"
    "Call: $52,000 on Christmas Day 2026, range $44,000\u2013$58,000, "
    "confidence 55%. Wrong if ETF outflows top $500m a day again or "
    "BTC breaks below $41,000."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    body = text.strip()
    assert 1 <= len(body) <= 800, f"entry length {len(body)}"
    # Guard the scored criteria: the entry must end with a concrete
    # Christmas Day 2026 price call, a range and a stated confidence,
    # plus the conditions that would prove the call wrong.
    assert "Christmas Day 2026" in body, "missing Christmas Day call"
    assert "range" in body and "confidence" in body, "missing range/confidence"
    assert "Wrong if" in body, "missing falsification conditions"
    assert body.encode("utf-8"), "entry must be UTF-8 text"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {path} ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
