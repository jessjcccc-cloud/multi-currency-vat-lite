#!/usr/bin/env python3
"""multi-currency-vat-lite (MIT) — Quick offline multi-currency VAT/GST totalizer. Not tax, accounting, or legal advice."""
from __future__ import annotations
import argparse, csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SALE_DIRECTIONS = {"sale", "sales", "income", "invoice", "revenue"}


def parse_dec(raw: str | None, default: str = "0") -> Decimal:
    s = str(raw if raw is not None else default).strip()
    for ch in ("$", "€", "£", ",", "%", " "):
        s = s.replace(ch, "")
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1]
    return Decimal(s or default)


def calc(path: Path) -> tuple[Decimal, Decimal]:
    out_t, in_t = Decimal("0"), Decimal("0")
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            t = (parse_dec(r.get("net_orig")) * parse_dec(r.get("tax_rate_pct")) / Decimal("100") * parse_dec(r.get("fx_to_usd"), "1")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            if (r.get("direction") or "sale").strip().lower() in SALE_DIRECTIONS:
                out_t += t
            else:
                in_t += t
    return out_t, in_t


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Quick offline multi-currency VAT/GST calculator. Not tax, accounting, or legal advice.")
    p.add_argument("csv_file")
    args = p.parse_args(argv)
    o, i = calc(Path(args.csv_file))
    print(f"Output Tax: ${o:,.2f} | Input Tax: ${i:,.2f} | Net Payable: ${o-i:,.2f} (Not tax, accounting, or legal advice.)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
