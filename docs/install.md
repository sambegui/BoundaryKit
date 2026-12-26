# Install and readiness

BoundaryKit is a small Python package plus documentation. It needs Python 3.11+
and, optionally, git.

## Install

From a checkout:

```bash
git clone https://github.com/sambegui/BoundaryKit
cd BoundaryKit
python3 -m venv .venv
.venv/bin/pip install .
.venv/bin/boundarykit --version
```

Directly from git (no clone):

```bash
python3 -m pip install "git+https://github.com/sambegui/BoundaryKit@v1.5.0"
```

For development, install in editable mode and run the checks:

```bash
.venv/bin/pip install -r requirements-docs.txt
.venv/bin/pip install -e .
make ci DOCS_PYTHON=.venv/bin/python
```

## Check the machine

```bash
boundarykit doctor
boundarykit doctor ./packets
```

`doctor` reports, locally: Python version (>= 3.11), boundarykit version, git on
PATH, pre-commit on PATH (optional), whether the directory is a git repository,
and the result of `boundarykit check` for every markdown file under `./packets`
(or the path given). Exit code is 0 when no check fails, 1 otherwise.

## Where to go next

- `boundarykit new my-workload -o packets/my-workload.md` to scaffold a packet;
- `boundarykit init . --packet my-workload` to create `packets/` and a pre-commit
  config in one step;
- [Packet CLI](cli.md) for `check`, `schema`, `new` and `doctor`;
- [Using BoundaryKit in CI](ci.md) for the GitHub Action and pre-commit hook.
