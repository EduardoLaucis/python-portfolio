"""
Web Scraper — scrapes article headlines from a public news RSS feed
and exports results to JSON or CSV.

Usage:
    python scraper.py
    python scraper.py --url https://feeds.bbci.co.uk/news/rss.xml --format csv
    python scraper.py --limit 10 --output results.json
"""

import argparse
import csv
import json
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    raise SystemExit("Install requests: pip install requests")


DEFAULT_FEED = "https://feeds.bbci.co.uk/news/rss.xml"


def fetch_rss(url: str, timeout: int = 10) -> list[dict]:
    response = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()

    root = ET.fromstring(response.content)
    channel = root.find("channel")
    if channel is None:
        raise ValueError("No <channel> element found in RSS feed.")

    items = []
    for item in channel.findall("item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        pub_date = item.findtext("pubDate", "").strip()
        description = item.findtext("description", "").strip()

        items.append({
            "title": title,
            "link": link,
            "published": pub_date,
            "description": description,
        })

    return items


def save_json(data: list[dict], output: str):
    with open(output, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"[✓] Saved {len(data)} items to {output}")


def save_csv(data: list[dict], output: str):
    if not data:
        print("[!] No data to save.")
        return
    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"[✓] Saved {len(data)} items to {output}")


def display(items: list[dict]):
    print(f"\nFetched {len(items)} articles:\n")
    for i, item in enumerate(items, 1):
        print(f"{i:>3}. {item['title']}")
        print(f"       {item['link']}\n")


def main():
    parser = argparse.ArgumentParser(description="Scrape RSS headlines and export them.")
    parser.add_argument("--url", default=DEFAULT_FEED, help="RSS feed URL")
    parser.add_argument("--limit", type=int, default=20, help="Max items to fetch (default: 20)")
    parser.add_argument(
        "--format", choices=["json", "csv", "print"], default="print",
        help="Output format (default: print)",
    )
    parser.add_argument("--output", help="Output file path (auto-named if not set)")
    args = parser.parse_args()

    print(f"[*] Fetching: {args.url}")
    items = fetch_rss(args.url)[:args.limit]

    if args.format == "print":
        display(items)
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = args.output or f"results_{timestamp}.{args.format}"
        if args.format == "json":
            save_json(items, output)
        else:
            save_csv(items, output)


if __name__ == "__main__":
    main()
