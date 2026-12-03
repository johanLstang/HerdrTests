import unittest
from pathlib import Path

class BaselineTests(unittest.TestCase):
    def test_fixture_contract_present(self):
        self.assertIn('HerdrCoordinator Recovery Test', Path('README.md').read_text())
        self.assertTrue(Path('AGENTS.md').is_file())

if __name__ == '__main__':
    unittest.main()
