# Pattern index

This is the closed list of patterns you may use. It has 68 pattern pages from <https://handbuch.wien.gv.at/pattern-library/patterns/>, generated 2026-12-01 against theme v2.10.0. If something is not on this list, it is not a Stadt Wien pattern, however plausible its name sounds.

Full URL: `https://handbuch.wien.gv.at/pattern-library/patterns/<slug>/`

Fetch a pattern before you use it. This table is only an address book. It does not document slots or attributes. The machine-readable version, with every allowed attribute, class and icon id, is [allowlist.json](allowlist.json). [scripts/check_frame.py](../scripts/check_frame.py) enforces it. The markup itself comes from `scripts/fetch_pattern.py` or, offline, from [samples/](samples/INDEX.md).

If a slug 404s or the handbook lists a pattern that is missing here, run `python3 -I scripts/refresh_allowlist.py` and use the refreshed list. Never guess a slug or a tag name.

## Layout

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Header | `header` | `wm-button` `wm-header` `wm-icon` `wm-input` `wm-list` `wm-nav-main` `wm-stack` |
| Stage | `stage` | `wm-carousel` `wm-cta` `wm-icon` `wm-stage` `wm-tag` `wm-tag-list` |
| Section | `section` | `wm-anchor` `wm-section` |
| Stack | `stack` | `wm-highlight` `wm-input` `wm-stack` |
| Grid | `grid` | `wm-card` `wm-grid` |
| Footer | `footer` | `wm-list` |
| Trenner | `trenner` | `wm-divider` |

## Navigation and actions

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Menü | `menu` | `wm-icon` `wm-list` `wm-nav-main` `wm-stack` |
| Suche | `suche` | No standalone example. Search is part of the `header` pattern. |
| Sidebar | `sidebar` | `wm-button` `wm-icon` `wm-sidebar` |
| In-Page Navigation | `in-page-navigation` | `wm-accordion` `wm-accordion-content` `wm-accordion-heading` `wm-anchor` `wm-nav-page` |
| Anker | `anker` | `wm-anchor` |
| Skip Link | `skip-link` | Plain HTML. Copy it from the example. |
| Links | `links` | `wm-cta` `wm-icon` `wm-quicklinks` |
| Hervorgehobener Link | `hervorgehobener-link` | `wm-anchor` `wm-card` `wm-cta` `wm-grid` `wm-icon` `wm-list` `wm-section` |
| Quicklink-Liste | `quicklink-liste` | `wm-chip` `wm-cta` `wm-quicklinks` `wm-section` |
| Reiter | `reiter` | `wm-tab` `wm-tabpanel` `wm-tabs` |
| Paginierung | `paginierung` | `wm-card` `wm-chip` `wm-cta` `wm-fetch` `wm-grid` `wm-icon` `wm-list` `wm-map-alt` `wm-mapmarker` `wm-pagination` `wm-quicklinks` `wm-stack` |
| Pager | `pager` | `wm-cta` `wm-pager` `wm-section` |
| Button | `button` | `wm-button` `wm-details` `wm-filter-selection` `wm-highlight` `wm-icon` `wm-stack` |
| Tag | `tag` | `wm-card` `wm-carousel` `wm-cta` `wm-icon` `wm-stack` `wm-stage` `wm-tag` `wm-tag-list` |

## Content

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Card | `card` | `wm-button` `wm-card` `wm-carousel` `wm-chip` `wm-cta` `wm-grid` `wm-icon` `wm-list` `wm-map-alt` `wm-mapmarker` `wm-quicklinks` `wm-section` `wm-stack` `wm-status` `wm-tag` `wm-tag-list` |
| Karussell | `karussell` | `wm-card` `wm-carousel` `wm-cta` `wm-stage` |
| Liste | `liste` | `wm-details` `wm-icon` `wm-list` `wm-stack` |
| Tabelle | `tabelle` | `wm-card` `wm-stack` `wm-status` `wm-tab` `wm-table` `wm-tabpanel` `wm-tabs` |
| Akkordeon | `akkordeon` | `wm-accordion` `wm-accordion-content` `wm-accordion-heading` `wm-button` `wm-icon` `wm-list` `wm-section` `wm-table` |
| Details | `details` | `wm-details` `wm-icon` `wm-list` |
| Vorspann | `vorspann` | `wm-section` `wm-stage` |
| Exposé | `expose` | `wm-anchor` `wm-card` `wm-cta` `wm-grid` `wm-icon` `wm-list` `wm-section` |
| Hervorhebung | `hervorhebung` | `wm-highlight` |
| Infobox | `infobox` | `wm-card` `wm-carousel` `wm-chip` `wm-cta` `wm-icon` `wm-list` `wm-map-alt` `wm-mapmarker` `wm-stack` |
| Meldung | `meldung` | `wm-notification` |
| Zitat | `zitat` | `wm-quote` |
| Kontakt | `kontakt` | `wm-button` `wm-card` `wm-grid` `wm-icon` `wm-list` `wm-section` `wm-stack` |
| Newsletter | `newsletter` | `wm-button` `wm-card` `wm-grid` `wm-icon` `wm-section` `wm-stack` |
| Zeitstempel | `zeitstempel` | `wm-details` |
| Status | `status` | `wm-fetch` `wm-status` `wm-table` |
| Chip | `chip` | `wm-card` `wm-chip` `wm-icon` `wm-list` `wm-map-alt` `wm-mapmarker` `wm-stack` |
| Modal | `modal` | `wm-button` `wm-card` `wm-carousel` `wm-gallery` `wm-stack` `wm-tab` `wm-table` `wm-tabpanel` `wm-tabs` |
| Flip-Card | `flipcard` | `wm-accordion` `wm-accordion-content` `wm-accordion-heading` `wm-button` `wm-card` `wm-list` `wm-stack` |
| Breaking News | `breakingnews` | `wm-breakingnews` `wm-header` `wm-icon` `wm-input` `wm-list` `wm-nav-main` `wm-stack` |
| Ladebildschirm | `ladebildschirm` | `wm-loadingscreen` |

