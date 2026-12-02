---
name: implement-backend-work
description: "Implement a planned service or storage change through its public handler and data boundaries."
---

# Implement backend work

Trace the existing request from its caller through policy checks and persistence. Reuse validated types and the established transaction or queue pattern. Define the invariant that must still hold after a retry, duplicate write or partial failure.

Implement and exercise the normal entry point, an invalid input, and the most consequential retry or compatibility case. For schema changes include a record created by the old version. Keep operational changes subject to the target environment’s own authorization.
