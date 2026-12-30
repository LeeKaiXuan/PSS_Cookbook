#!/usr/bin/env python3
"""Check the Chinese pages (docs-zh/) against the English ones (docs/) and build them into site/zh/.

    zensical build --clean --strict    first the English site: --clean empties site/
    python tools/build_zh.py           then the Chinese one

    --check           only check, do not build
    --prepare         check and write zensical.zh.toml, e.g., for `zensical serve -f zensical.zh.toml`
    --update PAGE...  record that these pages (e.g., learn/random.md) are up to date with the English ones

docs-zh/ holds the translated pages only. The Chinese site shows every other page in English, with
a note, and leaves it out of the search. See "Chinese version" in CONTRIBUTING.md.
"""
import argparse
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN, ZH = ROOT / "docs", ROOT / "docs-zh"
STAGE, CONFIG, SITE = ROOT / ".docs-zh-build", ROOT / "zensical.zh.toml", ROOT / "site" / "zh"

# Navigation sections; the label of a page is the title of its translation.
SECTIONS = {
    "Learn PSS": "PSS 入門", "Reference": "語法參考", "Recipes": "實用範例", "Literals": "常值",
    "Data Types": "資料型別", "Collections": "Collection", "Operators and Expressions": "運算子與運算式",
    "Activities": "Activity",
}
NOTE = '!!! note "本頁尚未翻譯，以下為英文版"\n'

FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
ANCHOR = re.compile(r'<h[2-6] id="([^"]+)"')
BADGE = re.compile(r"<!-- md:.*? -->")
LINK = re.compile(r"\]\(([^)\s]+)")
SOURCE = re.compile(r"^source: *(\w*) *\n", re.MULTILINE)
FRONT = re.compile(r"\A---\n(.*?)^---\n", re.MULTILINE | re.DOTALL)
TITLE = re.compile(r"^title: *(.+?) *$", re.MULTILINE)


def pages(root):
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*.md") if "includes" not in p.parts)


def blob(path):
    """The id that git gives to the content of the file."""
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:12]


def outline(text):
    """What both languages must share: headings, badges, code and link targets, each with its line."""
    res = {"headings": [], "code": [], "links": []}
    fence, start, block = None, 0, []
    for n, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if fence:
            if m and m.group(2).startswith(fence) and not m.group(3).strip():
                res["code"].append((start, "\n".join(block)))
                fence = None
            else:
                block.append(line)
            continue
        if m:
            # titles may be translated, the language and the line numbers may not
            fence, start = m.group(2), n
            block = [re.sub(r'\s*title="[^"]*"', "", m.group(3))]
            continue
        h = HEADING.match(line)
        if h:
            res["headings"].append((n, h.group(1)))
        res["headings"] += [(n, b) for b in BADGE.findall(line)]
        res["links"] += [(n, t) for t in LINK.findall(line)]
    return res


def check(page):
    """(errors, warnings) of a translated page."""
    if not (EN / page).is_file():
        return [f"there is no docs/{page}"], []
    text = (ZH / page).read_text(encoding="utf-8")
    en, zh, errors = outline((EN / page).read_text(encoding="utf-8")), outline(text), []
    for kind in ("headings", "code"):
        for (n, a), (m, b) in zip(en[kind], zh[kind]):
            if a != b:
                errors.append(f"line {m}: differs from line {n} of the English page: {b.strip()[:60]!r}, not {a.strip()[:60]!r}"
                              if kind == "headings" else f"line {m}: the code differs from line {n} of the English page")
                break
        else:
            if len(en[kind]) != len(zh[kind]):
                errors.append(f"{len(zh[kind])} {kind}, but {len(en[kind])} in the English page")
    a, b = (sorted({t for _, t in x["links"]}) for x in (en, zh))
    if a != b:
        errors.append(f"links differ from the English page: {sorted(set(a) ^ set(b))}")
    m, now = SOURCE.search(text), blob(EN / page)
    if not m:
        errors.append(f"no `source:` in the front matter; run tools/build_zh.py --update {page}")
    elif m.group(1) != now:
        return errors, [f"the English page has changed since the translation: git diff {m.group(1)} {now} "
                        f"(then run tools/build_zh.py --update {page})"]
    return errors, []


def update(page):
    path = ZH / page
    text = SOURCE.sub("", path.read_text(encoding="utf-8"), count=1)
    m = FRONT.match(text)
    if not m:
        sys.exit(f"docs-zh/{page}: no front matter")
    path.write_text(f"---\n{m.group(1)}source: {blob(EN / page)}\n---\n{text[m.end():]}", encoding="utf-8")


