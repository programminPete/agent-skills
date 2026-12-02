---
name: plan-backend-work
description: "Break an agreed service change into compatible schema, handler, integration and rollout steps."
---

# Plan backend work

Start with current callers and stored data. Work through mixed old/new deployments when a contract changes. Decide which format each intermediate version can read and write, and where backfill or reconciliation belongs.

Order work around invariants. Include the permission check, migration evidence, retry behavior and an observable API result in the relevant task. Mark any step needing operational authorization separately from a code change. Use fixtures to test partial failure before a live operation.
