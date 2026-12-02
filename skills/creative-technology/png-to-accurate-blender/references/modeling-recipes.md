# Reconstruction recipes

Read only the recipes relevant to the current part. Choose representations by profile, editing independence, and output purpose. Primitives are starting points; distinctive contours must still be fitted.

## Geometry choices

| Shape/evidence | Construction | Controls to expose | Typical failure |
| --- | --- | --- | --- |
| Rounded housing or panel | Profile/extrusion or bevelled box, shell where needed | width/height/depth, corner radii, wall thickness, inset | One global bevel erases distinct corners; hollow enclosure modeled solid |
| Reel, knob, wheel, vessel | Lathed profile or controlled cylinder | radius profile, axial depth, flange, recess, hub | Generic cylinders miss rim lips and stepped profiles |
| Handle, cable, pipe | Curve sweep with appropriate cross-section | path control points, section, bend radius, thickness | Wrong sweep orientation, pinched bends, no attachment |
| Opening, slot, recess | Deliberate topology or local Boolean with inspectable cutter | boundary, corner radii, depth, lip, spacing | Shadows mistaken for holes; Boolean damage hidden by shading |
| Repeated keys/vents/teeth | Shared prototype and array/instances | count, pitch, offsets, shared profile | Independent copies drift; count or spacing invented |
| Fabric/organic form | Coarse sculpt/subdivision mesh with landmark constraints | broad volumes, curvature, asymmetry, thickness | Premature detail; anatomical/joint relationships ignored |
| Label or shallow surface detail | Text/decal/map or shallow geometry | placement, scale, orientation, contrast | Text floats; unnecessary topology; projected text fails on orbit |

For organic references, split by volumes and silhouette arcs before folds or pores. Additional views may be necessary for anatomy, pose, and hidden shape. Do not force everything into a box/cylinder recipe. If an imported/generative mesh is already authorized and available, treat it as a hypothesis to inspect and correct—not automatically faithful source geometry.

## Practical modeling controls

Parameterize decisions the next correction will change. Prefer `housing.corner_radius`, `reel.center`, `opening.angular_span`, `panel.inset_depth` over anonymous vertex edits where feasible. A sculpt may instead need named layers/masks and saved stages; deterministic scripting is useful, not a prerequisite for every geometry type.

Work in part-local coordinates, then position the assembly. Put pivots at the real movement axis when animation is planned. Parent moving and fixed parts appropriately. Choose modifier order deliberately and inspect the resulting silhouette and shading.

Set bevels by the reference's projected edge width and manufacturing logic. A rough starting range for a machined detail might be 0.2–2% of its local width; a soft molded housing can require much larger or varying radii. These are search ranges, not prescriptions. Do not use one “premium bevel” across every object.

Give circular and curved profiles enough resolution that facets are below the required screen-space tolerance, then reassess at closeup size. More subdivisions do not fix a wrong profile. Avoid new geometry for a subpixel feature unless it affects silhouette, shadows, motion, or a promised closeup.

Inspect transforms before modifiers: nonuniform scale can distort bevel widths and normals. Apply transforms only where it is compatible with parenting, instances, modifiers, and animation. Keep an editable source before destructive operations.

Check overlaps, normals, coplanar faces, support contacts, wall thickness, and clearance. Closed parts should be structurally coherent; intentionally open shells need not be forcibly watertight. A render-ready asset is not automatically fabrication-ready.

## Material and light diagnosis

| Symptom | First diagnostic | Likely next control |
| --- | --- | --- |
| Many faces too bright | Compare broad diffuse regions under fixed exposure | Key/world strength or exposure |
| Highlight in wrong place | Clay/normal check and light movement trial | Surface normal/curvature or light location |
| Highlight too broad | Keep light size fixed for material trial | Roughness; then separate light-size trial |
| Metal looks like gray plastic | Inspect actual metallic response and reflected environment | Metallic setting and useful reflection sources |
| Corners appear melted | Silhouette and flat clay | Bevel/profile, not extra normal smoothing |
| Texture seems attached to camera | Orbit the object | UV/object coordinates or a documented single-view technique |

Use the minimum material layers that explain the image. A shaded pixel is not measured albedo. Keep color maps and data maps in the appropriate color spaces; do not apply a display transform to normal/roughness data. Inspect the current Principled BSDF sockets instead of assuming names from an older version.

Prefer broad lights that reveal planes. Introduce tiny lights, bloom, dirt, and detailed textures only when supported by the source and after geometry is stable. The diagnostic scene should make flaws easy to see.

See [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html) for current material controls and [Bevel modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html) for geometry options.
