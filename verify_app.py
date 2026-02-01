from playwright.sync_api import sync_playwright
import time

def verify_management(page):
    # Login
    print("Navigating to login...")
    page.goto("http://localhost:5173/login")

    print("Waiting for loader to disappear...")
    try:
        page.wait_for_selector("#initial-loader", state="detached", timeout=5000)
    except:
        print("Loader didn't disappear or wasn't found. Evaluating manually...")
        page.evaluate("document.getElementById('initial-loader')?.remove()")

    print("Filling credentials...")
    page.get_by_label("Username").fill("admin")
    page.get_by_label("Password").fill("admin123")

    print("Clicking Sign In...")
    page.get_by_role("button", name="SIGN IN").click()

    # Wait for navigation to dashboard
    print("Waiting for dashboard...")
    page.wait_for_url("**/dashboard", timeout=10000)

    # Navigate to Management
    print("Navigating to Management...")
    # There are two drawers (mobile/desktop), so two Management buttons. Click the visible one.
    # We can try selecting the one in the permanent drawer or just the first visible one.
    management_btn = page.get_by_role("button", name="Management").first
    management_btn.click()

    print("Waiting for management page...")
    page.wait_for_url("**/management", timeout=10000)

    # Check if Admission & Fees header is visible
    print("Checking for header...")
    page.wait_for_selector("text=Admission & Fees", timeout=10000)

    # Take screenshot
    print("Taking screenshot...")
    page.screenshot(path="verification_management.png")
    print("Done.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_management(page)
        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="verification_error.png")
        finally:
            browser.close()
