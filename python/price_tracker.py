"""Track the products in watchlist.txt. Each run adds the latest prices to prices.csv.

Up to 100 products cost A$0.175 a run, so even once a day fits in the free A$5.50 a month.

    python price_tracker.py
"""
import csv
import datetime
import pathlib
import sys

from pricilla import Pricilla

FIELDS = ["date", "product_key", "chain", "state", "brand", "name", "size_text", "price_cents", "was_price_cents",
          "special", "multibuy_text", "unit_price_cents", "unit_basis", "in_stock"]
HERE = pathlib.Path(__file__).parent
FILE = HERE / "prices.csv"

lines = (HERE / "watchlist.txt").read_text(encoding="utf-8").splitlines()
watchlist = {line.split("#")[0].strip() for line in lines} - {""}
api = Pricilla()

on_list = set(api.catalogue())
if watchlist - on_list:
    for key in api.add(sorted(watchlist - on_list)).get("unknown", []):
        print("Not found:", key)
if on_list - watchlist:
    print(f"{len(on_list - watchlist)} other products are on your Pricilla list. You pay for their rows too.")

saved = set()
if FILE.exists():
    with FILE.open(newline="", encoding="utf-8") as f:
        saved = {(row["date"], row["product_key"]) for row in csv.DictReader(f)}

today = str(datetime.date.today())
if all((today, key) in saved for key in watchlist):
    print("You already have today's prices.")
    sys.exit()

rows = [r for r in api.prices(max_pages=1) if r["product_key"] in watchlist]
new = [r for r in rows if (r["date"], r["product_key"]) not in saved]
is_new_file = not FILE.exists()
with FILE.open("a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, FIELDS, extrasaction="ignore")
    if is_new_file:
        writer.writeheader()
    writer.writerows(new)

print(f"Added {len(new)} prices to {FILE.name}.")
for key in sorted(watchlist - {r["product_key"] for r in rows}):
    print("No price that day:", key)
