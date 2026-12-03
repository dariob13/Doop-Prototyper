# Fetching pattern HTML

## Where the markup comes from, in this order

1. **Live, with the script:** `python3 -I scripts/fetch_pattern.py <slug> --list`, then `--variant "…"` or `--index n`. Use `--version` for the theme version. `--compact` only collapses whitespace and keeps the whole header, including the submenus that open with the menu button. For the header the script also points the logo link at https://www.wien.gv.at/. The script follows template links (the header's Vorschau panel is only a link to `/templates/patterns/header/standard/`), makes image URLs absolute, and prints a `<!-- Source: … -->` line per variant.
2. **The bundled snapshot** in [samples/](samples/INDEX.md), one file per pattern with every variant, for when there is no shell or the sandbox has no network. This is the normal case in the Claude app (claude.ai, Desktop), where people cannot use a terminal. Use the snapshot's theme version (in samples/INDEX.md) in the page shell, and say in the handoff that the snapshot was used.
3. **The web fetch tool** on the pattern page, only for a pattern missing from the snapshot, and only to confirm text. A markdown conversion drops attributes.

Never write markup from memory. The manual steps below describe what the script does.

The pattern library is the source of the markup. A remembered snippet is not.

Index: <https://handbuch.wien.gv.at/pattern-library/patterns/>

Pattern URL: `https://handbuch.wien.gv.at/pattern-library/patterns/<slug>/`

Slugs are in [pattern-index.md](pattern-index.md). Fetch the raw HTML of the pattern page (curl or a browser). A markdown conversion of the page drops the attributes and slots you need.

## Where the example sits

Each variant is an `h3` inside a `wm-anchor`, followed by a `wm-tabs.pl-samples` tab pair. The `h3` text is the variant name. Use that exact name in the Source comment and the handoff.

- **Code tab** (`pre.language-html > code.language-html`): the canonical markup for every pattern. It is syntax-highlighted, so strip the token `<span>`s, turn `<br>` into newlines, and decode the entities (`&lt;` → `<`, `&quot;` → `"`, `&amp;` → `&`).
- **Vorschau tab** (`wm-tabpanel.code-preview-rendered`): for most patterns this is the same markup, rendered live. For full-page patterns (`header`, `menu`, `footer`, and others) it only holds a `wm-cta` link to a template page such as `/pattern-library/templates/patterns/header/standard/`. That link is not the pattern. Take the Code tab, or open the template page and copy the region from it.

When the two disagree, the Code tab wins.

Skip the handbook chrome. The page has its own `wm-header`, a title `wm-stage` named after the pattern ("Stage", "Card", …), a sidebar `Alle Patterns`, and its own footer. Those are not the examples. Examples live only inside `.pl-samples`. Also strip handbook-only classes that leak into a few examples (`pl-*`, `code-preview*`) and `data-demo-*` attributes. Write the Tag example's `scrollable"` as `scrollable` (the stray quote is a typo in the handbook).

## What to keep

- The tags, including every `<wm-*>`, and the text inside them.
- Slot names (`slot="content"`, `slot="heading"`, `slot="media"`, `slot="postcontent"`, …).
- Attributes on the example (`size`, `color`, `gap`, `clickable`, `kind`, `type`, `iconid`, …). Copy the ones the variant uses. Do not add attributes that are not on that example, the pattern's property table, or [allowlist.json](allowlist.json).
- The logo `<svg>` inside the header example. Copy the paths. Do not redraw the shield.
- A source comment above the region:

```html
<!-- Source: https://handbuch.wien.gv.at/pattern-library/patterns/card/ — variant: Teaser -->
```

## What to change

- Visible German (or the live page's) wording, `href`s, and image URLs, so the example's demo content ("Gemeinderatswahl 2025", "Lorem ipsum", `#`) does not ship.
- Image `src` values that start with `/`. Make them absolute, as [page-shell.md](page-shell.md) says.
- The number of repeated items (cards, list items, quicklinks, tags), by duplicating an item from the same example.
- An attribute value, only to another value shown in the examples or on the pattern's property table.
- A content icon or an illustration, only as [icons-illustrations.md](icons-illustrations.md) describes.
- Nothing else. No new attributes, slots, classes, wrappers, inline styles, or `<style>`. If the live page needs a region the library cannot express, leave a labelled gap (see "Pattern lock" in [SKILL.md](../SKILL.md)) and list it in the handoff. Do not stretch a pattern to fake it.

## Before you stream

For each region, check that:

1. Its slug is in [pattern-index.md](pattern-index.md) and its variant name is an `h3` on that page.
2. Every `<wm-*>` tag, attribute, class and `iconid` in it is in [allowlist.json](allowlist.json).
3. Compared with the fetched example, only text, links, images, item count and allowed values differ.

`python3 -I scripts/check_frame.py <file>` does points 1 and 2 automatically. Point 3 is your diff.

Fetch a pattern once per task even if this skill mentions it. The handbook example wins over any template cached in an older skill or in the conversation.
