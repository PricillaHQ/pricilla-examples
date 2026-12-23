"""Save one product's price history as a spreadsheet and a chart. Costs A$0.175 for each 100 days with a price.

    python price_history.py coles:VIC:329607 2026-01-01
"""
import csv
import datetime
import sys

from pricilla import Pricilla, dollars, label

key = sys.argv[1] if len(sys.argv) > 1 else "coles:VIC:329607"
today = datetime.date.today()
start = sys.argv[2] if len(sys.argv) > 2 else str(today - datetime.timedelta(days=365))

api = Pricilla()
product = api.request("GET", f"/v1/products/{key}")
with api.listed([key]):
    rows = [r for r in api.history(key, max_pages=2, **{"from": start, "to": str(today)}) if r["price_cents"]]
if not rows:
    sys.exit("No prices for those dates.")

with open("history.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, ["date", "state", "price_cents", "source"], extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)

# A dot for each reading. "archive" readings are one national price, "daily" ones are for the state you asked for.
W, H, PAD = 900, 320, 50
days = [datetime.date.fromisoformat(r["date"]).toordinal() for r in rows]
top = max(r["price_cents"] for r in rows) * 1.1
x = lambda day: PAD + (day - days[0]) / max(1, days[-1] - days[0]) * (W - 2 * PAD)
y = lambda cents: H - PAD - cents / top * (H - 2 * PAD)
dots = "".join(f'<circle cx="{x(d):.1f}" cy="{y(r["price_cents"]):.1f}" r="4" fill="{"#c2410c" if r["source"] == "daily" else "#64748b"}">'
               f'<title>{r["date"]}: {dollars(r["price_cents"])}</title></circle>' for d, r in zip(days, rows))
levels = sorted({r["price_cents"] for r in rows})
labels = "".join(f'<text x="{PAD - 8}" y="{y(c) + 4:.1f}" text-anchor="end">{dollars(c)}</text><line x1="{PAD}" x2="{W - PAD}" y1="{y(c):.1f}" y2="{y(c):.1f}" stroke="#e2e8f0"/>'
                 for c in {levels[0], levels[-1]})
name = label(product).replace("&", "&amp;").replace("<", "&lt;")
with open("history.svg", "w", encoding="utf-8") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="13">'
            f'<rect width="{W}" height="{H}" fill="#fff"/><text x="{PAD}" y="26" font-size="16">{name}</text>{labels}{dots}'
            f'<text x="{PAD}" y="{H - 18}">{rows[0]["date"]}</text><text x="{W - PAD}" y="{H - 18}" text-anchor="end">{rows[-1]["date"]}</text>'
            f'<text x="{W / 2}" y="{H - 18}" text-anchor="middle">grey: one national price, orange: {key.split(":")[1]}. Prices by Pricilla (pricilla.dev)</text></svg>')

prices = [r["price_cents"] for r in rows]
print(f"{len(rows)} readings from {rows[0]['date']} to {rows[-1]['date']}")
print(f"Lowest {dollars(min(prices))}, highest {dollars(max(prices))}, latest {dollars(prices[-1])}")
print("Saved history.csv and history.svg")
