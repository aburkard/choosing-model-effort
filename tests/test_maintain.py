import csv
import io
import json
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

from scripts import maintain as m

TODAY = date(2026, 12, 20)


def catalog():
    result = {p: {"models": {}} for p in m.PREFIX}
    for model in m.BASE + ["GPT-7 Example"]:
        key = model.lower().replace(" ", "-")
        provider = next(p for p, prefix in m.PREFIX.items() if key.startswith(prefix))
        result[provider]["models"][key] = {
            "release_date": TODAY.isoformat(), "name": model, "reasoning": True,
            "tool_call": True, "description": "untrusted text", "cost": {"input": 1},
        }
    return result


class AutomationTests(unittest.TestCase):
    def test_new_release_without_benchmarks(self):
        rows = m.discover(catalog(), TODAY)
        self.assertIn("GPT-7 Example", {row[2] for row in rows})
        self.assertNotIn("untrusted", str(rows))
        self.assertNotIn("GPT-7 Example", m.BASE)

    def test_reject_untrusted_catalog_and_missing_models(self):
        for field, value in [("name", "=1+2"), ("cost", {"input": -1}),
                             ("reasoning_options", [{"type": "effort", "values": ["bad\nvalue"]}])]:
            data = catalog()
            data["openai"]["models"]["gpt-6.3-astra"][field] = value
            with self.assertRaises(ValueError):
                m.discover(data, TODAY)

    def test_reject_lost_effort_large_jump_or_zero_cost(self):
        for rows in [{}, {("M", "high"): {"score": 85, "usd": 1}},
                     {("M", "high"): {"score": 40, "usd": 0}}]:
            old = csv.DictReader(io.StringIO("model,effort,score,usd\nM,high,40,1\n"))
            with self.assertRaises(ValueError):
                m.validate("cursor", old, rows, ["M"])

    def test_public_summary_matches_objective(self):
        points = {("Faster", "medium"): dict(score=60, usd=2, minutes=1),
                  ("Cheaper", "high"): dict(score=60, usd=1, minutes=2)}
        page = m.frontiers({suite: points for suite in m.SUITES}, TODAY)
        self.assertEqual(page.count("| Cheaper |"), 3)
        self.assertEqual(page.count("| Faster |"), 1)

    def test_daily_noop_weekly_refresh_and_no_partial_writes(self):
        source = catalog()
        with tempfile.TemporaryDirectory() as tmp, patch.object(m.refresh, "fetch", return_value=json.dumps(source)), \
                patch.object(m, "collect", side_effect=ValueError("unavailable")) as fetch:
            folder = Path(tmp)
            rows = m.serialize(m.FIELDS, m.discover(source, TODAY))
            (folder / "releases.csv").write_text(rows)
            stamp = folder / "as-of.txt"
            stamp.write_text(TODAY.isoformat())
            (folder / "frontiers.md").touch()
            m.run(folder, TODAY + timedelta(days=6))
            fetch.assert_not_called()
            with self.assertRaises(ValueError):
                m.run(folder, TODAY + timedelta(days=7))
            fetch.assert_called_once()
            self.assertEqual(stamp.read_text(), TODAY.isoformat())
            (folder / "releases.csv").write_text(rows.replace("GPT-7 Example", "Previous"))
            with self.assertRaises(ValueError):
                m.run(folder, TODAY)
            self.assertEqual(fetch.call_count, 2)
            self.assertIn("Previous", (folder / "releases.csv").read_text())
