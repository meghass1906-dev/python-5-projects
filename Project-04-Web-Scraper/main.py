"""Scrape headlines or quotes from a user-supplied public webpage."""
from datetime import datetime, timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "StudentLearningScraper/1.0 (educational project)"}

def scrape():
    url = input("Public webpage URL: ").strip()
    if not url.startswith(("http://", "https://")):
        print("Please enter a valid http(s) URL."); return
    mode = input("Extract (1) headlines or (2) quotes/text? ").strip()
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"Request failed: {exc}"); return
    soup = BeautifulSoup(response.text, "html.parser")
    if mode == "1":
        items = [tag.get_text(" ", strip=True) for tag in soup.find_all(["h1", "h2", "h3"])]
        label = "Headlines"
    elif mode == "2":
        items = [tag.get_text(" ", strip=True) for tag in soup.select("blockquote, q")]
        if not items:
            items = [p.get_text(" ", strip=True) for p in soup.find_all("p") if p.get_text(strip=True)]
        label = "Quotes and text"
    else:
        print("Choose 1 or 2."); return
    items = [item for item in items if item]
    if not items:
        print("No matching content found."); return
    output = Path(__file__).with_name("scraped_results.txt")
    with output.open("w", encoding="utf-8") as f:
        f.write(f"{label} from {url}\nFetched {datetime.now(timezone.utc).isoformat()}\n\n")
        f.write("\n".join(f"{i}. {item}" for i, item in enumerate(items, 1)))
    print(f"Saved {len(items)} item(s) to {output.name}")
    for item in items[:10]: print("-", item)

if __name__ == "__main__":
    scrape()
