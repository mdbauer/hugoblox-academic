from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto('http://localhost:63216/')
    page.wait_for_load_state('networkidle')

    bio = page.query_selector('#section-resume-biography-3')
    children = bio.evaluate("""el => {
        const result = [];
        function walk(node, depth) {
            if (node.nodeType === 1 && depth < 3) {
                const cs = window.getComputedStyle(node);
                const rect = node.getBoundingClientRect();
                result.push({
                    tag: node.tagName,
                    class: node.className.substring(0, 80),
                    paddingBottom: cs.paddingBottom,
                    marginBottom: cs.marginBottom,
                    gapY: cs.rowGap || cs.gap,
                    bottom: Math.round(rect.bottom),
                    height: Math.round(rect.height)
                });
                for (const child of node.children) walk(child, depth + 1);
            }
        }
        walk(el, 0);
        return result;
    }""")
    for c in children:
        print(f"{c['tag']:10} h={c['height']:4} bot={c['bottom']:4} pB={c['paddingBottom']:6} mB={c['marginBottom']:6} gap={c['gapY']:6} class={c['class'][:60]}")

    browser.close()
