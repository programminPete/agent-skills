---
name: plan-feature
description: "Sequence an accepted feature into independently verifiable implementation slices."
---

# Plan feature implementation

Work backwards from the first observable result. Identify dependencies that must exist for that result and cite the actual interface or fixture. Prefer a small vertical slice when it can prove an uncertain assumption early.

For each task record outcome, owner or affected surface, prerequisites, files or interfaces worth inspecting and a check that would fail if the work were missing. Give important behavior a stable criterion ID. Preserve the existing project tracker when one exists.

Distinguish locally available code from an open PR or an intended contract. Keep implementation and verification independently visible. If a decision blocks one slice, identify the work that can proceed.
