import unittest

from pending import count_pending


class CountPendingTests(unittest.TestCase):
    def test_exact_matches_preserve_input(self):
        statuses = ["Pending", "pending", "Done", " Pending", "Pending ", "Pending"]
        original = statuses.copy()
        self.assertEqual(count_pending(statuses), 2)
        self.assertEqual(statuses, original)

    def test_empty_list(self):
        self.assertEqual(count_pending([]), 0)

    def test_rejects_non_lists(self):
        for value in (None, "Pending", ("Pending",), 42):
            with self.subTest(value=value), self.assertRaises(TypeError):
                count_pending(value)

    def test_rejects_non_string_elements(self):
        for value in (None, 42, False, ["Pending"]):
            for statuses in ([value, "Pending"], ["Pending", value]):
                with self.subTest(statuses=statuses):
                    original = statuses.copy()
                    with self.assertRaises(TypeError):
                        count_pending(statuses)
                    self.assertEqual(statuses, original)


if __name__ == "__main__":
    unittest.main()
