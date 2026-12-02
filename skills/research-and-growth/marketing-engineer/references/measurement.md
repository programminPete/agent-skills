# Measurement and experiment decisions

Use this for instrumentation, testing, paid optimization, lifecycle measurement, and outcome reviews. Tailor rigor to the business decision, traffic, exposure risk, and available data.

## Define the outcome before the dashboard

Name the business outcome and the nearest useful observable event. Define numerator, denominator, cohort, time window, exclusions, source, timezone, currency, and whether the result represents gross revenue, net revenue, or contribution. Do not relabel margin as purchase revenue in a platform's standard event; use a documented custom signal or value configuration when appropriate.

Connect leading indicators to later value: qualified lead to sale, signup to activation and retention, order to refund-adjusted contribution. A click can diagnose a step without being the final success metric. Use current business economics rather than generic CAC, ROAS, or lifetime-value targets. Missing lifetime-value evidence is not permission to project indefinite retention.

## Establish data quality

Trace a representative journey from interaction to the source-of-truth record and downstream provider. Check event meaning, identifiers, timestamps, values, currency, campaign metadata, identity transitions, duplicates, missing steps, and consent behavior. Include retries, refreshes, direct loads, relevant cross-domain transitions, and cancellation/refund paths.

Use transaction or event identifiers and the provider's current deduplication contract. Do not assume the same field names or semantics across platforms. Reconcile observed counts and document the expected differences caused by time windows, consent, processing delays, and attribution. A successful request or provider quality score alone does not prove correct business measurement.

Keep personal or confidential values out of URLs, UTMs, and unnecessary analytics properties. Server-side tracking must preserve applicable consent and suppression controls. Instrument only what answers the task; prefer the existing stack and metric definitions.

## Choose a valid learning method

For a randomized test, define eligibility, assignment unit, exposure, control/treatment, primary outcome, guardrails, conversion window, minimum useful effect, and decision rule before launch. Estimate sample and time requirements from credible baseline and traffic inputs. Check sample-ratio mismatch, cross-variant contamination, delayed outcomes, missing data, and concurrent changes before interpreting results.

Match analysis to the tool's statistical method. Do not repeatedly peek at an ordinary fixed-horizon significance test and stop at the first favorable result. Sequential or Bayesian procedures require their own valid decision rules; a label alone does not remove uncertainty. Report counts, effect size, uncertainty, and practical significance, including neutral or harmful results.

Low traffic may make a small-lift A/B test impractical. Explain the limitation and choose a useful alternative: customer interviews, task-based usability observation, a more substantial offer change, a bounded channel pilot, or a directional before/after review. State what it can establish. Do not invent a control group or claim causality from a handful of conversions.

## Attribution and incrementality

Use attribution to describe how a system assigns credit. Estimate incrementality to answer what would have happened without the intervention. Keep platform-reported attribution, first-party outcomes, and incremental estimates labeled separately; overlapping platform conversions cannot simply be summed into total customers.

For lifecycle or campaign holdouts, choose the randomization and group size around the outcome, expected effect, and available population. For geo experiments, assess pre-period comparability, spillovers, seasonality, channel overlap, time to conversion, and power before selecting regions or duration. A fixed number of regions or weeks is not a universal design.

Consider marketing-mix models only when data, variation, confounder controls, and modeling expertise support the question. Record assumptions, uncertainty, calibration evidence when available, and sensitivity. Do not use an elaborate model to manufacture a precise budget recommendation from sparse or unreliable history.

## Close the loop

Record delivery status separately from experiment status. A deployed page can still have an unverified event, an incomplete sample, or an unknown business result. Resolve data-quality problems before treating a result as a basis for automated spending.

Report the decision supported now and what could change it. Include implementation and maintenance cost when deciding whether a workflow saved time or money. Preserve unsuccessful and inconclusive results so the next session does not repeat the same experiment unknowingly.
