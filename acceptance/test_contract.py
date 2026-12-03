import unittest

class AcceptanceTests(unittest.TestCase):
    def test_unicode_label(self):
        from labels import normalize_label
        self.assertEqual(normalize_label(' A\u030asa '), 'Åsa')

    def test_invalid_labels(self):
        from labels import normalize_label
        for value in ('', '  ', None, 7):
            with self.subTest(value=value), self.assertRaises((TypeError, ValueError)):
                normalize_label(value)

    def test_even_total(self):
        from totals import even_total
        self.assertEqual(even_total([2, 3, 4, -2]), 4)
        self.assertEqual(even_total([]), 0)

    def test_invalid_totals(self):
        from totals import even_total
        for value in (None, (2, 4), [True], [2, '4'], [2.0]):
            with self.subTest(value=value), self.assertRaises(TypeError):
                even_total(value)

    def test_composed_summary(self):
        from summary import summarize
        self.assertEqual(summarize(' A\u030asa ', [2, 3, 4, -2]), 'Åsa: 4')

    def test_explicit_retention_input(self):
        from retention import retention_days
        self.assertEqual(retention_days(), 7)
        self.assertIs(type(retention_days()), int)

if __name__ == '__main__':
    unittest.main()
