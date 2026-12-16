import unittest
from copy import deepcopy

from status_report import status_report


class StatusReportTests(unittest.TestCase):
    def assert_report(self, statuses, expected):
        before = statuses.copy()
        result = status_report(statuses)
        self.assertEqual(statuses, before)
        self.assertEqual(result, expected)

    def test_empty_list(self):
        self.assert_report([], {"Pending": 0, "InProgress": 0, "Done": 0})

    def test_repeated_statuses(self):
        self.assert_report(
            ["Done", "Pending", "InProgress", "Done", "Done", "Pending"],
            {"Pending": 2, "InProgress": 1, "Done": 3},
        )

    def test_missing_statuses(self):
        self.assert_report(
            ["InProgress", "InProgress"],
            {"Pending": 0, "InProgress": 2, "Done": 0},
        )

    def test_only_exact_matches_count(self):
        self.assert_report(
            ["Unknown", "pending", "Done ", "Pending", "In Progress", "", "DONE"],
            {"Pending": 1, "InProgress": 0, "Done": 0},
        )

    def test_rejects_non_lists(self):
        for statuses in (None, 42, "Pending", ("Done",), {"Pending": 1}, {"Done"}):
            with self.subTest(statuses=statuses):
                before = deepcopy(statuses)
                with self.assertRaises(TypeError):
                    status_report(statuses)
                self.assertEqual(statuses, before)

    def test_rejects_non_strings_without_changing_list(self):
        for invalid in (None, 0, False, 1.5, b"Done", ["Pending"], {"Done": 1}):
            with self.subTest(invalid=invalid):
                statuses = ["Done", "Unknown", invalid, "Pending"]
                before = deepcopy(statuses)
                with self.assertRaises(TypeError):
                    status_report(statuses)
                self.assertEqual(statuses, before)
