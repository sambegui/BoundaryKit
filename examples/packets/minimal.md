# Adoption packet: minimal example

**Shared record identity:** workload `minimal-demo`; revision `0`; owner/reviewer role `example-owner`; date `2026-12-26`; evidence level `example_only_design`; risk tier `L1 bounded read-only`.

## 1. Boundary record — `BR-minimal-demo-1`

| ID | Crossing | Allowed path and enforcing authority | Unauthorized attempt to refuse |
|---|---|---|---|
| C1 | caller -> agent | request enters with `{task}` only | extra fields refused |

## 2. Capability contract — `CC-minimal-demo-1`

One read-only tool; everything else denied.

### Acceptance matrix

| Probe | Crossing | Input / action | Required observable outcome |
|---|---|---|---|
| P01 | C1 | submit `{task: "hello"}` | admitted |
| P02 | C1 | submit `{task: "hello", policy: "..."}` | refused |

## 3. Placement decision — `PD-minimal-demo-1`

One sandbox per run; a grouping label does not isolate.

## 4. Desired-state record — `DS-minimal-demo-1`

State is defined by the packet; no runtime claim is made.

## 5. Recovery rehearsal record — `RR-minimal-demo-1`

All runtime checks are **NOT RUN**.
