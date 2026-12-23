// Is this Coles special real? No key needed, up to 10 checks an hour.
//   node check-special.mjs "tim tam" VIC
const [product = "tim tam", state = "VIC"] = process.argv.slice(2);
const response = await fetch(`https://pricilla.dev/check?${new URLSearchParams({ q: product, state })}`);
console.log(await response.text());
if (!response.ok) process.exitCode = 1;
