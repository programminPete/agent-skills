---
name: verify-feature
description: "Assess an implemented feature against its acceptance criteria, including behavior across tasks."
---

# Verify a feature

Map each criterion to an actual check. Before calling an observation a defect, find the requirement it violates. Name what the check observes, the entry point, and any dependency it replaces. Label a user-reported result, an inspected prior run and a check you ran separately. A green fixture test cannot establish the production integration. Reuse applicable existing evidence and rerun checks affected by subsequent edits.

Inspect important state transitions, retry or cancellation paths and old inputs. For visual behavior, use the real rendered surface at a representative size and input mode. For a refactor, compare behavior across the old and new boundaries.

Mark each criterion passed, failed or unverified with the reason and a reproducible reference. Keep optional polish separate from a demonstrated defect. Report implementation status independently of the verification result.
