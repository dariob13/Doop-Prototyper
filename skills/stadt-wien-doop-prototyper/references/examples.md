# Example pages (Musterseiten)

wien.gv.at has one corporate design. Every page is built from the same patterns and follows the same layout logic, so a new page should look like a sibling of the pages below, not like a fresh design. Before you plan a page, pick the closest example here and copy its section order. Then fetch each pattern the normal way ([handbuch-fetch.md](handbuch-fetch.md)).

Source: the handbook's sample pages at <https://handbuch.wien.gv.at/pattern-library/musterseiten/>, read on 2026-12-01 (Handbuch 2.11.0, theme v2.10.0). The handbook says: "Diese Musterseiten dienen zur Orientierung, wie Übersichtsseiten, Detailseiten, Amtswege, Veranstaltungen et cetera gestaltet werden können." Pages marked Entwurf are internal drafts on the handbook. The others are live wien.gv.at pages. Both count as inspiration. Open the page before you rely on a sequence; the handbook can change them.

Each table lists the regions in page order. "Pattern" is the slug from [pattern-index.md](pattern-index.md), plus the variant name where it matters.

## What every page has in common

1. `header` (variant "Header wien.gv.at") and, before it, the `skip-link`.
2. `stage`. Almost always "Stage mit Titel": just the H1, no image. Only the start page and a few first-level topic pages use an image stage.
3. A `tag` list directly under the stage ("Tags unter der Stage"). On second-level and detail pages the first tag points back to the parent channel and carries the `chevron-left` icon, for example "Verkehr" on the Parken page. There are no breadcrumbs.
4. Content in `section`s. Sections alternate between white ("Section ohne Hintergrund") and grey ("Section mit Hintergrund", `highlight`). Running text sits in a section with `contentsize="text"`; card grids and carousels use the full width.
5. A contact card as the last content block, in a grey section (`kontakt`, inside a `grid` with `size="l"`). Headings seen: "Kontakt", "Fragen, Wünsche, Anliegen?", "Noch Fragen?".
6. `footer` (variant "Footer wien.gv.at").

Live pages also end `main` with an `akkordeon` titled "Diesen Inhalt teilen", "Diesen Inhalt einbetten" and "Informationen zum Inhalt". That block comes from the CMS. Add it only when you prototype an existing live page that has it.

## Übersichtsseiten (overview pages)

### Startseite wien.gv.at (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/startseite/>. Use it for a portal or entry page.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | Icon tags for top tasks (Amtswege, Stadtplan, Bezirke, …) | `tag` "Tags über Stage", with `amtswege` and `pin` icons |
| 2 | Rotating headline stories, each with H1 and link | `stage` "Stage mit Karussell" (`karussell` "Karussell in Stages") |
| 3 | "Häufig gesuchte Amtswege": 10 links, then a CTA | `section` + `quicklink-liste` "2 Spalten" + `hervorgehobener-link` |
| 4 | "Aktuelles": 6 news cards, then a CTA | `section` + `grid size="m"` + `card` (teaser, `blocklink`) |
| 5 | "Podcast": coloured highlight box | `section` + `hervorhebung` (Morgenrot) |
| 6 | "Veranstaltungen": one large event card and one card with an event list | `section highlight` + `grid size="l"` + `card size="l"` + `liste` "Event-Feed" |
| 7 | "Services": 8 small cards | `section` + `karussell` "Karussell mit kleinen Cards" |
| 8 | One full-width responsive card | `section` + `card size="full-responsive"` |

### 1. Ebene mit Media-Stage (live): Klima

<https://www.wien.gv.at/umwelt/klima>. Use it for a first-level topic with a strong image.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1, intro sentence, image, one link | `stage` "Stage mit Headerbild, Titel und hervorgehobenem Link" |
| 2 | Topic tags | `section contentsize="full"` + `tag` list |
| 3 | Short intro text | `section contentsize="text"` |
| 4 | "Aktuelles": 5 news cards | `section` + `karussell` "Karussell mit mittleren Cards" |
| 5 | Two link cards side by side ("Ausgewählte Klima-Projekte", "Wiener Klima-Themen") | `section highlight="nebelgrau"` + `grid size="l"` + `card` with `liste` |
| 6 | "Veranstaltungen": one card, one event-list card | `section` + `grid size="l"` + `card` + `liste` "Event-Feed" |
| 7 | Three document cards, each with a CTA | `grid size="m"` + `card` + `hervorgehobener-link` "in Card" |
| 8 | "Wie Wien seine Klimaziele erreichen will": two cards | `section highlight="nebelgrau"` + `grid size="l"` + `card` |
| 9 | Quote | `section contentsize="text"` + `zitat` |
| 10 | Contact | `section highlight` + `grid size="l"` + `kontakt` |

### 1. Ebene ohne Media-Stage (Entwurf): Wohnen

