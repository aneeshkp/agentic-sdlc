import json
import unittest
from pathlib import Path

from intake import render, validate

FIXTURE = Path(__file__).resolve().parents[1] / "cases" / "pending-model.json"


class IntakeTest(unittest.TestCase):
    def test_fixture_produces_a_source_labeled_handoff(self):
        output = render(validate(json.loads(FIXTURE.read_text(encoding="utf-8"))))
        self.assertIn("Fictional training scenario, not a customer report", output)
        self.assertIn("Observed problem:", output)
        self.assertIn("Open questions:", output)

    def test_missing_evidence_is_rejected(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        data["evidence"] = []
        with self.assertRaisesRegex(ValueError, "evidence"):
            validate(data)


if __name__ == "__main__":
    unittest.main()
