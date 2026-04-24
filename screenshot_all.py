from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    for name, url in [('home', '/'), ('research_top', '/research/')]:
        page.goto(f'http://localhost:63216{url}')
        page.wait_for_load_state('networkidle')
        page.screenshot(path=f'C:/Users/mbauer/Documents/website-hugoblox/review_{name}.png', full_page=(name == 'home'))

    browser.close()
