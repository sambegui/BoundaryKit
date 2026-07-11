# BoundaryKit

[![CI](https://github.com/sambegui/BoundaryKit/actions/workflows/ci.yml/badge.svg)](https://github.com/sambegui/BoundaryKit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **BoundaryKit** (formerly **agent-vm**) is a public security case study for governing untrusted
> AI-agent workloads with explicit policy boundaries, rootless runtime isolation, provider-boundary
> controls, rollback discipline, and evidence-backed validation.
>
> The project repository and public site remain hosted at `sambegui/agent-vm` and
> `agent-vm.sabe.dev`.

**A public, static case study for running an untrusted agent workload inside a governed
sandbox without publishing private topology.**

BoundaryKit Agent VM demonstrates the control pattern around a current public-safe architecture:
operator intent moves through a policy/promotion boundary into an OpenShell sandbox running a Hermes
Agent workload, with rootless Podman runtime posture, a managed provider/inference boundary,
NUC-class VM substrate, and public evidence receipts.

The project gives credit where it is due: NVIDIA OpenShell is the sandbox boundary, Hermes Agent is
the agent workload, rootless Podman keeps the runtime away from a privileged Docker daemon, and
NUC-class hardware shows the pattern on modest local infrastructure. NVIDIA NemoClaw is credited as
blueprint/control-lineage material, not as the live public runtime stage.

## What This Public Repo Is

- A public architecture narrative for treating agent workloads as untrusted.
- A static site for `agent-vm.sabe.dev`.
- Sanitized public evidence summaries for specific measured boundaries.
- A reference acceptance suite that demonstrates older/generic substrate ideas with fictional values.
- Public safety and documentation checks for keeping private deployment details out of the repo.

## What It Is Not

- Not a managed platform or hosted service.
- Not a live deployment map.
- Not proof that every private or future workload is production-ready.
- Not a copy of private runbooks, receipts, host topology, SSH paths, VM names, NAS paths, tokens, or
  incident details.

Public examples use fictional placeholders such as `agent-platform`, `demo-client`,
`demo-registry.example`, `secret://demo/...`, `10.0.0.60`, `0000000`, and all-zero digests.

## Current Public Architecture

```mermaid
flowchart TB
    PUB["public input / operator intent"]
    POL["policy and promotion boundary<br/>dry-run first · fail closed · rollback evidence"]
    RUN["OpenShell sandbox + Hermes Agent<br/>tool/data gates · measured inner boundary"]
    POD["rootless Podman runtime<br/>least-privilege execution posture"]
    PROV["managed provider boundary<br/>credentials resolved outside the sandbox"]
    VM["NUC-class VM substrate<br/>public summaries only"]
    REC["evidence and recovery overlay<br/>receipts · claim discipline · declassification review"]

    PUB --> POL --> RUN
    RUN --> POD
    RUN --> PROV
    POD --> VM
    PROV --> VM
    VM --> REC
```

The diagram is a reference model, not live topology. It intentionally omits hostnames, IP addresses,
VM names, ports, routes, service names, key names, mount paths, incidents, and recovery paths.

## Security Claims and Evidence

Four headline claims, each mapped to its strongest public artifact and its
[verification level](docs/verification.md). Unproven parts are named, not implied.

### Separate agent identity and rootless runtime

The control plane favors rootless container execution: no privileged Docker daemon, and a runtime
identity that holds no host privileges by design. **Level: architecture claim (design).** Two
adjacent properties are measured rather than assumed: the workload runs as a non-root process inside
the sandbox, and boundary denial is structural rather than dependent on a single cooperating
control — see [boundary receipt #1](docs/evidence/boundary-receipt-01-inner-sandbox.md). Private
operational identity details remain private.

### Deny-by-default egress, enforced at two layers

**Level: boundary measurement.**
[Boundary receipt #1](docs/evidence/boundary-receipt-01-inner-sandbox.md) records deny-by-default
egress refused at the application-layer (L7) proxy **and** refused again when the proxy was bypassed
with a raw socket at the network-namespace layer — the denial does not depend on one control.
Cloud-metadata SSRF, LAN lateral movement, and external DNS were refused in the same matrix.
Allowlisted egress is the designed complement; the measured matrix exercises the deny side.

### Release integrity: signing, digest pinning, drift, rollback

**Level: reference-lab validation.** The discipline is demonstrated end-to-end in the reference
suite: [`platform/images/build-sign-push`](platform/images/build-sign-push) (cosign signing and
digest pinning), [`platform/control/reconcile`](platform/control/reconcile) and
[`platform/control/align`](platform/control/align) (drift detection), and the dry-run-first
promotion/rollback tooling under [`control-plane/`](control-plane/). Production release signing and
rollback receipts exist in the private deployment and are not published.

### Adversarial containment validation

**Level: boundary measurement.** Containment is validated by the deterministic negative-test matrix
in [boundary receipt #1](docs/evidence/boundary-receipt-01-inner-sandbox.md) — each probe is a
defined crossing attempt with a recorded refusal — plus the credential-path follow-on in
[boundary receipt #2](docs/evidence/boundary-receipt-02-inference-boundary.md). The matrix is
empirical; a formal deny-except-allowlist proof is separately scoped and not claimed.

The staged microVM-per-task tier remains **designed, not proven**, and is labeled that way wherever
it appears.

## Verify It Yourself

```bash
git clone https://github.com/sambegui/BoundaryKit
cd BoundaryKit
make ci                    # static validation: four test suites + lint + YAML checks
scripts/public-safety-scan # the leak scanner run before every publish
```

Then read the two measured receipts:
[receipt #1](docs/evidence/boundary-receipt-01-inner-sandbox.md) (inner sandbox) and
[receipt #2](docs/evidence/boundary-receipt-02-inference-boundary.md) (inference boundary). The
claim vocabulary lives in [docs/verification.md](docs/verification.md).

## Evidence Status

| Area | Public status | Notes |
|---|---|---|
| Current sandbox runtime | boundary-measured | Public receipt #1 summarizes denied egress, SSRF, lateral movement, external DNS, read-only filesystem, and non-root checks for the inner sandbox boundary. |
| Managed inference boundary | boundary-measured | Public receipt #2 summarizes placeholder-in-sandbox credential handling and fail-closed behavior on the governed model path. |
| Rootless runtime posture | public architecture claim | The public case study favors rootless Podman and least-privilege runtime posture; private operational details stay private. |
| NUC-class substrate | public case-study context | The hardware class is intentionally generic and modest; no private host map is published. |
| Reference acceptance suite | lab/reference material | `platform/` keeps older generic VM, signed-image, and microVM acceptance fixtures as illustrative tests, not as the current public runtime story. |
| Production platform | not claimed | Production readiness requires workload-specific canary, auth, egress, audit, rollback, and SLO evidence. |

## 90-Second Tour

1. Start with [`docs/index.md`](docs/index.md) for the public reading order.
2. Read [`docs/architecture/00-overview.md`](docs/architecture/00-overview.md) for the current case-study
   architecture.
3. Read [`docs/evidence/governed-agent-workload-case-study.md`](docs/evidence/governed-agent-workload-case-study.md)
   for the current OpenShell/Hermes workload walkthrough.
4. Read [`docs/evidence/boundary-receipt-01-inner-sandbox.md`](docs/evidence/boundary-receipt-01-inner-sandbox.md)
   and [`docs/evidence/boundary-receipt-02-inference-boundary.md`](docs/evidence/boundary-receipt-02-inference-boundary.md)
   for the public measured boundaries.
5. Read [`docs/verification.md`](docs/verification.md) for the claim vocabulary.
6. Read [`docs/security-methodology.md`](docs/security-methodology.md), [`docs/threat-model.md`](docs/threat-model.md),
   and [`SECURITY.md`](SECURITY.md) for the public-safe security posture.
7. Treat [`platform/`](platform/) as a reference acceptance suite, not as the current live deployment design.

## Repository Map

| Path | What it is |
|---|---|
| `site/` | Static public site for `agent-vm.sabe.dev`. |
| `docs/index.md` | Public documentation index and reading order. |
| `docs/architecture/00-overview.md` | Current public case-study architecture. |
| `docs/architecture/01-isolation-substrate.md` | Reference acceptance-suite substrate, retained as illustrative lab material. |
| `docs/architecture/02-promotion-control-plane.md` | Dry-run-first promotion and rollback discipline, described at public control-objective level. |
| `docs/architecture/03-gateway-runtime-layout.md` | Legacy gateway fixture, retained as reference acceptance-suite history. |
| `docs/architecture/04-production-governance.md` | Risk tiers, canaries, fail-closed tools, audit, rollback, and evidence gates. |
| `docs/evidence/` | Sanitized public evidence summaries and claim discipline. |
| `docs/operations/` | Public-safe operator orientation; host-dependent lab commands are explicitly illustrative. |
| `platform/` | Older/generic reference acceptance suite for VM, image, reconcile/align, and microVM checks. |
| `examples/` | Fictional manifests and policy examples. |
| `control-plane/` | Dry-run-first promotion, rollback, smoke, and status tooling for guest releases (reference implementation). |
| `deploy/agent-gateway/` | Templated systemd layout for running gateway profiles as explicit, independently restartable services. |
| `.claude/skills/`, `CLAUDE.md` | Vendored NVIDIA NemoClaw operational docs (declared upstream snapshot) and repository instructions for coding agents. |
| `scripts/public-safety-scan` | Public safety scan for common leak classes. |

## Design Principles

- **Agents are untrusted workloads** - model output, tool arguments, external data, and retrieved
  content are treated as inputs that can be compromised or misdirected.
- **Policy before execution** - changes move through explicit gates, dry-run/review posture, and
  rollback expectations before stronger claims are made.
- **Rootless runtime posture** - the public case study avoids a privileged Docker daemon and favors
  rootless Podman for least-privilege execution.
- **Secrets by reference** - examples use references such as `secret://demo/...`; raw values do not
  belong in public docs, manifests, images, logs, or receipts.
- **Evidence over assertion** - each public claim names its evidence level and what it does not prove.
- **Public/private boundary first** - public docs are newly written with placeholders, never copied
  down from private topology or raw operational logs.

## Design Rationale

When Anthropic's platform team was asked what blocks enterprise agent deployment, their answer was
guardrails, not model capability — and the direction they sketch is agent-scoped identity,
least-privilege grants approved or denied per resource, and after-the-fact auditability
([the conversation](https://www.youtube.com/watch?v=ksfm6jeTg3Q)). BoundaryKit converged on the same
direction independently: the agent is a separate, unprivileged identity; egress and credential
grants are explicit and deny-by-default; every boundary claim carries evidence or a named gap. This
is convergence, not endorsement — cited because it describes the problem this repository works on.

## Safety Checks

Before publishing a branch, run:

```bash
make ci
scripts/public-safety-scan
git diff --check
```

Then do a manual declassification review for raw IPs, host aliases, VM names, SSH key names, NAS paths,
messaging identifiers, provider tokens, private repo paths, and live incident details. The scanner is
necessary but not sufficient.

## Status And License

BoundaryKit is a public case study plus a reference acceptance suite. It is a demonstration of
security architecture and evidence discipline for AI-agent workloads, not a turnkey product. Licensed
under **MIT** (see `LICENSE`).
