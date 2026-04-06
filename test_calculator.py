from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    filepath = os.path.abspath("LivingCalculator.html")
    page.goto(f"file://{filepath}")

    # Wait for the main calculator component to render
    page.wait_for_selector(".calculator-body", timeout=10000)

    # Verify core UI elements exist
    assert page.locator(".cyberpunk-display").is_visible(), "Display is not visible"

    # Simple calculation test: 7 * 8 = 56
    page.locator("button:has-text('AC')").click()
    page.locator("button:has-text('7')").click()
    page.locator("button:has(svg line[x1='6'][y1='6'])").click() # Multiply icon path
    page.locator("button:has-text('8')").click()
    page.locator("button:has-text('=')").click()

    # Verify display content
    display_text = page.locator(".cyberpunk-display .text-5xl").inner_text()
    assert display_text == "56", f"Expected 56, got {display_text}"

    print("All tests passed! UI rendered and basic calculation successful.")
    browser.close()
