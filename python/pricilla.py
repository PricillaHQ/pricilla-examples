"""A small client for the Pricilla API. No packages to install: copy this file next to your script.

Set your key first:  export PRICILLA_API_KEY=prc_live_...   (free at https://pricilla.dev/get-a-key)
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager

API = os.environ.get("PRICILLA_API_URL", "https://api.pricilla.dev")


class PricillaError(SystemExit):
    """Prints its message and stops the script, unless you catch it."""

    def __init__(self, status, code, message):
        super().__init__(f"{message} ({status} {code})")
        self.status, self.reason = status, code


class Pricilla:
    def __init__(self, key=None):
        self.key = key or os.environ.get("PRICILLA_API_KEY")
        if not self.key:
            sys.exit("Set PRICILLA_API_KEY first. Get a free key at https://pricilla.dev/get-a-key")

    def request(self, method, path, params=None, body=None):
        query = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v is not None})
        request = urllib.request.Request(
            f"{API}{path}" + (f"?{query}" if query else ""),
            data=json.dumps(body).encode() if body is not None else None,
            method=method,
            headers={"Authorization": f"Bearer {self.key}", "Content-Type": "application/json", "User-Agent": "pricilla-examples"},
        )
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    return json.load(response)
            except urllib.error.HTTPError as error:
                wait = float(error.headers.get("Retry-After") or 1)
                if error.code == 429 and attempt < 3 and wait <= 30:  # longer waits are the daily search limit
                    time.sleep(wait)
                    continue
                try:
                    problem = json.load(error)["error"]
                except (ValueError, KeyError):
                    problem = {"code": "unknown", "message": error.reason}
                raise PricillaError(error.code, problem["code"], problem["message"]) from None

    # Free
    def search(self, q, chain=None, state=None, limit=20):
        return self.request("GET", "/v1/search", {"q": q, "chain": chain, "state": state, "limit": limit})["results"]

    def catalogue(self):
        return self.request("GET", "/v1/catalogue")["items"]

    def add(self, keys):
        """Put products on your list. Prices and history only cover what's on it."""
        return self.request("POST", "/v1/catalogue", body={"items": list(keys)})

    def remove(self, keys):
        return self.request("DELETE", "/v1/catalogue", body={"items": list(keys)})

    def quote(self, **filters):
        return self.request("GET", "/v1/prices/quote", filters)

    def balance(self):
        return self.request("GET", "/v1/balance")

    # A$0.175 a page. A page is up to 100 products, each in every state on your list
    def prices(self, max_pages=1, **filters):
        """Prices for everything on your list. Asks for a free quote first, and stops if it's over max_pages."""
        quote = self.quote(**filters)
        if quote["pages"] > max_pages:
            sys.exit(f"This needs {quote['pages']} pages (A${quote['cost_micro_aud'] / 1e6:.3f}). Raise max_pages to allow it.")
        rows = []
        for page in range(1, quote["pages"] + 1):
            rows += self.request("GET", "/v1/prices", {**filters, "page": page})["rows"]
        return rows

    def history(self, product_key, max_pages=1, **dates):
        """One product's prices, oldest first. A page is up to 100 days. Use coles:*:329607 for every state. Send dates as {"from": "2026-01-01", "to": "2026-12-23"}."""
        rows, page = [], 1
        while True:
            answer = self.request("GET", "/v1/history", {"product_key": product_key, **dates, "page": page})
            rows += answer["rows"]
            if page >= min(answer["pages"], max_pages):
                return rows
            page += 1

    @contextmanager
    def listed(self, keys):
        """Put products on your list for a moment, then take off the ones that weren't there before."""
        new = sorted(set(keys) - set(self.catalogue()))
        unknown = self.add(new).get("unknown", []) if new else []
        if unknown:
            print("Not found:", ", ".join(unknown), file=sys.stderr)
        try:
            yield
        finally:
            if new:
                self.remove(new)


def label(row):
    """Brand, name and size, without repeating a part that's already in the name."""
    text = row["name"]
    if row["brand"] and row["brand"].lower() not in text.lower():
        text = f"{row['brand']} {text}"
    size = row["size_text"] or ""
    return text if size.replace(" ", "").lower() in text.replace(" ", "").lower() else f"{text} {size}"


def dollars(cents):
    return "-" if cents is None else f"${cents / 100:.2f}"
