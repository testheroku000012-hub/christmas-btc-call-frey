"""Christmas Day Bitcoin Call entry generator.

Writes a single 794-character BTC outlook to /output/entry.txt.
Standard library only; deterministic; no network, no env reads.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin trades $47,040 7 Dec, up 15% from a weekend flush to $40,833, "
    "lowest since Feb 2024. The trigger: warnings that AI advances threaten "
    "today's encryption. No exploit has been demonstrated, yet US spot ETFs "
    "bled $1.38B in December's first four sessions, incl. $715.6M out on "
    "3 Dec, after a record $6.20B left in November. The frightened money "
    "already sold. The $190.2M inflow on 2 Dec, ending a 10-session outflow "
    "streak, showed buyers stepping in at the lows. Into Christmas the "
    "driver is flow, not narrative: redemptions peaked with the panic, and "
    "thin holiday liquidity lifts dip-buying faster than selling. Call: "
    "$52,000 on Christmas Day, range $44,000-$58,000, confidence 55%. "
    "Wrong if BTC closes below $40,833, or a credible break of Bitcoin's "
    "cryptography is demonstrated by 25 Dec."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
