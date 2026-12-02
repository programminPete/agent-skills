# Camera fitting and comparison

Read before camera calibration, measurement setup, or diagnosing a global mismatch.

## Calibrate the projection

Fix source dimensions, crop, aspect ratio, and object coordinate frame. Use a coarse proxy with representative width, height, and depth. Camera distance, lens, and object scale can compensate for each other; fix a scale convention so the search is interpretable.

1. Estimate orientation from major parallel edges and top/side visibility.
2. Compare perspective and orthographic hypotheses if evidence is weak. Near-orthographic product imagery may come from a long lens; the prompt's camera words do not prove the generated camera.
3. Fit perspective strength using repeated-element size falloff and convergence.
4. Fit framing using camera translation/shift and lens or ortho scale as appropriate.
5. Adjust proxy proportions in a separate trial; recheck spatially distributed landmarks.
6. Check held-out landmarks, silhouette, and negative spaces before locking the camera.

Perspective changes relative projected sizes with depth. Orthographic scale changes projected size without perspective. Lens shift changes framing without rotating the camera. A tilted circular disk projects to an ellipse; do not immediately model it as an ellipse.

If many parts have errors in the same direction, inspect the camera, source transform, and coordinate conversion before editing every part. A camera change invalidates dependent geometric comparisons; rerender them. Diagnostic front/side/underside cameras can remain available separately.

## Projection in Blender

For a known world-space landmark, Blender's `bpy_extras.object_utils.world_to_camera_view(scene, camera, point)` provides normalized camera coordinates. It accounts for camera lens, shift, sensor, and projection type. Its origin is lower-left. For a full-frame render with square pixels and no border crop:

```python
from bpy_extras.object_utils import world_to_camera_view
p = world_to_camera_view(scene, camera, world_point)
if p.z <= 0:
    raise ValueError("Landmark is behind the camera")
# Continuous coordinates; use the same convention for reference annotations.
x = p.x * width
y = (1.0 - p.y) * height
```

Use actual rendered dimensions after resolution percentage. Account explicitly for non-square pixels, border crops, or other transforms if present. A projected point can be occluded; projection alone does not establish visibility. Do not substitute an object's origin for the center of a visible feature unless those actually coincide.

## Comparison conditions

Keep camera, resolution, crop, pixel aspect, geometry state, light rig, exposure, view transform, output color, and alpha convention traceable. Disable depth of field and motion blur for geometric diagnostics unless blur is the explicit target. Never auto-warp or independently recenter the render to improve a comparison score.

Generate silhouette/clay/part-isolation passes as needed. Cryptomatte can provide anti-aliased object/material isolation; simple object-index masks need care at edges. Keep numerical data passes out of the beauty color transform. Validate the actual available passes in the installed Blender version.

Segment foreground separately from cast shadow. Transparency, fur, blurred edges, and ambiguous cutout fringes may require separate masks or uncertain regions. A full-frame beauty difference mixes geometry, materials, lights, and background; use it to locate errors, not diagnose them alone.

## Practical measurements

| Measurement | Use | Limitation |
| --- | --- | --- |
| Mask IoU = intersection / union | Overall silhouette overlap | Large masses conceal small missing features |
| Symmetric contour distances, median/p95 | Local boundary displacement | Requires a trustworthy contour and distance implementation |
| Weighted landmark RMS | Placement, proportions, camera fit | A few easy points can overfit; use held-out/critical points |
| Per-feature landmarks/masks | Signature profiles and openings | Preserve global coordinates; do not independently align regions |
| Hole count, width, area, center | Negative-space topology and fit | Dark material is not automatically an opening |
| RGB or luminance difference | Appearance mismatch after geometry | Lighting/encoding/background dominate easily |

Normalize landmark errors by the **reference object's bounding-box diagonal**, not the full canvas diagonal. Report pixels at a declared resolution as well. Report each critical feature and worst error, not only means. Record reference annotation uncertainty so tolerances do not pretend to exceed the source evidence.

Illustrative goals for a clean opaque object near a 1024-pixel long edge: IoU ≥0.97; landmark RMS ≤0.5% of reference object diagonal; measured contour median ≤2 px and p95 ≤5 px. These are adjustable workflow heuristics, not Blender standards or Tripo benchmarks. Set stage and feature tolerances before the trial. Scale pixel tolerances with output size and evidence quality. A failed critical feature prevents acceptance even if the averages pass.

The bundled helper implements IoU, bbox, and landmark metrics. It does **not** implement contour distance, hole topology, perceptual similarity, or automated segmentation. Compute those separately when needed; otherwise mark them unmeasured. Never report illustrative targets as achieved measurements.

## Comparison helper

Requires Python 3 and Pillow. Use the available environment; do not modify the user's global Python installation just for this tool.

```bash
python3 scripts/compare_reference.py reference.png render.png \
  --reference-mask reference-mask.png \
  --render-mask render-mask.png \
  --landmarks landmarks.json \
  --out-dir diagnostics/C014
```

Inputs must be equal-size PNGs. Masks are optional but supplied as a pair: equal-size, opaque grayscale PNGs, foreground ≥128. Empty, colored, or transparent masks are rejected. Prepare and visually validate masks first. The source image's alpha is never silently used as segmentation.

Optional landmark JSON:

```json
{
  "coordinate_space": "pixel",
  "object_diagonal_px": 500,
  "points": [
    {
      "id": "top_rim",
      "reference": [240, 120],
      "render": [243, 124],
      "weight": 2,
      "critical": true
    }
  ]
}
```

The numbers above illustrate the schema. Supply actual measurements. IDs are unique, points lie inside the image, and diagonal/weights are finite and positive. Confidence weights should follow reference certainty and feature priority established before fitting.

Outputs: `side-by-side.png` preserves RGBA image content; `overlay.png` blends images 50/50 on neutral gray; `appearance-difference.png` shows absolute per-channel RGB difference on that backdrop; `report.json` contains hashes, metrics, compositing policy, and explicit omissions. Diagnostic headers add 32 pixels above content. Source files are untouched. Use a new output directory for each checkpoint.

No alignment, segmentation, aggregate score, or quality verdict is performed. Inspect diagnostics directly and use the stage's declared acceptance criteria.

The helper compares decoded 8-bit RGB values without ICC conversion or linearization. Establish a shared display encoding beforehand when source profiles differ; preserve the original and record any color-converted comparison copy. Do not interpret raw pixel differences as calibrated color measurements.

## Official references

Check documentation matching the installed version; the links below describe the relevant concepts and APIs.

- [Blender cameras](https://docs.blender.org/manual/en/latest/render/cameras.html): projection, lens, shift, orthographic scale.
- [Blender projection utilities](https://docs.blender.org/api/current/bpy_extras.object_utils.html): `world_to_camera_view`.
- [Render passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html): isolation and diagnostic data.
- [Color management](https://docs.blender.org/manual/en/latest/render/color_management.html): view transform and output pipeline.
