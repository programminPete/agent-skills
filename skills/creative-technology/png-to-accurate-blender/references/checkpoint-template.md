# Project and checkpoint records

Use compact Markdown or JSON; omit inapplicable fields and keep builder inputs machine-readable.

## Project contract

```yaml
project: object-name
reference: references/source.png
reference_sha256: recorded-from-file
reference_size_px: [width, height]
target: editable Blender asset and canonical still
viewing_range: canonical view plus plausible alternate views
priority_features: [outer silhouette, signature openings, control layout]
world_convention: Z up, width 1, front -Y, bottom-center origin
physical_scale: unspecified; normalized units
blender_version: detected-at-runtime
comparison_camera: camera.match
render_manifest: evidence/render-settings.json
geometry_tolerances: documented per stage and critical feature
review_cadence: internal microchecks; user at consequential choices
inferences: references/assumptions.md
current_accepted_checkpoint: C000
```

The render manifest records frame/crop, pixel aspect, camera transform/type/lens/sensor/shift or ortho scale, resolution/percentage, engine, samples/denoise, transparent film, lights/world, view transform/look/exposure, output color, build/config hashes, texture versions, and random seeds when used.

## One microstep

```yaml
id: C014
parent: C013
status: planned
part: reel.left
observation: rim sits too far inside the target silhouette
hypothesis: outer radius is too small
change_family: reel.left.outer_radius
delta: record actual old and proposed values before execution
frozen: [comparison_camera, reel_center, opening_profile, housing, lights]
expected_effect: rim expands around the fixed center; hub stays fixed
acceptance:
  - rim landmarks enter the declared stage tolerance
  - hub center and inter-reel clearance remain within tolerance
evidence: [full-clay.png, reel-left-crop.png, comparison/report.json]
result: measured errors, visual finding, and regressions
decision: accept, revert, split, or reopen upstream calibration
rollback: C013 config and accepted scene
next: most important remaining error
```

If both reels share one radius, first decide whether evidence supports a shared edit or an instance override. A template does not supersede actual dependency ownership.

## Splitting a difficult part

“Build the reel” is too broad when failures cannot be diagnosed. A useful sequence:

1. Locate center on the front plane.
2. Fit projected contour with a disk.
3. Fit thickness and plane offsets in a diagnostic view.
4. Fit hub radius/offset.
5. Shape one opening boundary in the reel plane.
6. Fit its corner radii and edge taper.
7. Propagate through radial repetition.
8. Check all negative spaces and intervening spokes.
9. Add rim and controlled bevels.
10. Verify mounting, clearance, and rotation axis.
11. Fit metal response under a fixed light.
12. Add fasteners if visible at delivery scale.

Split step 5 into angular span, radial span, and corner transitions if changing them together obscures the cause. Merge predictable operations when their result remains easy to verify. No fixed step count is required.

## Status and continuation

Use `planned`, `attempted`, `accepted`, `rejected`, and `needs evidence`. Acceptance requires evidence for the stated checks. Log unresolved discrepancies rather than hiding them in assumptions.

At interruption, record current accepted scene/config, exact next change, unresolved hypothesis, locked parameters, evidence paths, build/render command, and pending user decisions. Another agent should resume without rediscovering the project.
