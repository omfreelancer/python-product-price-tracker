from datetime import datetime
import requests

from storage import load_products_from_csv, append_price_history
from scraper import get_html, extract_price


def main():
    products = load_products_from_csv("data/products.csv")

    for product in products:
        print(f"\nChecking: {product['name']}")

        try:
            html = get_html(product["url"])
            price = extract_price(html)

            checked_at = datetime.now().isoformat(timespec="seconds")

            append_price_history(
                file_path="data/price_history.csv",
                checked_at=checked_at,
                name=product["name"],
                price=price,
                url=product["url"],
            )

            print("✅ Saved snapshot:", price)

        except (requests.exceptions.RequestException, ValueError) as e:
            print("❌ Failed:", e)
            continue


if __name__ == "__main__":
    main()