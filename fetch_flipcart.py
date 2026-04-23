from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_extra_http_headers({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"})
    page.goto("https://www.flipkart.com/search?q=gaming%20laptops&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off", wait_until="domcontentloaded", timeout=60000)
    
    # Scroll to load all content
    for _ in range(5):  # Scroll 5 times
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(3000)  # Wait 3 seconds
    
    html_content = page.content()
    
    with open(f"flipkart.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    browser.close()
    