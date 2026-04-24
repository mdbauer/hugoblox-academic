from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    for url, name in [('http://localhost:63216/', 'Homepage'), ('http://localhost:63216/research/', 'Research'), ('http://localhost:63216/other-writing/', 'Other Writing'), ('http://localhost:63216/teaching/', 'Teaching')]:
        page.goto(url)
        page.wait_for_load_state('networkidle')

        print(f"\n{'='*60}")
        print(f"  {name} ({url})")
        print(f"{'='*60}")

        results = page.evaluate("""() => {
            const items = [];
            const seen = new Set();
            const els = document.querySelectorAll('h1, h2, h3, h4, p, li, a, span, div');
            for (const el of els) {
                const text = el.textContent.trim().substring(0, 50);
                if (!text || text.length < 3) continue;
                const cs = window.getComputedStyle(el);
                const tag = el.tagName;
                const fontSize = cs.fontSize;
                const fontWeight = cs.fontWeight;
                const fontFamily = cs.fontFamily.split(',')[0].replace(/['"]/g, '');
                const lineHeight = cs.lineHeight;
                const key = tag + '|' + fontSize + '|' + fontWeight + '|' + text.substring(0, 20);
                if (seen.has(key)) continue;
                seen.add(key);
                // Only include visible, meaningful elements
                const rect = el.getBoundingClientRect();
                if (rect.height === 0 || rect.width === 0) continue;
                // Skip nav/footer
                if (el.closest('nav') || el.closest('footer') || el.closest('[x-data]')) continue;
                items.push({tag, fontSize, fontWeight, fontFamily, lineHeight, text: text.substring(0, 60)});
            }
            return items;
        }""")

        # Group by tag
        from collections import defaultdict
        by_tag = defaultdict(list)
        for r in results:
            by_tag[r['tag']].append(r)

        for tag in ['H1', 'H2', 'H3', 'H4', 'DIV', 'P', 'LI', 'A', 'SPAN']:
            entries = by_tag.get(tag, [])
            if not entries:
                continue
            # Deduplicate by font properties
            seen_props = set()
            unique = []
            for e in entries:
                props = (e['fontSize'], e['fontWeight'], e['fontFamily'])
                if props not in seen_props:
                    seen_props.add(props)
                    unique.append(e)
            for e in unique:
                print(f"  {e['tag']:5} {e['fontSize']:6} w={e['fontWeight']:4} {e['fontFamily']:15} lh={e['lineHeight']:6}  \"{e['text'][:45]}\"")

    browser.close()
