# Measurement decisions

First identify SDK/custom sender, backend capture, account region, identity mode, event names, property allowlists, consent/opt-out controls, test environments and limits. A custom collector may not populate a provider's standard web/session dashboards.

Use stable destination IDs plus placement IDs. Map them to reviewed public URLs, normalized source routes and finite surface enums. Avoid arbitrary URL/query/hash/text capture; paths themselves may contain sensitive data. Email/phone actions should use semantic keys unless a justified reviewed contract says otherwise. Carry device/source context explicitly when later-event reporting needs it; properties on a page-load event do not automatically become person/session properties.

Inventory ordinary anchors, image links, modals, custom routers, new tabs, keyboard/touch, WebGL controls, animated departures, embedded apps and standalone study pages. Capture at the accepted-action boundary once; a cancelled default can still mean accepted client-side navigation. Preserve navigation even when analytics fails. Count subsequent intentional actions while deduplicating duplicated handlers. Never infer full destination coverage from a parent application's SDK.

Distinguish activation, destination arrival, usable readiness and confirmed outcome. An outbound click cannot prove the destination loaded. A mailto/call/booking click is intent; actual submissions, bookings, purchases or qualified leads need appropriate authoritative evidence. If the destination is not controlled, report the boundary.

Identity determines valid metrics. Daily cookieless hashes cannot establish returning people, monthly human uniques, cross-device identity or cross-domain funnels. Check the actual provider implementation: salts, hostname input, collisions, midnight boundary and reporting timezone. No cross-site IDs or persistent cookies should be introduced merely to repair a dashboard. Retention analysis is a separate product/privacy decision.

Build a destination table (total activations + valid uniques), acquisition/page trends, ordered same-project journeys, error/readiness view and confirmed outcome view when supported. Define denominators. Clicks/page views can exceed 100%; label as a ratio. Placement CTR requires comparable exposure cohorts. Do not sum segment uniques. Match funnel project/destination across steps, using separate filtered funnels if needed.

For migration, version events/properties and annotate release dates. Missing historical properties remain unknown. Temporary dual-writing can preserve old dashboards but each new insight must count one event family. Store insight definitions with their ownership and scope. Keep provider credentials out of client HTML; a live multi-client portal requires backend authorization and client isolation.

Validate with a controlled sequence and expected counts, privacy/payload checks, duplicate/new-tab/navigation checks, direct destination loads and failure handling. Use local no-send diagnostics first; after an authorized release verify actual ingested events in the provider. A transport 200 may not mean accepted ingestion.

References to verify at use:

- [PostHog cookieless mode](https://posthog.com/tutorials/cookieless-tracking)
- [PostHog aggregations](https://posthog.com/docs/product-analytics/trends/aggregations)
- [PostHog funnels](https://posthog.com/docs/product-analytics/funnels)

Keep conclusions proportional: a small funnel screenshot is not a causal explanation of drop-off, and missing telemetry is not zero activity.
