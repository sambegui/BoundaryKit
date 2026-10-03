# Historical fictional substrate-validation example

> **Status:** Entirely fictional and illustrative. `example_only_pass` below is not a measured PASS,
> lab transcript, current runtime state, or evidence that a check was executed.

This retained example shows the *shape* of acceptance claims from a retired lab design. The former
runnable fixture no longer exists in the public repository.

## Example scope

| Area | Example result | Public interpretation |
|---|---|---|
| Reference VM smoke | `example_only_pass` | Fictional VM boot-check result shape, not an observed `/dev/kvm` test. |
| Long-running service | `example_only_pass` | Illustrates a health and pinned-artifact alignment result. |
| Higher-risk job | `example_only_pass` | Illustrates boot, exit, and residual-runtime checks. |
| Default-deny egress | `example_only_pass` | Illustrates blocked direct outbound and DNS-style attempts. |
| Timeout and teardown | `example_only_pass` | Illustrates an expected timeout and cleanup result. |

## Historical acceptance ideas

The retired fixture proposed nested boot, service alignment, denied network access, timeout, and
teardown checks. There are no runnable commands here. A fictional result illustrates what a future
receipt might record; it is not a report of a past or current measured validation.

## Non-claims

This state file does not claim:

- that the current reported architecture uses this retired fixture;
- that a private deployment, client workload, or production service passed these checks;
- that fictional example rows are measured lab or production evidence.
