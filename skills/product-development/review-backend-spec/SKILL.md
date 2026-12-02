---
name: review-backend-spec
description: "Check whether a proposed server contract is complete enough for its callers and implementers."
---

# Review a backend specification

Take an example request through the proposed contract as an unfamiliar caller. Check ownership, validation, response shape, failure modes, concurrency and backwards compatibility where applicable. Verify claims about existing handlers against code.

Find the smallest scenario that exposes each gap. Report the affected requirement, observable consequence and decision needed. Separate defects in the spec from work intentionally planned for implementation. A review-only request produces findings.
