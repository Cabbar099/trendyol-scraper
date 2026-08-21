# Trendyol E-Commerce Web Scraper (Python & Selenium)

An automated Python tool designed to scrape iPhone product data directly from Trendyol (Turkey's largest e-commerce platform). It bypasses dynamic content loading, filters specific categories, and extracts clean dataset for market analysis.

## Features

- **Targeted Category Filtering:** Extracts official iPhone devices while filtering out accessories/cases.
- **Dynamic Content Handling:** Uses Selenium to handle infinite scrolling and lazy-loaded image/price elements.
- **Pagination Support:** Seamlessly navigates through paginated product pages (`&pi=`).
- **Data Clean-up & Export:** Cleans raw string prices into float values and exports structured data to `JSON`.

## Tech Stack

- **Python 3**
- **Selenium WebDriver** (Browser Automation)
- **BeautifulSoup4** (HTML Parsing)
- **JSON & Pandas** (Data Processing)

## How It Works

1. Launch Chrome via Selenium in anti-detection mode.
2. Navigate through filtered category URLs.
3. Scroll and extract titles, prices, and links.
4. Export clean dataset to `trendyol_real_iphones.json`.

---

_Created as part of my Python Automation & Web Scraping Portfolio._
