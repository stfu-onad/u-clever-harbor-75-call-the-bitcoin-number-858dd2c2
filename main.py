#!/usr/bin/env python3
"""Call the Bitcoin number — deterministic entry writer.

Writes one Bitcoin price call for 00:00 UTC 8 December 2026 to
/output/entry.txt. Deterministic: constants only, no clock, env or network.
"""

from pathlib import Path

ENTRY = (
    "$41,900 at 00:00 UTC on 8 December 2026 because the NSA/CISA "
    "post-quantum warning triggered a $3.9B liquidation cascade from "
    "$60,000 to $41,666, and continued ETF outflows keep sellers "
    "pressing BTC back to retest that low."
)


def main() -> None:
    # Gate self-check: entry must be 1-280 chars, non-blank, one number
    # plus one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
