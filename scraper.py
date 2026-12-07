import requests
from bs4 import BeautifulSoup
import json
import time
from collections import Counter

BASE_URL = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0 Student Web Scraper"
}


def scrape_quotes():

    all_quotes = []
    url = BASE_URL + "/"

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            quote_boxes = soup.select("div.quote")

            for box in quote_boxes:

                text = box.select_one("span.text")
                author = box.select_one("small.author")

                tags = box.select("a.tag")

                if text and author:

                    quote_data = {
                        "text": text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in tags
                        ]
                    }

                    all_quotes.append(quote_data)

            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
                time.sleep(1)
            else:
                url = None

        except requests.RequestException as error:
            print("Error:", error)
            break

    return all_quotes


def save_data(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for quote in quotes:

            file.write("Quote: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 50 + "\n")


def show_summary(quotes):

    print("\n===== SCRAPING SUMMARY =====")

    print("Total Quotes:", len(quotes))

    if quotes:

        authors = Counter(
            quote["author"] for quote in quotes
        )

        tags = Counter(
            tag
            for quote in quotes
            for tag in quote["tags"]
        )

        print("Most Quoted Author:", authors.most_common(1)[0][0])
        print("Most Common Tag:", tags.most_common(1)[0][0])


if __name__ == "__main__":

    print("Starting Web Scraper...")

    data = scrape_quotes()

    save_data(data)

    show_summary(data)

    print("\nQuotes saved successfully!")