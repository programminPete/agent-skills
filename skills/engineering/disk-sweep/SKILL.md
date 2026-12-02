---
name: disk-sweep
description: "Find reclaimable development artifacts and support a user-approved local cleanup."
---

# Review disk cleanup candidates

Start read-only in the requested locations. Group candidates by actual disk use, regeneration cost and last use. Inspect active processes, worktrees, untracked files and symlinks before describing something as disposable.

Present exact paths, expected savings and recovery options. Get item-specific authorization for deletion and recheck each path immediately before the action. Prefer the platform’s recoverable removal method. Measure free space afterward and report actual recovery separately from estimates.
