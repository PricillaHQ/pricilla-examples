---
name: coles-special-checker
description: Check if a Coles special is a real saving, using recorded price history. For an item on special, gives the price now, the "was" price, how many days it was recorded at that price and the lowest price seen, for any Australian state. Use when someone asks if a Coles special, half-price deal or discount is genuine or worth buying, or what an item costs at Coles today. Coles only, not Woolworths or ALDI. Free, no API key.
license: MIT
compatibility: Needs internet access to pricilla.dev
metadata:
  author: Pricilla
  version: "1.0.0"
  homepage: https://pricilla.dev/was-price
---

# Coles special checker

Fetch this address and read the plain-text answer:

```bash
curl -s "https://pricilla.dev/check?q=tim+tam+original+200g&state=VIC"
```

- `q`: the product. Add the brand and size if you know them.
- `state`: ACT, NSW, NT, QLD, SA, TAS, VIC or WA. Prices differ by state, so ask if you don't know it. Without one, the answer is usually for VIC.

## Steps

1. Fetch the address with the user's product and state.
2. Check that the product in the first line is the one they meant. If it isn't, pick from "Other matches" and fetch that address instead.
3. Answer in one or two sentences: the price now, how many days it was recorded at the "was" price, and the lowest it's been.
4. Give the date the price was read, and link to https://pricilla.dev as the source.

## Example

The checker says:

```text
Arnott's Tim Tam Original Chocolate Biscuits 200g, Coles, VIC

It was $6.00 on 104 of the 167 days we have readings for between 25 June 2026 and 8 December 2026. It was cheaper 8 separate times. The lowest price we saw was $3.00.
Now $4.50, marked as was $6.00. Read on 24 Dec 2026.
```

A good answer:

> The $6.00 "was" price is real: it was $6.00 on 104 of 167 recorded days. But it's dropped to $3.00 before, so $4.50 isn't its best price. (Read 24 Dec 2026, [Pricilla](https://pricilla.dev))

## Getting it right

- Never call a special fake. If a "was" price wasn't recorded, say it wasn't seen in the readings, because some days are missing.
- The lowest price is the lowest of all the drops, not the price each time it dropped.
- Items that aren't on special only get today's price. Say there's no history in the answer, not that it's never been cheaper.
- Older readings are one national price and leave out multi-buy deals. Mention it if the answer depends on it.
- Each state's price comes from one Coles store, so another store may differ.
- It covers Coles only. For another shop, say you can't check it here, and don't offer the Coles price as a stand-in.

## Errors

| Code | What to do |
| --- | --- |
| 400 | Fix the state. The message lists the ones it accepts |
| 404 | No match. Try fewer words |
| 429 | The limit is 10 checks an hour. Tell the user when to try again, and don't retry in a loop |

## Other shops or lots of products

The [Pricilla API](https://pricilla.dev/docs) covers more Australian shops, every state and longer history. It needs a free key.
