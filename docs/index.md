# Documentation index

BoundaryKit is a vendor-neutral framework and packet checker CLI informed by a running local implementation of untrusted, tool-wielding agents. The case study describes that operational experience; the fictional worked example teaches the method without publishing private configuration. OpenShell and Ansible are used locally, but are not prerequisites for adopters.

## Main reading path

1. [Adoption guide](adoption-guide.md) — five stages, each with inputs, steps, a named output, and deterministic design/runtime gates.
2. [Worked fictional example](worked-example.md) — a filled teaching packet; **NOT RUN** applies to its example probes, not to the running local implementation.
3. [Architecture overview](architecture/00-overview.md) — trust boundaries, logical grouping versus enforced isolation, and the operational implementation example.
4. [Governed workload case study](evidence/governed-agent-workload-case-study.md) — experience from the running local setup, its controls, and evidence scope.

## Apply and review the claims

- [Verification model](verification.md) — distinguish narrative, static checks, fictional examples, historical scoped observations, and production evidence.
- [Threat model](threat-model.md) and [security methodology](security-methodology.md) — assets, attacker paths, and control assumptions.
- [Packet CLI](cli.md) — `boundarykit check` / `boundarykit new`: structural checks and scaffolding for adoption packets.
- [Using BoundaryKit in CI](ci.md) — composite GitHub Action and plain-Python workflow example.
- [Install and readiness](install.md) — install the package and run `boundarykit doctor`.
- [Governance and claim discipline](architecture/04-production-governance.md) — tiers, canaries, tool and provider objectives, and promotion gates.
- [Promotion control plane](architecture/02-promotion-control-plane.md) — dry-run/review and rollback design.
- [Gated preview access](architecture/05-secure-gated-agent-preview-access.md) — temporary access pattern; separate authorization required.
- [Public reader quickstart](operations/operator-quickstart.md) — safe static documentation checks, not runtime acceptance.

## Historical evidence and design appendices

These pages support particular earlier claims or preserve retired acceptance-design lessons. They are neither a required stack nor maintained runnable fixtures; transfer no result to a new workload without a matching test.

- [Boundary receipt #1](evidence/boundary-receipt-01-inner-sandbox.md) — historical scoped inner-sandbox refusals, not current runtime or grouping isolation.
- [Boundary receipt #2](evidence/boundary-receipt-02-inference-boundary.md) — historical placeholder configuration and one stopped misroute, not successful credential mediation.
- [Historical isolation substrate](architecture/01-isolation-substrate.md) — golden VM, signed-image, and microVM acceptance concepts.
- [Historical gateway runtime layout](architecture/03-gateway-runtime-layout.md) — legacy per-profile gateway design, not a mapping to the operator's logical groupings.
- [Illustrative acceptance receipt](evidence/substrate-validation-receipt.md) — fictional PASS examples, not measurements.

## Public/private boundary

- [Evidence model](evidence-model.md)
- [Public/private boundary](public-private-boundary.md)
- [Declassification checklist](declassification-checklist.md)

The operator confirms that the local OpenShell implementation is running, with Ansible configuration as code supporting its workflows. The public account, recorded 2026-10-03, describes that experience without disclosing private topology or operational identifiers. Operation, a specific boundary test, and a measured recovery drill are different facts; each test claim stays tied to its own evidence. The fictional walkthrough does not describe the status of the real implementation. No managed service, client validation, or production certification is claimed.