<https://handbuch.wien.gv.at/pattern-library/musterseiten/wohnen/>. The default first-level topic page.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 only | `stage` "Stage mit Titel" |
| 2 | 9 top-task tags | `section` + `tag` "Tag-Liste" |
| 3 | Two large cards, each an H2 with sub-topics and tags ("Wohnung finden", "Bauen") | `section highlight="nebelgrau"` + `grid size="l"` + `card size="l"` + `tag` "Tag in einer Card" |
| 4 | 6 news and topic cards | `section` + `grid size="m"` + `card size="m"` `blocklink` |
| 5 | "Fragen, Wünsche, Anliegen?" | `section highlight="nebelgrau"` + `grid size="l"` + `kontakt` |

### 2. Ebene: Parken (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/parken/>. A second-level topic with a task focus.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 only | `stage` "Stage mit Titel" |
| 2 | Back tag "Verkehr" plus 9 sub-topic tags | `section` + `tag` list (first tag with `chevron-left`) |
| 3 | Two questions as large cards: "Wo muss ich fürs Parken zahlen?", "Wie zahle ich fürs Parken?" (the second contains a table) | `section highlight` + `grid size="l"` + `card size="l"` + `tabelle` "Tabelle in Card" + `tag` |
| 4 | "Kurzparkzonen" map | `section` + `map` |
| 5 | "Parken für ...": audience links | `section contentsize="text"` + `quicklink-liste` |
| 6 | Two cards: "Abgeschleppt", "Parkgaragen & Park-and-Ride" | `section highlight` + `grid size="l"` + `card` |
| 7 | Info phone card | `section` + `grid size="l"` + `card size="l"` |
| 8 | "Noch Fragen?" | `section highlight` + `kontakt` |

### 2. Ebene: Radfahren (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/radfahren/>

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 only | `stage` "Stage mit Titel" |
| 2 | One tag ("Radwege im Stadtplan") | `section` + `tag` |
| 3 | Two large cards: "Route planen", "Radtouren und Mountainbiken" | `section` + `grid size="l"` + `card size="l"` |
| 4 | "Umleitungen im Radverkehr": one entry per diversion | `section contentsize="text"` + `akkordeon` |
| 5 | "Aktuelles": cards with a category chip | `section` + `karussell` + `card size="m"` + `chip` (Frischgrün) |
| 6 | "Planung und Konzepte": 3 cards | `section` + `grid size="m"` + `card size="m"` |
| 7 | "Amtswege": one-column link list | `section contentsize="text"` + `quicklink-liste` (`cols="1"`) |
| 8 | "Fragen, Wünsche, Anliegen?" | `section highlight` + `kontakt` |

### Filter pages (live): Kindergarten, Stadtplanung

<https://www.wien.gv.at/bildung/kindergarten-suche> and <https://www.wien.gv.at/stadtplanung/vorhaben-und-projekte>. Use them for a search or directory.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 only | `stage` "Stage mit Titel" |
| 2 | Back tag plus one related tag | `section contentsize="full"` + `tag` list |
| 3 | Search field, dropdown filters, submit button | `section` + `input` + `filter` "Filter erweitert mit Dropdown" + `button` "Button primär" |
| 4 | Hint box | `section contentsize="text"` + `hervorhebung` (Nebelgrau) + `details` |
| 5 | Result count as H2 ("Zeige 213 Ergebnisse"), results as list or map tabs | `fetch` + `reiter` (tabs "Kacheln" and "Karte") + `chip` |
| 6 | Contact | `section highlight` + `kontakt` |

In a prototype the results are static, so mark them as simulated.

## Detailseiten (detail pages)

### Detailseite Park (Entwurf): Donaupark

<https://handbuch.wien.gv.at/pattern-library/musterseiten/donaupark/>. Use it for a place, facility or venue.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 only | `stage` "Stage mit Titel" |
| 2 | Parent tags ("Freizeit", "Parks im 22. Bezirk") | `section` + `tag` list |
| 3 | Fact box: location with map link, size, offers, download, phone, plus a video | `section` + `infobox` "Horizontale Infobox mit Video" (icons `pin`, `info`, `download`, `telefon`) |
| 4 | Running text with H2s ("Spiel- und Sportplätze", "Sehenswürdigkeiten", …) | `section contentsize="text"` |
| 5 | Image carousel | `section` + `galerie` |
| 6 | "Weiterführende Informationen" | `section contentsize="text"` + `quicklink-liste` (`cols="1"`) |
| 7 | Related cards ("Auch noch leiwand") | `section` + `karussell` "Karussell mit mittleren Cards" |

### Projekt (live): Altes Landgut

<https://www.wien.gv.at/stadtplanung/altes-landgut>. Use it for an urban development or construction project: stage title, back tag "Vorhaben und Projekte", `infobox` with image gallery ("Horizontale Infobox mit Galerie"), then H2 sections such as "Projektstand", "Beteiligung", "Downloads", "Karte", and a newsletter card next to the contact.

### News (live): Gumpendorfer Straße

