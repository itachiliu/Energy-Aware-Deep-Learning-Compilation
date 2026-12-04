# Energy-Aware Deep Learning Compilation

Reproducibility materials for *A Survey of Energy-Aware Deep Learning Compilation:
From Cost Models to Production Compiler Stacks* (Xincheng He et al.). The survey
covers publications through **30 November 2026**.

## [Browse the 131 included papers](coding/literature-links.md)

Find publication links by study ID, or [download the full index as a CSV](coding/literature-links.csv).

## Coding and screening

- [Study-level coding](coding/coding-131-through-2026-11.csv) and
  [coding guide](coding/README.md)
- [Screening flow](methodology/prisma_counts-through-2026-11.csv),
  [June–November screening ledger](methodology/update_2026-06-01_2026-11-30.csv)
  and [search documentation](methodology/README.md)
- [Decision-level and mechanism matrix](matrix/README.md)
- [May baseline supplementary index](docs/supplementary-material-en.pdf)

The same study IDs and BibTeX keys identify papers in the link index, coding
table and Supplement S1. The publication link identifies the included version.
The index gives an additional open version when one was identified. The corpus
comprises 120 studies from the May baseline and 11 from the June–November
update. The screening flow is 285 identified records, 263 after deduplication,
194 after title and abstract screening, and 131 included.

## Evidence and measurement

| Directory | Contents |
| --- | --- |
| [Coding](coding/README.md) | Corpus coding, the codebook and the May baseline agreement records |
| [Matrix](matrix/README.md) | 73 studies meeting both axes, with counts and the recount script |
| [Ecosystem](ecosystem/README.md) | Evidence for the 21 production compiler and deployment entries and the six dedicated mapping/DSE tools |
| [Audit](audit/README.md) | Baseline consistency checks and the independent spot-check protocol |
| [Experiment](experiment/README.md) | Protocol, results, measurement and plotting scripts, and archived run logs for Section 4.4 and Supplement S3 |

No public documentation for the 21 production entries identifies energy, power
or EDP as a default compile-time objective. The six selected mapping and DSE
tools use energy-related search objectives.

The measurement archive covers 36 runnable configurations on the A100-PCIe and
80 on the RTX 4090, with eight 20 s windows per configuration. The
[run archive](experiment/data/raw-measurement-logs.zip) contains 117 log files.

## Reproduce the counts

```bash
python matrix/count_matrix.py
python matrix/count_matrix.py --baseline
```

The first command recounts the current 73 matrix entries. The second checks the
68 baseline entries. The [coding guide](coding/README.md) and [audit guide](audit/README.md)
explain the historical inputs and their relationship to the current manuscript.
Historical coding values and measurement outputs retain their original wording
and format so they can be checked against the original records.

## Citation and license

Please cite the survey when using the corpus, coding or benchmark data. This
repository’s own data, documentation and scripts are distributed under
[CC BY 4.0](LICENSE). Linked papers are governed by their respective licenses.

The manuscript-dependent checks in `audit/audit_scope_appendix_consistency.py`,
`audit/crosscheck_appendix.py` and `coding/kappa/sync_appendix_from_final.py`
expect the corresponding manuscript sources in a sibling `manuscript/`
directory.
