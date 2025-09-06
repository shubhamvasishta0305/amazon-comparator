import requests
from bs4 import BeautifulSoup
import random
import time

# List of user agents (helps bypass Amazon bot detection)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.5 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0 Safari/537.36",
]

def get_amazon_product(url):
    headers = {"User-Agent": random.choice(USER_AGENTS)}
    
    # Make the request
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Failed to fetch page, status code: {response.status_code}")
        return None

    soup = BeautifulSoup(response.content, "html.parser")

    # Product title
    title = soup.find("span", {"id": "productTitle"})
    title = title.get_text(strip=True) if title else "Not found"

    # Price
    price = soup.find("span", {"class": "a-price-whole"})
    price = price.get_text(strip=True) if price else "Not found"

    # Product description
    desc = soup.find("div", {"id": "productDescription"})
    if desc:
        description = desc.get_text(strip=True)
    else:
        # Sometimes description is in bullet points
        bullets = soup.select("ul.a-unordered-list li span.a-list-item")
        description = " | ".join([b.get_text(strip=True) for b in bullets]) if bullets else "Not found"

    # Rating
    rating = soup.find("span", {"data-asin"})
    rating = rating.get_text(strip=True) if rating else "Not found"

    return {
        "title": title,
        "price": price,
        "description": description,
        "rating": rating
    }

# Example usage
url = "https://www.amazon.com.be/-/en/TAILOR-Leather-Treggings-Ladies-16427/dp/B0DSQV8Q8J"
product_data = get_amazon_product(url)

print(product_data)
import csv
import os

# Data row to save
data = {
    "Title": title,
    "Price": price,
    "Rating": rating,
    "Description": desc,
    "Product Details": product_details
}

# Save to CSV
file_exists = os.path.isfile("amazon_products.csv")
with open("amazon_products.csv", mode="a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data.keys())
    if not file_exists:
        writer.writeheader()  # Write headers only once
    writer.writerow(data)

print("\n✅ Data saved to amazon_products.csv")

