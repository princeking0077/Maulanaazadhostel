from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Login
        print("Navigating to login...")
        page.goto("http://localhost:5173/#/login")

        # Wait for inputs
        page.wait_for_selector('input[type="text"]', timeout=10000)

        print("Logging in...")
        page.fill('input[type="text"]', "admin")
        page.fill('input[type="password"]', "admin123")
        page.click('button[type="submit"]')

        # Wait for dashboard
        print("Waiting for dashboard...")
        page.wait_for_url("**/dashboard", timeout=10000)
        page.wait_for_selector('h1', state='visible')

        # Verify Dashboard
        print("Verifying Dashboard...")
        dashboard_title = page.locator('h1').inner_text()
        print(f"Dashboard Title: {dashboard_title}")

        # Navigate to Management
        print("Navigating to Management...")
        # Use a more specific selector for the sidebar link if possible, or just text
        page.click('div[role="button"] >> text=Management')

        # Wait for Unified Page
        print("Waiting for Management page...")
        page.wait_for_url("**/management", timeout=10000)

        # Check for tabs
        print("Verifying Tabs...")
        page.wait_for_selector('button:has-text("ADMISSION")', state='visible')
        page.wait_for_selector('button:has-text("FEE COLLECTION")', state='visible')

        # Take screenshot
        print("Taking screenshot...")
        page.screenshot(path="verification/management_page.png")
        print("Success!")

    except Exception as e:
        print(f"Error: {e}")
        page.screenshot(path="verification/error.png")
    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
