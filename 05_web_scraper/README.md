# Web Scraper

Fetches article headlines from any public RSS feed and exports them to JSON or CSV.

## Features

- Parses RSS/XML feeds using the standard library (`xml.etree`)
- Exports to JSON, CSV, or prints to terminal
- Configurable source URL, item limit, and output path

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Print headlines to terminal (default: BBC News RSS)
python scraper.py

# Use a custom feed and save as JSON
python scraper.py --url https://feeds.bbci.co.uk/news/technology/rss.xml --format json

# Save as CSV with a custom filename
python scraper.py --format csv --output headlines.csv --limit 15
```
