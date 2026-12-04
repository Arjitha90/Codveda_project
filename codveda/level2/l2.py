
import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin


def scrape_website():

    base_url = "https://quotes.toscrape.com/"
    current_url = base_url

    all_quotes = []

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    print("Starting Web Scraper...")

    while current_url:

        try:
            print("\nScraping:", current_url)

            # Send HTTP GET request
            response = requests.get(
                current_url,
                headers=headers,
                timeout=15
            )

            # Check whether request was successful
            response.raise_for_status()

            # Parse HTML content
            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Find all quote containers
            quotes = soup.find_all(
                "div",
                class_="quote"
            )

            for quote in quotes:

                # Extract quote text
                text = quote.find(
                    "span",
                    class_="text"
                ).get_text(strip=True)

                # Extract author
                author = quote.find(
                    "small",
                    class_="author"
                ).get_text(strip=True)

                # Extract tags
                tags = [
                    tag.get_text(strip=True)
                    for tag in quote.find_all(
                        "a",
                        class_="tag"
                    )
                ]

                # Store extracted information
                all_quotes.append({
                    "Quote": text,
                    "Author": author,
                    "Tags": ", ".join(tags)
                })

            # Find next page link
            next_button = soup.find(
                "li",
                class_="next"
            )

            if next_button:
                next_link = next_button.find("a")["href"]
                current_url = urljoin(
                    current_url,
                    next_link
                )
            else:
                current_url = None

            # Be respectful to the website
            time.sleep(1)

        except requests.exceptions.RequestException as error:
            print("Network error:", error)
            break

        except (AttributeError, KeyError) as error:
            print("HTML parsing error:", error)
            break

    # Save extracted information to CSV
    if all_quotes:

        with open(
            "scraped_quotes.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["Quote", "Author", "Tags"]
            )

            writer.writeheader()
            writer.writerows(all_quotes)

        print("\nScraping completed!")
        print("Total quotes extracted:", len(all_quotes))
        print("Saved to scraped_quotes.csv")

    else:
        print("No data was extracted.")


if __name__ == "__main__":
    scrape_website()
