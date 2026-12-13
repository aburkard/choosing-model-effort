import csv
import io
import math
import sys
import unittest
from contextlib import redirect_stdout, redirect_stderr
from datetime import date
from unittest.mock import patch

from scripts import bench, refresh


class BenchmarkTests(unittest.TestCase):
    def run_query(self, *args):
        output = io.StringIO()
        with patch.object(sys, "argv", ["bench.py", *args]), redirect_stdout(output):
            bench.main()
        return output.getvalue()

    def test_pareto_ties_and_dominance(self):
        rows = [dict(score=x, usd=y) for x, y in
                [(4, 1), (5, 1), (5, 1), (5, 2), (8, 3), (1, None)]]
        self.assertEqual(list(bench.pareto(rows, "usd")), [rows[1], rows[2], rows[4]])

    def test_no_price_or_time_on_subtests(self):
        result = self.run_query("aa", "Neon", "--metric", "tools", "--effort", "high")
        self.assertIn("Neon", result)
        self.assertNotIn("xhigh", result)
        self.assertNotIn("$", result)
        self.assertNotIn("min/task", result)

    def test_reject_mismatched_metrics_and_unknown_models(self):
        for args in (("cursor", "--pareto", "minutes"), ("frontier", "--metric", "terminal"),
                     ("aa", "--metric", "physics", "--pareto", "usd"), ("aa", "Astra", "absent")):
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                self.run_query(*args)

    def test_snapshot_coverage_and_units(self):
        date.fromisoformat((bench.DATA / "as-of.txt").read_text().strip())
        for suite in bench.SUITES:
            with (bench.DATA / (suite + ".csv")).open() as f:
                reader = csv.DictReader(f)
                self.assertEqual(reader.fieldnames, ["model", "effort"] +
                                 (list(refresh.COLUMNS) if suite == "aa" else ["score", "usd"]))
                pairs = [(r["model"], r["effort"], {k: float(v) if v else None
                          for k, v in r.items() if k not in ("model", "effort")}) for r in reader]
            refresh.checked(pairs, refresh.coverage()[suite])
            for metric in (bench.TASKS if suite == "aa" else ["score"]):
                self.assertTrue(list(bench.points(suite, metric, [])))

    def test_fail_closed_on_bad_import(self):
        for parser in (refresh.frontier, refresh.cursor, refresh.artificial):
            with self.assertRaises(ValueError):
                list(parser("new edition", ["test"]))
        row = ("a", "low", {"score": 41, "usd": 1})
        for rows in ([], [row, row], [("a", "low", {"score": math.nan})]):
            with self.assertRaises(ValueError):
                refresh.checked(rows, ["a"])

    def test_new_model_without_all_boards(self):
        with patch.object(refresh, "CODING_ONLY", ["New model"]), patch.dict(
                refresh.EXCLUDE, {"cursor": {"New model"}}):
            candidates = refresh.coverage()
            self.assertIn("New model", candidates["frontier"])
            self.assertNotIn("New model", candidates["aa"])
            self.assertNotIn("New model", candidates["cursor"])

    def test_cursor_exact_version(self):
        page = """CursorBench 4.1<table>
            <tr><td>1</td><td>GPT-6.3 Astra Extra High</td><td>64.4%</td><td>$6.49</td></tr>
            <tr><td>2</td><td>GPT-6.2 Astra High</td><td>62.8%</td><td>$5.36</td></tr>
            </table>"""
        self.assertEqual(list(refresh.cursor(page, ["GPT-6.3 Astra"])),
                         [("GPT-6.3 Astra", "xhigh", {"score": 64.4, "usd": 6.49})])
