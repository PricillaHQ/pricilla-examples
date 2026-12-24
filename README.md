# Australian grocery and retail price API: examples

Get prices from Coles, ALDI, IGA and ten more Australian shops in Python or Node.js, plus Woolworths price history, using the [Pricilla API](https://pricilla.dev). There are no packages to install.

## Try it without a key

Is a special real? This checks the price history at every shop that sells it, up to 10 times an hour:

```bash
curl "https://pricilla.dev/check?q=tim+tam&state=VIC"
```

Or add it to your AI agent as a skill:

```bash
npx skills add PricillaHQ/pricilla-examples
```

In Claude Code, use `/plugin install pricilla --marketplace PricillaHQ/pricilla-examples`. In Gemini CLI, use `gemini extensions install https://github.com/PricillaHQ/pricilla-examples`.

## Get your first prices

1. [Get a free key](https://pricilla.dev/get-a-key). You get A$1 a month, which covers 5 requests of up to 100 prices.
2. Run this:

```bash
git clone https://github.com/PricillaHQ/pricilla-examples
cd pricilla-examples/python
export PRICILLA_API_KEY=prc_live_...
python3 first_prices.py "doritos supreme cheese 170g"
```

```text
Doritos Corn Chips Supreme Cheese 170g

ACT    $2.50  on special, marked as was $5.00
NSW    $2.50  on special, marked as was $5.00
...
NT     $2.62  on special, marked as was $5.25
```

## Examples

| I want to | Example | Cost |
| --- | --- | --- |
| Check if a special is real | [check_special.py](python/check_special.py), [check-special.mjs](node/check-special.mjs) | Free, no key |
| Get a product's price in every state | [first_prices.py](python/first_prices.py), [first-prices.mjs](node/first-prices.mjs) | A$0.175 |
| Find product keys | [find_products.py](python/find_products.py) | Free |
| Track prices in a spreadsheet | [price_tracker.py](python/price_tracker.py) | A$0.175 a run |
| See what's on special | [specials.py](python/specials.py) | Free, after a tracker run |
| Get a Discord alert when prices drop | [price_drops.py](python/price_drops.py) | Free, after a tracker run |
| Track prices every week without a server | [weekly-prices.yml](github-actions/weekly-prices.yml) | Fits in the free A$1 a month |
| Compare the same shop across states | [cheapest_state.py](python/cheapest_state.py) | A$0.175 |
| Compare Coles and ALDI by price per kg or litre | [compare_shops.py](python/compare_shops.py) | A$0.175 |
| Compare Coles and Woolworths specials over a year | [coles_vs_woolworths.py](python/coles_vs_woolworths.py) | A$0.35 |
| Chart a product's price history | [price_history.py](python/price_history.py) | From A$0.175 |
| Show prices in a web app without exposing my key | [api-proxy.mjs](node/api-proxy.mjs) | A$0.175 an hour at most |
| Give prices to Claude Code, Cursor or VS Code | [mcp](mcp) | Free to search |
| Have an AI build the app | [prompts](prompts) | |
| Let your AI agent check specials | [special-checker](skills/special-checker) | Free, no key |

Costs are for up to 100 products, and extra states are free. Prices cover everything on your list, so the scripts add what they need, and most take it off again afterwards.

## Before you build

- **Coles** prices are by state since 21 December 2026. Older ones, back to September 2023, are one national price with some gaps.
- **Woolworths** is history only, from September 2023 to 8 December 2026. Its website went offline that day after a cyber attack, and [online services won't be back until the new year](https://woolworthsgroup.com.au/au/en/our-newsroom/media-releases/latest-news/2026/21-december-update-on-woolworths-australia.html).
- State prices come from one store in each state for most shops. [See every shop](https://pricilla.dev/docs#shops-and-history).
- If we miss a day, there's no price for it. We never guess one.
- One free key gets 300 searches a day.
- Top-ups aren't open yet, so the free A$1 a month is the limit for now.
- If you need thousands of products a day, other services cost less. [Compare them](https://pricilla.dev/compare).

## Using the prices

You can use them in your own apps, including paid ones. On the free balance, add this link wherever you publish them:

```html
Prices by <a href="https://pricilla.dev">Pricilla</a>
```

You need a licence to publish the raw prices as a dataset or an API. The code here is [MIT licensed](LICENSE), and the [terms](https://pricilla.dev/terms) cover the data.

Something not working? [Open an issue](https://github.com/PricillaHQ/pricilla-examples/issues) or email support@pricilla.dev. Leave your key out of it.
