# 🏷️ Product Price Tracker (CSV + Email)

A freelance-style Python tool that tracks product prices over time, saves history to CSV, and emails you when a price drops (or hits a target price).

## ✅ MVP Features

- Read a list of products from a CSV file (name, URL, target_price)
- Visit each product page and extract:
  - current price
  - (optional) product title
- Append each check to a history CSV:
  - date, name, price, url
- If price <= target_price, send an email alert

## 📂 Project Structure

- main.py — entry point
- tracker.py — main tracking loop
- scraper.py — fetch page + extract price
- storage.py — read/write CSV files
- notifier.py — email alerts
- config.py — settings (email config, headers, etc.)
- data/products.csv — products list
- data/price_history.csv — price history (created by code)

## ▶️ Run

python main.py