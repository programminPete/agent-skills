---
name: build-interactive-ocean
description: "Add a press, release or ripple response to an existing water surface."
---

# Build interactive water

Identify whether displacement, surface normals, lighting or compositing creates the visible water. Map the pointer to a surface hit before emitting a ripple. A screen-space circle will slide when the camera moves. Store the origin and start time in the water’s coordinate system.

Separate the held depression from the released wave. Tune wavelength, travel speed, damping and reflection response one at a time under fixed lighting. Compare press, release, propagation and decay from the same camera. Bound simultaneous ripples and clear expired state.
