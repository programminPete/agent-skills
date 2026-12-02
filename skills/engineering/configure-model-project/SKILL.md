---
name: configure-model-project
description: "Set up or improve an application workflow that uses a language, vision or generation model."
---

# Configure a model-backed operation

Trace one real request from input assembly through the provider call, validation, persistence and display. Find the project’s existing provider adapter and model configuration. Read the current provider documentation and available models for the modalities, tools, structured output and latency the operation needs.

Use representative examples, a hard case and a failure case to compare configurations. Hold the input and scoring criteria fixed while changing one meaningful variable. Record model identifier, settings, date, observed quality, latency and cost if available. Keep identifiers configurable.

Validate outputs at the application boundary. Preserve cancellation, retry and billing semantics. A retried provider call must not duplicate a product action. Separate traces appropriate for debugging from private inputs that should stay out of logs.
