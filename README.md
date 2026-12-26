# BoundaryKit

[![CI](https://github.com/sambegui/BoundaryKit/actions/workflows/ci.yml/badge.svg)](https://github.com/sambegui/BoundaryKit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Live site](https://img.shields.io/badge/site-agent--vm.sabe.dev-informational.svg)](https://agent-vm.sabe.dev/)

**A vendor-neutral governance framework for untrusted AI-agent workloads.**

BoundaryKit maps the trust boundaries a workload actually has, picks the smallest
tool surface that still does the job, and turns the result into a reviewable
packet with explicit design and runtime gates. It is a framework plus a small
packet checker CLI, informed by a running local implementation. The repository
was renamed from `sambegui/agent-vm`; the public site is
[agent-vm.sabe.dev](https://agent-vm.sabe.dev/).

**Start here:** [Adoption guide](docs/adoption-guide.md) · [Worked example](docs/worked-example.md) · [Case study](docs/evidence/governed-agent-workload-case-study.md) · [Verification model](docs/verification.md) · [Documentation index](docs/index.md)

![BoundaryKit example boundary hierarchy](site/assets/trust-boundary.svg)

*One adoption shape: a generic host contains an operator-core VM, which hosts
logical workload groupings (realms) and individual sandboxes. A grouping label is
not itself an isolation boundary; the adoption guide explains how to choose and
test an actual enforcement layer.*

The framework requires no particular host, agent framework, sandbox, configuration
system, or provider. OpenShell and Ansible are optional implementations, not
required technology. Choose mechanisms you can inspect and test; keep evidence
scoped to the workload, version, and boundary actually measured.

## What you get here

- A five-stage [adoption method](docs/adoption-guide.md) with named outputs and
  explicit design/runtime gates.
- A fully filled [fictional worked example](docs/worked-example.md) showing the
  packet shape end to end.
- A public [case study](docs/evidence/governed-agent-workload-case-study.md) from
  the running local implementation.
- A [verification model](docs/verification.md) that separates narrative, static
  checks, fictional examples, historical observations, and production evidence.
- Public-safety tooling: `make ci` (tests, docs build, site link check, public-safety
  scan) and `scripts/public-safety-scan`.
- A small [packet CLI](docs/cli.md): `boundarykit check <packet.md>` validates the
  packet structure and `boundarykit new <workload>` prints a blank scaffold.
- A composite [GitHub Action](action.yml) and [CI guide](docs/ci.md) for gating packets
  in pull requests.

## Quickstart

Install it (`pip install .`, see [Install and readiness](docs/install.md)) or run
from a checkout with `PYTHONPATH=src`. Then:

```bash
PYTHONPATH=src python3 -m boundarykit new my-workload -o my-workload-packet.md
# fill the five records, then:
PYTHONPATH=src python3 -m boundarykit check my-workload-packet.md
```

`check` validates packet structure (sections, record ids, crossing/probe
references, NOT RUN discipline), not whether evidence is real. `boundarykit doctor`
reports local readiness (Python, git, pre-commit, packets in `./packets`). See
[docs/cli.md](docs/cli.md) and [docs/install.md](docs/install.md).

## Operational experience behind the framework

The operator runs a local implementation using a generic host, an operator-core VM,
logical workload groupings described as realms, and individual OpenShell agent
sandboxes. Ansible configuration as code supports its provisioning, maintenance,
and recovery workflows. This is operational experience, not a proposed deployment;
the public case study describes it at a high level without exposing private
configuration. *Realm* is the operator's grouping term, not an asserted OpenShell
object or proof of isolation. Specific security guarantees and completed recovery
drills require their own scoped evidence.

NVIDIA OpenShell is credited for sandboxing in that reported example. Hermes Agent,
rootless Podman, and NVIDIA NemoClaw appear in historical workload/runtime and
blueprint context; the generic hierarchy does not assert those components are part
of every grouping. BoundaryKit does not claim endorsement by those projects.

## What this repo is, and is not

- A five-stage adoption method and a fully filled **fictional** example, not an
  installer, managed service, or hosted runtime.
- A public account of operational local experience, alongside historical design
  lessons; not a copy of private topology, configuration, logs, credentials, or
  approvals.
- Separate records for the running implementation, historical boundary
  observations, and fictional teaching examples. **NOT RUN** in the worked example
  refers only to that example's unexecuted probes, not to the operational status of
  the local implementation.
- Public documentation and safety checks for keeping private implementation details
  out of this repository. Examples use fictional names and secret references, not
  operational values.

## Reading path

1. [Adoption guide](docs/adoption-guide.md): five stages, decision gates, and
   evidence discipline independent of vendor.
2. [Worked example](docs/worked-example.md): an adoption packet for a fictional
   read-only workload; all runtime observations are marked **NOT RUN**.
3. [Architecture overview](docs/architecture/00-overview.md): trust model, generic
   implementation hierarchy, and vendor-adapter distinction.
4. [Governed workload case study](docs/evidence/governed-agent-workload-case-study.md):
   experience from the running local implementation and the scope of its public
   evidence. The [verification model](docs/verification.md) distinguishes
   operational status from test results; the [documentation index](docs/index.md)
   lists historical appendices and receipts.

The example hierarchy is **generic host -> operator-core VM -> logical workload
groupings -> individual OpenShell sandboxes**. These are not equivalent boundaries:
a grouping label does not constrain processes, files, or network. The overview
supplies an accessible diagram and the guide explains how to choose and test an
actual enforcement layer.

## Repository map

| Path | Purpose |
|---|---|
| `docs/adoption-guide.md` | Vendor-neutral adoption method and pass/fail criteria |
| `docs/worked-example.md` | Filled fictional packet without runtime claims |
| `docs/index.md` | Reading paths and links to historical appendices |
| `docs/architecture/` | Current overview and historical/governance design context |
| `docs/evidence/` | Scoped public summaries, fictional receipt formats, and non-claims |
| `docs/operations/` | Public reader and review orientation, not a deployment runbook |
| `site/` | Static public site for `agent-vm.sabe.dev` |
| `platform/` | Historical acceptance-design lessons; runnable fixtures retired |
| `examples/` | Illustrative policy and manifest examples with fictional values |
| `examples/packets/minimal.md` | Smallest adoption packet that passes `boundarykit check` |
| `scripts/public-safety-scan` | Static scan for common public-tier leak classes |
| `src/boundarykit/` | Packet check and scaffold (`boundarykit check` / `new`) |

## Safety and claim discipline

Agents, model outputs, tool descriptions and arguments, and retrieved content are
untrusted. Define an allowlist and human approval for consequential action; start
egress at deny; keep secrets as references resolved outside the agent; require
separate observations for each claimed boundary. An architecture narrative, a
passing static check, and a fictional receipt are different from runtime proof.
Before production claims, collect workload-specific canary, authorization, egress,
audit, rollback/recovery, and service-objective evidence. See the
[verification model](docs/verification.md) and
[public/private boundary](docs/public-private-boundary.md).

After installing the docs renderer in an isolated environment as described in the
[public reader quickstart](docs/operations/operator-quickstart.md), the public
static checks are:

```bash
make ci DOCS_PYTHON=.venv/bin/python
.venv/bin/python scripts/public-safety-scan
git diff --check
```

These checks do not exercise a sandbox or recovery. Before publication, perform
the [declassification checklist](docs/declassification-checklist.md) and human
review for names, addresses, identifiers, paths, secrets, raw receipts, and
conceptual overclaims; scanner success is necessary, not sufficient.

## Status and license

BoundaryKit is an active public framework: the five-stage adoption method, the
worked example, the case study, and the `boundarykit` packet checker CLI (latest
release v1.1.0). The legacy runnable labs from the earlier acceptance design are
retired; the framework and its tooling are maintained here. The 2026-10-03
operator report dates the architecture narrative, not any boundary test.
BoundaryKit is not a turnkey product. Licensed under **MIT** (see `LICENSE`).

Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) and
[SECURITY.md](SECURITY.md).
