#!/usr/bin/env python3
"""Check a prototype frame's HTML against references/allowlist.json.

    python3 -I scripts/check_frame.py frame.html [more.html ...]
    cat frame.html | python3 -I scripts/check_frame.py -

Exit code 1 when any ERROR is found. Warnings need a look but do not fail.

ERROR  a custom element that is not a documented handbook pattern tag
ERROR  an attribute on a <wm-*> tag that no handbook example uses
ERROR  a class that no handbook example uses
ERROR  a <wm-icon iconid> that is not in the theme's icon set
ERROR  a handbook pictogram or illustration <img> whose URL is not in the catalogs
ERROR  a <style> element, or a stylesheet / script that is not the theme from assets.wien.gv.at
ERROR  a "Source:" comment that points at a slug that is not in the pattern list
ERROR  a wien.gv.at header (wm-header without microsite) on a page whose <html> lacks class "wien"
WARN   an enum value (color, size, kind, gap, ...) that no handbook example uses
WARN   an inline style attribute (allowed only when copied verbatim from the example)
WARN   an inline <script> (allowed only when copied verbatim from a handbook example)
INFO   labelled gaps (data-wm-gap) and the patterns cited in Source comments

Standard library only.
"""

import csv
import json
import re
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"
ALLOW = json.loads((REF / "allowlist.json").read_text(encoding="utf-8"))

# Attributes any element may carry. data-doop-* is written by Doop itself.
GLOBAL_ATTRS = re.compile(
    r"^(id|slot|lang|dir|hidden|role|tabindex|title|aria-[\w-]+|data-doop-[\w-]+|data-demo[\w-]*|data-wm-gap)$"
)
THEME_ORIGIN = "https://assets.wien.gv.at/theme/"
# Classes wien.gv.at and the handbook templates set on <html>. "wien" switches the
# theme to the wien.gv.at header layout (no nav band above the header, full-width
# search); without it the header renders like a microsite header.
HTML_CLASSES = {"wm-no-js", "wien"}
ASSET_PREFIX = "https://handbuch.wien.gv.at/look-and-feel/icons-und-illustrationen/"

TAG_RE = re.compile(r"<([a-zA-Z][\w-]*)((?:\s+[^\s=>/]+(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+))?)*)\s*/?>")
ATTR_RE = re.compile(r"([^\s=>/]+)(?:\s*=\s*(\"([^\"]*)\"|'([^']*)'|([^\s>]+)))?")


def catalog_urls():
    urls = set()
    for name in ("icon-catalog.tsv", "illustration-catalog.tsv"):
        path = REF / name
        if path.exists():
            with path.open(encoding="utf-8") as f:
                urls.update(row["url"] for row in csv.DictReader(f, delimiter="\t") if row.get("url"))
    return urls


ASSETS = catalog_urls()


def blank(m):
    return re.sub(r"[^\n]", " ", m.group(0))


