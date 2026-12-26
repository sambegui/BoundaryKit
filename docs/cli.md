# BoundaryKit CLI

`boundarykit` is a small Python (3.11+) tool for adoption packets. It checks the
structure of a packet markdown file and prints a blank five-record scaffold.
It is a convenience over the [adoption guide](adoption-guide.md), not a
replacement for review.

## Run from a checkout

```bash
PYTHONPATH=src python3 -m boundarykit check docs/worked-example.md
PYTHONPATH=src python3 -m boundarykit new my-workload
```

Install the package (`pip install -e .`) to get the `boundarykit` command.

## Commands

- `boundarykit check <packet.md> [...]` checks the packet's structure:
  - all five named outputs are present (Boundary record, Capability contract,
    Placement decision, Desired-state record, Recovery rehearsal record) with
    record ids using the right prefix (`BR-`, `CC-`, `PD-`, `DS-`, `RR-`);
  - the record ids share one workload/revision suffix;
  - the shared record identity fields appear (workload, revision, date, evidence
    level, risk tier);
  - every crossing `C#` is referenced by at least one probe `P#`, and no probe
    references an undefined crossing;
  - a design-level packet (`evidence level` containing design / example /
    fictional) marks its unexecuted checks **NOT RUN**.
- `boundarykit new <workload> [-o FILE] [--interactive]` prints (or writes) a blank
  five-record packet for that workload. `--interactive` prompts for the shared
  identity fields (owner, risk tier, revision, date, evidence level).
- `boundarykit init [path] [--packet WORKLOAD]` creates `packets/` and a
  `.pre-commit-config.yaml` with the boundarykit-check hook in a project; with
  `--packet` it also writes a starter packet.

- `boundarykit schema` prints the packet structure rules as one JSON document
  (sections and id prefixes, identity fields, crossing/probe patterns, design
  evidence keywords) for editors and tooling.
- `boundarykit doctor [path]` checks local readiness: Python version, git and
  pre-commit on PATH, whether the directory is a git repository, and
  `boundarykit check` on every packet under `./packets` (or the given path).
  Exits 1 if any check fails.

`check --json` prints one JSON object (`path`, `ok`, `problems`, `record_ids`,
`crossings`, `probes`, `evidence_level`) instead of text; exit codes are unchanged.

Exit codes: `0` pass, `1` failed checks, `2` unreadable input.
Several paths can be passed to `check` in one invocation; the exit code is the
worst result (2 over 1 over 0).

See [Using BoundaryKit in CI](ci.md) for a GitHub Action and workflow example.

## What it does not do

It does not judge whether evidence is real, whether a boundary is enforced, or
whether a probe was actually run. Passing `boundarykit check` is a structural
prerequisite for review, not a runtime result. A packet can pass every check and
still be wrong or fictional.
