# -*- coding: utf-8 -*-
"""Recount the 4x4 decision-level x mechanism matrix from the final coding.

Reads the 131-study coding table and rewrites matrix/matrix-counts-4x4.md.
Pass --baseline to print the 120-study baseline counts without writing a file.

    python matrix/count_matrix.py
"""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CODING = ROOT / "coding"
GRAN = ["Graph", "Loop/Op", "Placement", "Power"]
MECH = ["Analytical", "Learned", "AutoSearch", "Agentic"]
LABEL = {"Graph": "Computation graph", "Loop/Op": "Loop / operator",
         "Placement": "Heterogeneous placement", "Power": "Power state"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true", help="Recount the May 2026 baseline")
    args = parser.parse_args()
    filename = "coding-120-final.csv" if args.baseline else "coding-131-through-2026-11.csv"
    with (CODING / filename).open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    grid = {(g, m): 0 for g in GRAN for m in MECH}
    for r in rows:
        if r["granularity"] in GRAN and r["mechanism"] in MECH:
            grid[(r["granularity"], r["mechanism"])] += 1
    n = sum(grid.values())

    lines = [
        "# Supplement S1 decision matrix",
        "",
        f"The matrix includes the {n} studies with a code on both axes.",
        f"Source: [study-level coding](../coding/{filename}).",
        "",
        "| Decision level | " + " | ".join(MECH) + " |",
        "|---|" + "---:|" * len(MECH),
    ]
    for g in GRAN:
        cells = []
        for m in MECH:
            v = grid[(g, m)]
            if v == 0:
                cells.append("**0**" if (g, m) != ("Graph", "Agentic")
                             else "0$^{\\dagger}$")
            else:
                cells.append(str(v))
        lines.append("| {} | {} |".format(LABEL[g], " | ".join(cells)))
    lines += [
        "",
        "Row totals: " + ", ".join(
            "{} {}".format(g, sum(grid[(g, m)] for m in MECH)) for g in GRAN) + ".",
        "",
        "Graph, placement and power state have zero included agentic studies.",
        "$^{\\dagger}$ Agentic MLIR is a graph-level example outside the statistical sample.",
        "",
    ]
    print("n =", n)
    print("      " + " ".join("{:>11}".format(m) for m in MECH))
    for g in GRAN:
        print("{:>10}".format(g),
              " ".join("{:>11}".format(grid[(g, m)]) for m in MECH))
    if not args.baseline:
        (HERE / "matrix-counts-4x4.md").write_text("\n".join(lines), encoding="utf-8")
        print("wrote matrix/matrix-counts-4x4.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
