from flask import Flask, render_template, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.93 Safari/537.36"
}

def scrape_product(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    title = soup.find("span", {"id": "productTitle"})
    title = title.get_text(strip=True) if title else "Not found"

    price = soup.find("span", {"class": "a-price-whole"})
    price = price.get_text(strip=True) if price else "Not found"

    rating = soup.find("span", {"class": "a-icon-alt"})
    rating = rating.get_text(strip=True) if rating else "Not found"

    description = soup.find("div", {"id": "feature-bullets"})
    description = description.get_text(strip=True) if description else "Not found"

    # Product details
    details = {}
    tech_details = soup.find("table", {"id": "productDetails_techSpec_section_1"})
    if tech_details:
        for row in tech_details.find_all("tr"):
            key = row.find("th").get_text(strip=True)
            value = row.find("td").get_text(strip=True)
            details[key] = value

    product_details = soup.find("table", {"id": "productDetails_detailBullets_sections1"})
    if product_details:
        for row in product_details.find_all("tr"):
            key = row.find("th").get_text(strip=True)
            value = row.find("td").get_text(strip=True)
            details[key] = value

    bullet_details = soup.find("div", {"id": "detailBullets_feature_div"})
    if bullet_details:
        items = bullet_details.find_all("span", {"class": "a-text-bold"})
        for item in items:
            key = item.get_text(strip=True).replace(":", "")
            value = item.find_next("span").get_text(strip=True)
            details[key] = value

    # Product image
    img = soup.find("img", {"id": "landingImage"})
    image_url = img["src"] if img else ""

    return {
        "URL": url,
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Description": description,
        "Details": details,
        "Image": image_url
    }

@app.route("/", methods=["GET", "POST"])
def index():
    product1, product2 = None, None
    if request.method == "POST":
        url1 = request.form.get("url1")
        url2 = request.form.get("url2")
        if url1:
            product1 = scrape_product(url1)
        if url2:
            product2 = scrape_product(url2)
    return render_template("index.html", product1=product1, product2=product2)

if __name__ == "__main__":
    app.run(debug=True)

