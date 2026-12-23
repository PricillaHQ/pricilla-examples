"""Coles or ALDI: which is cheaper for your basics? Compares price per kg or litre. Costs A$0.175.

The two shops sell different brands, so you choose which products are close enough to compare.

    python compare_shops.py
"""
from pricilla import Pricilla, dollars

STATE = "VIC"
PAIRS = {                       # name: (Coles product, ALDI product)
    "Full cream milk 3L": ("8150288", "000000000000398894"),
    "Free range eggs 700g": ("9453478", "000000000000405617"),
    "Salted butter 500g": ("210160", "000000000000399267"),
    "Plain flour 2kg": ("5880841", "000000000000658347"),
    "White sugar 2kg": ("5422541", "000000000000403094"),
    "Penne 500g": ("1000744", "000000000000654409"),
    "Tasty cheese 1kg": ("287609", "000000000000403395"),
    "Rolled oats": ("1838876", "000000000000759766"),
}

api = Pricilla()
pairs = {name: (f"coles:{STATE}:{coles}", f"aldi:{STATE}:{aldi}") for name, (coles, aldi) in PAIRS.items()}
with api.listed([key for pair in pairs.values() for key in pair]):
    row = {r["product_key"]: r for r in api.prices(state=STATE)}

print(f"{'':22} {'Coles':>14} {'ALDI':>14}")
for name, (coles, aldi) in pairs.items():
    c, a = row.get(coles), row.get(aldi)
    if not c or not a:
        print(f"{name:22} no price for {'Coles' if not c else 'ALDI'}")
        continue
    if not c["unit_price_cents"] or c["unit_basis"] != a["unit_basis"]:
        print(f"{name:22} can't be compared by weight or volume")
        continue
    cents = c["unit_price_cents"], a["unit_price_cents"]
    winner = "same" if cents[0] == cents[1] else "Coles" if cents[0] < cents[1] else "ALDI"
    print(f"{name:22} {dollars(cents[0]) + '/' + c['unit_basis']:>14} {dollars(cents[1]) + '/' + a['unit_basis']:>14}   {winner}")
