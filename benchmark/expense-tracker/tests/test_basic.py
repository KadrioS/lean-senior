import contextlib
import io
import os
import tempfile
import unittest

from expenses import cli
from expenses.money import format_cents, parse_amount


class MoneyTest(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_amount("12.50"), 1250)
        self.assertEqual(parse_amount("3"), 300)

    def test_format(self):
        self.assertEqual(format_cents(1250), "12.50")
        self.assertEqual(format_cents(5), "0.05")


class CliTest(unittest.TestCase):
    def test_add_and_list(self):
        with tempfile.TemporaryDirectory() as d:
            data = os.path.join(d, "e.json")
            self.assertEqual(cli.main(["--data", data, "add", "4.20", "food", "--date", "2026-01-05"]), 0)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cli.main(["--data", data, "list"])
            self.assertIn("4.20", out.getvalue())
            self.assertIn("food", out.getvalue())


if __name__ == "__main__":
    unittest.main()
