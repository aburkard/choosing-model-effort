"""Stage public benchmark data for review. No access to T3, secrets or installed snapshots."""
import argparse
import csv
import json
import math
import re
import subprocess
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

# Exact published labels. Paired releases give all effort variants in one table.
PAIRS = [
    ("gpt-6-3-astra-vs-gpt-6-2-sol", "GPT-6.3 Astra", "GPT-6.2 Sol"),
    ("claude-opus-5-5-vs-gemini-4-neon", "Claude Opus 5.5", "Gemini 4 Neon"),
    ("claude-fable-5-2-vs-claude-sonnet-5-5", "Claude Fable 5.2", "Claude Sonnet 5.5"),
    ("gemini-4-hydrogen-vs-claude-haiku-5-5", "Gemini 4 Hydrogen", "Claude Haiku 5.5"),
    ("gemini-4-carbon-vs-gemini-4-neon", "Gemini 4 Carbon"),
]
# During a rollout, a release can be missing from one or both coding boards.
# Exclusions must be explicit so disappearing rows trigger a review.
EXCLUDE = {"frontier": set(), "cursor": set()}
CODING_ONLY = []  # Exact model names not yet published by AA.


def coverage():
    aa = [m for _, *group in PAIRS for m in group]
    models = set(aa + CODING_ONLY)
    return {"aa": aa, **{name: sorted(models - omit) for name, omit in EXCLUDE.items()}}


AA = "https://artificialanalysis.ai/models/comparisons/"
FC = "https://cognition.com/frontiercode"
CURSOR = "https://cursor.com/evals"
COLUMNS = {
    "score": "Intelligence Index", "usd": "Cost per TaskUSD", "minutes": "Time per TaskMinutes",
    "terminal": "Terminal-Bench 4.1", "repo": "FrontierCode-AA 2.0", "tools": "AutomationBench-AA",
    "science": "Terminal-Bench-Science 0.1", "physics": "CritPt v2 (Hard Subset)",
    "pdf": "GDP.pdf", "hle": "HLE-Diamond",
}
MODES = ["low", "medium", "high", "xhigh", "max", "persistent"]


class Table(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.rows = []
        self.cell = None
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        if tag in ("th", "td"):
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.rows[-1].append(" ".join("".join(self.cell).split()))
            self.cell = None


def artificial(page, selected):
    if "Intelligence Index v5.0.2" not in page:
        raise ValueError("Check AA methodology version")
    header, *body = Table(page).rows
    table = {r[0]: r for r in body if r}
    for i, label in enumerate(header[1:], 1):
        model, effort = label.rstrip(")").rsplit(" (", 1)
        if model in selected:
            values = {}
            for key, column in COLUMNS.items():
                if len(table[column]) != len(header):
                    raise ValueError(f"Misaligned AA column: {column}")
                raw = table[column][i].strip("%$")
                values[key] = None if raw in ("--", "—") else float(raw)
            yield model, effort, values


def frontier(page, selected):
    data = page.replace(r'\"', '"')
    marker = '"subsets":{"main":132},"data":'
    if "FrontierCode 2.0" not in data or data.count(marker) != 1:
        raise ValueError("Check FrontierCode version, tasks and scoring")
    scores = json.JSONDecoder().raw_decode(data.split(marker, 1)[1])[0]
    for model in selected:
        for effort, subset in scores.get(model, {}).items():
            result = subset["main"]
            yield model, effort, dict(score=round(100 * result["new_score"], 2), usd=result["cost"])


def cursor(page, selected):
    if "CursorBench 4.1" not in page:
        raise ValueError("Check CursorBench version")
    names = {m.removeprefix("Claude "): m for m in selected}
    for row in Table(page).rows:
        if len(row) < 4 or not row[0].isdigit():
            continue
        model, effort = row[1].replace("Extra High", "Xhigh").rsplit(" ", 1)
        if model in names:
            yield names[model], effort.lower(), dict(score=float(row[2].rstrip("%")),
                                                     usd=float(row[3].lstrip("$")))


def checked(rows, expected):
    result = {}
    for model, effort, values in rows:
        if effort not in MODES or (model, effort) in result:
            raise ValueError(f"Unexpected or duplicate effort: {model} {effort}")
        for key, x in values.items():
            if x is None and key not in ("score", "usd"):
                continue
            if x is None or not math.isfinite(x) or x < 0 or (key not in ("usd", "minutes") and x > 100):
                raise ValueError(f"Invalid {key} for {model} {effort}")
        result[model, effort] = values
    missing = set(expected) - {model for model, _ in result}
    if missing:
        raise ValueError(f"Missing models: {missing}. Review coverage before proceeding.")
    return result


def fetch(url, optional=False):
    return subprocess.check_output(["curl", "-q", "-fsSL", "--proto", "=https", "--max-time", "40",
                                    "--retry", "0" if optional else "1", "--max-filesize", "25000000", url],
                                   stderr=subprocess.DEVNULL if optional else None, encoding="utf-8")


def main(destination):
    # Fail closed on a changed suite. Never overwrite the installed dataset.
    if destination.exists():
        raise SystemExit("Choose a new, empty destination path")
    selected = coverage()
    aa = []
    for slug, *models in PAIRS:
        aa.extend(artificial(fetch(AA + slug), models))
    suites = {
        "aa": checked(aa, selected["aa"]),
        "frontier": checked(frontier(fetch(FC), selected["frontier"]), selected["frontier"]),
        "cursor": checked(cursor(fetch(CURSOR), selected["cursor"]), selected["cursor"]),
    }
    destination.mkdir(parents=True)
    for suite, rows in suites.items():
        with (destination / (suite + ".csv")).open("x", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["model", "effort", *(COLUMNS if suite == "aa" else ["score", "usd"])])
            for model, effort in sorted(rows, key=lambda pair: (pair[0], MODES.index(pair[1]))):
                writer.writerow([model, effort, *rows[model, effort].values()])
        print(suite, len(rows), "settings")
    (destination / "as-of.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    main(parser.parse_args().destination)
