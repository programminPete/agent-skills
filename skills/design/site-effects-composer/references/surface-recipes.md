# Surface choices

Use the relevant row to start a composition; adapt it to the existing product. These are role-based choices, not a list of effects every site should contain.

| Surface | Useful treatment | Avoid |
| --- | --- | --- |
| Primary CTA | Stable label and hitbox, localized hover light, immediate pressed fill; optional bounded charge and release accent | Waiting to navigate; sliding the whole target away; perpetual pulsing |
| Secondary action | Shared timing, lower contrast hover fill or short underline | Giving it the same halo and motion as the primary action |
| Close / back / reset | Immediate contrast and press response; clear focus | Charge, magnetic movement, elaborate exit delays |
| Toggle / mode selector | Persistent selected fill, marker or border; brief accent on the newly selected option | Animated beams on all options; selection represented only by color |
| Slider / scrubber | Direct movement, readable current value, restrained active track | Hold charge competing with drag; elasticity that obscures the value |
| Text input / search | Stable caret and text, visible focus, truthful pending state | Pointer warp inside text; busy animation with no operation |
| Link / navigation | Underline or small directional cue, current-page state | Scroll motion overwriting its hover transform; layout shifts |
| Card opening details | Contained hover glow and modest emphasis; whole-card action only if semantics permit | Moving nested controls with the card; multiple competing click targets |
| Header | Quiet at rest; state change tied to actual scroll position or navigation context | Continuous pulses; changing height and shifting document content |
| Footer | Small echoes of the site's control grammar; readable destinations | Replaying the hero's full visual intensity at the end of reading |
| Empty background | One spatial family: attract, reveal, trail, or charge/release | Capturing all page input; obscuring text; running full intensity behind an overlay |

## Maps and destination interfaces

Treat the panel, controls, scene, and background as separate owners. Review every control's actual job before choosing motion.

- **Open map:** acknowledge the press immediately. Animate the panel and scene as one arrival. Keep the close control and destinations usable throughout the decorative entrance. When the map is modal, preserve appropriate focus management and return focus on close.
- **Choose a destination:** show selection immediately with an enduring static marker and textual or shape cue. Optionally brighten its target or send one `destination-selected` hand-off to orient the scene. A hover preview must be visibly different from the committed selection and cannot silently change it.
- **Choose a visual mode:** update the mode without waiting for a ring or beam to finish. Let a short local accent settle into the persistent selected state. Do not run an accent on every mode simultaneously.
- **Zoom, reset, close:** keep hit areas stable and use direct press feedback. Favor clarity over hold effects. A zoom button's hold may repeat zoom only if that is deliberate functional behavior, with cancellation and an ordinary click path.
- **Drag the map:** crossing the drag threshold cancels any optional decorative charge. Stop automatic facing or camera travel when direct manipulation begins. Let the user's new intent win.
- **Hold empty map space:** optional only if it has a coherent exploratory purpose and does not interfere with pan or touch scrolling. Give the map ownership; do not also charge the sky behind it.
- **Read map details:** settle decorative camera and background motion. Keep live data truthful and selected state visible, while lowering effects that compete with text.
- **Close during motion:** cancel pending previews, camera destinations, hold timers, and local release effects. A stale callback must not reopen the map or alter selection later.

A useful choreography: the pressed destination brightens locally, the selected marker becomes clear, then the map faces that target if needed. The response follows the user's action without requiring the user to wait for it. Keep this hand-off separate from the backdrop's pointer behavior.

## Adapting reference sites

Extract the relationship between input and response. A dark site with a strong hold/release field might contribute “still hold gathers energy, release spends it once, reading areas stay quiet.” A new space site can express that through a destination marker and restrained orbital light; an agency site can express it through a project image and directional reveal.

Retain the timing and ownership principles where they work; choose geometry, palette, material, and intensity from the destination site's own art direction. Do not assume a reference's special behavior is correct for small buttons, forms, mobile scrolling, or every footer link. Apply the requested pass to the current site; mention other candidate sites without editing them unless they are in scope.
