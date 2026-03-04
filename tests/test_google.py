import re
from playwright.sync_api import expect

def test_google_search(page):
    page.goto("https://www.google.com/ncr")

    # Handle cookie popup (robust)
    try:
        page.get_by_role("button", name=re.compile("accept", re.IGNORECASE)).click(timeout=5000)
    except:
        print("No popup")

    # Use stable locator for search box
    search_box = page.locator("textarea[name='q']")
    search_box.fill("Playwright python")

    # Press Enter and wait for results
    search_box.press("Enter")
    page.wait_for_timeout(3000)

    # Wait until title updates
    expect(page).to_have_title(re.compile("playwright", re.IGNORECASE))
    page.wait_for_timeout(3000)



