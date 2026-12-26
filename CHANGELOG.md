# Changelog

All notable changes to the public BoundaryKit repository.

## 1.6.0 - 2026-12-26

- `boundarykit new --interactive`: prompts for the shared identity fields (owner,
  risk tier, revision, date, evidence level) and fills them into the scaffold.
- `boundarykit init [path] [--packet WORKLOAD]`: creates `packets/` and a
  `.pre-commit-config.yaml` with the boundarykit-check hook.

## 1.5.0 - 2026-12-26

- `boundarykit doctor [path]`: local readiness check (Python version, git,...
  pre-commit, git repository, and `check` on every packet under `./packets`).
- docs/install.md: install steps and the doctor output; linked from README,
  docs/cli.md and the docs index.

## 1.4.0 - 2026-12-26

- `boundarykit check` accepts several packet paths; exit code is the worst result.
- `.pre-commit-hooks.yaml` and a pre-commit snippet in docs/ci.md.
- `examples/packets/minimal.md`: the smallest packet that passes `boundarykit check`.

## 1.3.0 - 2026-12-26

- Composite GitHub Action (`action.yml`) and `docs/ci.md`: run `boundarykit check` on
  a packet in a pull request.
- README links the action and CI guide; `make ci` parses `action.yml` and scans
  `pyproject.toml`.

## 1.2.0 - 2026-12-26

- `boundarykit check --json` prints the check result as one JSON object (#8).
- `boundarykit schema` prints the packet structure rules as JSON (#9).

## 1.1.0 - 2026-12-26

- `boundarykit` CLI and Python package: `check` validates the structure of an adoption
  packet (five named outputs, shared record id suffix, crossing/probe references,
  NOT RUN discipline); `new` prints a blank five-record scaffold.
- Tests for the checker and scaffold; `make packet` runs the check on
  `docs/worked-example.md`, wired into `make ci`.

## 1.0.0 - 2026-12-26

First packaged public release.

- Adoption guide (`docs/adoption-guide.md`): five stages, named outputs, and
  design/runtime gates.
- Worked fictional example (`docs/worked-example.md`) and two reference workloads.
- Governed workload case study plus scoped boundary receipts and evidence records.
- Verification model, threat model, and public/private boundary docs.
- Static public site (`site/`), link check, public-safety scan, unit tests, and
  GitHub Actions CI and Pages workflows.
- MIT license.

Earlier history (as `agent-vm`, June to October 2026) is preserved in git.
