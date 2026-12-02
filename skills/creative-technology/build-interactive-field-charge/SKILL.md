---
name: build-interactive-field-charge
description: "Create a pointer-driven field that gathers on contact, stores energy and releases it visibly."
---

# Build a charging particle field

Keep pointer position, attraction, accumulated charge and release energy as separate signals. Measure visible convergence using local density or the gap between contours. Gate the focal light on convergence so it cannot appear before the geometry gathers.

Scale the outgoing pulse to the stored charge. Clamp the timestep, interrupt cleanly when the pointer moves, and settle back to the original field. Compare a short press with a long hold at the same position. Pause when hidden and keep the underlying task usable with touch and reduced motion.
