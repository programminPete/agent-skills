---
name: prepare-release-branch
description: "Create a requested release branch and align user-visible versions across platforms in a repository with a release convention."
---

# Prepare a release branch

Read the project’s release instructions and inspect recent release commits. Resolve the requested base to a specific commit and distinguish the marketing version from CI-owned build counters. Inspect every shipped target, including alternate flavors and extensions.

Use the project naming convention and the explicit base. Check for an existing branch before creating anything. Update only the intended version fields. Parse the resulting manifests with their native tools and compare with the expected list. Report branch, base and the changed versions. Publishing is a distinct operation.
