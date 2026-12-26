# Using BoundaryKit in CI

`boundarykit check` exits non-zero when a packet is structurally invalid, so it
can gate a pull request that adds or edits an adoption packet.

## Composite action

This repository is also a composite GitHub Action:

```yaml
name: boundarykit
on: [pull_request]
jobs:
  packet:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: sambegui/BoundaryKit@v1.3.0
        with:
          path: packets/my-workload.md
```

Inputs: `path` (packet markdown file, required) and `json` (`true` to print the
check result as JSON, default `false`).

This repository runs the action on `docs/worked-example.md` in
`.github/workflows/action-selftest.yml` on every push.

## Plain Python

If you prefer not to use the action, install the package from this repository
and call it directly:

```yaml
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.11"
      - run: |
          git clone --depth 1 https://github.com/sambegui/BoundaryKit /tmp/boundarykit
          python -m pip install --quiet /tmp/boundarykit
          boundarykit check packets/my-workload.md
```

`boundarykit check` is a structural check (sections, record ids, crossing/probe
references, NOT RUN discipline); it does not run probes or judge evidence. See
[Packet CLI](cli.md) for the rule list.

## pre-commit

Add the hook to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/sambegui/BoundaryKit
    rev: v1.4.0
    hooks:
      - id: boundarykit-check
```

The hook definition is in `.pre-commit-hooks.yaml`; it runs `boundarykit check`
on changed `packet`/`packets` markdown files.
