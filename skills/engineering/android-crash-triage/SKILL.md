---
name: android-crash-triage
description: "Diagnose an Android crash report using the affected release, stack frames and matching build artifacts."
---

# Triage an Android crash

Record the release, ABI, OS, frequency, affected process and whether the stack is Java/Kotlin or native. Match native symbols by build ID. A function name from a different build can send the entire investigation down the wrong path.

Read the first meaningful application or dependency frame and its caller. Compare library versions, build configuration and device distribution against a known-good release. Keep hypotheses ranked by the observation that would distinguish them.

Use synthetic data and the matching device or emulator where possible. Report the confidence, smallest proposed fix and what would verify it on the affected build. Preserve raw diagnostic evidence privately.
