from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto('http://localhost:63216/')
    page.wait_for_load_state('networkidle')

    sections = page.query_selector_all('.hbb-section')
    for i, s in enumerate(sections):
        box = s.bounding_box()
        computed = s.evaluate("""el => {
            const cs = window.getComputedStyle(el);
            return {
                paddingTop: cs.paddingTop,
                paddingBottom: cs.paddingBottom,
                marginTop: cs.marginTop,
                marginBottom: cs.marginBottom,
                id: el.id,
                classes: el.className
            }
        }""")
        print(f"Section {i}: id={computed['id']}")
        print(f"  padding: {computed['paddingTop']} / {computed['paddingBottom']}")
        print(f"  margin: {computed['marginTop']} / {computed['marginBottom']}")
        print(f"  box: y={box['y']:.0f} h={box['height']:.0f}")
        print()

    browser.close()