def fallback(text):
    """An English page for the Chinese site: with a note, and not in the search."""
    text = re.sub(r"\A---\n", "---\nsearch:\n  exclude: true\n", text) if FRONT.match(text) \
        else f"---\nsearch:\n  exclude: true\n---\n\n{text}"
    lines = text.split("\n")
    at = next(i for i, line in enumerate(lines) if line.startswith("# ")) + 1
    while at < len(lines) and lines[at].strip() and not BADGE.sub("", lines[at]).strip():
        at += 1                             # the badges of the page stay below its title
    return "\n".join(lines[:at] + ["", NOTE] + lines[at:])


def config(translated):
    """zensical.toml with the paths, the language and the navigation labels of the Chinese site."""
    text = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    url = tomllib.loads(text)["project"]["site_url"]

    def sub(old, new):
        nonlocal text
        if text.count(old) != 1:
            sys.exit(f"zensical.toml: expected once: {old}")
        text = text.replace(old, new)

    sub(f'site_url = "{url}"', f'site_url = "{url}zh/"\ndocs_dir = "{STAGE.name}"\nsite_dir = "site/zh"')
    sub('edit_uri = "blob/main/docs/"', 'edit_uri = "blob/main/docs-zh/"')
    sub("[project.theme]\n", '[project.theme]\nlanguage = "zh-Hant"\n')
    sub('"docs/includes/', f'"{STAGE.name}/includes/')
    text = re.sub(r"^\[project\.plugins\.redirects.*?(?=^\[)", "", text, flags=re.MULTILINE | re.DOTALL)
    for name, label in SECTIONS.items():
        sub(f'{{ "{name}" = [', f'{{ "{label}" = [')
    for page in translated:
        title = TITLE.search((ZH / page).read_text(encoding="utf-8")).group(1)
        text = re.sub(rf'"[^"]+" = "{re.escape(page)}"', lambda _: f'"{title}" = "{page}"', text)
    tomllib.loads(text)
    return "# Generated by tools/build_zh.py from zensical.toml\n" + text, url


def prepare(translated):
    shutil.rmtree(STAGE, ignore_errors=True)
    shutil.copytree(EN, STAGE)
    for page in pages(EN):
        if page in translated:
            shutil.copy(ZH / page, STAGE / page)
        else:
            (STAGE / page).write_text(fallback((EN / page).read_text(encoding="utf-8")), encoding="utf-8")
    text, url = config(translated)
    CONFIG.write_text(text, encoding="utf-8")
    return url


def html_file(site, page):
    return site / page.removesuffix("index.md").removesuffix(".md") / "index.html"


def check_anchors(translated):
    """The sections of both languages need the same anchors, or switching the language loses the place."""
    errors = []
    for page in translated:
        en, zh = (ANCHOR.findall(html_file(site, page).read_text(encoding="utf-8")) for site in (SITE.parent, SITE))
        errors += [f"docs-zh/{page}: heading with anchor #{b}, but #{a} in the English page; write {{#{a}}} after it"
                   for a, b in zip(en, zh) if a != b]
    if errors:
        sys.exit("\n".join(errors))


def finish(translated, url):
    """The English pages of the Chinese site: source and canonical links lead to the English page."""
    for page in set(pages(EN)) - set(translated):
        file = html_file(SITE, page)
        text = file.read_text(encoding="utf-8")
        new = text.replace(f"/main/docs-zh/{page}", f"/main/docs/{page}")
        new = re.sub(r'(<link rel="?canonical"? href="?)' + re.escape(html.escape(url)) + "zh/", rf"\g<1>{url}", new)
        file.write_text(new, encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true")
    p.add_argument("--prepare", action="store_true")
    p.add_argument("--update", nargs="+", metavar="PAGE")
    args = p.parse_args()
    for page in args.update or ():
        update(page)
    translated, failed = pages(ZH), False
    github = "GITHUB_ACTIONS" in os.environ
    for page in translated:
        for kind, messages in zip(("error", "warning"), check(page)):
            for m in messages:
                failed |= kind == "error"
                print(f"::{kind} file=docs-zh/{page}::{m}" if github else f"{kind}: docs-zh/{page}: {m}")
    print(f"docs-zh: {len(translated)} of {len(pages(EN))} pages translated")
    if failed:
        return 1
    if args.check or args.update:
        return 0
    if not args.prepare and not (SITE.parent / "index.html").is_file():
        sys.exit("build the English site first: zensical build --clean --strict")
    url = prepare(translated)
    if args.prepare:
        return 0
    subprocess.run(["zensical", "build", "--clean", "--strict", "-f", str(CONFIG)], cwd=ROOT, check=True)
    check_anchors(translated)
    finish(translated, url)
    return 0


if __name__ == "__main__":
    sys.exit(main())
