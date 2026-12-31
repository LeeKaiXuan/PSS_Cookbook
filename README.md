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
scripts/                 setup, lint, test and build: the commands that CI runs too
.github/                 CI, issue forms, and the branch rules to import on GitHub
```

The site is built with [Zensical](https://zensical.org/). See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to write a page.

## Building locally

Python 3.11 or later is required, and Bash for the scripts.

```bash
./scripts/setup               # Zensical plus the badge extension, into .venv
./scripts/lint                # check the Chinese pages against the English ones
./scripts/test                # check links, anchors and badges of the English site
./scripts/build               # build both languages into site/
```

CI runs the same four scripts before it deploys. For a live preview at http://localhost:8000/:

```bash
. .venv/bin/activate
zensical serve
```

To preview the Chinese site, run `python tools/build_zh.py --prepare` and then
`zensical serve -f zensical.zh.toml`. Repeat the first command after each edit.

The editable install (`-e`) is required: `zensical.toml` loads the badge extension by its
module name, and the install is what puts `extensions/` on the Python path.

Behind a TLS-intercepting proxy, point pip at the corporate CA bundle through the
environment, so the isolated build step of the editable install uses it too:
`PIP_CERT=/etc/pki/tls/certs/ca-bundle.crt ./scripts/setup`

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

Every push to `main` runs [.github/workflows/ci.yml](.github/workflows/ci.yml), which runs the
four scripts and publishes the `site/` directory to GitHub Pages as a Pages artifact
(repository Settings -> Pages -> Source must be "GitHub Actions"). A broken link, missing
anchor or badge error fails the deployment. Pull requests and the other branches run the same
checks, without the deployment.

`main` only takes pull requests from `develop` and `hot-fix`. See [RELEASING.md](RELEASING.md)
for the branches and the steps to publish.

## Maintenance

This project is maintained by one person in their spare time. The maintainer has the final say
on what is merged. Expect a first reply within a week or two.

## Getting help

- **Mistakes, questions and ideas:** open an issue in this repository.
- **Security problems:** follow [SECURITY.md](SECURITY.md). Do not open a public issue.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). By taking part, you agree to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## License

[Apache License 2.0](LICENSE). A few parts come from another project, see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
