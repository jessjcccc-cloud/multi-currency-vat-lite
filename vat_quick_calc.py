#!/usr/bin/env python3
"""multi-currency-vat-lite (MIT) — Quick offline multi-currency VAT/GST totalizer. Not tax, accounting, or legal advice."""
from __future__ import annotations
import argparse, csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

def calc(path: Path) -> tuple[Decimal, Decimal]:
    out_t, in_t = Decimal("0"), Decimal("0")
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            t = (Decimal(r["net_orig"]) * Decimal(r["tax_rate_pct"]) / Decimal("100") * Decimal(r["fx_to_usd"])).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            if r["direction"].strip().lower() == "sale": out_t += t
            else: in_t += t
    return out_t, in_t

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Quick offline multi-currency VAT/GST calculator. Not tax, accounting, or legal advice.")
    p.add_argument("csv_file")
    args = p.parse_args(argv)
    o, i = calc(Path(args.csv_file))
    print(f"Output Tax: ${o:,.2f} | Input Tax: ${i:,.2f} | Net Payable: ${o-i:,.2f} (Not tax, accounting, or legal advice.)")
    return 0

if __name__ == "__main__": raise SystemExit(main())
