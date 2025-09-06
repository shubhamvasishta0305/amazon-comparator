import requests
from bs4 import BeautifulSoup
import csv

# List of product URLs
urls = [
    "https://www.amazon.in/NIKE-Zoom-Pegasus-Black-White-Anthracite/dp/B0CT3ZD2PH?th=1&psc=1",
    "https://www.amazon.in/gp/aw/d/B0D1KND4R9?th=1"
]

# Headers to mimic a browser visit
headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.93 Safari/537.36"
}

# Function to scrape product data
def scrape_product(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    # Extracting product info
    title = soup.find("span", {"id": "productTitle"})
    title = title.get_text(strip=True) if title else "Not found"

    price = soup.find("span", {"class": "a-price-whole"})
    price = price.get_text(strip=True) if price else "Not found"

    rating = soup.find("span", {"class": "a-icon-alt"})
    rating = rating.get_text(strip=True) if rating else "Not found"

    description = soup.find("div", {"id": "feature-bullets"})
    description = description.get_text(strip=True) if description else "Not found"

    # Extract product details (check multiple sections)
    details = {}

    # First check "Technical Details" table
    tech_details = soup.find("table", {"id": "productDetails_techSpec_section_1"})
    if tech_details:
        rows = tech_details.find_all("tr")
        for row in rows:
            key = row.find("th").get_text(strip=True)
            value = row.find("td").get_text(strip=True)
            details[key] = value

    # Then check "Product Details" table
    product_details = soup.find("table", {"id": "productDetails_detailBullets_sections1"})
    if product_details:
        rows = product_details.find_all("tr")
        for row in rows:
            key = row.find("th").get_text(strip=True)
            value = row.find("td").get_text(strip=True)
            details[key] = value

    # Finally check "Detail Bullets" list
    bullet_details = soup.find("div", {"id": "detailBullets_feature_div"})
    if bullet_details:
        items = bullet_details.find_all("span", {"class": "a-text-bold"})
        for item in items:
            key = item.get_text(strip=True).replace(":", "")
            value = item.find_next("span").get_text(strip=True)
            details[key] = value

    return {
        "URL": url,
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Description": description,
        "Details": details if details else "Not found"
    }


# CSV file to store data
csv_file = "amazon_products.csv"

# Write headers once
with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["URL", "Title", "Price", "Rating", "Description", "Details"])

    # Scrape each URL and write to CSV
    for url in urls:
        product = scrape_product(url)  # ✅ Pass each URL to the function
        writer.writerow([
            product["URL"],
            product["Title"],
            product["Price"],
            product["Rating"],
            product["Description"],
            product["Details"]
        ])

print(f"✅ Data saved to {csv_file}")

