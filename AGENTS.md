# AGENTS.md

## Project overview

BoundaryKit is a documentation-first governance framework for untrusted
AI-agent workloads, plus a small Python packet-checker CLI (`boundarykit`) and
the static site built from `docs/`. This repository is the public tier:
sanitized reference architecture, fictional examples, and evidence derived
from private work. `CLAUDE.md` is binding for all agents — read it first,
along with `docs/public-private-boundary.md` and
`docs/declassification-checklist.md` before moving any content toward public
paths.

## Commands

From CONTRIBUTING.md / Makefile:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-docs.txt
make ci DOCS_PYTHON=.venv/bin/python    # syntax + yaml + test + packet + public-safety/site-check
git diff --check

# CLI from checkout
PYTHONPATH=src python3 -m boundarykit new my-workload -o my-workload-packet.md
PYTHONPATH=src python3 -m boundarykit check my-workload-packet.md
```

Individual Make targets: `syntax`, `yaml`, `test` (unittest discover under
`tests/`), `packet`, `public-safety`, `site-check`, `docs-build`. CI runs
`make ci` on Python 3.11 after `pip install -r requirements-docs.txt`.

## Project structure

- `docs/` — adoption guide, worked example, architecture, evidence, verification model, boundary/declassification policy.
- `site/` — static site built by `site/build_docs.py`; `scripts/check-site-links.py` checks links.
- `src/boundarykit/` — packet check/scaffold CLI; `tests/` — unittest suite.
- `scripts/public-safety-scan` — static leak-class scan.
- `examples/` — fictional manifests/packets; `platform/` — historical acceptance-design lessons (fixtures retired).
- `deploy/`, `action.yml`, `.github/` — deployment examples, composite action, CI, PR template, CODEOWNERS.
- `.claude/skills/` — skills referenced by CLAUDE.md.

## Conventions

- Public/private boundary is default-deny: only newly written, illustrative, fictional values belong in the public tier (`docs/`, `site/`, `platform/`, `deploy/`, `examples/`, README, SECURITY). Never sanitize a private file and move it in place; recreate it.
- Before moving content toward `docs/`, `site/`, or a partner: read `docs/public-private-boundary.md`, walk `docs/declassification-checklist.md`, run `scripts/public-safety-scan <path>` and `git diff --check`, then manually review for things the scanner misses (raw IPs, tokens/IDs, host/VM/service names, NAS/mount paths, image digests).
- Keep claims tied to evidence: never edit a claim above its evidence; mark fictional/unexecuted material **NOT RUN**; keep historical records dated and scoped.
- PR checklist in `.github/PULL_REQUEST_TEMPLATE.md` requires `make ci DOCS_PYTHON=.venv/bin/python`, clean `git diff --check`, no private values, and evidence-scoped claims.

## Guardrails

- Follow `CLAUDE.md` and `SECURITY.md`; do not rewrite the public/private policy or security reporting rules.
- Do not commit operational topology, hostnames, IPs, private paths, credentials, or live values; use fictional placeholders.
- Do not publish or promote unsupported claims; `boundarykit check` validates packet structure, not whether evidence is real.
- Do not weaken or skip `make ci` / public-safety checks.
