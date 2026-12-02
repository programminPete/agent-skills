---
name: plan-mobile-qa
description: "Turn a feature change into testable simulator, physical-device or unit-test scenarios."
---

# Plan mobile QA scenarios

Follow one task from setup to a user-visible result. Confirm selectors in the rendered accessibility tree for the current build. Prefer a stable semantic identifier over a translated label or coordinate.

Classify scenarios by capability. Put pure business rules in unit tests, deterministic interaction in simulator scenarios and hardware-dependent behavior on a real device. Identify cases involving purchases or external systems that need fixtures or an approved test environment.

Each scenario needs prerequisites, actions, pass criteria and a way to return to its starting state. Mark unverified selectors and unavailable hardware explicitly.
