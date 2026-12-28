"""Summarise a drain cleaner's loaded bench passes. Standard library only."""
import argparse
import csv
import math
from collections import Counter, defaultdict
from statistics import median


def summarise(rows, tolerance):
    if not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("tolerance must be finite and non-negative")
    counts = defaultdict(Counter)
    good = defaultdict(list)
    flagged = defaultdict(list)
    seen = set()
    for line, row in enumerate(rows, 2):
        try:
            key = row["revision"].strip(), row["condition"].strip()
            trial = row["trial_id"].strip()
            outcome = row["outcome"].strip()
            if not all(key) or not trial or trial in seen:
                raise ValueError("missing group or missing/duplicate trial ID")
            if outcome not in {"complete", "jam", "abort"}:
                raise ValueError("unknown outcome")
            names = ("input_g", "collected_g", "remaining_g", "escaped_g", "elapsed_s")
            values = [float(row[name]) for name in names]
            start, caught, left, escaped, seconds = values
            if not all(math.isfinite(v) and v >= 0 for v in values) or not start or not seconds:
                raise ValueError("check mass and time values")
        except (KeyError, TypeError, AttributeError, ValueError) as exc:
            raise ValueError(f"CSV line {line}: {exc}") from exc
        seen.add(trial)
        counts[key][outcome] += 1
        if max(caught, left, escaped) > start or abs(start - (caught + left + escaped)) > tolerance:
            flagged[key].append(trial)
        elif outcome == "complete":
            good[key].append((caught / start * 100, seconds))
    result = {}
    for key, count in sorted(counts.items()):
        passes = good[key]
        result[key] = dict(attempts=sum(count.values()), jams=count["jam"], aborts=count["abort"],
                           review=flagged[key], eligible=len(passes),
                           collection=median(p for p, _ in passes) if passes else None,
                           seconds=median(t for _, t in passes) if passes else None)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log")
    parser.add_argument("--tolerance-g", type=float, required=True)
    args = parser.parse_args()
    try:
        with open(args.log, encoding="utf-8-sig", newline="") as source:
            report = summarise(csv.DictReader(source), args.tolerance_g)
    except (OSError, ValueError, csv.Error) as err:
        parser.error(str(err))
    if not report:
        print("No trials recorded.")
    for (revision, condition), row in report.items():
        stats = f"{row['collection']:.1f}% collected, {row['seconds']:.2f} s" if row["eligible"] else "-"
        print(f"{revision} / {condition} | Attempts: {row['attempts']} | Jams: {row['jams']} | "
              f"Aborts: {row['aborts']} | Review: {', '.join(row['review']) or '-'}")
        print(f"  Medians for {row['eligible']} eligible passes: {stats}")
