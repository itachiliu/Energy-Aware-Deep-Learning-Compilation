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
LABEL = {"Graph": "计算图（Graph）", "Loop/Op": "循环/算子（Loop/Op）",
         "Placement": "异构放置（Placement）", "Power": "功耗状态（Power）"}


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
        "# 补充材料 S1 的 4×4 矩阵计数",
        "",
        "> 计数口径：仅统计决策层级与机制均落在四类中的补充材料 S1 样本（$n={}$）。编码取自"
        .format(n),
        "> `coding-131-through-2026-11.csv`，包含 5 月基线与 6–11 月补充检索纳入的论文。",
        "> 截止日期为 2026-11-30。计数脚本见 `matrix/count_matrix.py`。",
        "",
        "| 决策层级 | " + " | ".join(MECH) + " |",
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
        "行合计：" + "、".join(
            "{} {}".format(g, sum(grid[(g, m)] for m in MECH)) for g in GRAN) + "。",
        "",
        "空格（计数为 0 且正文无代表）：Placement × Agentic、Power × Agentic。",
        "$^{\\dagger}$ Graph × Agentic 计数为 0，但正文有非统计代表（agentic MLIR），",
        "故不计为空格。",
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
