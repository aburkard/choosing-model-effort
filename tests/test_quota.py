import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.quota import report, summarize

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)


def window(key, left, hours, duration=10080):
    return dict(id=key, kind="weekly" if duration == 10080 else "session",
                usedPercent=100 - left, windowDurationMins=duration,
                resetsAt=(NOW + timedelta(hours=hours)).isoformat())


def snapshot(driver, *windows):
    return dict(driver=driver, enabled=True, status="ready",
                usageLimits=dict(checkedAt=NOW.isoformat(), windows=list(windows)))


def show(driver, *windows):
    return summarize(driver, snapshot(driver, *windows), NOW)


class QuotaTests(unittest.TestCase):
    def test_compare_pace(self):
        codex = show("codex", window("primary", 10, 120))
        gemini = show("antigravity", window("gemini-weekly", 90, 24))
        self.assertIn("10% left (reset in 5d 0h, 71% of window left)", codex)
        self.assertIn("90% left (reset in 1d 0h, 14% of window left)", gemini)

    def test_distinguish_pools_and_blocking_windows(self):
        result = show("antigravity", window("gemini-5h", 0, 2, 300),
                      window("gemini-weekly", 90, 24), window("3p-weekly", 99, 24))
        self.assertIn("Gemini session 0% left", result)
        self.assertIn("Gemini weekly 90% left", result)
        self.assertIn("Claude/GPT weekly 99% left", result)
        result = show("claudeAgent", window("seven_day", 80, 2), window("seven_day_fable", 0, 2))
        self.assertIn("weekly 80% left", result)
        self.assertIn("Fable weekly 0% left", result)

    def test_limit_timestamp_controls_freshness(self):
        data = snapshot("codex", window("primary", 99, 2))
        data["checkedAt"] = NOW.isoformat()
        for age in (16, -30):
            data["usageLimits"]["checkedAt"] = (NOW - timedelta(minutes=age)).isoformat()
            self.assertIn("stale", summarize("codex", data, NOW))
        self.assertIn("awaiting refresh", show("codex", window("primary", 0, 0)))

    def test_missing_reset_fractional_and_invalid_values(self):
        w = window("secondary", 0.1, 3, 300)
        del w["resetsAt"]
        self.assertIn("<1% left (reset unknown)", show("codex", w))
        for bad in (None, -1, 101, True, "0", float("nan")):
            w["usedPercent"] = bad
            self.assertEqual(show("codex", w), "session unknown")

    def test_unknown_scope_and_unavailable_limits(self):
        w = window("primary", 90, 1)
        w["modelIds"] = ["private"]
        self.assertEqual(show("codex", w), "unrecognized scope")
        data = snapshot("codex", window("primary", 90, 1))
        data["usageLimits"]["unavailable"] = {"message": "private"}
        self.assertEqual(summarize("codex", data, NOW), "unknown")

    def test_missing_broken_and_private_data(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            data = snapshot("codex", window("primary", 42, 18))
            data["auth"] = {"label": "private"}
            data["usageLimits"]["windows"][0]["label"] = "private"
            (root / "codex.json").write_text(json.dumps(data))
            (root / "claudeAgent.json").write_text("private{")
            result = list(report(root, NOW))
            self.assertIn("42% left", result[0])
            self.assertEqual(result[1:], ["Claude — unknown", "Antigravity — unknown"])
            self.assertNotIn("private", str(result))
