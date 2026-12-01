# Layout archetypes

Start with [examples.md](examples.md): it maps the handbook's own sample pages to patterns and is the first reference for a page sequence. The sequences below are extra examples from live pages.

Starting sequences for a brief that does not already name its sections. They are editorial notes from live pages on 2026-10-16, not handbook templates. Open the live URL before trusting a sequence. If it redirects or is gone, record the page you used instead.

Every line names the pattern slug that builds it, all from the closed list in [pattern-index.md](pattern-index.md). Fetch that pattern and pick the variant that matches. A line with no matching variant becomes a labelled gap, not a custom block. Skip a section that does not help the citizen task.

## Topic guide

Example to recheck: <https://www.wien.gv.at/freizeit/baden>

1. Header (`header`)
2. Stage with image and overlapping title (`stage`)
3. Tag list: filters, parent, download (`tag`)
4. Two-column card grid: facts, table, quicklinks (`grid` + `card`, with `tabelle` and `quicklink-liste` inside cards as the card examples show)
5. Image cards (`card`)
6. Highlighted section, cards without a shadow (`section` highlight variant + `card`)
7. Section with an H2 and a map (`section` + `map`)
8. Link list (`links` or `liste`)
9. Highlighted contact (`kontakt`)
10. Footer (`footer`)

## Portal

Example to recheck: <https://www.wien.gv.at/>

1. Header (`header`)
2. Icon tags under the header (`tag`)
3. Stage with title and CTA (`stage`)
4. News cards, three columns, then a CTA (`grid` + `card`, `hervorgehobener-link`)
5. Quicklink list and a CTA (`quicklink-liste`, `hervorgehobener-link`)
6. Highlight, such as the podcast band on the start page (`section` highlight variant + `card` or `audio`)
7. Highlighted events (`section` highlight variant + `card`)
8. Carousel of small cards, plus a full-width responsive card (`karussell`, `card` size `full-responsive`)
9. Highlighted contact and newsletter (`kontakt`, `newsletter`)
10. Footer (`footer`)

## Topic page with a title-only stage

Example to recheck: <https://www.wien.gv.at/kultur/film> (older `/kultur/kino/` addresses redirect)

1. Header (`header`)
2. Stage, title only (`stage`)
3. Tags, including a back tag to the parent channel (`tag`)
4. Full-width card (`card`)
5. Two-column cards (`grid` + `card`)
6. Highlighted quicklinks (`section` highlight variant + `quicklink-liste`)
7. Carousel (`karussell`)
8. Quicklinks (`quicklink-liste`)
9. Highlighted contact (`kontakt`)
10. Footer (`footer`)

## When the brief is a type rather than a URL

- **Article or report.** `header`, `stage` (title only) and `vorspann`, `section` with the text content size, `liste` or `links`, `kontakt`, `footer`. Do not invent statistics to fill a table or card.
- **Service hub.** `header`, `tag` (icon tags), `stage` with a CTA, task `card`s in a `grid`, `quicklink-liste` for the frequent tasks, `kontakt`, `footer`. News must not push the task off the page.
- **Project or construction page.** `header`, `stage` with image, `status` or `tabelle` for verified status and dates, detail `card`s, `map`, `kontakt`, `footer`. Mark anything that would be live data as simulated. A timeline or progress graphic has no pattern: leave a gap.
- **Form or application.** `header`, `stage` (title only), `fortschrittsanzeige`, `formular-layouts` with the field patterns (`input`, `textfeld`, `select`, `radio`, `checkbox`, `upload`), `fehlerliste`, `button`, `footer`.

Breadcrumbs are not on current wien.gv.at pages, and the handbook has no breadcrumb pattern. The parent channel is a `tag` with a left chevron. If a live page shows a breadcrumb, leave a gap for it.
