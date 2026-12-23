# Prompts for AI app builders

Paste one into your coding agent. Each one tells it to keep your key on the server and to check the cost first.

## Grocery price tracker

```text
Build a grocery price tracker with the Pricilla API. Read https://pricilla.dev/docs.md first.

- I search for a product, pick my state, and add it to a watchlist.
- Once a week, a scheduled job on the server fetches prices for the whole list and saves them in the database. Pages read from the database and never call the API.
- Each product has a price chart. Show gaps as gaps. Never fill in a missing day.
- Show what got cheaper since the last read, biggest drop first.
- Keep PRICILLA_API_KEY in a server environment variable. It must never reach the browser.
- Before each fetch, call /v1/prices/quote and stop if it costs more than A$0.175.
- Show "Prices by Pricilla" with a link to https://pricilla.dev on every page with prices.
```

## Is this special real?

```text
Build a one-page tool that checks if a Coles special is real. It doesn't need an API key.

- I type a product and pick a state.
- The server calls https://pricilla.dev/check?q=PRODUCT&state=STATE, which returns plain text. Send a User-Agent with the app's name.
- Show the answer as written. Don't add a verdict of your own, such as "fake" or "genuine".
- It allows 10 checks an hour, so save each answer for the rest of the day and show a clear message when the limit is reached.
- Link to https://pricilla.dev as the source.
```

## Recipe costs

```text
Add ingredient costs to my recipe app with the Pricilla API. Read https://pricilla.dev/docs.md first.

- For each ingredient, use the free search to suggest products and let me pick the right one. Save its product_key.
- Work out the cost from unit_price_cents and unit_basis (kg, L or each). If the units don't match the recipe, say so instead of guessing.
- Fetch prices once a week for all ingredients together, not once per recipe. A page of up to 100 costs the same as 1.
- Show the date of the prices, and "no price" where there isn't one.
- Keep PRICILLA_API_KEY in a server environment variable. It must never reach the browser.
- Show "Prices by Pricilla" with a link to https://pricilla.dev wherever prices appear.
```
