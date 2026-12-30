"""Support badges and the generated support matrix (Python-Markdown extension).

Pages mark support status with HTML-comment shortcodes, so the badge markup
lives in one place and every page renders it identically:

    <!-- md:pssgen 2.2.0 -->        PSSGen supports the feature since v2.2.0
    <!-- md:pssgen-unsupported -->  PSSGen does not support the feature yet
    <!-- md:lrm 2.1 -->             the feature needs LRM 2.1 or later
    <!-- md:support-matrix -->      (support-matrix.md only) the generated table
    <!-- md:support -->             (in a table row) the badges of the section that the
                                    first link of the row points to

A badge belongs to the nearest heading above it. Headings that carry badges
must declare an explicit anchor (`## Title {#anchor}`) so the support matrix
can link to them.

Authoring mistakes (unknown shortcode, badge under a heading without an
anchor, pasted badge HTML) raise BadgeError, which stops the build: Zensical
does not route extension warnings into `--strict`.

The badge links point at the legend relative to the page being rendered, and
the matrix needs the navigation, so the extension reads both from Zensical's
rendering context. Zensical does not run MkDocs hooks, hence an extension.
"""

import os
import posixpath
import re

from markdown import Extension
from markdown.preprocessors import Preprocessor

SHORTCODE = re.compile(r"<!-- md:([\w-]+)(?: ([^<>]*?))? -->")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
EXPLICIT_ID = re.compile(r"\s*\{#([\w-]+)\}\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
TITLE = re.compile(r"^title:\s*(.+?)\s*$", re.MULTILINE)

ROW_LINK = re.compile(r"\]\(([\w./-]+\.md)#([\w-]+)[^)]*\)")
SUPPORT = "<!-- md:support -->"

MATRIX_PAGE = "support-matrix.md"
LEGEND_PAGE = "index.md"
BADGES = ("pssgen", "pssgen-unsupported", "lrm")

# (LRM version, PSSGen version, no PSSGen support, text of that badge, header of the support matrix)
TEXTS = {
    "en": ("LRM: Minimum version", "PSSGen: Minimum version", "PSSGen: Not supported yet",
           "Not supported yet", "| Page | Feature | LRM | PSSGen |"),
    "zh-Hant": ("LRM：最低版本", "PSSGen：最低版本", "PSSGen：尚未支援",
                "尚未支援", "| 頁面 | 功能 | LRM | PSSGen |"),
}


def _texts(config):
    return TEXTS.get((config.get("theme") or {}).get("language"), TEXTS["en"])


class BadgeError(Exception):
    """A page uses the badge shortcodes incorrectly."""


def _badge(icon, color, href, title, text):
    return (
        '<span class="mdx-badge"><span class="mdx-badge__icon">'
        f"[:material-{icon}:{{.{color}}}]({href} '{title}')"
        f'</span><span class="mdx-badge__text">{text}</span></span>'
    )


def _render(name, arg, src_uri, texts):
    lrm, pssgen, unsupported, unsupported_text, _ = texts
    legend = posixpath.relpath(LEGEND_PAGE, posixpath.dirname(src_uri) or ".")
    href = f"{legend}#symbol"
    if name == "pssgen" and arg:
        return _badge("tag-check-outline", "green", href, pssgen, f"v{arg}")
    if name == "pssgen-unsupported" and not arg:
        return _badge("tag-remove-outline", "red", href, unsupported, unsupported_text)
    if name == "lrm" and arg:
        return _badge("book-check-outline", "green", href, lrm, f"v{arg}")
    return None


def _heading_badges(markdown, anchor):
    """The badges directly under the heading `anchor`; None if there is no such heading."""
    in_fence, found = False, False
    codes = []
    for line in markdown.splitlines():
        if not found:
            if FENCE.match(line):
                in_fence = not in_fence
            m = None if in_fence else HEADING.match(line)
            found = bool(m and (m.group(2).rstrip().endswith(f"{{#{anchor}}}")))
            continue
        if SHORTCODE.sub("", line).strip():
            break
        codes += [m.group(0) for m in SHORTCODE.finditer(line)]
    return codes if found else None


def _row_support(line, src_uri, config):
    """Replace `md:support` in a table row; return (line, error)."""
    m = ROW_LINK.search(line)
    if not m:
        return line, f"{src_uri}: md:support needs a table row with a link to a section: {line}"
    docs = os.path.join(config.get("root_dir") or ".", config.get("docs_dir") or "docs")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(src_uri), m.group(1)))
    path = os.path.join(docs, target)
    codes = None
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            codes = _heading_badges(fh.read(), m.group(2))
    if not codes:
        return line, f"{src_uri}: md:support: no badges under {m.group(1)}#{m.group(2)}"
    return line.replace(SUPPORT, " ".join(codes)), None


