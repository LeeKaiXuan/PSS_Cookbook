# Contributing

Thank you for helping. This page explains how to report a problem, suggest a change, write a page and
send a pull request.

## Report a bug

Search the existing issues first. If yours is new, open an issue with the bug report form. Include the
address of the page, what is wrong, and the LRM section that shows what it should be.

For security problems, follow [SECURITY.md](SECURITY.md) instead.

## Suggest a page or a feature

Open an issue with the feature request form **before** you write a new page or change how the site
works, so we agree on the idea first. A pull request for a page that nobody has discussed may be closed.

Small fixes, such as typos and clear mistakes, can go straight to a pull request.

## Send a pull request

1. Create a branch from `develop`, and open the pull request against `develop`. The maintainer decides
   whether a fix also goes out early through `hot-fix`, where each commit names the bug report.
2. Keep the pull request to one topic.
3. Follow the rules for pages below, and run the scripts in [Before committing](#before-committing).
4. Describe what changed and why, and link the issue.

Pull requests are merged with a merge commit. See [RELEASING.md](RELEASING.md) for the branches and for
how the site is published.

You may use AI tools. You must understand the change and be able to explain it in your own words.

## Kinds of pages

The cookbook has three kinds of pages:

- **Learn** (`docs/learn/`): a tutorial for beginners, read in order. Every example is a complete file
  that PSSGen can run, followed by the command and the real output. Keep it to the features that a
  beginner needs, and link to the reference for the rest.
- **Reference** (`docs/reference/`): what a construct *is*. One page per LRM topic,
  placed under the directory of its LRM chapter. It states syntax and semantics, with
  short examples that show the effect of each operation. Add its syntax and its keywords to the
  [Cheat Sheet](docs/reference/cheat-sheet.md), and move its row in `docs/reference/index.md` out of
  "Not covered yet".
- **Recipe** (`docs/recipes/`): how to *solve* one modeling problem. It links back to the
  reference sections it relies on.

If a tip on a reference page grows beyond a few lines, or answers "how do I ...", make it
a recipe and leave a one-line `!!! tip "Recipe: [Title](...)"` pointer in its place.

Every new page must be added to `nav` in `zensical.toml`.

## Reference page skeleton

```markdown
---
title: List
description: LRM 3.1 §7.9.3 Lists
---

# List {#list}
<!-- md:pssgen 2.2.0 -->

## Properties {#properties}
...

## Declarations {#declarations}
<!-- md:pssgen 2.2.0 -->
...
```

- `description` names the LRM edition and section the page follows, as
  `LRM <edition> §<section number> <section title>`. Section numbers are taken from
  LRM 3.1; numbers differ between editions, so quote the edition you read.
- Cite a section in the text the same way, e.g., `(LRM 3.1 §7.9.3)`. The number after "LRM" is
  always the edition, and `§` always marks a section. Name an edition as `LRM 3.1`, not `PSS 3.1`
  or `PSSv3.1`.
- Add the page to the LRM-section table in `docs/reference/index.md`.

## Recipe skeleton

```markdown
---
title: Constrain the Sum of an Array
description: Use the array sum() method inside a constraint block
---

# Constrain the Sum of an Array

## Problem
What the reader is trying to achieve, in one or two sentences.

## Solution
The pattern, with a complete example that PSSGen accepts.

## See also
- Links to the reference sections the solution uses.
```

Add the recipe to `nav` in `zensical.toml` and to the table in `docs/recipes/index.md`.

## Support badges

Write badges as shortcodes; `extensions/pss_badges.py` renders them and collects them into the
[Support Matrix](docs/support-matrix.md). Never paste the rendered HTML.

| Shortcode | Meaning |
| :-------- | :------ |
| `<!-- md:lrm 2.1 -->` | The feature was introduced in LRM 2.1 (omit for 2.0 features) |
| `<!-- md:pssgen 2.2.0 -->` | PSSGen supports the feature since v2.2.0 |
| `<!-- md:pssgen-unsupported -->` | PSSGen does not support the feature yet |
| `<!-- md:support -->` | In a table row: the badges directly under the heading that the first link of the row points to |

- Put the badge on the line below the heading it describes. A badge belongs to the
  nearest heading above it.
- Where an LRM badge and a PSSGen badge stand together, put the LRM badge first. Badges on
  consecutive lines render side by side, so the order applies there too.
- **A heading that carries a badge needs an explicit anchor**, `## Title {#anchor}`. The
  support matrix links to it, and other pages may already link to it, so never rename an
  existing anchor. A badge under a heading without an anchor fails the build.
- Outside links use the anchors too. If a section goes away, put its anchor where the content is
  now, on a line of its own above that heading: `<a id="old-anchor"></a>`.
- The cookbook explains PSS, not PSSGen. Keep PSSGen versions and behavior out of the feature
  description, list items, tables, code annotations, and admonitions about the LRM. Apart from
  the badges, put them in admonitions of their own at the end of the section, after the
  description, the examples, the notes about the LRM and the recipe tips:

  ```markdown
  !!! info "PSSGen"
      Different *size*s are an error since v3.1.0.
  ```

- If a later PSSGen version extends the support (e.g., to more *element* types), list one version
  badge per line with what it added, in an admonition at the end of the section. Do not use a badge for a
  change that is not new support, such as a new error report; name the version in plain text in an
  `!!! info "PSSGen"` admonition.

  ```markdown
  !!! Success "PSSGen: supported *element* types"
      - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
      - <!-- md:pssgen 3.0.0 --> `bool`
  ```

- For partial support, use the version badge on the heading and explain the missing part
  in an admonition carrying `<!-- md:pssgen-unsupported -->`, also at the end of the section:

  ```markdown
  !!! Failure "<!-- md:pssgen-unsupported -->"
      PSSGen: Does not support `chandle` as *data_type*.
  ```

## Example conventions

- Fence PSS code as ` ```sv linenums="1" `.
- Show the effect of a statement in a trailing comment: `//  var: before -> after`.
- Mark code that is not allowed with `//  ILLEGAL` (semantic error) or
  `//  ILLEGAL SYNTAX` (parse error), add a code annotation `(1)` that says why, and put
  such examples in a `???+ failure "Illegal: ..."` block.
- Arrays: use the template form, `array<int, 4> intArray;`, in examples. The square form,
  `int intArray[4];`, is shown only where it behaves differently.
- Check examples against the LRM and, where the page claims PSSGen support, run them
  through PSSGen.

## Chinese version

`docs-zh/` holds the translated pages, at the same paths as in `docs/`. The Chinese site is in `/zh/`
and has its own search. It shows a page without a translation in English, with a note, and leaves it
out of the search.

- Write in Traditional Chinese. Keep PSS terms in English: action, activity, component, constraint,
  buffer, pool, instance, seed, testbench, model. Translate general words, e.g., 函式, 欄位, 隨機值.
- Do not translate code blocks, not even their comments. Only the `title="..."` may be translated.
- Keep the headings, badges and links of the English page. After each translated heading, write the
  anchor of the English one: `## 試試看 {#try-it}`.
- Do not break lines inside a paragraph: a line break shows as a space between Chinese characters.
- The `title:` of the page is also its label in the navigation.

`python tools/build_zh.py` checks these rules. When an English page has changed since its translation,
it warns and prints the `git diff` command that shows the change. Update the translation, then
record that it is up to date:

```bash
python tools/build_zh.py --update learn/random.md
```

## Before committing

```bash
./scripts/setup   # once, and again after a change of pyproject.toml
./scripts/lint    # check the Chinese pages against the English ones
./scripts/test    # check the English site
./scripts/build   # build both languages into site/
```

The builds must report "No issues found". CI runs the same scripts: a broken link
or missing anchor (strict validation) or a badge error (unknown shortcode, badge under a
heading without an anchor) stops the deployment. The scripts build with `--clean`, which also
regenerates the support matrix and the badges of the cheat sheet; incremental builds leave them stale.

## Commit messages

Start the subject with the LRM section the change is about, then say what changed:

```
[LRM 3.1/7.9.3 Lists] Add tip for shuffle()
```

Commit messages are ASCII only, so `/` replaces `§` in the subject.

Changes that are not about one section (build, layout, tooling) use a plain imperative
subject, for example `Pin build dependencies in pyproject.toml`.

A commit on `hot-fix` ends with the number of the bug report, for example
`[LRM 3.1/7.9.3 Lists] Correct the result of shuffle() (#12)`.

## License of contributions

Contributions are accepted under the [Apache License 2.0](LICENSE), the same as this project.
