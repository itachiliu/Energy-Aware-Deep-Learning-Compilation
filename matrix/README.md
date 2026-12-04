# 4×4 matrix counts and empty cells / 4×4 矩阵计数与空格

## English

The survey's organising skeleton is a two-dimensional matrix: compiler decision
level (Graph, Loop/Op, Placement, Power) against decision mechanism
(Analytical, Learned, AutoSearch, Agentic). Only supplementary S1 samples whose
decision level and mechanism both fall inside those four values are counted
(n = 73 through 30 November 2026).

| Decision level | Analytical | Learned | AutoSearch | Agentic |
|---|---|---|---|---|
| Graph | 6 | 3 | 11 | 0† |
| Loop / operator | 4 | 4 | 21 | 1 |
| Heterogeneous placement | 2 | 3 | 6 | 0 |
| Power state | 4 | 3 | 5 | 0 |

Row totals: Graph 20, Loop/Op 30, Placement 11, Power 12.

Empty cells are cells with an Appendix count of zero and no representative in
the text: **Placement × Agentic** and **Power × Agentic**. Graph × Agentic also
counts zero but is treated as non-empty because a non-statistical
representative, Agentic MLIR, is discussed in the text.

| File | Role |
|---|---|
| `matrix-counts-4x4.md`, `matrix-counts-4x4.tex` | The counts in the two formats used by the paper |
| `matrix-empty-cells.md` | Empty-cell rules and earlier coding notes |
| `count_matrix.py` | Recounts the 131-study corpus. Use `--baseline` to check the 68 entries from the May baseline. |

## 中文

本文的组织骨架是一个二维矩阵：编译器决策层级（Graph、Loop/Op、Placement、Power）
× 决策机制（Analytical、Learned、AutoSearch、Agentic）。仅统计决策层级与机制均落在
四类中的补充材料 S1 样本（截至 2026 年 11 月 30 日，n = 73）。

行合计分别为 Graph 20、Loop/Op 30、Placement 11、Power 12。

空格判定为"附录计数为 0 且正文无代表"：**Placement × Agentic** 与
**Power × Agentic**。Graph × Agentic 计数同为 0，但正文讨论了非统计代表
Agentic MLIR，故不记为空格。

| 文件 | 作用 |
|---|---|
| `matrix-counts-4x4.md`、`.tex` | 论文使用的两种格式的计数表 |
| `matrix-empty-cells.md` | 空格判定与历史编码记录 |
| `count_matrix.py` | 重算当前语料的矩阵计数。`--baseline` 输出 5 月基线的 68 篇矩阵子集。 |
