"""Find product keys for your watchlist. Free.

    python find_products.py "vegemite" VIC
    python find_products.py "full cream milk" VIC aldi
"""
import sys

from pricilla import Pricilla, label

if len(sys.argv) < 2:
    sys.exit(__doc__)
q, state, chain = (sys.argv[1:] + [None, None])[:3]
for p in Pricilla().search(q, state=state, chain=chain, limit=50):
    print(f"{p['product_key']:36} # {label(p)}")
