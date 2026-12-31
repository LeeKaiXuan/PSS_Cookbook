# Instructions for coding agents

This file is for AI coding tools. People should start with [README.md](README.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Commands

| Task | Command |
| --- | --- |
| Install dependencies into `.venv` | `./scripts/setup` |
| Check the Chinese pages against the English ones | `./scripts/lint` |
| Check links, anchors and badges | `./scripts/test` |
| Build the site into `site/` | `./scripts/build` |

Run `lint`, `test` and `build` before you say that a change is done. Report failures with their output.

## Layout

See "Project layout" in [README.md](README.md). Every Markdown file under `docs/` is a page of the site,
so documents about the repository belong in the root directory.

## Conventions

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before you write a page. It has the page skeletons, the badge
  shortcodes, the example conventions, the rules for the Chinese pages and the commit message format.
- Keep each change to one topic, and match the style of the pages around it.
- Never rename an existing heading anchor. Other pages and sites link to it.
- Do not state what the LRM says or what PSSGen does unless you checked it. Say what you could not check.
- Never weaken a check of the build to make it pass.
- Put build and check commands in `scripts/`, not in the workflow files.
- Pin GitHub Actions to an exact release tag, then run `gh actions-lock` and commit `.github/workflows/actions.lock`, which pins the commits. Never edit that file by hand.
- Work on `develop`. Use `hot-fix` only when the maintainer asks for a fix there. There, end each commit title with the number of the bug report, such as `(#12)`. Only the maintainer decides that a fix names a security advisory instead. Never merge anything into `hot-fix`, and never push to `main`. See [RELEASING.md](RELEASING.md).
- Merge with a merge commit. Do not squash or rebase.

## Ask first

- Adding a dependency
- Changing the license, the CI permissions or the way the site is published
- Pushing, publishing or tagging

Never commit secrets, credentials or internal data.
