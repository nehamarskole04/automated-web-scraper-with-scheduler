import logging
logging.basicConfig(
    filename="scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
import requests
from bs4 import BeautifulSoup
import csv
import sqlite3
import os
import time


def scrape_books():

    print("Scraping Started...")
    logging.info("Scraping Started")

    all_books = []

    for page in range(1, 51):

        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

        print("Fetching Page:", page)

        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        all_books.extend(books)

    print("Total Books Found:", len(all_books))
    logging.info("Total Books Found: %d", len(all_books))

    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price TEXT
    )
    """)

    cursor.execute("DELETE FROM books")

    with open("books.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["Book Name", "Price"])

        for book in all_books:

            name = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).get_text(strip=True)

            price = price.replace("Â£", "£").replace("Ã‚£", "£")

            writer.writerow([name, price])

            cursor.execute(
                "INSERT INTO books (name, price) VALUES (?, ?)",
                (name, price)
            )

    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM books")
    total = cursor.fetchone()

    print("Total Books in Database:", total[0])
    print("CSV File Location:", os.path.abspath("books.csv"))
    print("Data saved successfully!")
    logging.info("Data saved successfully!")

    conn.close()


while True:
    try:
        scrape_books()
    except requests.RequestException as error:
        print("Website Error:", error)
        logging.error("Website Error: %s", error)

    print("Next scraping will start after 1 minute...")
    time.sleep(60)
