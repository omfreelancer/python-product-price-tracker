import csv
from pathlib import Path


def load_products_from_csv(file_path: str) -> list:
    products = []
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Products file not found: {file_path}")

    with path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        required_headers = {"name", "url", "target_price"}
        headers = set(reader.fieldnames or [])
        missing = required_headers - headers

        if missing:
            raise ValueError(
                f"CSV headers are wrong/missing: {missing}. "
                f"Found headers: {reader.fieldnames}. "
                f"Expected: name,url,target_price"
            )

        for i, row in enumerate(reader, start=2):

            name = (row.get("name") or "").strip()
            url = (row.get("url") or "").strip()
            target_raw = (row.get("target_price") or "").strip()

            if not name or not url or not target_raw:
                raise ValueError(
                    f"CSV row {i} is incomplete. "
                    f"Got: name={row.get('name')}, url={row.get('url')}, target_price={row.get('target_price')}"
                )
            
            try:
                target_price = float(target_raw)
            except ValueError:
                raise ValueError(
                    f"CSV row {i} has invalid target_price: {target_raw!r}. Must be a number."
                )
            
            products.append(
                {"name": name, "url": url, "target_price": target_price}
            )

    return products

def append_price_history(
    file_path: str,
    checked_at: str,
    name: str,
    price: float,
    url: str,
) -> None:
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)  # ensure data/ exists

    file_exists = path.exists()

    with path.open(mode="a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["checked_at", "name", "price", "url"]
        )

        # If file is new/empty, write header once
        if not file_exists or path.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(
            {
                "checked_at": checked_at,
                "name": name,
                "price": price,
                "url": url,
            }
        )