from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    # Check Research page heading spacing
    page.goto('http://localhost:63216/research/')
    page.wait_for_load_state('networkidle')

    pubs_heading = page.locator('text=Publications').first
    box = pubs_heading.evaluate("""el => {
        const cs = window.getComputedStyle(el);
        return {
            marginBottom: cs.marginBottom,
            paddingBottom: cs.paddingBottom,
            tag: el.tagName,
            class: el.className
        }
    }""")
    print(f"Research 'Publications' heading: {box}")

    # Check Homepage headings
    page.goto('http://localhost:63216/')
    page.wait_for_load_state('networkidle')

    for title in ['About', 'News']:
        heading = page.locator(f'text={title}').first
        info = heading.evaluate("""el => {
            const cs = window.getComputedStyle(el);
            return {
                marginBottom: cs.marginBottom,
                paddingBottom: cs.paddingBottom,
                tag: el.tagName,
                class: el.className,
                parentClass: el.parentElement.className.substring(0, 80)
            }
        }""")
        print(f"Homepage '{title}' heading: {info}")

    browser.close()
