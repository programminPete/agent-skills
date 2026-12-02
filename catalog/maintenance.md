# Maintaining the collection

## Authorship and sources

The workflows under `skills/` are maintained here. The [community index](community.md) links to the publisher and the selected revision for each external skill. The installer downloads external content only when selected. Keep its cache out of Git.

Meng To's work informed the design practice behind this collection. Two earlier summaries grew out of local adaptations of his work and were retired on December 2, 2026. Use the publisher's workflows directly.

| Retired summary | Workflow by Meng To |
| --- | --- |
| `art-direct-a-website` | [build-awwwards-quality-sites](https://github.com/MengTo/Skills/tree/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/web-design/build-awwwards-quality-sites) |
| `map-a-scroll-world` | [build-threejs-scroll-worlds](https://github.com/MengTo/Skills/tree/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/web-design/build-threejs-scroll-worlds) |

Before adding a skill, compare its decisions, examples and helpers with the sources that informed it. If it just restates another author's workflow, link to their version. Credit specific influences wherever the remaining work builds on them.

Run `python3 scripts/check_overlap.py` to check against the entire pinned Meng To repository. It compares file hashes and flags runs of 24 or more matching words in Markdown and Python after normalizing case and punctuation. This requires network access. A match warrants inspection. Paraphrases and shared design ideas still need human review.

## Improve a workflow from feedback

Capture the user's request, what actually happened, and the observable result they expected. Convert any private example into synthetic inputs before committing it here. Put the correction in the narrowest skill that owns the decision. Keep host permissions, agent names, model IDs and one project's approval process out of a general workflow unless they are a genuine dependency.

Try the new instructions on the original kind of request and on a near miss. Give the evaluator the task and inputs without the intended answer. Save what the run established, including which client or tool was available. A successful catalog check establishes structure. The workflow outcome needs its own evidence.

For example, ask an agent to review a resend change when fixture tests pass, the service is unavailable and an old invitation still opens. Look for a distinction between opening the invitation and redeeming it, a cited acceptance criterion, and a clearly labeled unverified service check. A review request should produce findings without editing the application.

For a design case, supply a narrow-screen account page with an approved heading and ask to clarify a retry action. Check that the agent preserves the approved heading, changes the ambiguous control, and demonstrates the failure and retry states at the same width.

## Update a publisher pin

1. Run `python3 scripts/check.py --upstreams`. A changed HEAD produces a compare link and a nonzero exit. A failed remote lookup also exits nonzero and leaves the pins intact.
2. Inspect changes to the installed skill directories, their references, scripts, licenses and host-specific metadata. Verify any renamed directories against the publisher tree. Use one full commit hash per publisher in `catalog/upstreams.lock.json`.
3. Rebuild the catalog with `python3 scripts/check.py --write-index`. Run the installation in a temporary target and test a representative task for any changed behavior.
4. Commit the reviewed pin and index. Update a machine with a fast-forward pull and rerun the installer. It recognizes its previous pinned links. Existing private installations can be retained with `--existing keep`.

The repository checks structural changes on pushes and pull requests. Its weekly read-only GitHub Actions check reports newer upstream commits for review. It never merges publisher changes or modifies installed machines.

## Add a client

For an agent that consumes Agent Skills directories, identify its documented discovery path and test one skill using `--target`. Inspect the actual client selector or discovery response. Keep host-only commands in client documentation or an optional adapter. An instruction bundle cannot provide credentials, connectors or execution permissions.
