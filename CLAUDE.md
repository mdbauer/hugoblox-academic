# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

Personal academic website for Michael D. Bauer (michaeldbauer.com), built with Hugo and the HugoBlox Academic CV template. Uses Tailwind CSS v4 and deploys to Netlify. Migrated from Hugo Wowchemy Academic — the old site lives in `~/Documents/website-wowchemy` for reference.

## Build & Dev Commands

```bash
pnpm dev              # Local dev server (hugo server --disableFastRender)
pnpm build            # Production build: hugo --minify + pagefind indexing
hugo server           # Bare Hugo dev server
```

Required tools: Hugo v0.156.0 (extended), pnpm, Go 1.19+ (for Hugo modules). Hugo modules are defined in `go.mod` — run `hugo mod get -u` to update them.

## Architecture

### Hugo Modules (go.mod)

The site pulls its theme from three HugoBlox kit modules:
- `github.com/HugoBlox/kit/modules/blox` — core blocks/layouts
- `github.com/HugoBlox/kit/modules/slides` — reveal.js slides support
- `github.com/HugoBlox/kit/modules/integrations/netlify` — Netlify headers/redirects

### Configuration

All Hugo config lives in `config/_default/`:
- `hugo.yaml` — core Hugo settings, base URL, build options, taxonomies
- `params.yaml` — HugoBlox-specific config (identity, theme, header, footer, SEO, analytics) under the `hugoblox:` key using schema v2
- `menus.yaml` — navigation menu items
- `module.yaml` — Hugo module imports and mount points
- `languages.yaml` — language config (English only)

Site-level metadata (name, tagline, description) is in `params.yaml` under `hugoblox.identity`. Theme primary color is a muted slate-blue (`#2e5490`), set in `params.yaml` under `hugoblox.theme.colors.primary`.

### Content Structure

- `content/_index.md` — homepage with `type: landing` block sections:
  - `resume-biography-3` block (references author data from `data/authors/me.yaml`)
  - Markdown block for News
  - Disclaimer block
- `content/research.md` — dedicated Research landing page with three sections:
  - **Work in Progress** — manual markdown list of unpublished projects
  - **Working Papers** — `collection` block filtering `publication_type: 'article'` with `count: 0`
  - **Publications** — `collection` block filtering `publication_type: 'article-journal'` with `count: 0`
- `content/publications/` — each publication is a folder with `index.md` (front matter: title, authors, date, publication_types, publication, abstract, links) and `cite.bib`
- `content/other-writing.md` — landing page with separate markdown blocks per section (Blog Posts, Other Journal Articles, SF Fed Economic Letters)
- `content/teaching.md` — landing page with course listings (single markdown block, courses as `####` headings)

### Publication Types

- `publication_types: ["article-journal"]` — published journal articles, shown under "Publications" on Research page
- `publication_types: ["article"]` — working papers, shown under "Working Papers" on Research page
- `publication_types: ["paper-conference"]` — conference papers
- Publications sort by descending date within each section; adjust `date` to control ordering

### Author Data

Author profile is in `data/authors/me.yaml` (schema `hugoblox/author/v1`), not in `content/authors/`. Contains bio, experience timeline, awards, social links. Education and interests arrays are intentionally left empty — research areas are mentioned in the bio text instead.

### Customization

