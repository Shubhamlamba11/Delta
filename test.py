from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    filepath = os.path.abspath("test.html")
    page.goto(f"file://{filepath}")
    page.wait_for_selector("#root div")
    print(page.inner_html("#root"))
    browser.close()
