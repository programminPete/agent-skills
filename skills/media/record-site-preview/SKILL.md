---
name: record-site-preview
description: "Capture and finish a short video of a runnable site or WebGL interaction."
---

# Record a website preview

Choose a sequence around one real user task. Match browser viewport and recording dimensions, use a deterministic starting state and wait for actual content readiness. Use the host’s preferred browser when it supports the requested capture.

Drive the interaction at readable speed, leaving a settled final frame. Inspect a raw sample for missing GPU content or system audio before recording the full sequence. Preserve the source frame rate unless a different delivery rate was requested.

Trim dead time, export for the target player, decode the finished file and inspect representative frames. Check duration, dimensions and audio streams. Report whether the video contains audio.
