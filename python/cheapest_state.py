"""What does the same Coles shop cost in each state? Costs A$0.175.

    python cheapest_state.py
"""
from pricilla import Pricilla, dollars

STATES = ["ACT", "NSW", "NT", "QLD", "SA", "TAS", "VIC", "WA"]
BASKET = {                      # Coles product number: name
    "329607": "Tim Tam Original 200g",
    "5998852": "Vegemite 380g",
    "123011": "Coca-Cola 1.25L",
    "2358333": "Doritos Supreme Cheese 170g",
    "2351709": "Cadbury Dairy Milk 180g",
    "210160": "Coles Salted Butter 500g",
    "119455": "White Wings Plain Flour 1kg",
    "4835171": "Coles Vine Ripened Tomatoes 500g",
    "409499": "Coles Bananas, each",
}

api = Pricilla()
keys = [f"coles:{state}:{number}" for state in STATES for number in BASKET]
with api.listed(keys):
    price = {r["product_key"]: r["price_cents"] for r in api.prices(chain="coles")}

# Only compare what has a price everywhere, or a state would look cheap for missing something.
everywhere = [n for n in BASKET if all(f"coles:{s}:{n}" in price for s in STATES)]
for number in set(BASKET) - set(everywhere):
    print("Left out, not priced in every state:", BASKET[number])
totals = {s: sum(price[f"coles:{s}:{n}"] for n in everywhere) for s in STATES}
print(f"The same {len(everywhere)} products at Coles:\n")
for state, total in sorted(totals.items(), key=lambda t: t[1]):
    print(f"{state:4} {dollars(total):>8}")
