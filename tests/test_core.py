import json
import unittest
from pathlib import Path

from quotation_agent.core import calculate_quote


class CoreTests(unittest.TestCase):
    def test_quote_total(self):
        data = json.loads((Path(__file__).parents[1] / "examples/sample_quote.json").read_text())
        result = calculate_quote(data)
        self.assertEqual(result["subtotal"], "6000.00")
        self.assertEqual(result["total"], "6550.00")


if __name__ == "__main__":
    unittest.main()

