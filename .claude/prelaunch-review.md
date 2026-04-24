# Pre-launch Review Notes

Review conducted April 2026 based on survey of 18 peer sites in monetary economics / macro-finance.

## High priority

**1. Feature USMPD and CMR as cards on homepage.**
USMPD (data product) and CMR (research center) are currently mentioned as bullet points in the News block. Peer sites with comparable flagships lead visually with cards (Iacoviello, Pflueger, Maggiori, Nakamura). Create `content/project/usmpd/` and `content/project/cmr/`, use a `featured` widget between About and News.

**2. Add a Discussions page.**
Reverse-chronological list of papers discussed at conferences/seminars, with slide links. Rising convention among peers (Cieslak, Begenau, Miranda-Agrippino, Chodorow-Reich). Could use hugo-blox `talks/` content type or a simple markdown landing page.

**3. Add a Data & Code hub page.**
Umbrella page listing USMPD, replication packages, and code. Peers like Bundick, Chodorow-Reich, Pflueger have similar pages. Could be a standalone `content/data.md` landing page.

## Medium priority

**4. Further slim the News block.**
Already converted from long paragraphs to concise bullet points. Could still consider trimming to 2-3 items or converting to a dated log format. Priority drops if items 1-3 land.

**5. Make the Fed disclaimer site-wide.**
Currently only on the homepage. Should render on all pages. Best approach: move to `footer.text` in `config/_default/params.yaml`.

## Optional

- **Research statement PDF** — useful for hiring/tenure committees, uncommon otherwise.
- **Press page** — aggregates media coverage; most peers don't have one.
- **Bluesky icon** — add to social links if maintaining that account.

## Confirmed correct (do not change)

- Nav: Home, Research, Other Writing, Teaching, CV
- "Other Writing" as separate menu item
- Research page three-section structure (Work in Progress / Working Papers / Publications)
- Teaching page with syllabi links
- Social-icon sidebar (email, X, GitHub, LinkedIn, Scholar)
- Title hierarchy (VP in sidebar, CMR Director in bio)
- External profile links (Fed Website, Google Scholar, RePEc, SSRN)
- Light/dark toggle and search in header

## Implementation notes

- `projects/` content type for USMPD/CMR cards
- `talks/` content type for Discussions
- `post/` content type available for dated news log
- Site has extensive `custom.css` overrides — theme updates may require re-checking