def check(name, src):
    errors, warns, gaps, cited = [], [], [], set()
    line = lambda i: src.count("\n", 0, i) + 1

    def err(i, msg):
        errors.append(f"{name}:{line(i)}  ERROR  {msg}")

    def warn(i, msg):
        warns.append(f"{name}:{line(i)}  WARN   {msg}")

    for m in re.finditer(r"<!--\s*Source:\s*(\S+)", src):
        url = m.group(1)
        slug = re.search(r"^https://handbuch\.wien\.gv\.at/pattern-library/patterns/(.+?)/?$", url)
        template = re.search(r"^https://handbuch\.wien\.gv\.at/pattern-library/templates/patterns/([^/]+)/", url)
        if slug and slug.group(1) in ALLOW["patterns"]:
            cited.add(slug.group(1))
        elif template:
            # Full-page examples (header, vorspann, ...) live on handbook template pages.
            cited.add(f"template:{template.group(1)}")
        else:
            err(m.start(), f'Source comment cites "{url}", which is not a handbook pattern or template page')

    # Blank out comments and script/style bodies so their contents are not parsed as tags.
    body = re.sub(r"<!--[\s\S]*?-->", blank, src)
    body = re.sub(
        r"(<script\b[^>]*>)([\s\S]*?)(</script>)",
        lambda m: m.group(1) + re.sub(r"[^\n]", " ", m.group(2)) + m.group(3),
        body,
        flags=re.I,
    )
    body = re.sub(
        r"(<style\b[^>]*>)([\s\S]*?)(</style>)",
        lambda m: m.group(1) + re.sub(r"[^\n]", " ", m.group(2)) + m.group(3),
        body,
        flags=re.I,
    )

    html_classes, portal_header_at = None, None
    for m in TAG_RE.finditer(body):
        tag, at = m.group(1).lower(), m.start()
        attrs = {}
        for a in ATTR_RE.finditer(m.group(2) or ""):
            attrs[a.group(1).lower()] = next((g for g in a.group(3, 4, 5) if g is not None), "")

        if tag == "html":
            html_classes = set(attrs.get("class", "").split())
        if tag == "wm-header" and "microsite" not in attrs and portal_header_at is None:
            portal_header_at = at

        if "-" in tag:
            spec = ALLOW["tags"].get(tag)
            if not spec:
                why = (
                    "it exists in the theme bundle but is not a documented handbook pattern"
                    if tag in ALLOW["undocumentedThemeElements"]
                    else "it is not a handbook pattern tag"
                )
                err(at, f"<{tag}>: {why}")
                continue
            for k, v in attrs.items():
                if GLOBAL_ATTRS.match(k) or k in ("class", "style"):
                    continue
                if k not in spec["attributes"]:
                    err(at, f"<{tag} {k}>: no handbook example uses this attribute")
                    continue
                seen = spec["values"].get(k)
                if seen and v and v not in seen:
                    warn(at, f'<{tag} {k}="{v}">: value not in any example (seen: {", ".join(seen)}). '
                             "Confirm it on the pattern's property table")
            if tag == "wm-icon" and "iconid" in attrs and attrs["iconid"] not in ALLOW["icons"]:
                err(at, f'<wm-icon iconid="{attrs["iconid"]}">: not in the theme icon set. '
                        "Use a handbook pictogram <img> instead (see icons-illustrations.md)")

        for c in attrs.get("class", "").split():
            if tag == "html" and c in HTML_CLASSES:
                continue
            if c not in ALLOW["classes"]:
                err(at, f'class "{c}" on <{tag}>: no handbook example uses it')
        if "style" in attrs and tag != "html":
            warn(at, f"inline style on <{tag}>: keep only if copied verbatim from the example (image URL changes allowed)")
        if "data-wm-gap" in attrs:
            gaps.append(f"{name}:{line(at)}  GAP    {attrs['data-wm-gap'] or '(unlabelled)'}")

        if tag == "img" and attrs.get("src", "").startswith(ASSET_PREFIX) and ASSETS and attrs["src"] not in ASSETS:
            err(at, f"<img src={attrs['src']}>: not in icon-catalog.tsv or illustration-catalog.tsv")
        if tag == "style":
            err(at, "<style> element: the theme CSS is the only styling allowed")
        if tag == "link" and "stylesheet" in attrs.get("rel", "").lower() and not attrs.get("href", "").startswith(THEME_ORIGIN):
            err(at, f"stylesheet {attrs.get('href')}: only the Wiener Melange theme CSS may be loaded")
        if tag == "script":
            if "src" in attrs and not attrs["src"].startswith(THEME_ORIGIN):
                err(at, f"script {attrs['src']}: only theme JS may be loaded")
            if "src" not in attrs:
                warn(at, "inline <script>: keep only if copied verbatim from a handbook example")

    if portal_header_at is not None and html_classes is not None and "wien" not in html_classes:
        err(portal_header_at, 'wien.gv.at header without <html class="wm-no-js wien">: the theme then renders '
                              "an empty band above the header and a narrow search field. See page-shell.md")

    if not cited:
        warns.append(f'{name}  WARN   no "<!-- Source: https://handbuch.wien.gv.at/pattern-library/patterns/<slug>/ -->" comments found')
    return errors, warns, gaps, cited


def main(argv):
    if not argv:
        print("usage: python3 -I scripts/check_frame.py <frame.html|-> [...]", file=sys.stderr)
        return 2
    failed = False
    for f in argv:
        src = sys.stdin.read() if f == "-" else Path(f).read_text(encoding="utf-8")
        errors, warns, gaps, cited = check("stdin" if f == "-" else f, src)
        for l in errors + warns + gaps:
            print(l)
        print(
            f"{f}: {len(errors)} error(s), {len(warns)} warning(s), {len(gaps)} gap(s). "
            f"Patterns cited: {', '.join(sorted(cited)) or 'none'}. "
            f"Allowlist: theme {ALLOW['themeVersion']}, generated {ALLOW['generated']}."
        )
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