<https://www.wien.gv.at/mariahilf/gumpendorfer-strasse>. Use it for a news article.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | Headline as H1 | `stage` "Stage mit Titel" |
| 2 | Back tag to the district ("Mariahilf") plus one tag | `section contentsize="full"` + `tag` list |
| 3 | Lead paragraph | `section contentsize="text"` (or `vorspann`) |
| 4 | Article with H2s, quotes and an image | `section contentsize="text"` + `zitat` + `bild` "Bild mit Beschreibung" |
| 5 | Contact and newsletter cards | `section highlight` + `grid size="l"` + `kontakt` + `newsletter` "Newsletter Card" |

### Veranstaltung (live): Nationalpark Donau-Auen

<https://www.wien.gv.at/umwelt/nationalpark-donau-auen>. Use it for an event or excursion: stage title, back tag, `infobox` "Horizontale Infobox mit Galerie" (type, address with map link, price "Gratis", travel link, external site), an "Anreise" section, then contact and a newsletter card.

## Amtswege (official procedures)

### Amtsweg Parkpickerl (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/parkpickerl/>. Use it for every procedure page (apply, register, report). The H2 list below is the fixed procedure structure; keep it in this order.

| # | Region | Pattern |
| --- | --- | --- |
| 1 | H1 = the task ("Parkpickerl für Bewohner*innen im Wohnbezirk") | `stage` "Stage mit Titel" |
| 2 | Back tag "Verkehr", tag "Parken" | `section` + `tag` list |
| 3 | Service notice, for example planned maintenance | `section contentsize="text"` + `meldung` |
| 4 | "Für den Online-Antrag benötigen Sie:" checklist and the start button "Antrag starten" | `section contentsize="text"` + `card size="full"` + `button`; a tip in `hervorhebung` (Wasserblau) |
| 5 | In-page navigation over the H2 sections | `in-page-navigation` |
| 6 | H2 sections in this order: Allgemeine Informationen · Datenschutz · Voraussetzungen · Fristen und Termine · Zuständige Stelle · Erforderliche Unterlagen · Kosten und Zahlung · Formular · Zusätzliche Informationen | running text, `liste`, `tag`, `hervorhebung` (Wasserblau for tips, Goldgelb for warnings) |
| 7 | Contact | `section highlight` + `card size="l"` (`kontakt`) |

## Formulare (form flows)

### Formular Flow: Einstieg Amtsweg (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/ufo/>. Same structure as the Amtsweg page above ("UFO-Landeplatz beantragen"). It shows that a form always starts from a procedure page with the checklist, the start button and the fixed H2 sections.

### Formular Flow: Einstieg Mein Wien (Entwurf)

<https://handbuch.wien.gv.at/pattern-library/musterseiten/ufo-landeplatz/>. The step after login: stage title, a text section "Für Ihren Online-Antrag brauchen Sie:", a start `button`, and a prominent `hervorhebung` (`type="prominent"`, Flieder-light). For the form steps themselves use `fortschrittsanzeige`, the field patterns (`input`, `textfeld`, `select`, `radio`, `checkbox`, `upload`), `formular-layouts` and `fehlerliste`.

## Which example for which brief

| Brief | Start from |
| --- | --- |
| Portal or entry page | Startseite |
| Broad topic (Wohnen, Bildung, Umwelt) | Wohnen; Klima if there is a good image |
| Sub-topic with tasks (Parken, Radfahren) | Parken or Radfahren |
| Search, directory, list of locations | Kindergarten or Stadtplanung filter page |
| Park, pool, facility, venue | Donaupark |
| Construction or development project | Altes Landgut |
| News article | Gumpendorfer Straße |
| Event, excursion | Nationalpark Donau-Auen |
| Apply for, register, report something | Parkpickerl, then the form flow pages |

## What not to copy from live pages

The live pages are proof of layout, not a source of markup. Take the markup from the handbook pattern pages.

- Live pages use `<wm-figure>` for images. It is not a handbook pattern (see "Not patterns" in [pattern-index.md](pattern-index.md)). Use `bild` instead.
- Live markup carries CMS extras such as inline CSS variables (`--card-header-justify`, `--stage-margin-large`) and attributes like `flipcardaxis`. Leave them out unless the handbook example has them. `scripts/check_frame.py` flags them.
- Live copy is not always perfect. The Parkpickerl draft says "Wir ersuchen um Verständnis"; [voice.md](voice.md) says "bitten", not "ersuchen". The writing rules win.

## Layout rules the examples agree on

- One H1, in the stage. Section titles are H2. Card titles are H3, except when the card is the only heading in its section (two-card grids use H2 in the cards).
- Tasks come before news. On topic pages the top tasks (tags, quicklinks, task cards) sit above "Aktuelles".
- Grey and white sections alternate. Two grey sections are never adjacent.
- Two big things side by side: `grid size="l"`. Three: `grid size="m"`. Many small teasers: a carousel.
- Lists of links in text width use `quicklink-liste`. A row of CTAs under a card grid uses `hervorgehobener-link`.
- Colour comes from the patterns' own options (highlight sections, `hervorhebung` colours, chips). A topic never gets its own colour scheme.
