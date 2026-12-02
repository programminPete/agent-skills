"""Exercise attribution checks without a publisher checkout or network access."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_overlap import find_matches
from install import run_git


class OverlapTests(unittest.TestCase):
    def test_renamed_prose_and_identical_asset_but_not_short_shared_phrases(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "source"
            source.mkdir()
            run_git(source, "init", "--quiet")
            sentence = " ".join(f"word{i}" for i in range(24))
            (source / "SKILL.md").write_text("# Publisher title\n" + sentence)
            (source / "icon.bin").write_bytes(b"test asset")
            run_git(source, "add", ".")
            run_git(source, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "commit", "--quiet", "-m", "Synthetic publisher")
            note = root / "note.md"
            asset = root / "example.bin"
            short = root / "short.md"
            note.write_text("# New title\n" + sentence.upper().replace(" ", ", "))
            asset.write_bytes(b"test asset")
            short.write_text("word1 word2 word3")
            self.assertEqual(
                set(find_matches([note, asset, short], source)),
                {(note, "SKILL.md"), (asset, "icon.bin")},
            )
