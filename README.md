# PSS Cookbook

A reference and recipe collection for the Accellera Portable Test and Stimulus Standard
(PSS) language, with notes on what the [PSSGen](https://github.com/andestech/pss-gen)
generator supports.

Published site: <https://leekaixuan.github.io/PSS_Cookbook/>

## Project layout

```
docs/
  index.md               Home: how the cookbook is organized, badge legend, external references
  support-matrix.md      Generated from the badges in every page (see extensions/pss_badges.py)
  reference/             What a construct is: syntax and semantics, ordered by LRM chapter
  recipes/               How to solve a concrete modeling problem (Problem / Solution / See also)
  includes/              Stylesheet, scripts and abbreviations; not pages
docs-zh/                 The Chinese translation, same paths as docs/; translated pages only
overrides/               Replaced template of the theme: the language switch in the header
extensions/pss_badges.py Markdown extension: renders the support badges, builds the support matrix
tools/build_zh.py        Checks docs-zh/ against docs/ and builds it into site/zh/
zensical.toml            Site configuration and navigation
pyproject.toml           Pinned build dependencies; installs the badge extension
```

The site is built with [Zensical](https://zensical.org/). See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to write a page.

## Building locally

Python 3.11 or later is required.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .              # Zensical plus the badge extension
zensical serve                # live preview at http://localhost:8000/
zensical build --clean --strict   # the same checks CI runs before deploying: English,
python tools/build_zh.py          # then Chinese, because --clean empties site/
```

To preview the Chinese site, run `python tools/build_zh.py --prepare` and then
`zensical serve -f zensical.zh.toml`. Repeat the first command after each edit.

The editable install (`-e`) is required: `zensical.toml` loads the badge extension by its
module name, and the install is what puts `extensions/` on the Python path.

Behind a TLS-intercepting proxy, point pip at the corporate CA bundle through the
environment, so the isolated build step of the editable install uses it too:
`PIP_CERT=/etc/pki/tls/certs/ca-bundle.crt pip install -e .`

When the build host is remote, keep `zensical serve` bound to localhost and forward the
port over ssh instead of exposing it:

```bash
ssh -L 8000:localhost:8000 <build-host>
```

`zensical serve` and `zensical build` without `--clean` re-render only the pages whose
source changed, so the support matrix lags behind badge edits on other pages; run
`zensical build --clean` to regenerate it.

## Building with Docker

The repository `Dockerfile` extends the official Zensical image with the badge extension:

```bash
docker build -t pss-cookbook-docs .
docker run --rm -it -p 8000:8000 -v "$PWD":/docs pss-cookbook-docs
```

On Windows PowerShell, use `-v ${PWD}:/docs`. The server rebuilds the site whenever a
file under `docs/` changes. Rebuild the image after changing `extensions/` or
`pyproject.toml`.

## Deployment

Every push to `main` runs [.github/workflows/ci.yml](.github/workflows/ci.yml), which
installs the project, builds with `zensical build --clean --strict` and
`python tools/build_zh.py`, and publishes the `site/` directory to GitHub Pages as a Pages
artifact (repository Settings -> Pages -> Source must be "GitHub Actions"). A broken link,
missing anchor or badge error fails the deployment. A pull request runs the same builds as a
check, without the deployment.
