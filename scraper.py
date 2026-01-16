from bs4 import BeautifulSoup
import requests
import re


def get_html(url: str) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def extract_price(html: str) -> float:
    soup = BeautifulSoup(html, "html.parser")

    price_tag = soup.select_one("p.price_color")
    if price_tag is None:
        raise ValueError("Price element not found: p.price_color")

    raw = price_tag.get_text(strip=True)  
    cleaned = re.sub(r"[^0-9.]", "", raw)

    if not cleaned:
        raise ValueError(f"Price text invalid after cleaning: {raw!r}")

    return float(cleaned)