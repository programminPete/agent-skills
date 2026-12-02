#!/usr/bin/env python3
"""Compare aligned PNG evidence without inferring geometry or a quality verdict."""

import argparse
import hashlib
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, UnidentifiedImageError


BACKDROP = (128, 128, 128)
HEADER_HEIGHT = 32


def input_record(path):
    path = Path(path)
    return {"path": str(path.resolve()), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def load_png(path):
    try:
        with Image.open(path) as source:
            if source.format != "PNG":
                raise ValueError(f"Expected PNG input: {path}")
            if getattr(source, "n_frames", 1) != 1:
                raise ValueError(f"Animated PNG is unsupported: {path}")
            source.load()
            return source.convert("RGBA")
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError(f"Cannot read PNG {path}: {exc}") from exc


def load_mask(path, size):
    rgba = load_png(path)
    if rgba.size != size:
        raise ValueError(f"Mask dimensions must equal image dimensions: {path}")
    red, green, blue, alpha = rgba.split()
    if alpha.getextrema() != (255, 255):
        raise ValueError(f"Mask must be opaque; put foreground in grayscale values, not alpha: {path}")
    if ImageChops.difference(red, green).getbbox() or ImageChops.difference(red, blue).getbbox():
        raise ValueError(f"Mask must contain grayscale values, not ambiguous color labels: {path}")
    mask = rgba.convert("L").point(lambda value: 255 if value >= 128 else 0)
    if mask.getbbox() is None:
        raise ValueError(f"Mask has no foreground at threshold >= 128: {path}")
    return mask


def foreground_count(mask):
    return mask.histogram()[255]


def mask_metrics(reference, render):
    intersection = foreground_count(ImageChops.darker(reference, render))
    union = foreground_count(ImageChops.lighter(reference, render))
    reference_bbox, render_bbox = reference.getbbox(), render.getbbox()

    def center(box):
        return [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2]

    reference_center, render_center = center(reference_bbox), center(render_bbox)
    delta = [render_center[i] - reference_center[i] for i in range(2)]
    return {
        "threshold": ">=128 after grayscale luminance conversion; white is foreground",
        "reference_foreground_pixels": foreground_count(reference),
        "render_foreground_pixels": foreground_count(render),
        "intersection_pixels": intersection,
        "union_pixels": union,
        "binary_iou": intersection / union,
        "bbox_convention": "[left, top, right_exclusive, bottom_exclusive], top-left image origin",
        "reference_bbox_px": list(reference_bbox),
        "render_bbox_px": list(render_bbox),
        "bbox_edge_delta_px": [b - a for a, b in zip(reference_bbox, render_bbox)],
        "bbox_center_delta_px": delta,
        "bbox_center_distance_px": math.hypot(*delta),
        "delta_direction": "render minus reference; positive x is right, positive y is down",
    }


def finite_number(value, description, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{description} must be a finite number")
    try:
        value = float(value)
    except OverflowError as exc:
        raise ValueError(f"{description} is too large") from exc
    if not math.isfinite(value) or (positive and value <= 0):
        raise ValueError(f"{description} must be finite" + (" and greater than zero" if positive else ""))
    return float(value)


def load_landmarks(path, size):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read landmark JSON: {exc}") from exc
    if not isinstance(data, dict) or data.get("coordinate_space") != "pixel":
        raise ValueError("Landmarks require coordinate_space: 'pixel'")
    diagonal = finite_number(data.get("object_diagonal_px"), "object_diagonal_px", positive=True)
    points = data.get("points")
    if not isinstance(points, list) or not points:
        raise ValueError("Landmarks require a nonempty points list")
    seen, measured = set(), []
    for point in points:
        if not isinstance(point, dict):
            raise ValueError("Every landmark must be an object")
        identifier = point.get("id")
        if not isinstance(identifier, str) or not identifier.strip() or identifier in seen:
            raise ValueError("Landmark IDs must be nonempty, unique strings")
        seen.add(identifier)
        coordinates = {}
        for key in ("reference", "render"):
            value = point.get(key)
            if not isinstance(value, list) or len(value) != 2:
                raise ValueError(f"{identifier}.{key} must contain [x, y]")
            coordinates[key] = [finite_number(v, f"{identifier}.{key}") for v in value]
            if any(v < 0 or v >= limit for v, limit in zip(coordinates[key], size)):
                raise ValueError(f"{identifier}.{key} lies outside the image")
        weight = finite_number(point.get("weight", 1), f"{identifier}.weight", positive=True)
        critical = point.get("critical", False)
        if not isinstance(critical, bool):
            raise ValueError(f"{identifier}.critical must be true or false")
        delta = [b - a for a, b in zip(coordinates["reference"], coordinates["render"])]
        distance = math.hypot(*delta)
        percent = distance / diagonal * 100
        if not math.isfinite(percent):
            raise ValueError("Landmark percentage overflows; object_diagonal_px is too small")
        measured.append({"id": identifier, **coordinates, "weight": weight, "critical": critical,
                         "delta_px": delta, "error_px": distance,
                         "error_object_diagonal_percent": percent})
    weight_sum = sum(point["weight"] for point in measured)
    if not math.isfinite(weight_sum):
        raise ValueError("Landmark weights overflow; use smaller relative weights")
    # Normalize first, avoiding overflow from weight * distance ** 2.
    mean = sum(point["weight"] / weight_sum * point["error_px"] for point in measured)
    rms = math.sqrt(sum(point["weight"] / weight_sum * point["error_px"] ** 2 for point in measured))
    maximum = max(point["error_px"] for point in measured)
    return {
        "coordinate_space": "pixel; top-left origin; positive x right, positive y down",
        "object_diagonal_px": diagonal,
        "object_diagonal_source": "explicit user-supplied reference-object diagonal; never inferred",
        "count": len(measured),
        "weighted_mean_px": mean,
        "weighted_rms_px": rms,
        "max_px": maximum,
        "weighted_mean_object_diagonal_percent": mean / diagonal * 100,
        "weighted_rms_object_diagonal_percent": rms / diagonal * 100,
        "max_object_diagonal_percent": maximum / diagonal * 100,
        "points": measured,
        "critical_points": [point for point in measured if point["critical"]],
    }


def composite(image):
    backdrop = Image.new("RGBA", image.size, BACKDROP + (255,))
    return Image.alpha_composite(backdrop, image).convert("RGB")


def labeled(image, label):
    result = Image.new("RGBA", (image.width, image.height + HEADER_HEIGHT), (24, 24, 24, 255))
    result.paste(image, (0, HEADER_HEIGHT))
    ImageDraw.Draw(result).text((8, 9), label, fill="white")
    return result


def compare(reference_path, render_path, out_dir, reference_mask=None, render_mask=None, landmarks=None):
    reference, render = load_png(reference_path), load_png(render_path)
    if reference.size != render.size:
        raise ValueError("Reference and render dimensions must match; no resizing or alignment is performed")
    if bool(reference_mask) != bool(render_mask):
        raise ValueError("Provide both --reference-mask and --render-mask, or neither")
    report = {
        "schema_version": 1,
        "inputs": {"reference": input_record(reference_path), "render": input_record(render_path)},
        "dimensions": {"width": reference.width, "height": reference.height},
        "alignment": "none: no crop, resize, translation, rotation, or registration",
        "compositing": {
            "side_by_side": "source RGBA alpha preserved below opaque label header",
            "overlay_and_difference": "each source alpha composited over fixed RGB backdrop before comparison",
            "backdrop_rgb": list(BACKDROP),
            "color_handling": "decoded 8-bit RGB values; no ICC conversion, linearization, or color normalization",
            "overlay": "50/50 blend of composited reference and render",
            "difference": "raw per-channel absolute RGB difference; appearance-only, not geometric accuracy",
        },
        "mask_metrics": None,
        "landmark_metrics": None,
        "omissions": [],
        "interpretation": "Diagnostics only; no aggregate quality score, threshold, or pass/fail verdict",
    }
    if reference_mask:
        ref_mask, candidate_mask = load_mask(reference_mask, reference.size), load_mask(render_mask, reference.size)
        report["inputs"].update(reference_mask=input_record(reference_mask), render_mask=input_record(render_mask))
        report["mask_metrics"] = mask_metrics(ref_mask, candidate_mask)
    else:
        report["omissions"].append("Mask IoU and bounding-box metrics omitted: no explicit mask pair; alpha is not inferred as a mask")
    if landmarks:
        report["landmark_metrics"] = load_landmarks(landmarks, reference.size)
        report["inputs"]["landmarks"] = input_record(landmarks)
    else:
        report["omissions"].append("Landmark errors omitted: no explicit landmark JSON")

    output = Path(out_dir)
    artifact_names = ("side-by-side.png", "overlay.png", "appearance-difference.png", "report.json")
    source_paths = {Path(record["path"]) for record in report["inputs"].values()}
    if any((output / name).resolve() in source_paths for name in artifact_names):
        raise ValueError("Output would overwrite an input; choose a separate --out-dir")
    output.mkdir(parents=True, exist_ok=True)
    pair = Image.new("RGBA", (reference.width * 2, reference.height + HEADER_HEIGHT), (0, 0, 0, 0))
    pair.paste(labeled(reference, "REFERENCE"), (0, 0))
    pair.paste(labeled(render, "RENDER"), (reference.width, 0))
    pair.save(output / "side-by-side.png")
    ref_rgb, render_rgb = composite(reference), composite(render)
    labeled(Image.blend(ref_rgb, render_rgb, 0.5), "50/50 APPEARANCE OVERLAY").save(output / "overlay.png")
    labeled(ImageChops.difference(ref_rgb, render_rgb), "RAW RGB DIFFERENCE: APPEARANCE ONLY").save(output / "appearance-difference.png")
    report["artifacts"] = {
        "side_by_side": "side-by-side.png", "overlay": "overlay.png",
        "appearance_difference": "appearance-difference.png",
        "image_content_offset_y_px": HEADER_HEIGHT,
        "annotation": "Headers are diagnostic labels outside source-image pixels; original inputs are untouched",
    }
    (output / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="Original reference PNG")
    parser.add_argument("render", type=Path, help="Aligned Blender-render PNG of identical dimensions")
    parser.add_argument("--reference-mask", type=Path, help="Opaque grayscale foreground mask; >=128 is foreground")
    parser.add_argument("--render-mask", type=Path, help="Opaque grayscale foreground mask; >=128 is foreground")
    parser.add_argument("--landmarks", type=Path, help="Pixel-coordinate landmark JSON with explicit object_diagonal_px")
    parser.add_argument("--out-dir", required=True, type=Path)
    args = parser.parse_args()
    try:
        compare(args.reference, args.render, args.out_dir, args.reference_mask, args.render_mask, args.landmarks)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Wrote diagnostic evidence to {args.out_dir.resolve() / 'report.json'}")


if __name__ == "__main__":
    main()
