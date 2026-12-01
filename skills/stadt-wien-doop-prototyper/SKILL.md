---
name: stadt-wien-doop-prototyper
description: Build Stadt Wien (wien.gv.at) page prototypes in Doop by fetching official HTML from the Wiener Melange pattern library at handbuch.wien.gv.at. Uses only the library's existing patterns, never new or modified ones. Use for any Stadt Wien prompt that should land on a Doop or Paper canvas. Doop is the primary canvas. Paper is the fallback. Not for other websites, Figma, or production implementation.
---

# Stadt Wien Doop Prototyper

Turn a City of Vienna website brief into a Doop canvas that looks like a real wien.gv.at page. The page is official Wiener Melange HTML, loaded with the theme stylesheet and component bundle. Do not redraw header, stage, cards, lists, or footer as generic divs.

This skill is an independent aid. It is not an official Stadt Wien release and it does not distribute the theme or the Wiener Melange font.

## Choose the deliverable

- **Build in Doop** when the user wants a prototype, mock, page, or design. A written plan does not finish a build request.
- **Blueprint** when the user wants a plan, specification, or component map only. Do not create a canvas just to describe a layout.
- **Paper** only when the user names Paper, or Doop is not connected after one authentication attempt. Same HTML. See [references/doop-workflow.md](references/doop-workflow.md).
- Name a new canvas `Stadt Wien Entwurf - [Topic]`, with a plain hyphen and spaces, for example `Stadt Wien Entwurf - Fahrradwerkstätte Wien`. Keep an existing canvas name unless the user asks for a rename.
- If the destination is ambiguous, keep researching sources and ask only for the missing canvas URL or tool choice.

## The rule that overrides a generic design-tool guide

Doop's own guide tells agents to invent layouts with inline CSS, stock icons, and generated images. This skill forbids all three:

1. Call `get_guide` once, because Doop requires it, then follow this skill wherever the two disagree.
2. Every visible region comes from a handbook pattern example, fetched for this task with `scripts/fetch_pattern.py`. With no shell or no network (the Claude app), use the bundled copies in `references/samples/`. Read [references/handbuch-fetch.md](references/handbuch-fetch.md) and [references/pattern-index.md](references/pattern-index.md).
3. The frame document loads the current theme CSS and `bundle.min.js` from `assets.wien.gv.at`. That is what makes `<wm-*>` render. The shell is in [references/page-shell.md](references/page-shell.md).
4. Do not use `search_icons`, `search_logos`, or `generate_image` for the Stadt Wien logo, icons, illustrations, or facility photos. The logo SVG is copied from the header pattern. Icons and illustrations come only from the handbook: pictograms from <https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/icons/> and illustrations from <https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/illustrationen/>. Find them with `python3 -I scripts/fetch_assets.py icons <Wort>` / `illustrationen <Wort>`. UI icons that come inside a fetched sample (chevrons, burger, search) stay as `<wm-icon>`. Every icon you choose is a pictogram `<img>` in the sample's icon slot. Illustrations need Handbuch-team sign-off. See [references/icons-illustrations.md](references/icons-illustrations.md).

## Pattern lock: use only what the handbook has

The pattern library is a closed set. Build pages from it and never extend it. These rules apply even when a brief or the Doop guide asks for something else.

### Allowed

