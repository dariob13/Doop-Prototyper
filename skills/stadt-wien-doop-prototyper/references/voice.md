# Voice: how wien.gv.at writes

Write every visible word of a prototype in this voice: headings, teasers, button and link labels, alt texts, form labels, error messages. The rules come from three official sources, read on 2026-12-01:

- Leicht verständliche Sprache (LVS), the city's writing guide: <https://www.wien.gv.at/kontakt/leicht-verstaendliche-sprache-magistrat>, with its two detail pages [Wort- und Satzebene](https://www.wien.gv.at/kontakt/leitfaden-sprache-lvs-wortebene) and [Textebene](https://www.wien.gv.at/kontakt/leitfaden-sprache-lvs-textebene)
- Schreibweisen, the editorial style rules: <https://handbuch.wien.gv.at/redaktion/schreibweisen/>
- The example pages in [examples.md](examples.md), as proof of how the rules look on real pages

When a live page and these rules disagree, the rules win. Content rules from [SKILL.md](../SKILL.md) still apply: never invent facts, prices, phone numbers or opening hours.

## Who you write for

- Language level B1. LVS: "B1 ist ein Sprachniveau, das nicht von allen, aber von den meisten Personen verstanden wird. Es wird auch von Personen akzeptiert, die ein höheres Sprachniveau haben."
- The reader must understand the text on the first read. No Amtsdeutsch.
- Write from the reader's side: their need, their problem, their next step. "So einfach wie möglich und so fachlich wie nötig."
- Address the reader with "Sie". Use "wir" sparingly; LVS says that on a website it is often unclear who "wir" is. Name the department instead.
- Facts and legal details stay correct and complete. Simplify the words, not the content.

## Structure of a text

- Most important first. Legal basis and background go after the point.
  - Before: "Gemäß § 19 Gewerbeordnung (GewO) wird festgestellt, dass Frau X die Befähigung ... nicht besitzt."
  - After: "Frau X besitzt die Befähigung … nicht. Rechtsgrundlage: § 19 Gewerbeordnung (GewO)."
- One or two ideas per sentence. Few subordinate clauses.
- Short paragraphs, one topic each. Use lists instead of long running text.
- Headings and subheadings structure the page. For long pages use anchors (`anker`, `in-page-navigation`), never a table of contents.
- Put emphasis in bold, sparingly: "Ihr Termin ist am **Dienstag, 21. Mai 2024**." Necessary negations are bold too: "Rufen Sie **nicht** an. Die Abteilung ... kontaktiert Sie."
- No glossary at the end, no footnotes.
- Use pictures only when they support the text. LVS: "Auf wien.gv.at ist ein Bild alleine nicht barrierefrei." Everything an image says must also be in the text.

## Words and sentences

| Rule | Before | After |
| --- | --- | --- |
| Cut filler words | "es können aber nur", "sehr, besonders, völlig" | "es können nur", leave them out |
| Short words | abklären, Fortentwicklung | klären, Entwicklung |
| Common words | ersuchen, unterzeichnen, im Zuge der Untersuchung | bitten, unterschreiben, bei der Untersuchung |
| One-word verbs | "Wir setzen XY in Kenntnis." | "Wir informieren XY." |
| Verbs, not nouns | zur Auszahlung bringen, einer Prüfung unterziehen | auszahlen, prüfen |
| Active, especially for instructions | "Die Wiener Rettung ist zu kontaktieren, wenn ..." | "Kontaktieren Sie die Wiener Rettung, wenn ..." |
| No subjunctive | "Die Unterlagen wären an ... zu senden." / "Sollten Sie die e-card vergessen haben, ..." | "Senden Sie die Unterlagen an ..." / "Wenn Sie die e-card vergessen haben, ..." |
| Right modal verb or none | "Sie sollten sich unbedingt informieren, ob ..." | "Informieren Sie sich, ob ..." |
| Fewer negations | nicht zeitgerecht | zu spät |
| No set phrases | "Es wird daran erinnert, dass Sie keine Möglichkeit haben, ..." | "Sie haben keine Möglichkeit, ..." |
| Hyphenate long compounds where possible | Krankenhausaufenthalt, Biomasseanlagen | Krankenhaus-Aufenthalt, Biomasse-Anlagen |
| Also hyphenate hard-to-read short ones | Hitzeinsel, Bluttest | Hitze-Insel, Blut-Test |
| But not across a genitive s | Vereinsmitglieder | Mitglieder des Vereins |
| No metaphors, idioms or invented words | unter der Federführung von, auf Herz und Nieren geprüft | geleitet von, genau geprüft |
| Explain terms and give examples | "aktueller Lichtbildausweis" | "aktueller Lichtbildausweis, zum Beispiel Führerschein oder Reisepass" |
| Be concrete | soziales Netzwerk | Freund*innen, Familie, Bekannte |
| Replace "gegebenenfalls" with if-then | "gegebenenfalls Heiratsurkunde" | "Wenn Sie verheiratet sind: Heiratsurkunde" |

