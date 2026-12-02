---
name: readable-codebase-changes
description: "Add or refactor application code while preserving existing behavior and the project's maintained conventions."
---

# Make code easier to maintain

Start from a caller and a nearby maintained implementation. Search for both the likely name and the behavior of a helper before creating one. Inspect what a shared component does to loading, focus, disabled interaction and state lifetime before replacing a local primitive.

Give substantial data construction, branching and side effects named responsibilities. Keep render and configuration code declarative. Extract a component, helper or hook when its interface makes the result easier to understand. A long argument list can reveal that ownership is still in the wrong place.

Record the behavior that must survive. Exercise it through the same entry point after moving code, including cancellation, stale results and relevant errors. Use comments to preserve a non-obvious reason or contract. Explain any intentional behavior change separately.