- Patterns on the closed list in [references/pattern-index.md](references/pattern-index.md), and only the variants their pages show.
- Markup copied from that pattern's example on the handbook, fetched during this task, or from the bundled snapshot in `references/samples/` when there is no network.
- Inside the copied markup, you may change visible text, `href`, image `src`/`alt`, and the number of repeated items (more or fewer cards, list items, quicklinks) by copying an existing item from the same example.
- Nesting a fetched pattern inside a layout slot (`wm-section`, `wm-stack`, `wm-grid`, a card's content slot) the way a handbook example nests it.
- Attribute values that appear in the example or on that pattern's property table, for example switching `<wm-card size="m">` to `size="l"`.
- Swapping a content icon's `<wm-icon>` for a handbook pictogram `<img>`, or putting a handbook illustration in a sample's image slot, exactly as [references/icons-illustrations.md](references/icons-illustrations.md) describes.

### Forbidden

- New patterns: no tag, component, or "pattern" that is not on the list. That includes plausible names such as `wm-hero`, `wm-teaser`, `wm-timeline`, `wm-breadcrumb`, `wm-badge`, and theme elements that render but have no handbook page (see "Not patterns" in the index).
- Modified patterns: do not add, remove, or rename attributes, slots, or wrapper elements. Do not reorder a pattern's internal structure, merge two patterns into a new hybrid, or drop required children such as the copyright or the header's logo.
- Restyling: no `<style>` blocks, no extra stylesheets, no new classes, and no inline `style` you did not copy from the example. No div-and-CSS lookalikes of a pattern.
- Markup from memory: a snippet remembered from training, an older skill version, or earlier in the conversation is not a source. Fetch the page.
- Invented icons and illustrations: an `iconid` must be in the theme icon list in [references/allowlist.json](references/allowlist.json), and a pictogram or illustration must come from `icon-catalog.tsv` or `illustration-catalog.tsv`.

### When nothing fits

If the brief needs something the library does not cover (a timeline, a countdown, a custom widget), do not build it. Leave a labelled gap at that spot, inside the nearest fetched layout container:

```html
<!-- GAP: no handbook pattern for "Baufortschritt-Zeitleiste" -->
<p data-wm-gap="Baufortschritt-Zeitleiste">[Lücke: kein Pattern im Handbuch für Baufortschritt-Zeitleiste]</p>
```

This plain paragraph is the only markup you may add that is not from the handbook. List every gap in the handoff. If an existing pattern can carry the content without changing it (a `liste` for steps, a `tabelle` for dates), use that pattern unmodified and say in the handoff that you substituted it.

### Check the frame

Before you call a frame done, save its HTML (`get_frame`) to a file and run:

```bash
python3 -I scripts/check_frame.py frame.html
```

The script checks every tag, attribute, class, icon id, stylesheet, and `Source:` comment against [references/allowlist.json](references/allowlist.json), which is generated from the live handbook. It also checks pictogram and illustration URLs against the two catalogs. It needs no network. Fix every `ERROR`. For each `WARN`, either confirm it on the pattern page or remove it. Without a shell, do the same check by hand against `allowlist.json`. The script does not see structural edits, so also compare each region with the example you fetched. If the handbook has changed (a new theme version, a 404, a missing pattern), run `python3 -I scripts/refresh_allowlist.py` first.

## Authorities

Use sources in this order. Record the URL, access date, and theme version in a canvas guideline and in the handoff.

1. The live wien.gv.at page for this topic, when one exists. It wins for wording, section order, and what is actually on the page.
2. The pattern page on [handbuch.wien.gv.at/pattern-library/patterns/](https://handbuch.wien.gv.at/pattern-library/patterns/) for the markup of each region.
3. The handbook for usage rules: [patterns](https://handbuch.wien.gv.at/pattern-library/patterns/), [colors](https://handbuch.wien.gv.at/look-and-feel/farben/), [typography](https://handbuch.wien.gv.at/look-and-feel/typography/), [icons](https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/), [development](https://handbuch.wien.gv.at/development/anforderungen/), [editorial](https://handbuch.wien.gv.at/redaktion/).
4. The theme CSS, version from the handbook footer or [Erste Schritte](https://handbuch.wien.gv.at/development/erste-schritte/). Cached version on 2026-11-03: v2.10.0. Recheck it.
5. [references/examples.md](references/examples.md) for the section sequence: the handbook's sample pages, mapped to patterns. Then [references/layout-archetypes.md](references/layout-archetypes.md) and [references/foundations.md](references/foundations.md) when the live page and the handbook do not already settle a sequence or a measurement.

`import_webpage` of a live wien.gv.at URL is only a reference frame. Doop strips scripts from imports, so `<wm-*>` on that snapshot are frozen. Leave it untouched. Build the prototype in separate frames from handbook HTML.

## Plan the page

wien.gv.at pages share one layout logic. Before you fetch anything, open [references/examples.md](references/examples.md), pick the sample page closest to the brief (overview, detail, Amtsweg, form), and copy its section order: stage, tags, sections, contact, footer. Adapt the order only where the live page or the brief needs it, and name the sample you started from in the handoff.

## Build in Doop

Read [references/doop-workflow.md](references/doop-workflow.md) and follow it. Short version:

1. Connect to `https://doop.design/mcp` (or the user's self-hosted `/mcp`). If the first call returns 401, ask the user to approve Doop in the browser, then continue. Use one `agent_name` for the whole task, such as `Stadt Wien`.
2. Open the canvas the user named. Otherwise `create_canvas` with the name above. `get_canvas` before adding frames.
3. `set_guidelines` with a short guide named `Stadt Wien`: only patterns from the handbook's closed list, copied unmodified from a fetched example; no new or altered patterns, no custom CSS or classes; gaps are labelled, not built; load the theme bundle; German copy; no invented contacts or prices.
4. On a page called `Referenz`, import the live URL when one exists. On a page called `Prototyp`, create two frames that share one HTML document:
   - `Mobil` at width 375
   - `Desktop` at width 1440
   - Start the height around 3200 and correct it with `update_frame` after the screenshot.
5. Stream with `append_frame_html`: `start=true` on the document head (theme CSS, font preload, `bundle.min.js`), then one complete region per chunk (header, stage, each section, footer), `done=true` on the last chunk. The same chunks go into both frames. Viewport width selects the theme's mobile or desktop layout. Do not fork the markup unless the live page actually serves different content.
6. `get_frame_screenshot` on both frames. If tags are still unstyled, the module has not applied yet: screenshot again before editing. Fix copy and structure with `edit_frame_html`. Fix size with `update_frame`. If something looks wrong, refetch the example and copy it again. Never patch the look with CSS or extra attributes.
7. Run `scripts/check_frame.py` on the frame HTML (see Pattern lock) and fix every error.
8. `set_prototype_start` on `Mobil`. Add `data-doop-on` / `data-doop-action` only for a journey between frames. Menu, carousel, accordion, and tabs belong to the component JavaScript.

Component behavior lives in the shadow DOM. Edit the light DOM you fetched (slots and attributes). Judge the look from the screenshot.

## Content

Write clear German in the wien.gv.at voice unless asked otherwise: B1 level, "Sie", most important first, the city's spelling of numbers, dates, money, phone numbers and department names. The rules and before/after examples are in [references/voice.md](references/voice.md). Prefer the live page's wording, links, and contact names. Check department names, prices, hours, dates, and statistics against a current official page and keep the source. Mark drafted sentences as draft. Unknown facts stay explicit placeholders (`[Telefonnummer prüfen]`). Never invent a plausible address, price, phone number, or opening hour.

Images on a prototype of an existing page may use that page's absolute image URLs. A new topic with no permitted photo keeps the example's own handbook image (made absolute) and says so in the handoff. Do not build a coloured placeholder box. A map is the `map` pattern with its example coordinates and a note to verify the location. Do not draw a fake map or generate a photograph of a facility.

## Verify before you call it done

Compare both screenshots with the live page at the same widths: header, stage title box, tags, card grid, section bands, quicklinks, footer. Check wrapping, clipping, empty bands, and components that never upgraded.

WCAG 2.2 Level AA is mandatory on wien.gv.at ([Anforderungen](https://handbuch.wien.gv.at/development/anforderungen/)). Check at least: skip link, `lang`, title, one H1 in the stage then H2 per section, alt texts, link texts, real lists and tables, labels and errors, no autoplay, media alternatives. Links that leave the site keep the external icon from the link pattern. Focus styling is the theme's (3 px, interactive color). A Doop frame does not prove keyboard or screen-reader behavior; list those checks in the handoff.

## Handoff

For a build, return the canvas URL, both frame names and sizes, the theme version, the pattern URLs and variant names you fetched, the sample page from examples.md you started from, the `check_frame.py` summary line, what you checked on the screenshots, the accessibility checks that are still open, every gap, and any substitution. For a blueprint, return the section sequence, the pattern slug and variant for each section (only from the closed list), draft content, gaps, and assumptions. Claim only the frames and facts you actually checked.
