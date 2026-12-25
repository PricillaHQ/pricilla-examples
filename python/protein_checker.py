"""Is the protein version healthier than the regular one? No key needed.

    python protein_checker.py "oats"
    python protein_checker.py "https://www.coles.com.au/product/..."
    python protein_checker.py            # every comparison, as one table

The answer is Markdown, so you can also hand it straight to an AI model.
"""
import sys
import urllib.error
import urllib.parse
import urllib.request

product = " ".join(sys.argv[1:])

url = "https://pricilla.dev/protein-checker.md"
if product:
    url += "?" + urllib.parse.urlencode({"q": product})
try:
    # Python's default User-Agent gets blocked, so send your own.
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pricilla-examples"}), timeout=30) as response:
        print(response.read().decode())
except urllib.error.HTTPError as error:
    sys.exit(error.read().decode() or f"HTTP {error.code}")
