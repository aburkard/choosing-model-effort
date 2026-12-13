"""Query one offline benchmark at a time. No billing or T3 access."""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "benchmarks"
SUITES = {"aa": "AA Intelligence Index 5.0.2", "frontier": "FrontierCode 2.0 weighted %",
          "cursor": "CursorBench 4.1 %"}
TASKS = {"terminal": "Terminal-Bench 4.1", "repo": "FrontierCode-AA 2.0",
         "tools": "AutomationBench-AA", "science": "Terminal-Bench-Science 0.1",
         "physics": "CritPt v2 hard", "pdf": "GDP.pdf", "hle": "HLE-Diamond"}


def points(suite, metric, filters):
    with (DATA / (suite + ".csv")).open(newline="") as f:
        for row in csv.DictReader(f):
            if filters and not any(name.lower() in row["model"].lower() for name in filters):
                continue
            if row[metric]:
                yield dict(model=row["model"], effort=row["effort"], score=float(row[metric]),
                           usd=float(row["usd"]), minutes=float(row["minutes"]) if row.get("minutes") else None)


def pareto(rows, axis):
    """Maximize score and minimize the selected cost. Keep exact ties."""
    rows = [r for r in rows if r[axis] is not None]
    for row in sorted(rows, key=lambda r: r[axis]):
        if not any(other["score"] >= row["score"] and other[axis] <= row[axis]
                   and (other["score"] > row["score"] or other[axis] < row[axis])
                   for other in rows):
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=SUITES)
    parser.add_argument("models", nargs="*", help="model substrings, e.g. Astra Neon")
    parser.add_argument("--metric", choices=TASKS, help="AA subtest, without composite costs")
    parser.add_argument("--pareto", choices=["minutes", "usd"], help="best score for the given resource")
    parser.add_argument("--effort", action="append", help="repeat to include multiple settings")
    opts = parser.parse_intermixed_args()
    if opts.suite != "aa" and (opts.metric or opts.pareto == "minutes"):
        parser.error("subtests and time are only available for AA")
    if opts.metric and opts.pareto:
        parser.error("index-wide cost/time cannot price an individual subtest")
    data = list(points(opts.suite, opts.metric or "score", opts.models))
    for name in opts.models:
        if not any(name.lower() in r["model"].lower() for r in data):
            parser.error("no data for " + name)
    if opts.effort:
        data = [r for r in data if r["effort"] in opts.effort]
    if opts.pareto:
        data = list(pareto(data, opts.pareto))
    if not data:
        parser.error("no matching points")
    title = "AA " + TASKS[opts.metric] + " %" if opts.metric else SUITES[opts.suite]
    print((DATA / "as-of.txt").read_text().strip(), title, "· published settings only")
    if not opts.metric:
        print("USD/task" + (" and estimated min/task" if opts.suite == "aa" else "") +
              " · subscription usage unknown")
    for r in data:
        price = "" if opts.metric else f"  ${r['usd']:g}"
        time = "" if opts.metric or r["minutes"] is None else f"  {r['minutes']:g}m"
        print(f"{r['model']:<19} {r['effort']:<10} {r['score']:6g}{price}{time}")


if __name__ == "__main__":
    main()
