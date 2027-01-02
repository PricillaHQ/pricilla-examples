"""Coles or Woolworths: which had the better specials on the same product? Costs A$0.35, a page for each shop.

    python coles_vs_woolworths.py
    python coles_vs_woolworths.py coles:VIC:329607 woolworths:AU:36066

Find keys for other products with find_products.py. Woolworths' website was offline for most of December 2026,
so this compares the year up to 8 December. Prices are national and leave out multi-buy deals.
"""
import sys

from pricilla import Pricilla, dollars, label

keys = sys.argv[1:3] if len(sys.argv) > 2 else ["coles:VIC:329607", "woolworths:AU:36066"]  # Tim Tam Original 200g

api = Pricilla()
names = [label(api.request("GET", f"/v1/products/{key}")) for key in keys]
with api.listed(keys):
    shops = [[r for r in api.history(key, **{"from": "2025-12-09", "to": "2026-12-08"}) if r["price_cents"]] for key in keys]
if not all(shops):
    sys.exit("One of these has no prices for that year.")

# Some products have a shorter history at one shop, so only compare the time both have.
start = max(rows[0]["date"] for rows in shops)
print(f"{start} to 2026-12-08\n")
for key, name, rows in zip(keys, names, shops):
    # Readings are mostly from days the price changed, so begin with the price each shop already had.
    first = max(i for i, r in enumerate(rows) if r["date"] <= start)
    prices = [r["price_cents"] for r in rows[first:]]
    drops = sum(now < before for before, now in zip(prices, prices[1:]))
    print(f"{key.split(':')[0].title()}: {name}")
    print(f"  Highest {dollars(max(prices))}, lowest {dollars(min(prices))}, price drops: {drops}\n")