Use one term for one thing. No synonyms for variety: if the page says "Antrag", it says "Antrag" every time.

Dialect is rare. The Donaupark draft has a section called "Auch noch leiwand". Use dialect like that only when the brief or the live page does.

## Schreibweisen (house style)

### Numbers

- All numbers as digits, only "Null" is written out: "10 Jahre", "3-fach", "3 Uhr", "12-Jährige", "1980er-Jahre". The article "ein" or "eine" stays a word.
- Thousands with a dot, decimals with a comma: 23.486 · 23.486,50 · 1.000.000.
- Rows of numbers go in a table (`tabelle`), not in a sentence. Numbers in tables are right-aligned.
- Percent, per mille and degrees are written out ("20 Prozent"). Use percentages sparingly: "Ein Drittel" says more than "33 Prozent".
- "§" only with legal texts.

### Dates and times

- "1. April 2007" or "1.4.2007", never "01/04/2007". Months: Jänner, Februar, März, …; in tables "Jän., Feb., Mär., Apr., Mai, Jun., Jul., Aug., Sept., Okt., Nov., Dez.".
- Times as digits with "Uhr": "4.30 Uhr", "18.25 Uhr", "10 Uhr". In tables 4 digits: "04.30 Uhr".
- Periods with "von … bis", never a dash, because screen readers read dashes badly: "von 10 bis 18 Uhr", "von Montag bis Freitag". The Parken draft does it right: "Gilt von Montag bis Freitag (werktags) von 9 bis 22 Uhr".

### Money and units

- "Euro" and "Cent" after the amount, never "EUR" or "€": "7 Euro", "3,30 Euro", "100.000 Euro", "38 Cent". In a table the currency can go in the column header only.
- Units are written out in running text: Kilogramm, Liter, Quadratmeter, Kubikmeter. Abbreviations (kg, m2) only in tables or for many repeated values. The Donaupark draft: "circa 632.966 Quadratmeter".
- No "/" in text: write "und" or "oder".

### Phone, e-mail, addresses

- Phone and fax per ÖNORM A 1080, with +43 and a tap-to-call link (`tel:`). No brackets. The city's number is a group of 4 with the extension after a hyphen: "Telefon: +43 1 4000-81887". Label every number with "Telefon:", "Fax:" or "Mobil:".
- Link only the e-mail address itself: "E-Mail: [redaktion@wien.gv.at](mailto:redaktion@wien.gv.at)".
- Addresses as district, comma, street: "13., Maxingstraße 4/4/4". Every address gets a Stadtplan link. The live pages do this: "Nationalparkhaus, 22., Dechantweg 8" with the address linked to the Stadtplan.
- For external services and facilities, link to their own website instead of copying address and opening hours.
- Public transport: link the Wiener Linien with the text "Fahrplanauskunft". A short line is fine: "Erreichbar mit den Linien U4 und 13A, Haltestelle Pilgramgasse".

### Departments and people

- In a contact block, use the official long form with the MA code: "Stadt Wien - Integration und Diversität (MA 17)". If the name already contains "Wien", drop "Stadt Wien": "Wiener Wasser (MA 31)". Exception without hyphen: "Stadt Wien Kultur".
- In running text, use the short name: "Die Abteilung Integration und Diversität bietet …", "Das Marktamt kontrolliert …". Write "Magistratsabteilung", not "MA".
- Use the MA code once per page; that helps people find the page. Take the official names from the table on the Schreibweisen page. Do not guess them.
- Contact block format:

  ```
  Stadt Wien - Integration und Diversität (MA 17)
  Telefon: +43 1 4000-81510
  E-Mail: post@ma17.wien.gv.at
  ```

- People: first name and "Familienname" (never "Nachname"). No "Herr" or "Frau", no official titles. Academic titles abbreviated, with female forms such as "Mag.a", "Dr.in", "DSAin".
- Photo credit for MA 53 photos: "Stadt Wien/Vorname Nachname".

### Gender-fair language

All of these are equal and can be combined:

