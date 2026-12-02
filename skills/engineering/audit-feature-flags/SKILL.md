---
name: audit-feature-flags
description: "Trace how rollout flags, eligibility and permissions combine across user-visible entry points."
---

# Review feature flag behavior

Pick one concrete action and list every way to reach it, including a deep link, resumed session and cached screen. Trace each gate to its owner, default and refresh behavior. Distinguish eligibility to see the control from permission to perform the action.

Build a small truth table covering the meaningful combinations. Include unavailable configuration and a change while the app is open. Verify both what the user sees and the authoritative behavior at the service boundary.
