#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def validate_manifest(path: Path) -> list[str]:
    errors = []
    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("aspect_ratio") != "9:16":
        errors.append("aspect_ratio must be '9:16'")

    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        errors.append("scenes must be a non-empty list")
        return errors

    valid_modes = {
        "diorama",
        "cross_section",
        "map",
        "donut_chart",
        "bar_chart",
        "stat_card",
        "poll_abc",
        "outro",
    }

    for idx, scene in enumerate(scenes):
        prefix = f"scenes[{idx}]"
        if not scene.get("id"):
            errors.append(f"{prefix}.id is required")
        duration = scene.get("duration_sec")
        if not isinstance(duration, (int, float)) or duration <= 0:
            errors.append(f"{prefix}.duration_sec must be > 0")
        if scene.get("visual_mode") not in valid_modes:
            errors.append(f"{prefix}.visual_mode is invalid")
        if not scene.get("narration"):
            errors.append(f"{prefix}.narration is required")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_manifest.py <manifest.json>", file=sys.stderr)
        return 2
    errors = validate_manifest(Path(sys.argv[1]))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: manifest is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
