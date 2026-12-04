# Baseline audit and independent spot check

Two kinds of audit are recorded here.

**Internal audit.** The single-coder, rule-based coding stage is kept as a
historical trace, together with the difference list against the final coding.
At that stage 23 of the 120 included records were changed by S-level
overrides; after two-coder independent coding replaced it, the number of rows on
which the same rule differs from the final coding rose to 87. This is the
evidence that rule-based coding cannot substitute for human judgement.

**Non-author spot check (optional).** A third party can fill the independent
columns of `coding-audit-sample30.csv` following `coding-audit-protocol.md`, then
run `audit_coding.py` to obtain the agreement rate and Cohen's κ. The sample sheet contains the 30 selected records.

| File | Role |
|---|---|
| `code_matrix.py`, `internal-audit.md` | Rule-based historical coding and its audit |
| `appendix-matrix-code.csv` | Machine-readable mirror of supplementary S1, including the object-type column |
| `coding-audit-protocol.md` | Protocol for an independent, non-author spot check |
| `coding-audit-sample30.csv` | The 30-item sample sheet to be filled by the auditor |
| `audit_coding.py` | Computes agreement and κ from the filled sample |
| `audit_scope_appendix_consistency.py`, `crosscheck_appendix.py` | Consistency checks binding the scope section, supplementary S1 and the machine-readable copy |

The two consistency checkers report `no inconsistencies found` and 0 mismatches.
