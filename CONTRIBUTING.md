# Contributing

The cookbook has two kinds of pages:

- **Reference** (`docs/reference/`): what a construct *is*. One page per LRM topic,
  placed under the directory of its LRM chapter. It states syntax and semantics, with
  short examples that show the effect of each operation.
- **Recipe** (`docs/recipes/`): how to *solve* one modeling problem. It links back to the
  reference sections it relies on.

If a tip on a reference page grows beyond a few lines, or answers "how do I ...", make it
a recipe and leave a one-line `!!! tip "Recipe: [Title](...)"` pointer in its place.

Every new page must be added to `nav` in `zensical.toml`.

## Reference page skeleton

```markdown
---
title: List
description: PSSv3.1/7.9.3 Lists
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
  `PSSv<edition>/<section number> <section title>`. Section numbers are taken from
  PSS 3.1; numbers differ between editions, so quote the edition you read.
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
| `<!-- md:pssgen 2.2.0 -->` | PSSGen supports the feature since v2.2.0 |
| `<!-- md:pssgen-unsupported -->` | PSSGen does not support the feature yet |
| `<!-- md:lrm 2.1 -->` | The feature was introduced in PSS LRM v2.1 (omit for 2.0 features) |

- Put the badge on the line below the heading it describes. A badge belongs to the
  nearest heading above it.
- **A heading that carries a badge needs an explicit anchor**, `## Title {#anchor}`. The
  support matrix links to it, and other pages may already link to it, so never rename an
  existing anchor. A badge under a heading without an anchor fails the build.
- For partial support, use the version badge on the heading and explain the missing part
  in an admonition carrying `<!-- md:pssgen-unsupported -->`:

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

## Before committing

```bash
zensical build --clean --strict
```

The build must report "No issues found". CI deploys with the same command: a broken link
or missing anchor (strict validation) or a badge error (unknown shortcode, badge under a
heading without an anchor) stops the deployment. `--clean` also regenerates the support
matrix, which incremental builds leave stale.

## Commit messages

Start the subject with the LRM section the change is about, then say what changed:

```
[PSSv3.1/7.9.3 Lists] Add tip for shuffle()
```

Changes that are not about one section (build, layout, tooling) use a plain imperative
subject, for example `Pin build dependencies in pyproject.toml`.
