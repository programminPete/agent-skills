---
name: evaluate-agent-skill
description: "Revise a reusable skill from a concrete failure, user correction or change in agent capabilities."
---

# Evaluate an agent skill

Record the request, the observed behavior, and what a user could see if the skill worked. Identify where the decision failed: discovery description, instructions, missing evidence, unavailable tool or obsolete reference. Correct the narrowest cause.

Build a synthetic case that reproduces the decision without exposing the original material. Include a nearby request that should take a different route. Try the revised instructions in a fresh context when available, giving the evaluator the request and artifacts without the expected answer.

Compare the observable outputs, record model/tool/date for actual runs and retain remaining uncertainty. Update a pinned upstream only after reading its changes. Keep tool-specific invocation advice conditional on the capability being available.
