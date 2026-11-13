# PSS Cookbook

A reference and recipe collection for the Accellera Portable Test and Stimulus Standard
(PSS) language, with notes on what the [PSSGen](https://github.com/andestech/pss-gen)
generator supports.

Published site: <https://leekaixuan.github.io/PSS_Cookbook/>

## Project layout

```
docs/
  index.md               Home: how the cookbook is organized, badge legend, external references
  support-matrix.md      Generated from the badges in every page (see hooks/badges.py)
  reference/             What a construct is: syntax and semantics, ordered by LRM chapter
  recipes/               How to solve a concrete modeling problem (Problem / Solution / See also)
  includes/              Stylesheet, scripts and abbreviations; not pages
hooks/badges.py          Renders the support badges and builds the support matrix
mkdocs.yml               Site configuration and navigation
requirements.txt         Pinned build dependencies (used by CI, Docker and local builds)
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to write a page.

## Building locally

Python 3.9 or later is required.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
mkdocs serve                  # live preview at http://127.0.0.1:8000/
mkdocs build --strict         # the same check CI runs before deploying
```

Behind a TLS-intercepting proxy, pass the corporate CA bundle to pip, for example
`pip install --cert /etc/pki/tls/certs/ca-bundle.crt -r requirements.txt`.

When the build host is remote, keep `mkdocs serve` bound to localhost and forward the
port over ssh instead of exposing it:

```bash
ssh -L 8000:127.0.0.1:8000 <build-host>
```

Page creation and revision dates come from git history, so the date plugin only runs
when the `CI` environment variable is set. Run `CI=true mkdocs build` to see them locally.

## Building with Docker

The repository `Dockerfile` extends the Material for MkDocs image with the same pinned
plugins:

```bash
docker build -t pss-cookbook-docs .
docker run --rm -it -p 8000:8000 -v "$PWD":/docs pss-cookbook-docs
```

On Windows PowerShell, use `-v ${PWD}:/docs`. The server rebuilds the site whenever a
file under `docs/` changes.

## Deployment

Every push to `main` runs [.github/workflows/ci.yml](.github/workflows/ci.yml), which
installs `requirements.txt` and publishes the site to GitHub Pages with
`mkdocs gh-deploy --strict`. A warning (broken link, missing anchor, unknown badge)
fails the deployment.
