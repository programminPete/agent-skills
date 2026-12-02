"""Validate the catalog, rebuild its indexes, or check for upstream changes."""

import argparse
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

from library import ROOT, catalog


def indexes(skills):
    groups = defaultdict(list)
    for skill in skills.values():
        groups[skill.upstream or skill.group].append(skill)
    own = [
        "# Maintained workflows",
        "",
        "Each link opens a workflow maintained in this repository. "
        "See the [source notes](maintenance.md#authorship-and-sources) and "
        "the [external skills by publisher](community.md).",
        "",
    ]
    community = ["# Community skills", "", "These skills are fetched directly from their publishers at the reviewed commits. Each link opens the exact revision selected in this collection.", ""]
    for group, entries in sorted(groups.items()):
        upstream = bool(entries[0].upstream)
        lines = community if upstream else own
        lines.extend([f"## {group if upstream else group.replace('-', ' ').title()}", ""])
        if group == "MengTo/Skills":
            lines.extend(["These skills are by [Meng To](https://github.com/MengTo/Skills).", ""])
        for skill in sorted(entries, key=lambda s: s.name):
            if upstream:
                url = f"https://github.com/{group}/tree/{skill.revision}"
                if skill.path != Path("."):
                    url += f"/{skill.path}"
                lines.append(f"- [{skill.name}]({url})")
            else:
                lines.append(f"- [{skill.name}](../{skill.path}/SKILL.md) — {skill.description}")
        lines.append("")
    return {"originals.md": "\n".join(own), "community.md": "\n".join(community)}


def check_links():
    issues = []
    files = [ROOT / "README.md", *(ROOT / "skills").rglob("*.md"), *(ROOT / "catalog").glob("*.md")]
    for file in files:
        if not file.exists():
            issues.append(f"Missing {file.name}")
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^\s)]+)\)", file.read_text()):
            url = urlsplit(target)
            if url.scheme or not url.path:
                continue
            resolved = (file.parent / unquote(url.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                issues.append(f"{file.relative_to(ROOT)}: unresolved {target}")
    return issues


def diff_upstreams(skills):
    drift = []
    pins = {s.upstream: s.revision for s in skills.values() if s.upstream}
    for repo, pinned in sorted(pins.items()):
        remote = f"https://github.com/{repo}.git"
        output = subprocess.check_output(["git", "ls-remote", "--exit-code", remote, "HEAD"], text=True)
        head = output.split()[0]
        if head != pinned:
            drift.append(f"{repo}: https://github.com/{repo}/compare/{pinned}...{head}")
    return drift


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-index", action="store_true")
    parser.add_argument("--upstreams", action="store_true", help="Report publisher revisions that need review.")
    args = parser.parse_args()
    skills = catalog()
    issues = []
    for name, content in indexes(skills).items():
        path = ROOT / "catalog" / name
        if args.write_index:
            path.write_text(content)
        elif not path.exists() or path.read_text() != content:
            issues.append(f"Stale index {name}. Run python3 scripts/check.py --write-index.")
    issues.extend(check_links())
    if args.upstreams:
        issues.extend(diff_upstreams(skills))
    if issues:
        sys.exit("\n".join(issues))
    original = sum(not skill.upstream for skill in skills.values())
    print(f"Validated {original} maintained workflows and {len(skills) - original} external skills.")


if __name__ == "__main__":
    main()