def _scan(markdown):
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
            if sc.group(1) in BADGES:
                yield heading, anchor, sc.group(0)


def _nav_pages(items):
    """Source paths of the navigation, in navigation order."""
    for item in items or ():
        url = item.get("url")
        if url and url.endswith(".md") and "://" not in url:
            yield url
        yield from _nav_pages(item.get("children"))


def _matrix(config):
    docs = os.path.join(config.get("root_dir") or ".", config.get("docs_dir") or "docs")
    rows, errors = [], []
    for src_uri in _nav_pages(config.get("nav")):
        if src_uri in (MATRIX_PAGE, LEGEND_PAGE):
            continue
        with open(os.path.join(docs, src_uri), encoding="utf-8") as fh:
            src = fh.read()
        tm = TITLE.search(src)
        page_title = tm.group(1) if tm else src_uri
        features = {}
        for heading, anchor, code in _scan(src):
            if anchor is None:
                msg = f"{src_uri}: badge under heading without {{#anchor}}: {heading}"
                if msg not in errors:
                    errors.append(msg)
                continue
            bucket = "lrm" if "md:lrm" in code else "pssgen"
            codes = features.setdefault((heading, anchor), {"pssgen": [], "lrm": []})[bucket]
            if code not in codes:
                codes.append(code)
        for (heading, anchor), b in features.items():
            link = src_uri + (f"#{anchor}" if anchor else "")
            label = (heading or page_title).replace("|", "\\|")
            rows.append(
                f"| [{page_title}]({src_uri}) | [{label}]({link}) | "
                f"{' '.join(b['lrm'])} | {' '.join(b['pssgen'])} |"
            )
    if errors:
        raise BadgeError("\n".join(errors))
    head = _texts(config)[-1] + "\n| :--- | :--- | :--- | :--- |"
    return head + "\n" + "\n".join(rows)


def _context(md):
    try:
        from zensical.extensions.context import ContextPreprocessor
    except ImportError:
        ctx = None
    else:
        ctx = ContextPreprocessor.from_markdown(md)
    if ctx is None:
        raise BadgeError("pss_badges needs Zensical's rendering context (page path, nav)")
    return ctx


class BadgePreprocessor(Preprocessor):
    def run(self, lines):
        ctx = _context(self.md)
        src_uri = ctx.page.path.replace(os.sep, "/")
        text = "\n".join(lines)
        errors = []

        if "mdx-badge" in text:
            errors.append(f"{src_uri}: raw badge HTML; use the md:pssgen / md:lrm shortcodes")
        if src_uri == MATRIX_PAGE:
            text = text.replace("<!-- md:support-matrix -->", _matrix(ctx.config))

        if SUPPORT in text:
            rows = text.split("\n")
            for i, row in enumerate(rows):
                if SUPPORT in row and row.lstrip().startswith("|"):
                    rows[i], error = _row_support(row, src_uri, ctx.config)
                    if error:
                        errors.append(error)
            text = "\n".join(rows)

        def repl(m):
            name, arg = m.group(1), m.group(2)
            if name == "support-matrix":
                errors.append(f"{src_uri}: md:support-matrix is only expanded in {MATRIX_PAGE}")
                return ""
            out = _render(name, arg, src_uri, _texts(ctx.config))
            if out is None:
                errors.append(f"{src_uri}: unknown or malformed shortcode {m.group(0)}")
                return m.group(0)
            return out

        text = SHORTCODE.sub(repl, text)
        if errors:
            raise BadgeError("\n".join(errors))
        return text.split("\n")


class BadgeExtension(Extension):
    def extendMarkdown(self, md):
        # Runs before the raw-HTML block stash (20), which would swallow a
        # shortcode standing on its own line, and after top-level fenced code
        # (superfences, 25) is stashed, so code blocks are left untouched.
        md.preprocessors.register(BadgePreprocessor(md), "pss_badges", 24)


def makeExtension(**kwargs):
    return BadgeExtension(**kwargs)
