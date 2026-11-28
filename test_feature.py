
import unittest
from workflows import handover_report


class HandoverTests(unittest.TestCase):

    def test_open_incident(self):
        result = handover_report(
            [True, True, False, True, True]
        )

        self.assertEqual(result["total_incidents"], 2)
        self.assertEqual(result["open_incidents"], 1)
        self.assertEqual(
            result["latest_incident"]["opened_at"], 5
        )

    def test_no_incidents(self):
        result = handover_report([True, False, True])

        self.assertEqual(result["total_incidents"], 0)
        self.assertEqual(result["open_incidents"], 0)
        self.assertIsNone(result["latest_incident"])


if __name__ == "__main__":
    unittest.main()
