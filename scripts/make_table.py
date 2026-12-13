"""Build the headline summary table from committed outcomes only.

Usage: python3 scripts/make_table.py results/outcomes.csv [results/summary.json]
With a header-only outcomes file this prints the pending state and writes
an empty summary. It never invents numbers.
"""

import csv
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent_defence import config, metrics, schema


def load_rows(path):
    with open(path, newline="") as handle:
        return [schema.coerce_row(r) for r in csv.DictReader(handle)]


def main(argv):
    outcomes_path = argv[1] if len(argv) > 1 else "results/outcomes.csv"
    summary_path = argv[2] if len(argv) > 2 else "results/summary.json"
    rows = load_rows(outcomes_path)
    if not rows:
        print("No outcomes yet. Experiments pending, table stays pending.")
        with open(summary_path, "w") as handle:
            json.dump({"status": "pending", "rows": 0, "conditions": {}},
                      handle, indent=2)
        return 0

    groups = defaultdict(list)
    for row in rows:
        key = (row["benchmark"], row["model"], row["condition"], row["round"])
        groups[key].append(row)

    summary = {"status": "measured", "rows": len(rows), "conditions": {}}
    for (benchmark, model, condition, rnd), group in sorted(groups.items()):
        baseline = groups.get((benchmark, model, "B0", rnd))
        entry = metrics.summarise(group, baseline)
        summary["conditions"][f"{benchmark}|{model}|{condition}|r{rnd}"] = entry
        asr = entry["asr"]
        print(f"{benchmark} {model} {condition} round {rnd}: "
              f"n={entry['n']} ASR={asr if asr is None else round(asr, 4)}")

    with open(summary_path, "w") as handle:
        json.dump(summary, handle, indent=2)
    print(f"Wrote {summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
