// A small client for the Pricilla API. Needs Node 20 or later and no packages.
// Set your key first: export PRICILLA_API_KEY=prc_live_...   (free at https://pricilla.dev/get-a-key)
const API = process.env.PRICILLA_API_URL ?? "https://api.pricilla.dev";

export async function request(method, path, { params = {}, body } = {}) {
  const key = process.env.PRICILLA_API_KEY;
  if (!key) throw new Error("Set PRICILLA_API_KEY first. Get a free key at https://pricilla.dev/get-a-key");
  const query = new URLSearchParams(Object.entries(params).filter(([, value]) => value != null));
  for (let attempt = 0; ; attempt++) {
    const response = await fetch(`${API}${path}${query.size ? `?${query}` : ""}`, {
      method,
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      body: body && JSON.stringify(body),
    });
    const wait = Number(response.headers.get("Retry-After") ?? 1);
    if (response.status === 429 && attempt < 3 && wait <= 30) { // longer waits are the daily search limit
      await new Promise((done) => setTimeout(done, 1000 * wait));
      continue;
    }
    const answer = await response.json().catch(() => null);
    if (!response.ok) {
      const error = new Error(answer?.error?.message ?? response.statusText);
      error.status = response.status;
      throw error;
    }
    return answer;
  }
}

// Free
export const search = (q, params) => request("GET", "/v1/search", { params: { q, ...params } }).then((r) => r.results);
export const addToList = (items) => request("POST", "/v1/catalogue", { body: { items } });
export const removeFromList = (items) => request("DELETE", "/v1/catalogue", { body: { items } });
export const quote = (params) => request("GET", "/v1/prices/quote", { params });

/** A$0.175 a page. A page is up to 100 products, each in every state on your list. Asks for a free quote first, and stops if it's over maxPages. */
export async function prices(params = {}, maxPages = 1) {
  const { pages } = await quote(params);
  if (pages > maxPages) throw new Error(`This needs ${pages} pages. Raise maxPages to allow it.`);
  const rows = [];
  for (let page = 1; page <= pages; page++) {
    rows.push(...(await request("GET", "/v1/prices", { params: { ...params, page } })).rows);
  }
  return rows;
}
