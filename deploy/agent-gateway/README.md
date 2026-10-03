# Historical multi-profile gateway design

> **Status:** Historical design note. The per-profile launcher, service template, and configuration
> were retired. This is not a deployment guide, runnable validation recipe, or current runtime map.

The former design used a separate runtime source and lifecycle for each profile, avoiding conflicts
between shared symlinks and environment overrides. Its lasting lessons are to derive the actual
running artifact, isolate mutable state by workload, and avoid inferring security isolation from
application-level profile separation.

The operator-reported implementation instead uses a host, operator-core VM, logical workload groups
called realms, and individual OpenShell sandboxes. Realm is an operator grouping label, not an
asserted OpenShell object. OpenShell and Ansible are implementation choices, not framework
requirements. Configuration as code supports recovery workflows without proving successful recovery.
This page preserves no private configuration or current runtime or realm-isolation claim.

See [architecture overview](../../docs/architecture/00-overview.md) and
[verification model](../../docs/verification.md) for current public claims.
