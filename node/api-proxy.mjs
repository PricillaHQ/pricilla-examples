// Keeps your key off the browser. Your web app calls this, and this calls Pricilla.
// It saves each answer for an hour, so 1,000 visitors cost the same as one.
//   ALLOWED_ORIGIN=https://your-app.example node api-proxy.mjs
//   GET /                                            a small page that shows your list
//   GET /search?q=vegemite&chain=coles&state=VIC    free
//   GET /prices?state=VIC                            A$0.175 per 100 products on your list, at most once an hour, every state included
import { readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { prices, search } from "./pricilla.mjs";

const STATES = ["ACT", "NSW", "NT", "QLD", "SA", "TAS", "VIC", "WA"];
const HOUR = 3_600_000;
const origin = process.env.ALLOWED_ORIGIN ?? "http://localhost:3000";
const saved = new Map();

/** Keeps the promise, not just the answer, so visitors who arrive together share one request. */
function cached(key, load) {
  const hit = saved.get(key);
  if (hit && Date.now() - hit.at < HOUR) return hit.answer;
  if (saved.size >= 500) saved.delete(saved.keys().next().value);
  const answer = load();
  saved.set(key, { at: Date.now(), answer });
  answer.catch(() => saved.delete(key));
  return answer;
}

createServer(async (request, response) => {
  const send = (status, body) =>
    response.writeHead(status, { "Content-Type": "application/json", "Access-Control-Allow-Origin": origin }).end(JSON.stringify(body));
  try {
    const { pathname, searchParams } = new URL(request.url, "http://localhost");
    const state = searchParams.get("state")?.toUpperCase();
    if (request.method !== "GET") return send(405, { error: "Only GET is allowed." });
    if (pathname === "/") return response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" }).end(await readFile(new URL("page.html", import.meta.url)));
    if (state && !STATES.includes(state)) return send(400, { error: "Unknown state." });
    if (pathname === "/prices") return send(200, (await cached("prices", () => prices())).filter((row) => !state || row.state === state));
    if (pathname === "/search") {
      const q = (searchParams.get("q") ?? "").trim().toLowerCase().slice(0, 80);
      if (q.length < 2) return send(400, { error: "Send q, with at least 2 letters." });
      const chain = searchParams.get("chain") ?? undefined;
      return send(200, await cached(`search ${q} ${chain} ${state}`, () => search(q, { chain, state })));
    }
    send(404, { error: "Try /search or /prices." });
  } catch (error) {
    console.error(error.message);
    send(502, { error: "Couldn't get prices right now." });
  }
}).listen(process.env.PORT ?? 8787, () => console.log(`Ready on http://localhost:${process.env.PORT ?? 8787}, for ${origin}`));
