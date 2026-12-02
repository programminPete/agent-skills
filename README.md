# Agent Skills

Reusable workflows for building products, designing interfaces, working with 3D and media, and evaluating the result. The same skill directory can be used by Codex and Claude Code.

## Browse

| Collection | Contents |
| --- | --- |
| [Product development](skills/product-development) | Brainstorming, specifications, plans, implementation and verification |
| [Engineering](skills/engineering) | Maintainability, model-backed features, mobile QA, release preparation and skill evaluation |
| [Design](skills/design) | Brand research, runnable UI, product critique and interaction design |
| [Creative technology](skills/creative-technology) | Three.js, Blender, atmospheric effects, walkable levels and gameplay cameras |
| [Research and growth](skills/research-and-growth) | Source-based briefs, competitive research, measurement and technical writing |
| [Media](skills/media) | Screen capture, mockup animation, frame inspection and showcase videos |
| [Community skills](catalog/community.md) | Selected upstream techniques linked to their original publishers and exact revisions |

Browse the [workflows maintained here](catalog/originals.md). Each has its own `SKILL.md` and loads supporting references on demand.

The optional community catalog links to external work, including web design techniques by [Meng To](https://github.com/MengTo/Skills). Selecting one downloads the publisher's version into an ignored local cache. [Authorship and sources](catalog/maintenance.md#authorship-and-sources)

The workflows and tooling maintained here use the [MIT license](LICENSE). External skills keep their publishers' licenses.

## Install

On macOS or Linux, use Git and Python 3.9 or newer. Keep the checkout in a stable location. These examples install a single skill into the personal discovery directories of both clients.

```sh
git clone https://github.com/programminPete/agent-skills.git
cd agent-skills
python3 scripts/install.py --skill verify-feature --dry-run
python3 scripts/install.py --skill verify-feature
```

To install the workflows maintained here, use `python3 scripts/install.py --agent both`. Add `--with-upstream` to include all pinned community skills, or pass a name with `--skill` to select just one. The first installation from a publisher needs network access. Subsequent runs reuse the pinned checkout in `.cache/upstreams/`. Some workflows require additional tools such as Blender, FFmpeg or an authorized browser.

Existing same-name installations stop the default operation before any links change. Choose `--existing keep` to retain them, or `--existing backup` to move conflicts to a separate run directory under `~/.local/state/agent-skills/backups/` before replacing them. The backup tree mirrors original absolute paths beneath the run directory. To restore a skill, remove its installed link and move its backed-up entry back to its original location. Relative links regain their original meaning at that location.

## Use in an agent

On a Mac with older Codex installations, `--existing keep` also checks for a same-name legacy skill in `$CODEX_HOME/skills` (normally `~/.codex/skills`) before creating a duplicate registration. A different machine can install the public version directly.

| Agent | Personal discovery directory | Example request |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | “Use $verify-feature to review the resend flow against these acceptance criteria.” |
| Claude Code | `~/.claude/skills/` | `/verify-feature Review the resend flow against these acceptance criteria.` |

Open a fresh session to check discovery. For project scope or a compatible client with a different discovery path, pass `--target /path/to/skills`. A machine-local symlink works while its source checkout is present. To share a skill through another repository, copy its complete folder into that project's documented discovery path.

The workflows use the tools available in the current session and follow the project's instructions and approved copy. A reference to a browser, image generator or secondary reviewer describes a capability the workflow may need. Use an available equivalent and report what was actually verified. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Agent Skills specification](https://agentskills.io/specification)

## Keep skills current

```sh
git pull --ff-only
python3 scripts/check.py
python3 scripts/install.py --agent both --existing keep
```

Linked workflows follow edits immediately. To refresh external skills, repeat your original selection with `--skill` or `--with-upstream`. To check for newer publisher revisions, run `python3 scripts/check.py --upstreams`. The [maintenance guide](catalog/maintenance.md) covers feedback, behavioral trials, update review and client compatibility.
