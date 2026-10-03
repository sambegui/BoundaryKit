# BoundaryKit

> **BoundaryKit** (formerly **agent-vm**) is a documentation-first, vendor-neutral governance framework informed by a running local implementation of untrusted AI-agent workloads. The project repository and public site remain hosted at `sambegui/agent-vm` and `agent-vm.sabe.dev`.

**Start with the [adoption guide](docs/adoption-guide.md), then use the [filled fictional example](docs/worked-example.md) to assemble your own reviewable packet.** Map trust boundaries, select the smallest tool surface, distinguish organizational grouping from enforced isolation, version desired state, and rehearse recovery. Every stage has inputs, actions, a named output, and explicit design/runtime pass-or-fail checks. A complete design packet is not a tested deployment.

The framework requires no particular host, agent framework, sandbox, configuration system, or provider. OpenShell and Ansible are optional implementations, not required technology. Choose mechanisms you can inspect and test; keep evidence scoped to the workload, version, and boundary actually measured.

## Operational experience behind the framework

The operator runs a local implementation using a generic host, an operator-core VM, logical workload groupings described as realms, and individual OpenShell agent sandboxes. Ansible configuration as code supports its provisioning, maintenance, and recovery workflows. This is operational experience, not a proposed deployment; the public case study describes it at a high level without exposing private configuration. *Realm* is the operator's grouping term, not an asserted OpenShell object or proof of isolation. Specific security guarantees and completed recovery drills require their own scoped evidence.

NVIDIA OpenShell is credited for sandboxing in that reported example. Hermes Agent, rootless Podman, and NVIDIA NemoClaw appear in historical workload/runtime and blueprint context; the generic hierarchy does not assert those components are part of every grouping. BoundaryKit does not claim endorsement by those projects.

## What this repo is—and is not

- A five-stage adoption method and a fully filled **fictional** example, not an installer, managed service, or hosted runtime.
- A public account of operational local experience, alongside historical design lessons—not a copy of private topology, configuration, logs, credentials, or approvals.
- Separate records for the running implementation, historical boundary observations, and fictional teaching examples. **NOT RUN** in the worked example refers only to that example's unexecuted probes, not to the operational status of the local implementation.
- Public documentation and safety checks for keeping private implementation details out of this repository. Examples use fictional names and secret references, not operational values.

## Reading path

1. [Adoption guide](docs/adoption-guide.md) — five stages, decision gates, and evidence discipline independent of vendor.
2. [Worked example](docs/worked-example.md) — an adoption packet for a fictional read-only workload; all runtime observations are marked **NOT RUN**.
3. [Architecture overview](docs/architecture/00-overview.md) — trust model, generic implementation hierarchy, and vendor-adapter distinction.
4. [Governed workload case study](docs/evidence/governed-agent-workload-case-study.md) — experience from the running local implementation and the scope of its public evidence. The [verification model](docs/verification.md) distinguishes operational status from test results; the [documentation index](docs/index.md) lists historical appendices and receipts.

The example hierarchy is **generic host → operator-core VM → logical workload groupings → individual OpenShell sandboxes**. These are not equivalent boundaries: a grouping label does not constrain processes, files, or network. The overview supplies an accessible diagram and the guide explains how to choose and test an actual enforcement layer.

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
| `scripts/public-safety-scan` | Static scan for common public-tier leak classes |

## Safety and claim discipline

Agents, model outputs, tool descriptions and arguments, and retrieved content are untrusted. Define an allowlist and human approval for consequential action; start egress at deny; keep secrets as references resolved outside the agent; require separate observations for each claimed boundary. An architecture narrative, a passing static check, and a fictional receipt are different from runtime proof. Before production claims, collect workload-specific canary, authorization, egress, audit, rollback/recovery, and service-objective evidence. See the [verification model](docs/verification.md) and [public/private boundary](docs/public-private-boundary.md).

After installing the docs renderer in an isolated environment as described in the [public reader quickstart](docs/operations/operator-quickstart.md), the public static checks are:

```bash
make ci DOCS_PYTHON=.venv/bin/python
.venv/bin/python scripts/public-safety-scan
git diff --check
```

These checks do not exercise a sandbox or recovery. Before publication, perform the [declassification checklist](docs/declassification-checklist.md) and human review for names, addresses, identifiers, paths, secrets, raw receipts, and conceptual overclaims; scanner success is necessary, not sufficient.

## Status and license

BoundaryKit retains historical acceptance-design lessons while presenting a vendor-neutral adoption pattern. This local closeout retires legacy runnable labs and narrows public claims; it does not archive the repository or rerun runtime tests. The 2026-10-03 operator report dates the architecture narrative, not any boundary test. BoundaryKit is not a turnkey product. Licensed under **MIT** (see `LICENSE`).
