---
name: align-backend-spec
description: "Reconcile a backend specification with product obligations, existing API handlers, schemas and callers."
---

# Align a backend contract

List each caller-visible operation. Trace one example from entry point through authorization, validation, persistence and response. For writes, inspect duplicate delivery and failure after a partial write. Record where the actual contract differs from the desired one.

Update the contract with the selected semantics. Make old records, migrations and compatibility explicit when they affect callers. Attach a compact obligation-to-evidence table when several sources disagree. Preserve product questions for their owner and keep code changes within the requested scope.
