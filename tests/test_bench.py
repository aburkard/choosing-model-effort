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

    def test_cost_per_task_shown_for_composites(self):
        for suite in bench.SUITES:
            self.assertIn("$", self.run_query(suite))
            self.assertIn("$", self.run_query(suite, "--usd"))
            self.assertIn("$", self.run_query(suite, "--pareto", "usd"))
        self.assertIn("$", self.run_query("aa", "--pareto", "minutes"))
        with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
            self.run_query("aa", "--metric", "tools", "--usd")

    def test_unknown_times_are_explicit_and_cannot_win(self):
        rows = [dict(model="Untimed", effort="high", score=80, usd=1, minutes=None),
                dict(model="Timed", effort="high", score=60, usd=2, minutes=3)]
        with patch.object(bench, "points", return_value=rows):
            self.assertIn("$1  —", self.run_query("aa"))
            report = self.run_query("aa", "--pareto", "minutes")
            self.assertIn("Skipped settings without times for Untimed", report)
            self.assertIn("3m", report)
            self.assertNotIn("$1", report)
        with patch.object(bench, "points", return_value=rows[:1]), redirect_stderr(io.StringIO()) as err:
            with self.assertRaises(SystemExit):
                self.run_query("aa", "--pareto", "minutes")
            self.assertIn("no estimated task times for Untimed", err.getvalue())

    def test_no_price_or_time_on_subtests(self):
        result = self.run_query("aa", "Neon", "--metric", "tools", "--effort", "high")
        self.assertIn("Neon", result)
        self.assertNotIn("xhigh", result)
        self.assertNotIn("$", result)
        self.assertNotIn("minutes/task", result)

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

    def test_aa_live_version_and_labels(self):
        rows = ["Intelligence Index", "Cost per TaskUSD", "Time per TaskMinutes",
                "Terminal-Bench 4.1", "FrontierCode-AA 2.0", "AutomationBench-AA v1.5",
                "Terminal-Bench-Science 0.1", "FrontierPhysics", "GDP.pdf v1.1", "HLE-Diamond"]
        page = ("<script>Intelligence Index v5.0.2 → v5.1</script>"
                "<p>Artificial Analysis Intelligence Index v5.1<!-- --> includes:</p>"
                "<table><tr><th></th><th>Gemini Helium (minimal)</th></tr>" +
                "".join(f"<tr><td>{label}</td><td>{i + 1}</td></tr>"
                        for i, label in enumerate(rows)) + "</table>")
        parsed = list(refresh.artificial(page, ["Gemini Helium"]))
        plain = page.replace("<!-- -->", "")
        self.assertEqual(list(refresh.artificial(plain, ["Gemini Helium"])), parsed)
        self.assertEqual(parsed[0][:2], ("Gemini Helium", "minimal"))
        self.assertEqual(parsed[0][2]["physics"], 8)
        for old, new in (("Index v5.1", "Index v5.2"), ("FrontierPhysics", "CritPt v2 (Hard Subset)"),
                         ("AutomationBench-AA v1.5", "AutomationBench-AA"),
                         ("GDP.pdf v1.1", "GDP.pdf"), ("GDP.pdf v1.1", "FrontierPhysics"),
                         ("<td>8</td>", "")):
            with self.subTest(label=old), self.assertRaises(ValueError):
                list(refresh.artificial(page.replace(old, new), ["Gemini Helium"]))
        self.assertEqual(list(refresh.artificial("no comparison", ["M"], optional=True)), [])

    def test_cursor_short_names_and_minimal_effort(self):
        names = ["Gemini 4 Carbon", "Gemini 4 Hydrogen", "Gemini 4 Neon", "Gemini Helium"]
        labels = ["Gemini Carbon High", "Gemini Hydrogen Medium", "Gemini Neon Extra High",
                  "Gemini Helium Minimal", "Gemini 5 Neon High"]
        page = "CursorBench 4.1<table>" + "".join(
            f"<tr><td>1</td><td>{label}</td><td>55%</td><td>$1</td></tr>"
            for label in labels) + "</table>"
        rows = refresh.checked(refresh.cursor(page, names), names)
        self.assertEqual(list(rows), list(zip(names, ["high", "medium", "xhigh", "minimal"])))

        with self.assertRaisesRegex(ValueError, "Ambiguous CursorBench label"):
            list(refresh.cursor(page, names + ["Gemini 5 Neon"]))

    def test_cursor_exact_version(self):
        page = """CursorBench 4.1<table>
            <tr><td>1</td><td>GPT-6.3 Astra Extra High</td><td>64.4%</td><td>$6.49</td></tr>
            <tr><td>2</td><td>GPT-6.2 Astra High</td><td>62.8%</td><td>$5.36</td></tr>
            </table>"""
        self.assertEqual(list(refresh.cursor(page, ["GPT-6.3 Astra"])),
                         [("GPT-6.3 Astra", "xhigh", {"score": 64.4, "usd": 6.49})])
