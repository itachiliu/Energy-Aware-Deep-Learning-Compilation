# 补充材料 S1 的 4×4 矩阵计数

> 计数口径：仅统计决策层级与机制均落在四类中的补充材料 S1 样本（$n=73$）。编码取自
> `coding-131-through-2026-11.csv`，包含 5 月基线与 6–11 月补充检索纳入的论文。
> 截止日期为 2026-11-30。计数脚本见 `matrix/count_matrix.py`。

| 决策层级 | Analytical | Learned | AutoSearch | Agentic |
|---|---:|---:|---:|---:|
| 计算图（Graph） | 6 | 3 | 11 | 0$^{\dagger}$ |
| 循环/算子（Loop/Op） | 4 | 4 | 21 | 1 |
| 异构放置（Placement） | 2 | 3 | 6 | **0** |
| 功耗状态（Power） | 4 | 3 | 5 | **0** |

行合计：Graph 20、Loop/Op 30、Placement 11、Power 12。

空格（计数为 0 且正文无代表）：Placement × Agentic、Power × Agentic。
$^{\dagger}$ Graph × Agentic 计数为 0，但正文有非统计代表（agentic MLIR），
故不计为空格。
