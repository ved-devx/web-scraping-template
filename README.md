# Web Scraping Template (Playwright + BeautifulSoup)

A reusable web scraping template that demonstrates a clean **Fetch → Parse workflow** using Playwright and BeautifulSoup.

This project shows how to scrape dynamic websites and extract structured data in a scalable way.

---

## 🚀 Features

- Dynamic scraping using Playwright (Chromium)
- Handles JavaScript-rendered content
- Scroll automation to load full page data
- Clean separation:
  - Fetching (browser automation)
  - Parsing (data extraction)
- Flexible selectors with fallbacks
- Structured output generation

---

## 🧠 Architecture Overview

This project follows a **2-step scraping approach**:

### 1. Fetch Phase (`fetch.py`)
- Launches browser using Playwright
- Sets custom user-agent
- Loads the target webpage
- Scrolls to load dynamic content
- Saves full HTML locally

---

### 2. Parse Phase (`parse.py`)
- Loads saved HTML file
- Uses BeautifulSoup to parse data
- Extracts:
  - Product Name
  - Price
  - Discount
  - Rating
- Uses fallback selectors for robustness
- Outputs clean structured text

---

## 🔄 Workflow
-Website → Playwright (Fetch) → HTML File → BeautifulSoup (Parse) → Structured Output

---

## 📁 Output

- Extracted data saved in `output.txt`
- Includes:
  - Laptop details
  - Price
  - Discount
  - Rating
  - Total count

---

## ⚙️ Technologies Used

- Python 🐍
- Playwright
- BeautifulSoup (bs4)

---

## 💡 Why This Project Matters

This is not just a scraper — it's a **reusable scraping template**.

It can be adapted for:
- E-commerce scraping
- Data collection
- Market research
- Automation pipelines

---

## ⚠️ Note

Websites frequently change their HTML structure.  
Selectors may need updates if scraping stops working.

---

## 👨‍💻 Developer

Ved Vatsal  
Python Developer | Automation & Web Scraping Specialist
