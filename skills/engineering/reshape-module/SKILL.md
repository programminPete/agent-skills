---
name: reshape-module
description: "Extract, reorganize or promote a prototype module while preserving its consumers and behavior."
---

# Restructure a reusable module

Map imports, registry entries, style ownership, data assumptions and runtime side effects. Capture a baseline through the existing preview or public entry point. Select a boundary that has meaningful inputs and a clear owner.

Move behavior in reversible steps. Keep compatible exports while migrating callers when needed. Check production and preview consumers separately. Retire the old path only after all active consumers and registry entries are accounted for and the removal is in scope.
