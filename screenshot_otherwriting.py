from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto('http://localhost:63216/other-writing/')
    page.wait_for_load_state('networkidle')
    page.screenshot(path='C:/Users/mbauer/Documents/website-hugoblox/otherwriting_screenshot.png', full_page=True)
    browser.close()
