import unittest
import json
from triage import triage


class Routes(unittest.TestCase):
    def rows(self, status, n):
        return [json.dumps(dict(routeKey="POST /checkout", status=status))] * n

    def test_threshold(self):
        self.assertEqual(triage(self.rows(502, 5)+self.rows(200, 95))[0]["failure_pct"], 5)

    def test_client_errors(self):
        self.assertEqual(triage(self.rows(404, 100)), [])

    def test_volume(self):
        self.assertEqual(triage(self.rows(503, 99)), [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            triage(self.rows(999, 1))
