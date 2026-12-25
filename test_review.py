import unittest
import json
from pathlib import Path
from review import review


class Handoff(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("case.json").read_text())

    def test_case(self):
        self.assertEqual(review(self.data), Path("handover.md").read_text())

    def test_missing_telemetry(self):
        self.data["slo"] = {"state": "no data"}
        self.assertIn("Restore telemetry", review(self.data))

    def test_clean(self):
        self.data["alarm"]["action"] = "resolve"
        self.data["slo"]["state"] = "observe"
        self.data["requests"] = []
        self.data["gate"]["promote"] = True
        self.data["recovery"]["rpo"]["met"] = True
        self.assertIn("No pending actions", review(self.data))
