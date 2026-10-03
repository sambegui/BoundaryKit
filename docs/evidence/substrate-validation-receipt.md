# Fictional historical acceptance-receipt example

This entire packet is illustrative, with fictional PASS outcomes. No check in this table is a
measured result, and the retired `platform/` lab is not maintained or runnable. It cannot establish
current runtime state or validate a private deployment.

## Scope

| Item | Value |
|---|---|
| Repository area | Historical `platform/` design, runnable fixture retired |
| Evidence type | Fictional illustrative receipt, not reference-lab validation |
| Mutating production systems | None |
| Secrets included | None |
| Claim supported | Receipt format and acceptance objectives can be illustrated. |
| Claim not supported | Any actual PASS, current sandbox/realm isolation, recovery, or production readiness |

## Fictional example outcomes — NOT measured

| Proposed check | Illustrative result |
|---|---|
| Nested microVM boot | `example_only_pass` |
| Reference VM validation | `example_only_pass` |
| Higher-risk job output | `example_only_pass` |
| Direct-IP egress denial | `example_only_pass` |
| DNS egress denial | `example_only_pass` |
| Timeout and teardown | `example_only_pass` |

A historical fixture envisioned an acceptance summary such as `PASS=6 FAIL=0`. This text is a
fictional target, **not** output from an executed acceptance run.

The six checks are:

1. reference service health responds locally;
2. running image digest matches the pinned manifest;
3. higher-risk sandbox fixture boots;
4. default-deny egress blocks external network access;
5. default-deny egress blocks DNS exfiltration attempts;
6. teardown leaves zero residual runtime artifacts.

## Relationship to public observations

[Receipt #1](boundary-receipt-01-inner-sandbox.md) preserves historical scoped sandbox probe
observations. [Receipt #2](boundary-receipt-02-inference-boundary.md) preserves placeholder
configuration and one failed-misroute observation. Neither is a current runtime retest; this
fictional example contributes no measurement to either.

## Non-claims

This receipt does **not** claim:

- that this repository is a turnkey production product;
- that every possible agent framework has been deployed;
- that a live customer or owner-facing workload passed canary gates;
- that cloud-hosted infrastructure exists behind example host names;
- that any private credential, token, endpoint, VM name, host path, or incident detail is present;
- that fictional acceptance examples establish any present architecture behavior.

## Follow-up evidence needed for production readiness

Before any real workload is called production-ready, capture:

- exact source SHA or artifact digest;
- policy version and fail-closed test;
- auth allow/deny events without token values;
- provider-boundary proof without printing credential material;
- egress-deny audit event;
- rollback drill output and elapsed time;
- canary health/SLO comparison against a baseline.
