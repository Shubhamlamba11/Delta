from playwright.sync_api import sync_playwright

def verify_simon_game():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Open the HTML file
        # Using %20 for space in "Simon Says"
        page.goto("file:///app/JS/Simon%20Says/index.html")

        # Verify title
        print(f"Title: {page.title()}")
        assert "Simon Says Game" in page.title()

        # Verify buttons are present and have aria-labels

        # Check Red Button
        red_btn = page.get_by_role("button", name="Red")
        assert red_btn.is_visible()
        print("Red button found and visible")

        # Check Yellow Button
        yellow_btn = page.get_by_role("button", name="Yellow")
        assert yellow_btn.is_visible()
        print("Yellow button found and visible")

        # Check Green Button
        green_btn = page.get_by_role("button", name="Green")
        assert green_btn.is_visible()
        print("Green button found and visible")

        # Check Purple Button
        purple_btn = page.get_by_role("button", name="Purple")
        assert purple_btn.is_visible()
        print("Purple button found and visible")

        # Take a screenshot of the initial state
        page.screenshot(path="verification/simon_initial.png")
        print("Initial screenshot taken")

        # Test Focus State
        # Focus on the red button
        red_btn.focus()
        page.wait_for_timeout(500) # Wait for styles to apply
        page.screenshot(path="verification/simon_focus_red.png")
        print("Focus screenshot taken")

        browser.close()

if __name__ == "__main__":
    verify_simon_game()
