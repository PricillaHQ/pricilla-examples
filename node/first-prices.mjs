// Search for a product, then get its latest price in every state. Costs A$0.175, which your free A$5.50 a month covers.
//   node first-prices.mjs "vegemite 380g"
import { addToList, prices, search } from "./pricilla.mjs";

const found = await search(process.argv[2] ?? "vegemite 380g", { chain: "coles", limit: 50 });
if (!found.length) throw new Error("No Coles product matches that.");

// One result per state. Take all the ones for the first product.
const product = found[0];
const keys = found.filter((p) => p.product_id === product.product_id).map((p) => p.product_key);
await addToList(keys); // Prices only cover products on your list. Adding them is free.

const rows = (await prices({ chain: "coles" })).filter((row) => keys.includes(row.product_key));
console.log(`${product.brand ?? ""} ${product.name} ${product.size_text}, read on ${rows[0]?.date}`);
for (const row of rows.sort((a, b) => a.price_cents - b.price_cents)) {
  console.log(row.state.padEnd(4), `$${(row.price_cents / 100).toFixed(2)}`, row.special ? "on special" : "");
}
