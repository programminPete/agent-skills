---
name: site-effects-composer
description: "Coordinate several pointer, scroll or motion effects that share input, layers or animated properties."
---

# Combine effects on a website

Map the layers and assign each input and animated property one owner. Decide which element should respond when a menu or button overlays an interactive canvas. Use a named event for an intentional handoff between layers.

Keep hover separate from selected state and press feedback separate from action dispatch. A quick tap should complete the ordinary action once. Cancel any stored charge or drag on pointer cancellation, focus loss or navigation.

Exercise overlapping controls, release outside the surface, rapid switching, keyboard activation, touch scrolling and reduced motion. Inspect a busy frame and the return to idle for stale effects and ongoing work.

- For choosing feedback for overlapping controls and background layers, use the [surface recipes guide](references/surface-recipes.md).
