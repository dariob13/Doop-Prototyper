# Changelog

## 1.4.2 (2026-12-03)

Fixes the header not matching wien.gv.at.

- page-shell.md: `<html lang="de" class="wm-no-js wien">`, as on wien.gv.at and the handbook header template. The theme only applies the wien.gv.at header layout under `.wien`; without it the header got an empty band of about 55 px above it and a narrow search field.
- check_frame.py: an ERROR when a wien.gv.at header (no `microsite`) sits on a page whose `<html>` lacks `wien`; `wien` and `wm-no-js` are allowed on `<html>`.
- fetch_pattern.py: `--compact` now only collapses whitespace. It no longer deletes the header's nested submenus, so the opened menu matches the live site. The header logo now links to https://www.wien.gv.at/ instead of the handbook home page.
- references/samples/header.html regenerated with the full menus and the corrected logo link.

## 1.4.1 (2026-12-01)

- Removed `references/accessibility.md`. SKILL.md keeps the WCAG 2.2 Level AA requirement from the handbook and a short checklist; links to the removed file are gone from SKILL.md, voice.md and the README.

## 1.4.0 (2026-12-01)

- New `references/examples.md`: the 15 handbook sample pages (Musterseiten: overview pages, detail pages, Amtsweg, form flows), each as a section-by-section table with the pattern and variant that builds it, plus the layout rules they share and which sample fits which brief. SKILL.md now starts every build by picking a sample page.
- New `references/voice.md`: the wien.gv.at writing rules from Leicht verständliche Sprache (word, sentence and text level) and the handbook's Schreibweisen (numbers, dates, money, phone, addresses, departments, gender-fair language, abbreviations, English edition), with before/after examples and copy taken from the sample pages.
- New `references/accessibility.md`: WCAG 2.2 Level AA, which the handbook makes mandatory. A 15-point checklist for every prototype, all 55 Level A and AA criteria mapped to theme, prototype or later testing, and an accessibility block for the handoff.
- examples.md notes that live pages use `<wm-figure>`, which is not a handbook pattern; prototypes use `bild`.

## 1.3.0 (2026-12-01)

Adds a pattern lock. The skill now uses only patterns from the Wiener Melange pattern library and never invents or modifies them.

- SKILL.md has a new "Pattern lock" section. It lists what may change in a copied example (text, links, images, item count, documented attribute values) and what is forbidden (new patterns, modified patterns, custom CSS or classes, markup from memory, invented icons). A region with no pattern is a labelled `data-wm-gap` paragraph, not a hand-built block.
- New `references/allowlist.json`, generated from the Code tab of all 482 handbook examples: 68 patterns, 57 `wm-*` tags with their attributes and seen values, the classes used in examples, and the 79 icon ids from the theme's `Icon.js`. It also lists the 9 elements that `bundle.min.js` registers but the handbook does not document (for example `wm-badge`, `wm-figure`, `wm-tourismuszeile`), which are banned.
- New `scripts/check_frame.py`, which validates frame HTML against the allowlist, including handbook pictogram and illustration URLs against the catalogs. Required before a frame counts as done. The whole offline snapshot in `references/samples/` passes it.
- New `scripts/refresh_allowlist.py`, which rebuilds the allowlist from the live handbook.
- Pattern index regenerated from the handbook. It now lists the tags each pattern uses and the theme elements that are not patterns.
- handbuch-fetch.md: the Code tab is the canonical source. For `header`, `menu`, `footer` and other full-page patterns, the Vorschau tab only holds a link to a template page.
- Removed the permissions for "labelled extra CSS" and for grey image and map placeholders. An empty photo or illustration slot keeps the sample's own handbook image. Maps use the `map` pattern. Layout archetypes now name the pattern slug for every step.

## 1.2.0 (2026-11-04)

- No terminal needed. `dist/stadt-wien-doop-prototyper.zip` uploads in the Claude app (Customize > Skills > Upload a skill), or a Team/Enterprise owner provisions it for everyone. Doop connects as a custom connector in the app.
- `scripts/fetch_pattern.py` fetches the handbook samples. It follows the header's template link, so it copies the real header and not the "Header öffnen" link. `scripts/snapshot_patterns.py` saves an offline copy of all samples to `references/samples/`, and the skill uses it when its sandbox has no network.
- Handbook changes from 2026-11-04: `divider` is now `trenner`, there is a new pattern `ladebildschirm`, and the icon and illustration catalogs are refreshed.

## 1.1.0 (2026-11-04)

- Icons and illustrations: only the official handbook sources are allowed. Icons come from <https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/icons/> (228 pictograms) and illustrations from <https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/illustrationen/> (219).
- New `scripts/fetch_assets.py` (search and `--refresh`), `references/icons-illustrations.md`, and cached catalogs `references/icon-catalog.tsv` and `references/illustration-catalog.tsv`.
- UI icons inside fetched samples stay as `wm-icon`. Chosen content icons are pictogram `<img>`s. Illustrations are flagged for Handbuch-team sign-off.

## 1.0.0 (2026-11-03)

First release of `stadt-wien-doop-prototyper`.

- Doop is the canvas. Frames are 375 and 1440, sharing one HTML document so the theme's breakpoints apply.
- Component markup is fetched from the handbook pattern pages (`code-preview-rendered`), not redrawn.
- The frame head loads the Wiener Melange stylesheet and `bundle.min.js` from `assets.wien.gv.at`.
- Paper is documented as the fallback and uses the same HTML.
- Pattern index covers the 67 handbook slugs listed on 2026-11-03. Theme version cached in the shell is v2.10.0.
