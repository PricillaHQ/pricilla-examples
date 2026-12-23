"""What got cheaper since the last time price_tracker.py ran? Reads prices.csv, so it costs nothing.

    python price_drops.py
    DISCORD_WEBHOOK=https://discord.com/api/webhooks/... python price_drops.py
"""
import csv
import json
import os
import pathlib
import sys
import urllib.request

from pricilla import label

FILE = pathlib.Path(__file__).parent / "prices.csv"
if not FILE.exists():
    sys.exit("Run price_tracker.py first.")

seen = {}
with FILE.open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        seen.setdefault(row["product_key"], []).append(row)

for rows in seen.values():
    rows.sort(key=lambda r: r["date"])
latest_day = max(rows[-1]["date"] for rows in seen.values())
drops = []
for rows in seen.values():
    if len(rows) > 1 and rows[-1]["date"] == latest_day:
        before, now = int(rows[-2]["price_cents"]), int(rows[-1]["price_cents"])
        if now < before:
            drops.append((1 - now / before, before, now, rows[-1]))

if not drops:
    print("Nothing got cheaper.")
    sys.exit()
lines = [f"{label(r)} at {r['chain']} {r['state']}: ${now / 100:.2f}, was ${before / 100:.2f} ({share:.0%} less)"
         for share, before, now, r in sorted(drops, key=lambda d: -d[0])]
message = f"Cheaper on {latest_day}:\n" + "\n".join(lines)
print(message)

webhook = os.environ.get("DISCORD_WEBHOOK")
if webhook:
    body = json.dumps({"content": message[:1900], "allowed_mentions": {"parse": []}}).encode()
    urllib.request.urlopen(urllib.request.Request(webhook, data=body, headers={"Content-Type": "application/json", "User-Agent": "pricilla-examples"}), timeout=30)
