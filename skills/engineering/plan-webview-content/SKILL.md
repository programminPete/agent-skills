---
name: plan-webview-content
description: "Review navigation and recovery behavior when a native app embeds web content."
---

# Plan embedded web content

Draw the boundary between native routes, in-view navigation and links handed to the OS. Follow an example of each through initial load, redirect, back navigation and app resume. Verify URL and origin checks where the bridge crosses that boundary.

Define what the user sees on expiry, empty content and offline reload. Exercise the real embedded view on the target platform. Record which behaviors a desktop-browser preview cannot establish.
