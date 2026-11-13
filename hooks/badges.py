"""Support badges and the generated support matrix.

Pages mark support status with HTML-comment shortcodes, so the badge markup
lives in one place and every page renders it identically:

    <!-- md:pssgen 2.2.0 -->        PSSGen supports the feature since v2.2.0
    <!-- md:pssgen-unsupported -->  PSSGen does not support the feature yet
    <!-- md:lrm 2.1 -->             the feature needs PSS LRM v2.1 or later
    <!-- md:support-matrix -->      (support-matrix.md only) the generated table

A badge belongs to the nearest heading above it. Headings that carry badges
must declare an explicit anchor (`## Title {#anchor}`) so the support matrix
can link to them; a missing anchor is reported as a warning, which fails
`mkdocs build --strict`.
"""

import logging
import posixpath
import re

log = logging.getLogger("mkdocs.hooks.badges")

SHORTCODE = re.compile(r"<!-- md:([\w-]+)(?: ([^<>]*?))? -->")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
EXPLICIT_ID = re.compile(r"\s*\{#([\w-]+)\}\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
TITLE = re.compile(r"^title:\s*(.+?)\s*$", re.MULTILINE)

MATRIX_PAGE = "support-matrix.md"
LEGEND_PAGE = "index.md"

_nav_pages = []


def _badge(icon, color, href, title, text):
    return (
        '<span class="mdx-badge"><span class="mdx-badge__icon">'
        f"[:material-{icon}:{{.{color}}}]({href} '{title}')"
        f'</span><span class="mdx-badge__text">{text}</span></span>'
    )


def _render(name, arg, src_uri):
    legend = posixpath.relpath(LEGEND_PAGE, posixpath.dirname(src_uri) or ".")
    href = f"{legend}#symbol"
    if name == "pssgen" and arg:
        return _badge("tag-check-outline", "green", href, "PSSGen: Minimum version", f"v{arg}")
    if name == "pssgen-unsupported":
        return _badge("tag-remove-outline", "red", href, "PSSGen: Not supported yet", "Not supported yet")
    if name == "lrm" and arg:
        return _badge("book-check-outline", "green", href, "LRM: Minimum version", f"v{arg}")
    return None


def _scan(src_uri, markdown):
    """Yield (heading_text, anchor, badge_shortcode) for badges outside code and tables."""
    in_fence = False
    heading, anchor = None, None
    parents = {}  # heading level -> text, so a sub-heading is labeled with its section
    for line in markdown.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING.match(line)
        if m:
            level, text = len(m.group(1)), m.group(2)
            idm = EXPLICIT_ID.search(text)
            anchor = idm.group(1) if idm else None
            text = SHORTCODE.sub("", EXPLICIT_ID.sub("", text)).strip()
            parents = {k: v for k, v in parents.items() if k < level}
            parents[level] = text
            heading = " › ".join(v for k, v in sorted(parents.items()) if k > 1)
            if level == 1:
                anchor = ""  # the page title links to the page itself
            continue
        if line.lstrip().startswith("|"):
            continue  # summary tables repeat the badges of the sections they index
        for sc in SHORTCODE.finditer(line):
            if sc.group(1) in ("pssgen", "pssgen-unsupported", "lrm"):
                yield heading, anchor, sc.group(0)


def on_nav(nav, config, files):
    _nav_pages[:] = [p.file for p in nav.pages]
    return nav


def _matrix(files):
    rows = []
    for f in _nav_pages:
        if f.src_uri in (MATRIX_PAGE, LEGEND_PAGE):
            continue
        with open(f.abs_src_path, encoding="utf-8") as fh:
            src = fh.read()
        tm = TITLE.search(src)
        page_title = tm.group(1) if tm else f.src_uri
        features = {}
        missing = []
        for heading, anchor, code in _scan(f.src_uri, src):
            if anchor is None:
                if heading not in missing:
                    missing.append(heading)
                    log.warning("%s: badge under heading without {#anchor}: %s", f.src_uri, heading)
                continue
            key = (heading, anchor)
            features.setdefault(key, {"pssgen": [], "lrm": []})
            bucket = "lrm" if "md:lrm" in code else "pssgen"
            if code not in features[key][bucket]:
                features[key][bucket].append(code)
        for (heading, anchor), b in features.items():
            link = f.src_uri + (f"#{anchor}" if anchor else "")
            label = (heading or page_title).replace("|", "\\|")
            rows.append(
                f"| [{page_title}]({f.src_uri}) | [{label}]({link}) | "
                f"{' '.join(b['pssgen'])} | {' '.join(b['lrm'])} |"
            )
    head = "| Page | Feature | PSSGen | LRM |\n| :--- | :--- | :--- | :--- |"
    return head + "\n" + "\n".join(rows)


def on_page_markdown(markdown, page, config, files):
    src_uri = page.file.src_uri
    if page.file.src_uri == MATRIX_PAGE:
        markdown = markdown.replace("<!-- md:support-matrix -->", _matrix(files))

    def repl(m):
        name, arg = m.group(1), m.group(2)
        if name == "support-matrix":
            log.warning("%s: md:support-matrix is only expanded in %s", src_uri, MATRIX_PAGE)
            return ""
        out = _render(name, arg, src_uri)
        if out is None:
            log.warning("%s: unknown shortcode %s", src_uri, m.group(0))
            return m.group(0)
        return out

    if "mdx-badge" in markdown:
        log.warning("%s: raw badge HTML; use the md:pssgen / md:lrm shortcodes", src_uri)
    return SHORTCODE.sub(repl, markdown)
