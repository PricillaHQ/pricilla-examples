---
name: special-checker
description: Check if a special at an Australian shop is a real saving, using recorded price history. Shows the product at every shop that sells it, with the price now, the "was" price, how often it was recorded at that price and the lowest price seen. Covers groceries, pharmacy, homewares and PC parts at shops including Coles, Woolworths (past prices), ALDI, IGA, Kmart, Chemist Warehouse, Priceline and Umart. Use when someone in Australia asks if a special, half-price deal or discount is genuine or worth buying, what something costs, or which shop is cheapest. Free, no API key.
license: MIT
compatibility: Needs internet access to pricilla.dev
metadata:
  author: Pricilla
  version: "1.2.0"
  homepage: https://pricilla.dev/was-price
---

# Special checker

Fetch this address and read the plain-text answer:

```bash
curl -s "https://pricilla.dev/check?q=tim+tam+original+200g&state=VIC"
```

- `q`: the product. Add the brand and size if you know them.
- `state`: ACT, NSW, NT, QLD, SA, TAS, VIC or WA. Supermarket prices differ by state, so ask if you don't know it. For anything else, leave it out.
- `shop`: optional. Finds the best match at one shop, such as `shop=woolworths`. The answer still lists the other shops that sell it.

If the Pricilla `compare_shops` tool is connected and signed in, use it instead. It gives the same prices with a higher limit. If it asks to sign in and the user doesn't want to, use the address above.

## Steps

1. Fetch the address with the user's product and state.
2. Check that the product in the first line is the one they meant. If it isn't, or the shop they asked about is missing, look in "Other matches" and fetch that address instead.
3. Answer in one or two sentences: the price now, how many days it was recorded at the "was" price, and the lowest it's been. If another shop is cheaper today, say so.
4. Give the date the price was read, and link to https://pricilla.dev as the source.

## Example

The checker says:

```text
Arnott's Tim Tam Original Chocolate Biscuits 200g, VIC

ALDI: $4.49, read on 24 Dec 2026. Not on special. It was $4.49 on all 40 days we have readings for between 12 November 2026 and 24 December 2026.
Coles: $4.50, marked as was $6.00, read on 24 Dec 2026. It was $6.00 on 104 of the 167 days we have readings for between 25 June 2026 and 8 December 2026. It was cheaper 8 separate times. The lowest price we saw was $3.00.
Woolworths: No price today. Its most common price was $6.00, on 104 of the 183 days we have readings for between 9 June 2026 and 8 December 2026. It was cheaper 11 separate times. The lowest price we saw was $3.00.
```

A good answer:

> The $6.00 "was" price at Coles is real: it was $6.00 on 104 of 167 recorded days. But it's dropped to $3.00 before, and ALDI has them for $4.49 today. (Read 24 Dec 2026, [Pricilla](https://pricilla.dev))

## Getting it right

- Never call a special fake. If a "was" price wasn't recorded, say it wasn't seen in the readings, because some days are missing.
- The lowest price is the lowest of all the drops, not the price each time it dropped.
- "No price today" means the shop can't be read right now. Give its past prices as past prices, never as what it costs today.
- If there aren't enough readings for a shop, say so. Don't use another shop's record in its place.
- A shop that isn't in the answer may still sell it. Say it wasn't in the results, not that it isn't sold there.

## Errors

| Code | What to do |
| --- | --- |
| 400 | Fix the state, shop or product. The message says what it accepts |
| 404 | No match. Try fewer words |
| 429 | The limit is 10 checks an hour. Tell the user when to try again, and don't retry in a loop |

## Lots of products

The [Pricilla API](https://pricilla.dev/docs) has every state and longer history. It needs a free key. Read https://pricilla.dev/llms.txt first for plans, limits and shops. Prices are at https://pricilla.dev/pricing.
