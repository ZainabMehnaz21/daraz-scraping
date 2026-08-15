# Daraz Product Scraper

Playwright-based Daraz Pakistan smartphone scraper with cleaning and Excel-export utilities.

## Features

- Crawls Daraz smartphone listing pages.
- Extracts product names, prices, ratings, review counts, URLs, images, sellers, and availability fields when present.
- Cleans raw product records and converts results to Excel.
- Keeps generated data outside version control.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Usage

Run from the project root:

```powershell
python spiders/daraz_smartphones.py
python spiders/clean_smartphones.py
python spiders/con_excel.py
```

## Responsible use

This project is for educational purposes. Review Daraz's Terms of Service, robots.txt, and applicable laws before running it. Use conservative request rates and do not collect personal or restricted data.

Generated JSON, CSV, Excel, HTML, logs, caches, virtual environments, and browser profiles are ignored by Git.