## Media

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Bild | `bild` | `wm-carousel` `wm-gallery` |
| Copyright | `copyright` | `wm-copyright` |
| Galerie | `galerie` | `wm-carousel` `wm-gallery` |
| Video-Player | `video` | `wm-card` `wm-cta` `wm-details` `wm-grid` `wm-icon` `wm-list` `wm-section` `wm-stack` |
| Audio-Player | `audio` | `wm-card` `wm-details` `wm-highlight` `wm-icon` `wm-list` `wm-stack` |
| Map | `map` | `wm-button` `wm-map-alt` `wm-mapmarker` `wm-stack` |
| Icon | `icon` | `wm-icon` `wm-stack` |
| Logo | `logo` | Plain HTML. Copy it from the example. |

## Forms

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Formular: Block | `formular-block` | `wm-formblock` `wm-input` `wm-notification` `wm-stack` `wm-upload` |
| Formular: Layouts | `formular-layouts` | `wm-form` `wm-input` `wm-section` `wm-stack` |
| Formular: Validierung | `formulare` | `wm-checkbox` `wm-form` `wm-input` `wm-radio` `wm-textarea` `wm-upload` |
| Formular: Input | `input` | `wm-form` `wm-highlight` `wm-input` `wm-notification` |
| Formular: Textfeld | `textfeld` | `wm-form` `wm-highlight` `wm-textarea` |
| Formular: Checkbox | `checkbox` | `wm-checkbox` `wm-form` `wm-grid` `wm-highlight` `wm-stack` |
| Formular: Radio | `radio` | `wm-highlight` `wm-radio` |
| Formular: Select | `select` | `wm-highlight` `wm-select` |
| Formular: Combobox | `combobox` | `wm-input` |
| Formular: Switch | `switch` | `wm-switch` |
| Formular: Filter | `filter` | `wm-filter` `wm-filter-selection` |
| Formular: Upload | `upload` | `wm-button` `wm-form` `wm-icon` `wm-table` `wm-upload` |
| Formular: Fehlerliste | `fehlerliste` | `wm-formerrorsummary` |
| Formular: Fortschrittsanzeige | `fortschrittsanzeige` | `wm-formprogress` |
| One Time Password | `OneTimePassword/otp` | `wm-otp` `wm-stack` |

## Other

| Pattern | Slug | Tags in its examples |
| --- | --- | --- |
| Bot | `bot` | `wm-button-wienbot` `wm-wienbot` |
| Fetch | `fetch` | `wm-button` `wm-card` `wm-chip` `wm-cta` `wm-fetch` `wm-grid` `wm-icon` `wm-input` `wm-list` `wm-map-alt` `wm-mapmarker` `wm-quicklinks` `wm-stack` `wm-status` `wm-table` |
| Social Media | `social-media` | `wm-button` `wm-card` `wm-carousel` `wm-grid` `wm-icon` `wm-list` `wm-section` `wm-stack` |

## Not patterns

The theme bundle (`bundle.min.js`) also registers these elements: `wm-badge`, `wm-fetch-v2`, `wm-figure`, `wm-footnote`, `wm-form-group`, `wm-iframe`, `wm-map`, `wm-modal`, `wm-tourismuszeile`. None of them has a handbook pattern page, so do not use them, even though they would render. The same goes for any `wm-*` name that is not in [allowlist.json](allowlist.json).

## Regions that show up on almost every wien.gv.at page

Fetch these by default, then add only the patterns the brief and the live page need:

1. `header`: the variant "Header wien.gv.at" (logo, search, menu), not a "Sonderauftritte" sample.
2. `stage`: the variant that matches the live page (image and title, image and title and CTA, or title only).
3. `section`, `stack`, `grid`: grouped the way the live page groups its content.
4. `footer`: the variant "Footer wien.gv.at". Keep the official link names.

Cards, tags, quicklinks and contact are the next most common. Each is still its own fetch (`card`, `tag`, `quicklink-liste`, `kontakt`).
