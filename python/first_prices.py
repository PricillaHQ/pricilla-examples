"""Search for a product, then get its latest price in every state. Costs A$0.175, which your free A$5.50 a month covers.

    python first_prices.py "vegemite 380g"
"""
import sys
from collections import Counter

from pricilla import Pricilla, dollars, label

api = Pricilla()
found = api.search(sys.argv[1] if len(sys.argv) > 1 else "vegemite 380g", chain="coles", limit=50)
if not found:
    sys.exit("No Coles product matches that.")
# One result per state, so take the product that's sold in the most states.
product_id = Counter(p["product_id"] for p in found).most_common(1)[0][0]
product = next(p for p in found if p["product_id"] == product_id)
keys = [p["product_key"] for p in found if p["product_id"] == product_id]
print(label(product) + "\n")

with api.listed(keys):
    rows = [r for r in api.prices(chain="coles") if r["product_key"] in keys]

for row in sorted(rows, key=lambda r: r["price_cents"]):
    special = "  on special" if row["special"] else ""
    if row["special"] and row["was_price_cents"]:
        special += f", marked as was {dollars(row['was_price_cents'])}"
    print(f"{row['state']:4} {dollars(row['price_cents']):>7}{special}")
if rows:
    print(f"\nRead on {rows[0]['date']}, at one store in each state.")
