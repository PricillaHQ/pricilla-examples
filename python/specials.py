"""Which products on your watchlist are on special? Reads prices.csv, so it costs nothing.

    python specials.py
"""
import csv
import pathlib
import sys

from pricilla import label

FILE = pathlib.Path(__file__).parent / "prices.csv"
if not FILE.exists():
    sys.exit("Run price_tracker.py first.")
with FILE.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

day = max(r["date"] for r in rows)
specials = [r for r in rows if r["date"] == day and r["special"] == "True"]
print(f"{len(specials)} on special on {day}\n")
for r in sorted(specials, key=lambda r: r["name"]):
    was = f", marked as was ${int(r['was_price_cents']) / 100:.2f}" if r["was_price_cents"] else ""
    deal = f" ({r['multibuy_text']})" if r["multibuy_text"] else ""
    print(f"{label(r)}, {r['chain']} {r['state']}: ${int(r['price_cents']) / 100:.2f}{was}{deal}")
