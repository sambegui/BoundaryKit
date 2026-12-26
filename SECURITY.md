# Security policy

This repository is a vendor-neutral adoption framework with a fictional worked
example, a packet checker CLI, and scoped historical observations. It is not a deployable platform or production proof.
It contains no live credentials, private inventories, or operational topology.

## Reporting security issues

If you find a vulnerability or unsafe example:

1. Prefer GitHub private vulnerability reporting if it is enabled for this repository.
2. If private reporting is unavailable and the issue is not sensitive, open a GitHub issue with a
   minimal reproducer.
3. Do **not** include live tokens, private keys, private endpoint names, customer data, or screenshots
   containing secrets.

## Supported scope

Security review is welcome for:

- public safety and documentation checks;
- historical design material in `platform/` and `deploy/agent-gateway/` (not supported executables);
- secret-handling assumptions;
- digest pinning and signing assumptions;
- egress-deny and sandbox assumptions;
- documentation that could lead an operator to an unsafe action.

Out of scope:

- scans of infrastructure that merely resembles the illustrative host names here;
- social engineering;
- denial-of-service testing against third-party services;
- attempts to obtain or guess credentials.

## Repository safety rules

- Do not commit raw secrets, private keys, session cookies, tokens, or live endpoint details.
- Use placeholders such as `$TOKEN`, `$API_KEY`, and `secret://...` in examples.
- Keep mutating commands dry-run by default where practical.
- Keep CI permissions read-only unless a workflow explicitly needs more.
- Treat AI-agent tool descriptions, schemas, prompts, and fetched content as untrusted input.

## Production-use warning

This repository does not supply a validated walking skeleton or production proof. Before adapting the
architecture for a real workload, establish a deployment-specific threat model, secret-handling plan,
rollback runbook and drill, audit sink, monitoring plan, and canary evidence packet.
