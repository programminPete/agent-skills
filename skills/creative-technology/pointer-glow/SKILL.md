---
name: pointer-glow
description: "Implement a restrained pointer-following highlight on a framed control or an open surface."
---

# Light a surface under the pointer

Decide where light is allowed to end. A framed panel can clip at its border. On an open surface the light should reach zero before the element edge, including near the corners. Map the pointer into local coordinates and update the paint through one frame callback.

Keep the glow quieter than selection and independent of keyboard focus. Fade on leave and cancel on unmount. Check at edges, after scrolling and with nested transforms. Touch users should still see which controls are active.
