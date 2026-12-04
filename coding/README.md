# Corpus coding

The [131-study file through 30 November 2026](coding-131-through-2026-11.csv)
mirrors Supplement S1. The `cohort` and `update_record_id` fields identify the
120 May baseline studies and link the 11 June–November additions to the
[screening ledger](../methodology/update_2026-06-01_2026-11-30.csv). The
`granularity` column is the manuscript's decision level. The agreement records
below concern the May baseline.

[Publication links](literature-links.md) use the same study IDs and BibTeX keys
as the coding table. See the [CSV](literature-links.csv) for machine use.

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
