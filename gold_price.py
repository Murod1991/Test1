import requests
from datetime import datetime

URL = "https://api.gold-api.com/price/XAU"

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    price = data.get("price")
    symbol = data.get("symbol", "XAU")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"[{now}] {symbol}/USD narxi: ${price}")
except Exception as e:
    print(f"Xato yuz berdi: {e}")

