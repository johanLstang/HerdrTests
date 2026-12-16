import unittest
from pathlib import Path


class Baseline(unittest.TestCase):
    def test_isolated_checkout(self):
        self.assertIn("HerdrTests V2", Path("README.md").read_text())
