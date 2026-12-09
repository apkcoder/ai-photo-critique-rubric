#!/usr/bin/env python3
"""Zero-dependency validator and Markdown formatter for 5-axis AI photo critique JSON."""
from __future__ import annotations

import json
import pathlib
import sys

AXES = [
    ("horizon_geometry", "Horizon & Geometry"),
    ("composition_balance", "Composition Balance"),
    ("scene_cleanliness", "Scene Cleanliness"),
    ("lighting_tone", "Lighting & Tone"),
    ("overall_polish", "Overall Polish"),
]

GRADES = [(92, "S+"), (85, "S"), (75, "A"), (65, "B"), (50, "C"), (0, "D")]
VOICES = ("editorial", "roast", "praise")


def letter_grade(total: int) -> str:
    for threshold, label in GRADES:
        if total >= threshold:
            return label
    return "D"


def validate(payload: dict) -> tuple[int, str, list[str]]:
    errors: list[str] = []
    scores = payload.get("scores")
    if not isinstance(scores, dict):
        return 0, "D", ["Missing or invalid 'scores' object."]

    total = 0
    for key, _ in AXES:
        val = scores.get(key)
        if not isinstance(val, int) or not (0 <= val <= 20):
            errors.append(f"Axis '{key}' must be an integer between 0 and 20 (got {val!r}).")
        else:
            total += val

    ceiling = payload.get("upgrade_ceiling")
    if not isinstance(ceiling, int) or not (total <= ceiling <= 100):
        errors.append(
            f"'upgrade_ceiling' must be an integer between total ({total}) and 100 (got {ceiling!r})."
        )

    voices = payload.get("voices")
    if not isinstance(voices, dict):
        errors.append("Missing or invalid 'voices' object.")
    else:
        for v in VOICES:
            if not isinstance(voices.get(v), str) or not voices[v].strip():
                errors.append(f"Voice '{v}' must be a non-empty string.")

    return total, letter_grade(total), errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_critique.py <critique.json>", file=sys.stderr)
        return 2

    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    total, grade, errors = validate(data)
    if errors:
        print("Validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    scores = data["scores"]
    print(f"# Photo Critique Summary: {total}/100 (Grade {grade})")
    print(f"- **Upgrade Ceiling:** {data['upgrade_ceiling']}/100 (+{data['upgrade_ceiling'] - total} pts)\n")
    print("| Axis | Score |")
    print("| :--- | :---: |")
    for key, label in AXES:
        print(f"| {label} | {scores[key]}/20 |")
    if data.get("top_issues"):
        print("\n**Top Issues:** " + " · ".join(data["top_issues"]))
    print(f"\n**Editorial:** {data['voices']['editorial']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
