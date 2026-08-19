import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://books.toscrape.com/"

response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

books = []

for book in soup.select("article.product_pod"):

    title = book.select_one("h3 a")["title"]

    price = book.select_one(
        ".price_color"
    ).text.strip()

    availability = book.select_one(
        ".availability"
    ).text.strip()

    rating_class = book.select_one(
        ".star-rating"
    ).get("class", [])

    rating = (
        rating_class[1]
        if len(rating_class) > 1
        else "N/A"
    )

    link = book.select_one("h3 a")["href"]

    books.append({
        "Title": title,
        "Price": price,
        "Availability": availability,
        "Rating": rating,
        "URL": link
    })

df = pd.DataFrame(books)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/books.csv",
    index=False,
    encoding="utf-8-sig"
)

print("===================================")
print("     WEB SCRAPING COMPLETED")
print("===================================")
print("Total books scraped:", len(df))
print("CSV file created: data/books.csv")
print()
print(df.head())