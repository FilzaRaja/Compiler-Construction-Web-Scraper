# Web Scraping — Compiler Construction Course Project

A collaborative academic project for the Compiler Construction course, submitted on 26 January 2025. The project demonstrates how web-page data extraction can be related to concepts such as pattern matching, parsing, and structured data transformation.

## Team
- Filza Raja
- Menal Shahid

## Project overview
The Python program retrieves an eBay product page and attempts to extract:
- Product ID from the product URL
- Product title from the page's first `h1` element
- Price using a regular expression
- Average rating using a regular expression
- Sold count using a regular expression
- Individual review text from matching HTML elements

The extracted fields are printed and appended to `products.json`.

## Compiler Construction connection
- **Pattern matching / lexical-analysis analogy:** regular expressions identify price, rating, sold-count, and product-ID patterns.
- **Parsing:** BeautifulSoup parses the HTML document into a structure that can be queried.
- **Structured transformation:** extracted page content is converted into a Python dictionary and serialized as JSON.

This is an educational analogy and a web-scraping application; it is not a compiler or a complete implementation of compiler phases.

## Technologies
- Python
- `requests`
- `beautifulsoup4` (BeautifulSoup)
- Python standard-library `re` and `json`

## Setup

```bash
python -m pip install -r requirements.txt
python src/web_scraper.py
```

When prompted, enter a product URL. If extraction succeeds, the program prints the result and appends it to `products.json` in the current working directory.

## Limitations
- The extraction rules depend on the target page's current HTML structure and text patterns; website changes may break them.
- The program makes a single HTTP request and does not implement pagination or batch processing.
- The current output file is newline-delimited JSON objects rather than one valid JSON array.
- The code does not include automated tests or verified coverage across multiple product pages.
- A successful HTTP response does not guarantee that the expected product details are present.

## Responsible use
Use the scraper only where permitted. Review the target website's terms, robots.txt guidance, and applicable laws; avoid excessive requests and do not collect personal or restricted data.

## Files
- `src/web_scraper.py` — project source code
- `docs/Project-Report-Redacted.pdf` — original course report with student registration numbers removed
