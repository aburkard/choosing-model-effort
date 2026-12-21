"""Query one offline benchmark at a time. No billing or T3 access."""
import argparse
import csv
from pathlib import Path

if __package__:
    from .refresh import AA_VERSION, COLUMNS
else:
    from refresh import AA_VERSION, COLUMNS

DATA = Path(__file__).resolve().parents[1] / "benchmarks"
SUITES = {"aa": f"AA Intelligence Index {AA_VERSION}", "frontier": "FrontierCode 2.0 weighted %",
          "cursor": "CursorBench 4.1 %"}
TASKS = {k: v for k, v in COLUMNS.items() if k not in ("score", "usd", "minutes")}


def points(suite, metric, filters):
    with (DATA / (suite + ".csv")).open(newline="") as f:
        for row in csv.DictReader(f):
            if filters and not any(name.lower() in row["model"].lower() for name in filters):
                continue
            if row[metric]:
                yield dict(model=row["model"], effort=row["effort"], score=float(row[metric]),
                           usd=float(row["usd"]) if row["usd"] else None,
                           minutes=float(row["minutes"]) if row.get("minutes") else None)


def pareto(rows, axis):
    """Maximize score and minimize the selected cost. Keep exact ties."""
    rows = [r for r in rows if r[axis] is not None and r["score"] is not None]
    # Visit the highest score first at each price, retaining every exact tie.
    best, cost = float("-inf"), None
    for row in sorted(rows, key=lambda r: (r[axis], -r["score"])):
        if row["score"] > best or (row["score"] == best and row[axis] == cost):
            best, cost = row["score"], row[axis]
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=SUITES)
    parser.add_argument("models", nargs="*", help="model substrings, e.g. Astra Neon")
    parser.add_argument("--metric", choices=TASKS, help="AA subtest, without composite costs")
    parser.add_argument("--pareto", choices=["minutes", "usd"], help="best score for the given resource")
    parser.add_argument("--usd", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--effort", action="append", help="repeat to include multiple settings")
    opts = parser.parse_intermixed_args()
    if opts.suite != "aa" and (opts.metric or opts.pareto == "minutes"):
        parser.error("subtests and time are only available for AA")
    if opts.metric and (opts.pareto or opts.usd):
        parser.error("index-wide cost/time cannot price an individual subtest")
    data = list(points(opts.suite, opts.metric or "score", opts.models))
    for name in opts.models:
        if not any(name.lower() in r["model"].lower() for r in data):
            parser.error("no data for " + name)
    if opts.effort:
        data = [r for r in data if r["effort"] in opts.effort]
    untimed = []
    if opts.pareto == "minutes":
        untimed = sorted({r["model"] for r in data if r["minutes"] is None})
    if opts.pareto:
        data = list(pareto(data, opts.pareto))
    if untimed and not data:
        parser.error("no estimated task times for " + ", ".join(untimed))
    if not data:
        parser.error("no matching points")
    title = "AA " + TASKS[opts.metric] + " %" if opts.metric else SUITES[opts.suite]
    print((DATA / "as-of.txt").read_text().strip(), title, "· published settings only")
    show_price = not opts.metric
    if show_price:
        print("API USD/task · subscription usage unknown")
    if not opts.metric and opts.suite == "aa":
        print("Estimated minutes/task · — unavailable")
        if untimed:
            print("Skipped settings without times for " + ", ".join(untimed))
    for r in data:
        price = f"  ${r['usd']:g}" if show_price else ""
        time = ""
        if not opts.metric and opts.suite == "aa":
            time = "  —" if r["minutes"] is None else f"  {r['minutes']:g}m"
        print(f"{r['model']:<19} {r['effort']:<10} {r['score']:6g}{price}{time}")


if __name__ == "__main__":
    main()
