"""Validate a training intake and print a source-labeled RFE handoff."""

import json
import sys
from pathlib import Path

TEXT_FIELDS = ("case_id", "source", "source_kind", "user_role", "observed_problem", "impact", "desired_outcome")
LIST_FIELDS = ("evidence", "open_questions")


def validate(data: object) -> dict:
    if not isinstance(data, dict):
        raise ValueError("intake must be a JSON object")
    for name in TEXT_FIELDS:
        if not isinstance(data.get(name), str) or not data[name].strip():
            raise ValueError(f"{name} must be non-empty text")
    for name in LIST_FIELDS:
        value = data.get(name)
        if not isinstance(value, list) or not value or any(
            not isinstance(item, str) or not item.strip() for item in value
        ):
            raise ValueError(f"{name} must be a non-empty list of non-empty text")
    return data


def render(data: dict) -> str:
    return "\n".join(
        [
            f"Case: {data['case_id']} ({data['source_kind']})",
            f"Source: {data['source']}",
            f"User: {data['user_role']}",
            f"Observed problem: {data['observed_problem']}",
            f"Impact: {data['impact']}",
            f"Desired outcome: {data['desired_outcome']}",
            "Evidence:",
            *(f"- {item}" for item in data["evidence"]),
            "Open questions:",
            *(f"- {item}" for item in data["open_questions"]),
            "Draft the WHAT and WHY; keep unknowns explicit. Do not invent customers, targets, or an implementation.",
        ]
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 intake.py <intake.json>", file=sys.stderr)
        return 2
    try:
        data = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"Invalid intake: {exc}", file=sys.stderr)
        return 2
    print(render(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
