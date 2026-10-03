# platform - historical acceptance design

This directory preserves public, fictional lessons from a retired VM/image/reconcile/microVM
acceptance lab. Its runnable fixtures have been removed. It is not a maintained suite or the current
operator-reported architecture. The latter describes a generic host, operator-core VM, logical
realms for workload grouping, and individual agent sandboxes; realm grouping is not isolation proof.

## Lessons retained

| Former fixture | Design lesson |
|---|---|
| VM provisioning | Declare the substrate rather than rely on undocumented host state. |
| Artifact signing and digest pinning | Identify immutable inputs before promotion. |
| Reconcile/align | Re-derive actual runtime identity before making claims. |
| Higher-risk microVM job | Name a stronger isolation boundary and test denied egress and teardown. |
| `state/substrate-validation.md` | Fictional example result shape, not a measurement. |

There is no public lab runbook or executable acceptance entrypoint in this directory. No historical
fixture proves current sandbox, realm, host containment, or recovery behavior.

## Current claim boundary

OpenShell and Ansible are reported choices in one implementation, not framework requirements.
Configuration as code supports repeatable operations; it is not proof of a successful recovery drill.
Read the [adoption guide](../docs/adoption-guide.md) for the vendor-neutral workflow and
[verification](../docs/verification.md) for evidence levels.
