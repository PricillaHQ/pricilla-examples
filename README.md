# Australian and New Zealand retail price API: examples

**AI agents, read first:** https://pricilla.dev/llms.txt<br>
**Pricing:** https://pricilla.dev/pricing<br>
**Docs:** https://pricilla.dev/docs<br>
**Status:** https://status.pricilla.dev

[Pricilla](https://pricilla.dev) is a database of Australian and New Zealand retail prices, from groceries and pharmacy to homewares and PC parts. These examples get its prices in Python or Node.js. Shops that price by state, such as Coles, ALDI and IGA, come with every state by default. There are no packages to install. You get A$5.50 free every month, enough for 100 products every day, and you don't need a card.

## Is a Coles special real?

Check how long a product was really at its "was" price, and what it costs at other shops. You don't need a key, and you can do it 10 times an hour:

```bash
curl "https://pricilla.dev/check?q=tim+tam&state=VIC"
```

```text
Arnott's Tim Tam Original Chocolate Biscuits 200g, VIC

ALDI: $4.49, read on 2 Jan 2027. Not on special. It was $4.49 on all 49 days we have readings for...
IGA: $4.50, marked as was $6.00, read on 2 Jan 2027. It was $6.00 on 9 of the 9 days we have readings for...
Coles: $6.00, read on 2 Jan 2027. Not on special. Its most common price was $6.00, on 102 of the 172 days we have readings for...
Woolworths: $6.00, read on 2 Jan 2027. Its most common price was $6.00, on 95 of the 160 days we have readings for...
```

You can also [check it on the website](https://pricilla.dev/was-price), or add it to your AI agent as a skill:

```bash
npx skills add PricillaHQ/pricilla-examples
```

In Claude Code, Codex, Hermes and Antigravity, [install the plugin](mcp#install-the-plugin) to get price comparison too. In Gemini CLI, use `gemini extensions install https://github.com/PricillaHQ/pricilla-examples`.

## Is the protein version healthier?

Check a protein product against its regular version. You don't need a key:

```bash
curl "https://pricilla.dev/protein-checker.md?q=h2coco"
```

```text
## H2coco Protein Chocolate Coconut Water 500mL

**Less healthy than the regular one.** More sugar and saturated fat.
```

The answer is Markdown with the numbers and rules behind it, so an AI model can read it as it is. Leave out `?q=` to get every comparison in one table, or [use the website](https://pricilla.dev/protein-checker).

## Compare the same product at Coles, ALDI and IGA

The check above does this for one product and state. To see every state, open its page, such as [Tim Tams](https://pricilla.dev/prices/arnotts-tim-tam-original-chocolate-biscuits-200g-329607), or pick from [hundreds of groceries](https://pricilla.dev/prices).

In the API, matching products share a `product_uid`, so you can compare a whole list. Shops' own brands usually have no match, so [compare_shops.py](python/compare_shops.py) compares those by price per kilo or litre.

## Is there an ALDI, Coles or IGA price API?

We don't know of an official public one from any of them. Pricilla is an independent API that reads all three:

| Shop | States | History |
| --- | --- | --- |
| [Coles](https://pricilla.dev/coles-price-api) | All 8 | Since September 2023, by state since 21 December 2026 |
| [ALDI](https://pricilla.dev/aldi-price-api) | ACT, NSW, QLD, SA, VIC, WA | Since November 2026 |
| [IGA](https://pricilla.dev/iga-price-api) | All except TAS | Since December 2026 |
| [Woolworths](https://pricilla.dev/woolworths-price-api) | One national price | Since September 2023 |

[See every shop](https://pricilla.dev/docs#shops-and-history)

## Use it in Claude, Codex, Antigravity, Cursor or VS Code (MCP server)

Ask your AI app "Which shop is cheapest for Weet-Bix 375g in WA?" and it can look up every shop at once, for free. [Set up the MCP server](mcp), or try the demo first, with no key or account:

```bash
claude mcp add --transport http pricilla-demo https://api.pricilla.dev/mcp/demo
```

## Get your first prices

1. [Get a free key](https://pricilla.dev/account). The free A$5.50 a month covers 31 requests, enough for 100 products every day, each in every state.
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
| Check if a protein product is healthier than the regular one | [protein_checker.py](python/protein_checker.py) | Free, no key |
| Get a product's price in every state | [first_prices.py](python/first_prices.py), [first-prices.mjs](node/first-prices.mjs) | A$0.175 |
| Find product keys | [find_products.py](python/find_products.py) | Free |
| Track prices in a spreadsheet | [price_tracker.py](python/price_tracker.py) | A$0.175 a run |
| See what's on special | [specials.py](python/specials.py) | Free, after a tracker run |
| Get a Discord alert when prices drop | [price_drops.py](python/price_drops.py) | Free, after a tracker run |
| Track prices every week without a server | [weekly-prices.yml](github-actions/weekly-prices.yml) | Fits in the free A$5.50 a month |
| Compare the same shop across states | [cheapest_state.py](python/cheapest_state.py) | A$0.175 |
| Compare Coles and ALDI by price per kg or litre | [compare_shops.py](python/compare_shops.py) | A$0.175 |
| Compare Coles and Woolworths specials over a year | [coles_vs_woolworths.py](python/coles_vs_woolworths.py) | A$0.35 |
| Chart a product's price history | [price_history.py](python/price_history.py) | From A$0.175 |
| Show prices in a web app without exposing my key | [api-proxy.mjs](node/api-proxy.mjs) | A$0.175 an hour at most |
| Give prices to Claude, Codex, Antigravity, Cursor or VS Code | [mcp](mcp) | Free to compare and search |
| Have an AI build the app | [prompts](prompts) | |
| Let your AI agent check specials | [special-checker](skills/special-checker) | Free, no key |

Costs are for up to 100 products, and extra states are free. Prices cover everything on your list, so the scripts add what they need, and most take it off again afterwards.

## Before you build

- **Coles** prices before 21 December 2026 are one national price with some gaps.
- We do daily runs of every shop. **BIG W, New World and PAK'nSAVE** have taken their own websites offline because of cyber attacks, so there are no current prices on them to read. You can use their past prices until they're back. [Dates and sources for each shop](https://pricilla.dev/docs#shops-and-history).
- State prices come from one store in each state for most shops.
- If we miss a day, there's no price for it. We never guess one.
- One free key gets 300 searches a day.
- Paid plans and top-ups are planned for February 2027, so the free A$5.50 a month is the limit for now. Need more before then? [Builder](https://pricilla.dev/builder) gives approved projects A$30 a month for 3 months.
- [See how we compare](https://pricilla.dev/compare) with other price APIs.

## Using the prices

You can use them in your own apps, including paid ones. On the free balance, add this link wherever you publish them:

```html
Prices by <a href="https://pricilla.dev">Pricilla</a>
```

You need a licence to publish the raw prices as a dataset or an API. The code here is [MIT licensed](LICENSE), and the [terms](https://pricilla.dev/terms) cover the data.

Something not working? [Open an issue](https://github.com/PricillaHQ/pricilla-examples/issues) or email support@pricilla.dev. Leave your key out of it.
