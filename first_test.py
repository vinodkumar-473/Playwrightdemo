from playwright.sync_api import sync_playwright

with sync_playwright() as p:
        # Launch browser
    browser = p.chromium.launch(headless=False)

        # Create new page
    page = browser.new_page()

        # Open Google
    page.goto("https://www.google.com")

        # Get and print title
    title = page.title()
    print("Page Title:", title)
    

        # Close browser
    browser.close()
