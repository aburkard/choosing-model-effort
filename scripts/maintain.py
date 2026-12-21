"""Public release discovery and controlled benchmark publication, independent of T3."""
import argparse
import csv
import io
import json
import math
import re
import subprocess
from datetime import date, timedelta
from pathlib import Path

if __package__:
    from . import bench, refresh
else:
    import bench, refresh

DATA = Path(__file__).resolve().parents[1] / "benchmarks"
CATALOG = "https://models.dev/api.json"
FIELDS = ("provider", "id", "model", "release", "efforts", "input_usd_per_m", "output_usd_per_m")
PREFIX = {"openai": "gpt-", "anthropic": "claude-", "google": "gemini-"}
BASE = refresh.coverage()["aa"] + refresh.CODING_ONLY
SUITES = ("aa", "frontier", "cursor")


def price(value):
    if value is None:
        return ""
    if type(value) not in (float, int) or not math.isfinite(value) or not 0 <= value <= 10000:
        raise ValueError("Invalid list price")
    return str(value)


def discover(source, today):
    """Only copy structured fields. Never import descriptions or provider instructions."""
    records = []
    order = {effort: i for i, effort in enumerate(refresh.MODES)}
    for provider, prefix in PREFIX.items():
        for key, item in source[provider]["models"].items():
            name = item.get("name", "")
            if not (key.startswith(prefix) and re.fullmatch(r"[a-z0-9.-]{3,80}", key)
                    and re.fullmatch(r"(GPT-|Claude |Gemini )[A-Za-z0-9 .-]{1,60}", name)
                    and item.get("reasoning") and item.get("tool_call")):
                continue
            if re.search(r"-(healthcare|latest|image|audio|tts|embedding)(-|$)", key):
                continue
            if not item.get("release_date") or item.get("status") == "deprecated":
                continue
            release = date.fromisoformat(item["release_date"])
            if release > today or (name not in BASE and release <= date(2026, 12, 12)):
                continue
            costs = item.get("cost") or {}
            modes = {m for option in item.get("reasoning_options") or []
                     if option.get("type") == "effort" for m in option.get("values", [])}
            if not all(re.fullmatch(r"[a-z][a-z0-9_-]{0,20}", m) for m in modes):
                raise ValueError("Unexpected effort label")
            records.append((provider, key, name, release.isoformat(), " ".join(sorted(modes, key=lambda m: (order.get(m, 99), m))),
                            price(costs.get("input")), price(costs.get("output"))))
    if not set(BASE).issubset({row[2] for row in records}):
        raise ValueError("Baseline releases missing. Check upstream catalog changes.")
    return sorted(records)


def serialize(header, rows):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()


def new_aa(model):
    slug = re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")
    if not re.fullmatch(r"[a-z0-9-]{1,80}", slug):
        raise ValueError("Invalid comparison slug")
    try:
        page = refresh.fetch(refresh.AA + slug + "-vs-gpt-6-3-astra", optional=True)
    except subprocess.CalledProcessError:
        # A new release may not yet have a comparison. Never drop a previous point.
        return []
    return list(refresh.artificial(page, [model], optional=True))


def collect(models):
    aa = []
    for slug, *group in refresh.PAIRS:
        aa.extend(refresh.artificial(refresh.fetch(refresh.AA + slug), group))
    for model in sorted(set(models) - set(BASE)):
        aa.extend(new_aa(model))
    selected = refresh.coverage()
    return {
        "aa": refresh.checked(aa, selected["aa"]),
        "frontier": refresh.checked(refresh.frontier(refresh.fetch(refresh.FC), models), selected["frontier"]),
        "cursor": refresh.checked(refresh.cursor(refresh.fetch(refresh.CURSOR), models), selected["cursor"]),
    }


