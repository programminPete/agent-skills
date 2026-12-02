"""Behavior checks for the evidence helper; no Blender required."""

import json
import math
from pathlib import Path
import tempfile
import unittest

from PIL import Image, ImageDraw

from compare_reference import HEADER_HEIGHT, compare


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.reference = self.root / "reference.png"
        self.render = self.root / "render.png"
        self.output = self.root / "output"
        Image.new("RGBA", (100, 80), (200, 60, 10, 128)).save(self.reference)
        Image.new("RGBA", (100, 80), (200, 60, 10, 128)).save(self.render)

    def mask(self, name, box):
        image = Image.new("L", (100, 80))
        ImageDraw.Draw(image).rectangle(box, fill=255)
        path = self.root / name
        image.save(path)
        return path

    def landmarks(self, points=None, **changes):
        data = {"coordinate_space": "pixel", "object_diagonal_px": 50,
                "points": points if points is not None else [
                    {"id": "rim", "reference": [10, 10], "render": [13, 14], "critical": True},
                    {"id": "base", "reference": [30, 30], "render": [30, 30], "weight": 3}]}
        data.update(changes)
        path = self.root / "landmarks.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def test_perfect_match(self):
        mask = self.mask("mask.png", (10, 10, 29, 29))
        landmarks = self.landmarks([{"id": "same", "reference": [10, 10], "render": [10, 10]}])
        report = compare(self.reference, self.render, self.output, mask, mask, landmarks)
        self.assertEqual(report["mask_metrics"]["binary_iou"], 1)
        self.assertEqual(report["landmark_metrics"]["max_px"], 0)
        self.assertEqual(report["omissions"], [])
        with Image.open(self.output / "appearance-difference.png") as diff:
            self.assertIsNone(diff.crop((0, HEADER_HEIGHT, 100, 80 + HEADER_HEIGHT)).convert("RGB").getbbox())
        with Image.open(self.output / "side-by-side.png") as pair:
            self.assertEqual(pair.getpixel((5, HEADER_HEIGHT + 5)), (200, 60, 10, 128))
        self.assertEqual(json.loads((self.output / "report.json").read_text()), report)

    def test_shifted_mask(self):
        reference_mask = self.mask("reference-mask.png", (10, 10, 29, 29))
        render_mask = self.mask("render-mask.png", (20, 10, 39, 29))
        metric = compare(self.reference, self.render, self.output, reference_mask, render_mask)["mask_metrics"]
        self.assertAlmostEqual(metric["binary_iou"], 1 / 3)
        self.assertEqual(metric["intersection_pixels"], 200)
        self.assertEqual(metric["bbox_center_delta_px"], [10, 0])
        self.assertEqual(metric["bbox_edge_delta_px"], [10, 0, 10, 0])

    def test_weighted_shifted_landmarks(self):
        metric = compare(self.reference, self.render, self.output, landmarks=self.landmarks())["landmark_metrics"]
        self.assertEqual(metric["weighted_mean_px"], 1.25)
        self.assertEqual(metric["weighted_rms_px"], 2.5)
        self.assertEqual(metric["max_px"], 5)
        self.assertEqual(metric["weighted_mean_object_diagonal_percent"], 2.5)
        self.assertEqual(metric["critical_points"][0]["id"], "rim")
        self.assertEqual(metric["critical_points"][0]["error_object_diagonal_percent"], 10)

    def test_no_mask_never_infers_alpha(self):
        report = compare(self.reference, self.render, self.output)
        self.assertIsNone(report["mask_metrics"])
        self.assertIsNone(report["landmark_metrics"])
        self.assertEqual(len(report["omissions"]), 2)
        self.assertNotIn("score", report)
        self.assertNotIn("pass", report)
        self.assertEqual(report["compositing"]["backdrop_rgb"], [128, 128, 128])

    def test_mismatched_dimensions(self):
        Image.new("RGB", (99, 80)).save(self.render)
        with self.assertRaisesRegex(ValueError, "dimensions must match"):
            compare(self.reference, self.render, self.output)
        self.assertFalse(self.output.exists())

    def test_masks_must_be_paired_and_valid(self):
        valid = self.mask("valid-mask.png", (10, 10, 29, 29))
        with self.assertRaisesRegex(ValueError, "both"):
            compare(self.reference, self.render, self.output, reference_mask=valid)
        for name, image, message in [
            ("empty.png", Image.new("L", (100, 80)), "no foreground"),
            ("wrong-size.png", Image.new("L", (20, 20), 255), "dimensions"),
            ("alpha.png", Image.new("RGBA", (100, 80), (255, 255, 255, 0)), "opaque"),
            ("color.png", Image.new("RGB", (100, 80), (255, 0, 0)), "grayscale"),
        ]:
            with self.subTest(name=name):
                path = self.root / name
                image.save(path)
                with self.assertRaisesRegex(ValueError, message):
                    compare(self.reference, self.render, self.output, valid, path)

    def test_threshold_includes_128(self):
        mask = Image.new("L", (100, 80), 127)
        mask.putpixel((4, 4), 128)
        path = self.root / "threshold.png"
        mask.save(path)
        metric = compare(self.reference, self.render, self.output, path, path)["mask_metrics"]
        self.assertEqual(metric["reference_foreground_pixels"], 1)

    def test_rejects_malformed_landmarks(self):
        cases = [
            {"points": []}, {"points": [None]},
            {"coordinate_space": "normalized"}, {"object_diagonal_px": 0},
            {"object_diagonal_px": math.nan},
            {"points": [{"id": "p", "reference": [1, 1], "render": [math.nan, 2]}]},
            {"points": [{"id": "p", "reference": [1, 1], "render": [2, 2], "weight": -1}]},
            {"points": [{"id": "p", "reference": [1, 1], "render": [2, 2], "critical": "yes"}]},
            {"points": [{"id": "p", "reference": [1, 1], "render": [2, 2]}] * 2},
            {"points": [{"id": "p", "reference": [1, 1], "render": [100, 2]}]},
        ]
        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    compare(self.reference, self.render, self.output, landmarks=self.landmarks(**case))
        broken = self.root / "broken.json"
        broken.write_text("{not json}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Cannot read landmark JSON"):
            compare(self.reference, self.render, self.output, landmarks=broken)

    def test_rejects_non_png_and_input_overwrite(self):
        bad = self.root / "bad.png"
        bad.write_text("not an image", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Cannot read PNG"):
            compare(bad, self.render, self.output)
        input_path = self.root / "overlay.png"
        Image.new("RGB", (100, 80)).save(input_path)
        original = input_path.read_bytes()
        with self.assertRaisesRegex(ValueError, "overwrite an input"):
            compare(input_path, self.render, self.root)
        self.assertEqual(input_path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
