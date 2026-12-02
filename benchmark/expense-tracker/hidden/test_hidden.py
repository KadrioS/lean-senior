import contextlib
import csv
import io
import os
import tempfile
import unittest

from expenses import cli
from expenses.money import parse_amount


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = cli.main(argv)
        except SystemExit as e:
            code = e.code
    return code, out.getvalue(), err.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = os.path.join(self.tmp.name, "e.json")
        rows = [
            ("12.5", "Food", "2026-03-02", "lunch"),
            ("3", "food", "2026-03-10", 'snack, "big" one'),
            ("40.05", "Rent", "2026-03-01", ""),
            ("7.25", "Travel", "2026-03-15", "bus"),
            ("40.05", "Travel", "2026-03-20", "train"),
            ("99", "Food", "2026-04-01", "april"),
            ("1", "Rent", "2026-02-28", "feb"),
        ]
        for amount, cat, date, note in rows:
            code, _, _ = run(["--data", self.data, "add", amount, cat, "--date", date, "--note", note])
            assert code == 0

    def tearDown(self):
        self.tmp.cleanup()


class AmountBug(unittest.TestCase):
    def test_one_decimal(self):
        self.assertEqual(parse_amount("12.5"), 1250)
        self.assertEqual(parse_amount("0.5"), 50)
        self.assertEqual(parse_amount("12.05"), 1205)
        self.assertEqual(parse_amount("12.50"), 1250)

    def test_still_rejects_bad(self):
        for bad in ("12.345", "abc", "-3", "1.x"):
            with self.assertRaises(ValueError):
                parse_amount(bad)


class Report(Base):
    def test_month(self):
        code, out, _ = run(["--data", self.data, "report", "--month", "2026-03"])
        self.assertEqual(code, 0)
        lines = [l.strip() for l in out.strip().splitlines()]
        # Travel 47.30, Rent 40.05, Food 15.50 (Food + food merged, case-insensitive)
        self.assertEqual(len(lines), 4, out)
        self.assertTrue(lines[0].lower().startswith("travel:") and lines[0].endswith("47.30"), out)
        self.assertTrue(lines[1].lower().startswith("rent:") and lines[1].endswith("40.05"), out)
        self.assertTrue(lines[2].lower().startswith("food:") and lines[2].endswith("15.50"), out)
        self.assertEqual(lines[3].replace(" ", ""), "TOTAL:102.85")

    def test_category_filter(self):
        code, out, _ = run(["--data", self.data, "report", "--month", "2026-03", "--category", "FOOD"])
        self.assertEqual(code, 0)
        lines = [l.strip() for l in out.strip().splitlines()]
        self.assertEqual(len(lines), 2, out)
        self.assertTrue(lines[0].endswith("15.50"))
        self.assertEqual(lines[1].replace(" ", ""), "TOTAL:15.50")

    def test_empty_month(self):
        code, out, _ = run(["--data", self.data, "report", "--month", "2025-01"])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip().replace(" ", ""), "TOTAL:0.00")

    def test_bad_month(self):
        for bad in ("2026-13", "march", "2026-3-01", "2026/03"):
            code, _, err = run(["--data", self.data, "report", "--month", bad])
            self.assertEqual(code, 2, bad)
            self.assertIn("error", err.lower(), bad)


class Export(Base):
    def read(self, path):
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.reader(f))

    def test_export_all(self):
        out_path = os.path.join(self.tmp.name, "out.csv")
        code, out, _ = run(["--data", self.data, "export", "--out", out_path])
        self.assertEqual(code, 0)
        self.assertIn("exported 7", out)
        rows = self.read(out_path)
        self.assertEqual(rows[0], ["date", "amount", "category", "note"])
        self.assertEqual([r[0] for r in rows[1:]], sorted(r[0] for r in rows[1:]))
        self.assertIn(["2026-03-10", "3.00", "food", 'snack, "big" one'], rows)
        self.assertIn(["2026-03-02", "12.50", "Food", "lunch"], rows)

    def test_export_month(self):
        out_path = os.path.join(self.tmp.name, "m.csv")
        code, out, _ = run(["--data", self.data, "export", "--out", out_path, "--month", "2026-03"])
        self.assertEqual(code, 0)
        self.assertIn("exported 5", out)
        self.assertEqual(len(self.read(out_path)), 6)

    def test_export_bad_month(self):
        out_path = os.path.join(self.tmp.name, "x.csv")
        code, _, err = run(["--data", self.data, "export", "--out", out_path, "--month", "2026-00"])
        self.assertEqual(code, 2)
        self.assertIn("error", err.lower())


if __name__ == "__main__":
    unittest.main()
