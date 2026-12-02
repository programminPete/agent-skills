"""Read the public skill catalog and its immutable upstream selections."""

import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*")
REVISION = re.compile(r"[0-9a-f]{40}")


@dataclass(frozen=True)
class Skill:
    name: str
    path: Path
    group: str
    description: str = ""
    upstream: str = ""
    revision: str = ""

    def source(self, cache):
        if self.upstream:
            return cache / self.upstream / self.revision / self.path
        return ROOT / self.path


def original_skill(entry):
    # The public library uses two one-line YAML fields. A JSON string is a YAML string.
    text = entry.read_text(encoding="utf-8")
    front, marker, body = text.removeprefix("---\n").partition("\n---\n")
    if not text.startswith("---\n") or not marker or not body.strip():
        raise ValueError(f"Missing skill frontmatter or body: {entry}")
    fields = dict(line.split(": ", 1) for line in front.splitlines())
    name = fields["name"]
    description = json.loads(fields["description"])
    if name != entry.parent.name or not isinstance(description, str) or not 1 <= len(description) <= 1024:
        raise ValueError(f"Invalid skill name or description: {entry}")
    return Skill(name, entry.parent.relative_to(ROOT), entry.parent.parent.name, description)


def catalog():
    skills = [original_skill(entry) for entry in sorted((ROOT / "skills").glob("*/*/SKILL.md"))]
    locks = json.loads((ROOT / "catalog/upstreams.lock.json").read_text())
    for repo, record in locks.items():
        revision = record["revision"]
        if not REPO.fullmatch(repo) or not REVISION.fullmatch(revision):
            raise ValueError(f"Invalid upstream pin: {repo}")
        for name, location in record["skills"].items():
            if location != "." and not all(SLUG.fullmatch(part) for part in location.split("/")):
                raise ValueError(f"Invalid upstream directory: {location}")
            skills.append(Skill(name, Path(location), "community", upstream=repo, revision=revision))

    indexed = {}
    for skill in skills:
        if not SLUG.fullmatch(skill.name) or len(skill.name) > 64 or skill.name in indexed:
            raise ValueError(f"Duplicate or invalid skill: {skill.name}")
        indexed[skill.name] = skill
    return indexed
