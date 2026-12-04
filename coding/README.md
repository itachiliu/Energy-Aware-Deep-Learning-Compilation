# Corpus coding / 文献编码

The [131-study file through 30 November 2026](coding-131-through-2026-11.csv)
mirrors Supplement S1. The `cohort` and `update_record_id` fields identify the
120 May baseline studies and link the 11 June–November additions to the
[screening ledger](../methodology/update_2026-06-01_2026-11-30.csv). The
`granularity` column is the manuscript's decision level. The agreement records
below concern the May baseline.

[截至 2026 年 11 月 30 日的 131 篇编码](coding-131-through-2026-11.csv)对应当前英文稿
补充材料 S1。5 月基线为 120 篇，6–11 月新增 11 篇，后者通过
`update_record_id` 对应[筛选记录](../methodology/update_2026-06-01_2026-11-30.csv)。
下列一致性材料为基线历史记录。

## May baseline

The May baseline archive covers 120 studies and includes the controlled
vocabulary, both coders' independent sheets,
the disagreement list, the reconciliation records, the third-round adjudication
package and the final merged table.

The first-round sheets preserve the pre-exclusion candidate set for audit
traceability. S10 was excluded after full-text assessment because its workload
is not deep-learning inference. The final baseline table contains 120 studies.

Historical CSV sheets and adjudication records retain the legacy field name
`granularity` for audit continuity. In the paper, the supplementary tables and
all current documentation, this field is named **decision level**.

The coded fields are **category**, **decision level**, **mechanism** and
**object type**. Both coders worked independently from the same published
manual; units fixed by the worked-example sheets are excluded from the
agreement statistics.

| File | Role |
|---|---|
| `coding-rubric-v2.md`, `coding-rubric-v3.md` | The controlled vocabulary and decision rules, v2 and the extended v3 |
| `codebook-v2-worked-examples.csv`, `codebook-v3-worked-examples.csv` | Worked examples that fix the vocabulary |
| `coding-sheet-A-v2.csv`, `coding-sheet-A-v3.csv` | Coder A, first-round independent coding |
| `coding-sheet-B-v2.csv`, `coding-sheet-B-v3.csv` | Coder B, first-round independent coding |
| `reconciliation-sheet.csv` | The 96 disagreeing units |
| `reconciliation-resolution-1-full.csv`, `reconciliation-resolution-2.csv` | The two per-unit reconciliation rounds |
| `reconciliation-resolution-final.txt` | The single authoritative resolution table covering all 96 units |
| `adjudication-round3-guide.md`, `adjudication-round3-rules.csv`, `adjudication-round3-coder-A.csv`, `-coder-B.csv` | Third-round criterion-first adjudication package |
| `coding-120-final.csv` | Final coding and agreement audit input for the May baseline |
| `kappa/` | κ computation, reconciliation merge and appendix synchronisation scripts with their reports |

Historical agreement report for the first independent round. Section 3 gives
the sample sizes and percentages used for the current manuscript.

| Field | N | Agreement | κ |
|---|---|---|---|
| Category | 118 | 79.7% | 0.77 |
| Decision level | 118 | 74.6% | 0.66 |
| Mechanism | 114 | 73.7% | 0.65 |
| Object type | 118 | 89.8% | 0.85 |

Integrity: the first-round sheets are preserved unmodified. Reconciliation and
adjudication results live in separate files.

## 中文

本目录还保存 5 月基线 120 篇文献的编码记录，包括受控词表、两位编码者的独立
编码表、争议清单、复议记录、第三轮裁定包，以及最终归并表。

第一轮编码表保留排除前的候选记录，以维持审计链。S10 因负载不是深度学习推理
而在全文资格审查后排除。最终基线编码表包含 120 篇。

历史 CSV 与裁定记录为保持审计链连续，保留旧字段名 `granularity`；在论文正文、
补充材料表格及当前说明中，该字段统一称为**决策层级**。

编码字段为**类别**、**决策层级**、**机制**、**对象类型**四项。两位编码者依据同一份
公开手册独立完成；示例表所固定的单元不计入一致性统计。

| 文件 | 作用 |
|---|---|
| `coding-rubric-v2.md`、`coding-rubric-v3.md` | 受控词表与判据，v2 及扩充后的 v3 |
| `codebook-v2-worked-examples.csv`、`codebook-v3-worked-examples.csv` | 固定词表口径的示例 |
| `coding-sheet-A-v2.csv`、`coding-sheet-A-v3.csv` | 编码者 A 第一轮独立编码 |
| `coding-sheet-B-v2.csv`、`coding-sheet-B-v3.csv` | 编码者 B 第一轮独立编码 |
| `reconciliation-sheet.csv` | 96 个不一致单元清单 |
| `reconciliation-resolution-1-full.csv`、`reconciliation-resolution-2.csv` | 两轮逐单元复议记录 |
| `reconciliation-resolution-final.txt` | 覆盖全部 96 个单元的唯一权威决议表 |
| `adjudication-round3-*.md/.csv` | 第三轮"先定判据、再落单元"裁定包 |
| `coding-120-final.csv` | 5 月基线的最终编码与一致性审计输入 |
| `kappa/` | κ 计算、复议归并与附录同步脚本及其报告 |

第一轮独立编码的标准两人 Cohen's κ：类别 0.77、决策层级 0.66、机制 0.65、
对象类型 0.85。诚实性：第一轮编码表不作修改，复议与裁定结果一律另存。
