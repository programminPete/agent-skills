"""Link selected skills into local agent discovery directories (macOS/Linux)."""

import argparse
import fcntl
import os
import subprocess
import sys
import tempfile
import uuid
from contextlib import contextmanager
from pathlib import Path

from library import REVISION, ROOT, catalog


def run_git(directory, *args, stdin=None):
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-C", str(directory), *args],
        input=stdin, text=True, stdout=subprocess.PIPE, check=True,
    )
    return result.stdout.strip()


def prepare_upstream(cache, skills):
    first = skills[0]
    destination = cache / first.upstream / first.revision
    if destination.is_dir():
        if run_git(destination, "rev-parse", "HEAD") != first.revision:
            raise ValueError(f"Cached checkout has a different revision: {destination}")
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as staging:
        checkout = Path(staging) / "checkout"
        checkout.mkdir()
        run_git(checkout, "init", "--quiet")
        url = f"https://github.com/{first.upstream}.git"
        run_git(checkout, "remote", "add", "origin", url)
        run_git(checkout, "fetch", "--quiet", "--depth=1", "--filter=blob:none", "origin", first.revision)
        patterns = ["/LICENSE*", "/README*", "/*BEST_PRACTICES.md"]
        for skill in skills:
            patterns.append("/**" if skill.path == Path(".") else f"/{skill.path}/**")
        # Install skills as instruction bundles. Loading a host plugin is a separate choice.
        patterns.extend(["!**/.claude-plugin/**", "!**/.mcp.json", "!**/hooks/hooks.json"])
        run_git(checkout, "sparse-checkout", "set", "--no-cone", "--stdin", stdin="\n".join(patterns) + "\n")
        run_git(checkout, "checkout", "--quiet", "--detach", first.revision)
        for skill in skills:
            if not (checkout / skill.path / "SKILL.md").is_file():
                raise ValueError(f"Missing upstream skill at pinned revision: {skill.name}")
        checkout.rename(destination)


def destinations(args):
    if args.target:
        return [args.target.expanduser().absolute()]
    home = Path.home()
    roots = {"codex": home / ".agents/skills", "claude": home / ".claude/skills"}
    return list(roots.values()) if args.agent == "both" else [roots[args.agent]]


def link_state(destination, source, skill, cache):
    if destination.is_symlink():
        target = destination.resolve()
        if target == source.resolve():
            return "current"
        # A previously installed revision of this same upstream skill can be moved forward.
        publisher_cache = (cache / skill.upstream).resolve()
        if skill.upstream and target.is_relative_to(publisher_cache):
            parts = target.relative_to(publisher_cache).parts
            if parts and REVISION.fullmatch(parts[0]) and Path(*parts[1:]) == skill.path:
                return "update"
    if os.path.lexists(destination):
        return "conflict"
    return "install"


def make_plan(roots, chosen, cache, existing):
    plan = []
    shared_codex = Path.home() / ".agents/skills"
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    for root in roots:
        for skill in chosen:
            source = skill.source(cache)
            destination = root / skill.name
            if existing == "keep" and root == shared_codex and not os.path.lexists(destination):
                legacy = codex_home / "skills" / skill.name
                if (legacy / "SKILL.md").is_file() and legacy.resolve() != source.resolve():
                    plan.append(("keep", legacy, source, skill))
                    continue
            if root.resolve().is_relative_to(source.resolve()) or source.resolve().is_relative_to(destination):
                raise ValueError(f"Install destination overlaps source: {destination}")
            action = link_state(destination, source, skill, cache)
            if action == "conflict":
                if existing == "error":
                    raise ValueError(f"Existing skill: {destination}. Select --existing keep or backup.")
                action = existing
            plan.append((action, destination, source, skill))
    return plan


def install_entry(action, destination, source, backups):
    if action in ("current", "keep"):
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Stage on the destination filesystem so updates replace old links atomically.
    temporary = destination.with_name(f".agent-skill-{uuid.uuid4().hex}")
    temporary.symlink_to(source, target_is_directory=True)
    saved = None
    try:
        if action == "backup":
            # Store the path relative to the filesystem root to disambiguate agent directories.
            saved = backups / destination.relative_to(destination.anchor)
            saved.parent.mkdir(parents=True, exist_ok=True)
            destination.rename(saved)
        if action == "install" and os.path.lexists(destination):
            raise ValueError(f"Destination appeared during installation: {destination}")
        temporary.replace(destination)
    except BaseException:
        if saved is not None and os.path.lexists(saved) and not os.path.lexists(destination):
            saved.rename(destination)
        raise
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def installation_lock(state):
    state.mkdir(parents=True, exist_ok=True)
    with (state / "install.lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def install(args):
    entries = catalog()
    if args.skill:
        unknown = sorted(set(args.skill) - entries.keys())
        if unknown:
            raise ValueError(f"Unknown skills: {', '.join(unknown)}")
        chosen = [entries[name] for name in sorted(set(args.skill))]
    else:
        chosen = [s for s in entries.values() if args.with_upstream or not s.upstream]

    cache = (ROOT / ".cache/upstreams").resolve()
    state = Path.home() / ".local/state/agent-skills"
    roots = destinations(args)
    if args.dry_run:
        for action, dest, source, _ in make_plan(roots, chosen, cache, args.existing):
            print(f"{action:8} {dest} -> {source}")
        return
    with installation_lock(state):
        plan = make_plan(roots, chosen, cache, args.existing)
        required = {s.upstream for action, _, _, s in plan if s.upstream and action != "keep"}
        for repo in sorted(required):
            prepare_upstream(cache, [s for s in entries.values() if s.upstream == repo])
        for action, _, source, _ in plan:
            if action != "keep" and not (source / "SKILL.md").is_file():
                raise ValueError(f"Incomplete source: {source}")
        backups = state / "backups" / uuid.uuid4().hex
        for action, destination, source, _ in plan:
            install_entry(action, destination, source, backups)
            print(f"{action:8} {destination}")
        if backups.exists():
            print(f"Backups: {backups}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--agent", choices=["codex", "claude", "both"], default="both")
    target.add_argument("--target", type=Path, help="An alternative agent skill directory.")
    parser.add_argument("--skill", action="append", help="Select one named skill. Repeat as needed.")
    parser.add_argument("--with-upstream", action="store_true", help="Include all pinned community skills.")
    parser.add_argument("--existing", choices=["error", "keep", "backup"], default="error")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing or fetching.")
    args = parser.parse_args()
    try:
        install(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
