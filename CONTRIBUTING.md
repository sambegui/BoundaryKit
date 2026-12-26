# Contributing to BoundaryKit

Thanks for taking a look. This repository is a public, documentation-first
governance framework; contributions are welcome for docs, examples, checks, and
the public site.

## Ground rules

- **Keep the public/private boundary.** Only newly written, illustrative, fictional
  values belong here: no operational topology, host names, IP addresses, private
  paths, or credentials. Read [docs/public-private-boundary.md](docs/public-private-boundary.md)
  and walk [docs/declassification-checklist.md](docs/declassification-checklist.md)
  before adding anything derived from a real setup.
- **Keep claims tied to evidence.** Never edit a claim above the evidence it is
  tied to. Mark fictional or unexecuted material as **NOT RUN**; keep historical
  records dated and scoped. See [docs/verification.md](docs/verification.md).
- **Small, reviewable changes** with a clear reason.

## Before opening a pull request

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-docs.txt
make ci DOCS_PYTHON=.venv/bin/python
git diff --check
```

`make ci` runs Python syntax checks, YAML parse (when ruby is installed), unit
tests, the docs build, the site link check, and the public-safety scan. It should
pass before review.

## Reporting issues

Use the issue template. For vulnerabilities or unsafe examples, follow
[SECURITY.md](SECURITY.md) instead of opening a public issue.

## Where things live

- `docs/` — the framework, worked example, evidence, verification model
- `site/` — the static site built by `site/build_docs.py`
- `scripts/` — link check and the public-safety scan
- `examples/`, `platform/` — illustrative and historical material

## License

By contributing, you agree your contributions are licensed under the MIT License
(see `LICENSE`).
