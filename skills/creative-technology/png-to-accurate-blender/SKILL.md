---
name: png-to-accurate-blender
description: "Fit a 3D object to a reference image using calibrated projection, silhouettes and repeatable comparisons."
---

# Reconstruct a reference in Blender

Lock source crop, aspect and a scale convention. Fit a coarse proxy before detailed geometry. Test perspective against orthographic projection using repeated size, convergence and held-out landmarks. A single image leaves depth and hidden surfaces ambiguous.

Fit primary masses, silhouette and negative spaces. Use clay and part-isolation renders to separate geometry errors from material or exposure errors. Change one parameter family at a time and compare in the original coordinate system. Avoid independently aligning renders to hide projection drift.

After locking geometry, match material and lighting. Deliver the editable scene, matched view, diagnostic angles and remaining inferred geometry. Check any requested export in its actual target renderer.

- For calibrating the camera and comparing renders, use the [camera and measurement guide](references/camera-and-measurement.md).
- For choosing geometry for a distinctive part, use the [modeling recipes guide](references/modeling-recipes.md).
- For recording a repeatable fit, use the [checkpoint template guide](references/checkpoint-template.md).
