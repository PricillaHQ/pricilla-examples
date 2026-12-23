"""Is this Coles special real? No key needed, up to 10 checks an hour.

    python check_special.py "tim tam" VIC
"""
import sys
import urllib.error
import urllib.parse
import urllib.request

product = sys.argv[1] if len(sys.argv) > 1 else "tim tam"
state = sys.argv[2] if len(sys.argv) > 2 else "VIC"

url = "https://pricilla.dev/check?" + urllib.parse.urlencode({"q": product, "state": state})
try:
    # Python's default User-Agent gets blocked, so send your own.
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pricilla-examples"}), timeout=30) as response:
        print(response.read().decode())
except urllib.error.HTTPError as error:
    sys.exit(error.read().decode() or f"HTTP {error.code}")
