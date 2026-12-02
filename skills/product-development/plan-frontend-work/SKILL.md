---
name: plan-frontend-work
description: "Turn accepted screen behavior into frontend tasks with clear data dependencies and verification."
---

# Plan frontend work

Trace the primary interaction through UI state, data ownership and service calls. Note a component or hook worth reusing and any behavior the shared primitive would change, such as focus, selection, layout or cancellation.

Plan the smallest runnable slice. Identify which states can be exercised with fixtures, where real integration is required and which visual checks need a particular viewport or input device. Record the evidence expected for each task.