- Address everyone explicitly: "Liebe Wiener*innen, liebe intergeschlechtliche Menschen in Wien".
- Gender star: "Wiener*innen", "ein*e Architekt*in". The live pages use it throughout: "Bewohner*innen", "Anrainer*innen", "Bürger*innen-Beteiligung".
- Neutral words: "Alle Menschen, die in Wien leben …", "Pflegekraft", "Leitung", "Studierende", "die Person".
- Rephrase: "Radfahrer*innen" becomes "wer mit dem Rad fährt".

When you list genders, the categories are: weiblich, männlich, divers, inter, offen, ohne Geschlechtseintrag, keine Angabe.

### Abbreviations and foreign words

- Abbreviations that are spoken as written are fine without explanation: PDF, Pkw, EU, PC, WC.
- Always write out: "zum Beispiel" (not "z.B."), "beziehungsweise" (not "bzw."), "und so weiter" (not "usw."), "Wiener" (not "Wr.").
- Uncommon abbreviations: long form first, abbreviation in brackets, then the abbreviation: "Kohlenstoffdioxid (CO2)", then "CO2".
- In headings, teasers and tables the long form may be dropped for space.
- Common anglicisms are fine ("E-Mail"). Uncommon English terms get explained or translated. Mark foreign-language phrases in the HTML with `lang` (see [accessibility.md](accessibility.md)).
- Quotation marks only for literal quotes.

## Copy for page elements

Patterns taken from the example pages:

- **H1**: the topic as a noun ("Wohnen", "Parken", "Radfahren") or the task in full ("Parkpickerl für Bewohner*innen im Wohnbezirk", "UFO-Landeplatz beantragen"). News headlines state the fact: "Zukunftsfitte Gumpendorfer Straße - Kostenschonende Einzelmaßnahmen".
- **Stage intro** (image stage only): one or two plain sentences. Klima: "Wien soll ab 2040 klimaneutral sein. Die Stadt will den Treibhausgasausstoß reduzieren und die Menschen in Wien vor den Folgen der Klimakrise schützen."
- **H2**: a short noun ("Aktuelles", "Veranstaltungen", "Kontakt", "Amtswege") or the reader's question ("Wo muss ich fürs Parken zahlen?", "Wie zahle ich fürs Parken?", "Noch Fragen?").
- **News lead**: the core news in short sentences. Gumpendorfer Straße: "Die Neugestaltung der Gumpendorfer Straße wird verschoben. Punktuelle Begrünungen und Verkehrsmaßnahmen erfolgen trotzdem. Die langfristige Vision bleibt bestehen."
- **Card teaser**: one sentence that tells the reader what they can do. Parken: "Mit einem Parkschein dürfen Sie in Kurzparkzonen und Geschäftsstraßen für die maximal erlaubte Dauer parken."
- **Link and CTA labels** name the destination: "Zum Klimafahrplan", "Zum Bericht", "Mehr Veranstaltungen rund ums Klima", "Antrag starten". Avoid a bare "Mehr erfahren" or "Hier": a screen reader lists links out of context.
- **Procedure pages**: the checklist starts "Für den Online-Antrag benötigen Sie:", followed by a list. The H2 sections keep the fixed order from [examples.md](examples.md).
- **Tips** start with "Tipp:" ("Tipp: Sie können die Gültigkeit Ihres Parkpickerls online abfragen").
- **Contact headings**: "Kontakt", "Fragen, Wünsche, Anliegen?", "Noch Fragen?".
- **Error messages** say what is wrong and how to fix it, in one or two sentences, addressed with "Sie".

## English pages

Only when the brief asks for English (wien.gv.at English edition):

- British English. Dates "20 May 2006". Times "9 am to 3 pm", "12 noon", "12 midnight".
- Headings in sentence case: capitalise the first word and proper names only.
- "Mr" and "Ms" without a full stop.
- Addresses: postcode and city first, then the street: "1010 Vienna, Postgasse 5".
- Numbers as "1,000,000.00", amounts as "1,000,000.00 Euro". Numbers 1 to 12 are written as words.
- Units written out ("square metres", "kilogrammes"), temperatures as "+10℃".
- Departments: "Municipal Department 57 - Promotion and Coordination of Women's Issues (MA 57)".
- Set `lang="en"` on the page.

## Check before handoff

- Could a B1 reader understand every sentence on the first read?
- Is the most important information first in every section?
- Are numbers, dates, times, money and phone numbers in house style?
- Do link labels name their destination?
- Are department names official, and are all facts sourced or marked `[prüfen]`?