- `assets/css/custom.css` — extensive CSS overrides:
  - Wider prose and content containers (`max-w-prose`, `max-w-3xl` set to 900px)
  - Compact section spacing (`.hbb-section` padding `1.5rem`, `.resume-biography` padding `2rem`, overriding theme's `6rem` defaults)
  - Citation view font size (`1.25rem`) and paper title styling (bold, primary-600 blue, no underline)
  - Consistent link styling across all `.blox-markdown .prose a` and `.bio-text a` (bold, primary-600 blue)
  - Active nav link highlighting (`.nav-link.active` in primary-600)
  - Reduced heading margins (`.blox-markdown .mb-6`, `.blox-resume-biography-3 .mb-8`)
  - Name font weight reduced from `font-black` (900) to 700
  - Collection block gap reduction (`.blox-collection .mt-16`)
- `layouts/_partials/hooks/head-end/` — hook point for injecting into `<head>` (currently empty)
- `static/uploads/` — PDFs (CV, paper drafts, syllabi, replication packages, data files)

### Deployment

Netlify config in `netlify.toml`. Build: `pnpm install` → `hugo --gc --minify` → `pnpm run pagefind`. Hugo version pinned at 0.156.0, Node 22.

## Content Conventions

Published papers use `publication_types: ["article-journal"]`, working papers use `["article"]`. Links use `type: custom` with a `label` field, or `type: pdf` for PDF links. The `content/publications/_index.md` sets `view: citation` for the listing format.

Standalone pages (other-writing, teaching) use `type: landing`. Other Writing uses separate `block: markdown` sections for each category (so headings are centered block titles). Teaching uses a single markdown block with `####` headings for individual courses.

The homepage News section is a bullet-point list (concise items). No Current Work or Recent Publications sections on the homepage — those live on the Research page instead.

## Common Tasks

**Adding a new publication:**
1. Create `content/publications/{slug}/index.md` with YAML front matter (title, authors, date, publication_types, publication, abstract, links)
2. Place any PDF in `static/uploads/`
3. Use `publication_types: ["article-journal"]` for published journal articles, `["article"]` for working papers
4. Adjust `date` to control sort order within the Research page sections

**Updating homepage News:**
Edit `content/_index.md` — the News section is a bullet-point markdown list in the `sections:` array.

**Updating Work in Progress:**
Edit the first markdown block in `content/research.md` — manually listed projects with bold titles and coauthor names.

**Updating author profile:**
Edit `data/authors/me.yaml` (bio, experience, awards, social links). Research areas are stated in the bio text, not in the interests array.

**Adding a menu item:**
Add an entry to `config/_default/menus.yaml` under `main:` with `name`, `url`, and `weight`.

## Design Decisions

- **Compact spacing**: HugoBlox theme defaults are overridden globally in `custom.css` for a denser, more academic feel. The `--hb-spacing-section` variable and `.hbb-section` padding use `!important` to override the theme's `@layer components` rules.
- **Muted slate-blue theme** (`#2e5490`): Chosen over the default indigo for a more professional, scholarly appearance.
- **Bold blue links everywhere**: Paper titles, bio links, teaching links, and other-writing links all use the same `font-weight: 600; color: primary-600` style for consistency.
- **Active nav highlighting**: The `.nav-link.active` class is styled with `primary-600` since the theme doesn't visually differentiate active nav items by default.
- **No page titles on Teaching/Other Writing**: Removed redundant page titles since the active nav state already indicates the current page.
- **No theme picker**: The color theme dropdown is disabled (`theme_picker: false`); only the light/dark toggle remains.
- **No education/interests sidebar**: These are left empty in the author YAML — research areas are mentioned inline in the bio text.

## Pre-launch Status

The site is migrated from Wowchemy but not yet live — michaeldbauer.com still runs the old site (`~/Documents/website-wowchemy`). See `.claude/prelaunch-review.md` for the prioritized list of remaining items based on peer-site comparison.

## Migration Notes (from Wowchemy)

Key differences from the old site (`~/Documents/website-wowchemy`):
- Publication types changed from numeric strings (`"2"`, `"3"`) to semantic (`"article-journal"`, `"article"`)
- Author data moved from `content/authors/admin/_index.md` to `data/authors/me.yaml`
- Static files moved from `static/files/` to `static/uploads/`
- Homepage is now a single `content/_index.md` with block sections instead of separate widget files in `content/home/`
- Research is a dedicated `content/research.md` page (was `content/research/` with separate widget files)
- CV link points to `uploads/cv_bauer.pdf` (was `files/cv_mbauer.pdf`)
- Old site used SCSS overrides (`assets/scss/custom.scss`); new site uses plain CSS (`assets/css/custom.css`) with Tailwind v4
- `cite.bib` files were migrated and exist in the new publication folders
- Old publication slugs renamed: `carbon-pricing` → `cpc`, `fed-mps` → `fomc-communication`, `framework-uncertainty` → `uncertainty-risks-monetary-policy`, `swedish-firms` → `prices-monetary-policy`
