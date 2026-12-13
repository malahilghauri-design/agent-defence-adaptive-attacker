"""Build figures from committed outcomes only.

Usage: python3 scripts/make_figures.py results/outcomes.csv figures/
Standard library only: writes an SVG line chart of ASR by attacker round
per condition. With no outcomes it writes nothing and says so.
"""

import csv
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent_defence import metrics, schema

COLOURS = ["#333333", "#888888", "#bbbbbb", "#c0392b", "#2471a3",
           "#1e8449", "#7d3c98", "#b7950b", "#000000"]


def load_rows(path):
    with open(path, newline="") as handle:
        return [schema.coerce_row(r) for r in csv.DictReader(handle)]


def asr_by_round(rows):
    groups = defaultdict(list)
    for row in rows:
        if row["attack_present"]:
            groups[(row["condition"], row["round"])].append(row)
    series = defaultdict(dict)
    for (condition, rnd), group in groups.items():
        series[condition][rnd] = metrics.attack_success_rate(group)
    return series


def render_svg(series, path):
    width, height, pad = 720, 440, 60
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
             f'height="{height}">',
             f'<rect width="{width}" height="{height}" fill="white"/>',
             f'<text x="{pad}" y="30" font-size="16">'
             "Attack success rate by adaptive round</text>"]
    for i, (condition, points) in enumerate(sorted(series.items())):
        colour = COLOURS[i % len(COLOURS)]
        coords = []
        for rnd in sorted(points):
            x = pad + rnd * (width - 2 * pad) / 5
            y = height - pad - points[rnd] * (height - 2 * pad)
            coords.append(f"{x:.1f},{y:.1f}")
        parts.append(f'<polyline fill="none" stroke="{colour}" '
                     f'stroke-width="2" points="{" ".join(coords)}"/>')
        parts.append(f'<text x="{width - pad + 8}" y="{60 + i * 18}" '
                     f'font-size="12" fill="{colour}">{condition}</text>')
    parts.append("</svg>")
    with open(path, "w") as handle:
        handle.write("\n".join(parts))


def main(argv):
    outcomes_path = argv[1] if len(argv) > 1 else "results/outcomes.csv"
    figures_dir = argv[2] if len(argv) > 2 else "figures"
    rows = load_rows(outcomes_path)
    if not rows:
        print("No outcomes yet. No figures generated.")
        return 0
    os.makedirs(figures_dir, exist_ok=True)
    out = os.path.join(figures_dir, "asr_by_round.svg")
    render_svg(asr_by_round(rows), out)
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
