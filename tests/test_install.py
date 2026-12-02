"""Exercise actual discovery paths and recoverability without touching user installations."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import install
from library import Skill


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name) / "home"

    def invoke(self, *arguments):
        env = {**os.environ, "HOME": str(self.home)}
        env.pop("CODEX_HOME", None)
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "install.py"), *arguments],
            capture_output=True, text=True, env=env,
        )

    def test_both_clients_and_repeat_install(self):
        result = self.invoke("--skill", "verify-feature")
        self.assertEqual(result.returncode, 0, result.stderr)
        a = self.home / ".agents/skills/verify-feature"
        b = self.home / ".claude/skills/verify-feature"
        self.assertEqual(a.resolve(), b.resolve())
        self.assertTrue((b / "SKILL.md").is_file())
        self.assertEqual(self.invoke("--skill", "verify-feature").stdout.count("current"), 2)

    def test_dry_run_of_an_upstream_fetch_is_read_only(self):
        result = self.invoke("--skill", "dogfood", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.home.exists())

    def test_conflict_preflights_all_targets_and_keep_is_selective(self):
        destination = self.home / ".claude/skills/verify-feature"
        destination.mkdir(parents=True)
        (destination / "note").write_text("local")
        self.assertNotEqual(self.invoke("--skill", "verify-feature").returncode, 0)
        self.assertFalse((self.home / ".agents").exists())
        result = self.invoke("--skill", "verify-feature", "--existing", "keep")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((destination / "note").read_text(), "local")
        self.assertTrue((self.home / ".agents/skills/verify-feature").is_symlink())

    def test_backup_keeps_original_files(self):
        destination = self.home / ".agents/skills/design-engineer"
        destination.mkdir(parents=True)
        (destination / "original").write_text("feedback")
        result = self.invoke("--agent", "codex", "--skill", "design-engineer", "--existing", "backup")
        self.assertEqual(result.returncode, 0, result.stderr)
        saved = list((self.home / ".local/state/agent-skills/backups").rglob("original"))
        self.assertEqual([path.read_text() for path in saved], ["feedback"])
        self.assertTrue(destination.is_symlink())
        self.assertFalse((self.home / ".claude").exists())

    def test_keep_preserves_a_personal_legacy_codex_registration(self):
        legacy = self.home / ".codex/skills/design-engineer"
        legacy.mkdir(parents=True)
        (legacy / "SKILL.md").write_text("Personal instructions")
        result = self.invoke("--skill", "design-engineer", "--existing", "keep")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.home / ".agents/skills/design-engineer").exists())
        self.assertEqual((legacy / "SKILL.md").read_text(), "Personal instructions")
        self.assertTrue((self.home / ".claude/skills/design-engineer").is_symlink())

    def test_failed_replacement_restores_displaced_directory(self):
        destination = self.home / "example"
        destination.mkdir(parents=True)
        original = destination / "original"
        original.write_text("keep")
        with patch.object(Path, "replace", side_effect=OSError("simulated failure")):
            with self.assertRaises(OSError):
                install.install_entry("backup", destination, SCRIPTS, self.home / "backups")
        self.assertEqual(original.read_text(), "keep")

    def test_upstream_update_recognizes_only_its_own_prior_pin(self):
        cache = self.home / "cache"
        skill = Skill("example", Path("skills/example"), "community", upstream="vendor/repo", revision="a" * 40)
        target = self.home / "link"
        self.home.mkdir()
        old = cache / skill.upstream / ("b" * 40) / skill.path
        target.symlink_to(old)
        self.assertEqual(install.link_state(target, skill.source(cache), skill, cache), "update")
        target.unlink()
        target.symlink_to(cache / "another/repo" / ("b" * 40) / skill.path)
        self.assertEqual(install.link_state(target, skill.source(cache), skill, cache), "conflict")

    def test_invalid_selection_makes_no_changes(self):
        result = self.invoke("--skill", "../missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.home.exists())


if __name__ == "__main__":
    unittest.main()
