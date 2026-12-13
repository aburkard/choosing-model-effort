"""Summarize subscription windows from T3's default local provider caches."""

import json
import math
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROVIDERS = {"codex": "Codex", "claudeAgent": "Claude", "antigravity": "Antigravity"}
MAX_AGE = timedelta(minutes=15)


def timestamp(value):
    if isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if parsed.utcoffset() is not None:
                return parsed
        except ValueError:
            pass
    return None


def scope(driver, key):
    # Never print arbitrary cache labels, diagnostic messages or account fields.
    if driver == "codex":
        return {"primary": "", "secondary": "", "individual": "individual "}.get(key)
    if driver == "claudeAgent":
        if key in ("five_hour", "seven_day"):
            return ""
        for family in ("fable", "opus", "sonnet", "haiku"):
            if key == "seven_day_" + family:
                return family.title() + " "
    if driver == "antigravity" and key in ("gemini-5h", "gemini-weekly"):
        return "Gemini "
    if driver == "antigravity" and key in ("3p-5h", "3p-weekly"):
        return "Claude/GPT "
    return None


def describe(driver, window, now):
    if not isinstance(window, dict) or not isinstance(window.get("id"), str):
        return "unknown window"
    prefix = scope(driver, window["id"])
    kind = window.get("kind")
    if (prefix is None or kind not in ("session", "weekly", "monthly")
            or window.get("modelIds") or window.get("providerIds")):
        return "unrecognized scope"
    name = prefix + kind
    used = window.get("usedPercent")
    if type(used) not in (int, float) or not 0 <= used <= 100:
        return name + " unknown"
    left = 100 - used
    percent = "<1" if 0 < left < 1 else ">99" if 99 < left < 100 else str(round(left))
    reset = timestamp(window.get("resetsAt"))
    if reset is None:
        return f"{name} {percent}% left (reset unknown)"
    if reset <= now:
        return name + " awaiting refresh"

    minutes = math.ceil((reset - now).total_seconds() / 60)
    hours, mins = divmod(minutes, 60)
    days, hrs = divmod(hours, 24)
    eta = f"{days}d {hrs}h" if days else f"{hrs}h {mins}m" if hours else f"{mins}m"
    duration = window.get("windowDurationMins")
    pace = ""
    if type(duration) in (int, float) and 0 < minutes <= duration:
        time_left = max(1, round(100 * minutes / duration))
        pace = f", {time_left}% of window left"
    return f"{name} {percent}% left (reset in {eta}{pace})"


def summarize(driver, data, now):
    if not isinstance(data, dict) or data.get("driver") != driver:
        return "unknown"
    if data.get("enabled") is not True or data.get("status") != "ready":
        return "unavailable"
    limits = data.get("usageLimits")
    if not isinstance(limits, dict) or limits.get("unavailable") or limits.get("needsUsageAccess"):
        return "unknown"
    checked = timestamp(limits.get("checkedAt"))
    if not checked or not timedelta(0) <= now - checked <= MAX_AGE:
        return "stale or undated"
    windows = limits.get("windows")
    if not isinstance(windows, list) or not windows:
        return "unknown"
    return " / ".join(describe(driver, w, now) for w in windows)


def report(cache, now):
    for driver, name in PROVIDERS.items():
        try:
            data = json.loads((cache / (driver + ".json")).read_text(encoding="utf-8"))
            summary = summarize(driver, data, now)
        except (OSError, ValueError):
            summary = "unknown"
        yield f"{name} — {summary}"


if __name__ == "__main__":
    home = Path(os.environ.get("T3CODE_HOME") or Path.home() / ".t3")
    print(*report(home / "caches", datetime.now(timezone.utc)), sep="\n")