def validate(suite, old, rows, allowed):
    columns = list(refresh.COLUMNS) if suite == "aa" else ["score", "usd"]
    header = ["model", "effort", *columns]
    if old.fieldnames != header:
        raise ValueError("Unexpected snapshot header")
    changes = 0
    for entry in old:
        key = (entry["model"], entry["effort"])
        if key not in rows:
            raise ValueError(f"{suite}: missing previous effort {key}")
        for metric in columns:
            if entry[metric] == "":
                continue
            before, after = float(entry[metric]), rows[key][metric]
            if after is None:
                raise ValueError(f"{suite}: lost {metric} for {key}")
            if metric in ("usd", "minutes"):
                outlier = before > 0 and not 0.4 <= after / before <= 2.5
            else:
                outlier = abs(before - after) > 12
            if outlier:
                raise ValueError(f"{suite}: unexpected {metric} shift for {key}")
            if metric == "score" and abs(before - after) > 0.01:
                changes += 1
    if changes > max(5, len(rows) // 3):
        raise ValueError(f"{suite}: widespread score changes, check methodology")
    result = []
    for model, effort in sorted(rows, key=lambda p: (p[0], refresh.MODES.index(p[1]))):
        values = rows[model, effort]
        if model not in allowed or list(values) != columns:
            raise ValueError("Unexpected model or columns")
        if not refresh.subtests_only(values) and (values["usd"] is None or values["usd"] <= 0):
            raise ValueError("Invalid cost per task")
        if suite == "aa" and values["minutes"] is not None and values["minutes"] <= 0:
            raise ValueError("Invalid time per task")
        result.append([model, effort, *values.values()])
    return serialize(header, result)


def frontiers(suites, today):
    """Render the same Pareto sets as bench.py without ingesting any web prose."""
    lines = ["# Model and effort comparisons", "",
             f"Collected {today.isoformat()} · [Sources, units and caveats](guide.md)", "",
             "Shortlist models for the task first. Each frontier keeps the highest scores "
             "for a given time or cost within a suite. USD per task reflects API usage. "
             "Check subscription allowance separately."]

    def add_frontier(key, axis):
        unit = "estimated minutes" if axis == "minutes" else "USD"
        timing = " Estimated min/task |" if key == "aa" else ""
        lines.extend(["", f"## {bench.SUITES[key]} by {unit}", "",
                      "| Model | Effort | Score | USD/task |" + timing,
                      "|---|---|---:|---:|" + ("---:|" if timing else "")])
        points = [dict(model=name, effort=effort, **values)
                  for (name, effort), values in sorted(suites[key].items())]
        for r in bench.pareto(points, axis):
            row = f"| {r['model']} | {r['effort']} | {r['score']:g} | {r['usd']:g} |"
            if timing:
                row += f" {r['minutes']:g} |" if r["minutes"] is not None else " — |"
            lines.append(row)

    untimed = sorted({model for (model, _), values in suites["aa"].items()
                      if values["score"] is not None and values["minutes"] is None})
    if untimed:
        lines.extend(["", "Settings without estimated times are excluded from the time comparison. "
                      "Missing times affect " + ", ".join(untimed) + "."])
    add_frontier("aa", "minutes")
    add_frontier("aa", "usd")
    for key in ("frontier", "cursor"):
        rows = suites[key]
        efforts = [e for e in refresh.MODES if any(e == effort for _, effort in rows)]
        lines.extend(["", f"## {bench.SUITES[key]} by effort", "",
                      "| Model | " + " | ".join(efforts) + " |", "|---|" + "---:|" * len(efforts)])
        for model in sorted({name for name, _ in rows}):
            scores = [f"{rows[model, e]['score']:g}" if (model, e) in rows else "—" for e in efforts]
            lines.append(f"| {model} | " + " | ".join(scores) + " |")
        add_frontier(key, "usd")
    return "\n".join(lines) + "\n"


def run(folder, today, full=False):
    releases = discover(json.loads(refresh.fetch(CATALOG)), today)
    path = folder / "releases.csv"
    catalog = serialize(FIELDS, releases)
    previous = path.read_text() if path.exists() else ""
    prior = list(csv.DictReader(io.StringIO(previous)))
    if prior and len({r[1] for r in releases} ^ {r["id"] for r in prior}) > 8:
        raise ValueError("Unexpected release count change")
    stamp = folder / "as-of.txt"
    age = (today - date.fromisoformat(stamp.read_text().strip())).days
    summary = folder / "frontiers.md"
    if not full and previous == catalog and summary.exists() and 0 <= age < 7:
        print("No release or pricing changes. Benchmark refresh not due.")
        return
    models = sorted({row[2] for row in releases} | set(refresh.CODING_ONLY))
    if len(models) - len(BASE) > 30:
        raise ValueError("Review and retire outdated releases before expanding further")
    suites = collect(models)
    updates = {}
    for suite in SUITES:
        dest = folder / (suite + ".csv")
        with dest.open(newline="") as f:
            updates[dest] = validate(suite, csv.DictReader(f), suites[suite], models)
        print(suite, len(suites[suite]), "settings verified")
    updates[summary] = frontiers(suites, today)
    updates[stamp] = today.isoformat() + "\n"
    updates[path] = catalog
    for dest, content in updates.items():
        if not dest.exists() or dest.read_text() != content:
            dest.write_text(content)
            print("Updated", dest.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="refresh even if not yet due")
    args = parser.parse_args()
    run(DATA, date.today(), args.full)
