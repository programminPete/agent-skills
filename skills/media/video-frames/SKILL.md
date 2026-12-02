---
name: video-frames
description: "Extract timestamped stills from a recording for layout, motion or interaction analysis."
---

# Inspect video frames

Use a new output directory for each pass. Read the source dimensions, duration and rotation with ffprobe or a comparable media inspector. Take a sparse first pass to locate the event, then sample a short window around onset, midpoint and settle. Retain timestamps and source identity.

Use a command such as `ffmpeg -ss 4.2 -i input.mp4 -frames:v 1 -vf scale=800:-1 frame-4.2s.png` in the new directory. Substitute a measured time and quote actual paths. For variable-frame-rate material, consult frame presentation timestamps when timing precision matters.

Report what consecutive frames establish and where audio, real-time playback or a finer sample would change the conclusion. Keep previous passes available for comparison.
