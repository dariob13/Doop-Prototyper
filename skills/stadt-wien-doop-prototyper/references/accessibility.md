# Accessibility: WCAG 2.2 Level AA

The handbook makes WCAG 2.2 Level AA mandatory: "Für Inhalte auf wien.gv.at ist die Einhaltung der Richtlinien für ein barrierefreies Web-Design nach WCAG 2.2 Level AA Pflicht." ([Anforderungen](https://handbuch.wien.gv.at/development/anforderungen/), read 2026-12-01). The standard is <https://www.w3.org/TR/WCAG22/>. Level AA means every Level A and every Level AA success criterion: 55 in total. 4.1.1 Parsing was removed in 2.2.

The same page requires manual testing with:

- keyboard or similar input devices
- screen readers: NVDA and JAWS on Windows, VoiceOver on macOS and iOS, TalkBack on Android
- no JavaScript, on any device and browser

A Lighthouse score of 100 or zero errors in axe or WAVE is welcome but proves nothing on its own.

## Who is responsible for what

- **The theme and the patterns** bring keyboard support, ARIA roles and states, focus styling (3 px, interactive colour), the brand colour combinations and responsive layout. You keep that intact by following the pattern lock in [SKILL.md](../SKILL.md): no custom CSS, no changed markup.
- **You, in the prototype**, decide everything the patterns cannot: text alternatives, heading order, link texts, labels, language, reading order, which variant to use, what goes in a table. Most failures in a prototype come from these choices.
- **A Doop frame cannot prove** keyboard, screen reader or no-JS behaviour. Do not claim conformance. List those tests in the handoff as open.

## What you do in every prototype

1. **Skip link.** Put the `skip-link` pattern first in `body`. Its target is `#content`, so give `main` the `id="content"` ([page-shell.md](page-shell.md)). (2.4.1)
2. **Language.** `<html lang="de">`. Mark phrases in another language: `<span lang="en">Smart City</span>`. English pages use `lang="en"`. (3.1.1, 3.1.2)
3. **Page title.** `<title>` names the page topic, for example "Parken | Stadt Wien". (2.4.2)
4. **Headings.** One H1, in the stage. Then H2 per section, H3 inside. Never skip a level for looks, and never use a heading only to make text big. (1.3.1, 2.4.6)
5. **Alt texts.** Every content image gets an `alt` that says what the image shows in the context. Decorative pictograms next to text get `alt=""`. A `<wm-icon>` that carries meaning keeps its text content (for example `<wm-icon iconid="info">Information</wm-icon>`), because the component uses that text as its accessible name. Never put information only in an image. (1.1.1)
6. **Link texts.** Every link says where it goes: "Zum Klimafahrplan", not "Mehr erfahren" or "Hier". Keep the external-link and download markers the link pattern provides. File links name type and size, as the handbook examples do ("Übersichtsplan: 850 KB PDF"). (2.4.4)
7. **Real lists and tables.** Lists are `ul`/`ol` inside the `liste` pattern. Tabular data goes in the `tabelle` pattern with header cells and a caption. No layout tables. (1.3.1)
8. **Colour is never the only signal.** Status, required fields and errors also have text. A `chip` or `status` always has a label. (1.4.1)
9. **Text on backgrounds.** Use only the colour combinations the patterns offer. White text belongs on Abendstimmung only. No text on top of photos unless the pattern itself does it (stage title box). (1.4.3, 1.4.11)
10. **Forms.** Every field has a visible label from the field pattern (`label` attribute on `wm-input`, `wm-select`, …). Required fields say so in text. Fields that ask for personal data get the matching `autocomplete` value. Errors use the field's `error` attribute and the `fehlerliste` pattern, and the text says how to fix the error. (1.3.5, 3.3.1, 3.3.2, 3.3.3)
11. **No autoplay.** Do not set `autoplay` on a carousel. Nothing moves, blinks or updates on its own without a pause control. (2.2.2)
12. **Media.** A video needs captions and, where the picture carries information, audio description or a text alternative. Audio needs a transcript; the `audio` pattern has variants with one. In a prototype, note in the handoff which media still need captions or transcripts. (1.2.1 to 1.2.5)
13. **Reading order.** The DOM order is the reading and focus order. Do not rely on visual position to make sense. (1.3.2, 2.4.3)
14. **Prototype links.** Doop's `data-doop-on` wiring goes on a real `<a href>` or `<button>`, never on a `div`. (2.1.1, 4.1.2)
15. **Mobile and zoom.** Check the 375 frame and also think at 320 CSS pixels wide: no horizontal scrolling, no clipped text. (1.4.10)

## All Level A and AA criteria

"Theme" means the patterns already handle it as long as you do not change them. "You" means a decision in the prototype. "Test" means it can only be confirmed in the built product.

### 1 Perceivable

| SC | Level | Name | In a Stadt Wien prototype |
| --- | --- | --- | --- |
| 1.1.1 | A | Non-text Content | You: alt texts, icon names, no information only in images. |
| 1.2.1 | A | Audio-only and Video-only (Prerecorded) | You: transcript or text alternative. |
| 1.2.2 | A | Captions (Prerecorded) | You: captions for every video with sound. |
| 1.2.3 | A | Audio Description or Media Alternative (Prerecorded) | You: description or text alternative for video. |
| 1.2.4 | AA | Captions (Live) | You: captions for live streams ("Card mit Livestream"). |
| 1.2.5 | AA | Audio Description (Prerecorded) | You: audio description where the picture carries information. |
| 1.3.1 | A | Info and Relationships | You: headings, lists, tables, labels as real markup. |
| 1.3.2 | A | Meaningful Sequence | You: DOM order matches reading order. |
| 1.3.3 | A | Sensory Characteristics | You: no "click the red button on the right"; name the control. |
| 1.3.4 | AA | Orientation | Theme. Do not lock orientation. |
| 1.3.5 | AA | Identify Input Purpose | You: `autocomplete` on personal-data fields. |
| 1.4.1 | A | Use of Color | You: text alongside every colour signal. |
| 1.4.2 | A | Audio Control | You: no autoplaying audio. |
| 1.4.3 | AA | Contrast (Minimum) | You: only the colour combinations the patterns offer, no text on images, no custom colours. The minimum is 4.5:1 for text. Test. |
| 1.4.4 | AA | Resize Text | Theme. Test at 200 % zoom. |
| 1.4.5 | AA | Images of Text | You: no text baked into images, except logos. |
| 1.4.10 | AA | Reflow | Theme. Check at 320 CSS pixels. |
| 1.4.11 | AA | Non-text Contrast | Theme styles controls and focus; do not restyle them. The minimum is 3:1. Test. |
| 1.4.12 | AA | Text Spacing | Theme. Test with increased spacing. |
| 1.4.13 | AA | Content on Hover or Focus | Theme. Do not add custom tooltips. |

### 2 Operable

| SC | Level | Name | In a Stadt Wien prototype |
| --- | --- | --- | --- |
| 2.1.1 | A | Keyboard | Theme for components. You: interactions only on real links and buttons. Test. |
| 2.1.2 | A | No Keyboard Trap | Theme (modal, menu). Test. |
| 2.1.4 | A | Character Key Shortcuts | Do not add single-key shortcuts. |
| 2.2.1 | A | Timing Adjustable | You: no time limits in flows; if a session times out, plan a warning and extension. |
| 2.2.2 | A | Pause, Stop, Hide | You: no carousel `autoplay`; nothing moves on its own. |
| 2.3.1 | A | Three Flashes or Below Threshold | You: no flashing content. |
| 2.4.1 | A | Bypass Blocks | You: `skip-link` first, `main id="content"`. |
| 2.4.2 | A | Page Titled | You: a descriptive `<title>`. |
| 2.4.3 | A | Focus Order | You: logical DOM order. Test. |
| 2.4.4 | A | Link Purpose (In Context) | You: link texts name the destination. |
| 2.4.5 | AA | Multiple Ways | Site level: header search and menu. Keep the full header. |
| 2.4.6 | AA | Headings and Labels | You: headings and labels describe the content. |
| 2.4.7 | AA | Focus Visible | Theme. Never override focus styles. |
| 2.4.11 | AA | Focus Not Obscured (Minimum), new in 2.2 | Theme. Do not add sticky or fixed elements. |
| 2.5.1 | A | Pointer Gestures | Theme (carousel has buttons). Do not require swipes. |
| 2.5.2 | A | Pointer Cancellation | Theme. |
| 2.5.3 | A | Label in Name | You: an `aria-label`, if any, must contain the visible text. |
| 2.5.4 | A | Motion Actuation | Do not use device motion. |
| 2.5.7 | AA | Dragging Movements, new in 2.2 | Do not require dragging; `upload` has a button. |
| 2.5.8 | AA | Target Size (Minimum), new in 2.2 | Theme sizes its controls; do not shrink them, and do not crowd small links outside running text. The minimum is 24 by 24 CSS pixels. Test. |

### 3 Understandable

| SC | Level | Name | In a Stadt Wien prototype |
| --- | --- | --- | --- |
| 3.1.1 | A | Language of Page | You: `lang="de"` (or `en`). |
| 3.1.2 | AA | Language of Parts | You: `lang` on foreign-language phrases. |
| 3.2.1 | A | On Focus | Theme. No context change on focus. |
| 3.2.2 | A | On Input | You: filters and selects do not navigate by themselves; use a submit button, as the filter example pages do. |
| 3.2.3 | AA | Consistent Navigation | Theme: the same header and footer on every page. |
| 3.2.4 | AA | Consistent Identification | You: the same function gets the same label everywhere ("Antrag starten", "Kontakt"). |
| 3.2.6 | A | Consistent Help, new in 2.2 | You: contact in the same place on every page, the last content section, as in [examples.md](examples.md). |
| 3.3.1 | A | Error Identification | You: field `error` text plus `fehlerliste`. |
| 3.3.2 | A | Labels or Instructions | You: visible labels, required marking, format hints. |
| 3.3.3 | AA | Error Suggestion | You: error text says how to fix it. |
| 3.3.4 | AA | Error Prevention (Legal, Financial, Data) | You: a review step before submitting an application or payment. |
| 3.3.7 | A | Redundant Entry, new in 2.2 | You: do not ask for the same data twice in one flow; prefill or offer "same as above". |
| 3.3.8 | AA | Accessible Authentication (Minimum), new in 2.2 | You: no puzzles or memory tests at login; allow paste and password managers. |

### 4 Robust

| SC | Level | Name | In a Stadt Wien prototype |
| --- | --- | --- | --- |
| 4.1.2 | A | Name, Role, Value | Theme for `<wm-*>`. You: no clickable `div`s, no changed component markup. |
| 4.1.3 | AA | Status Messages | Theme for `meldung` and result counts in `fetch`. You: use those patterns for status text. |

## Beyond AA

AAA is not required. One AAA criterion matches the city's own rule: 3.1.5 Reading Level asks for text at lower-secondary level, and Leicht verständliche Sprache asks for B1 ([voice.md](voice.md)). Write to B1 anyway.

## In the handoff

Add an accessibility block:

- what you checked in the prototype (the 15 points above)
- every media item that still needs captions, audio description or a transcript
- the open manual tests: keyboard, NVDA, JAWS, VoiceOver, TalkBack, no JavaScript, 200 % zoom, 320 px reflow, text spacing
- that the prototype makes no WCAG conformance claim
