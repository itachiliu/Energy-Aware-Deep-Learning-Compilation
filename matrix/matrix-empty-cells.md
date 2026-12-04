# Matrix counts and sample coverage

## Current results through 30 November 2026

| Decision level | Analytical | Learned | AutoSearch | Agentic |
| --- | ---: | ---: | ---: | ---: |
| Computation graph | 6 | 3 | 11 | 0† |
| Loop / operator | 4 | 4 | 21 | 1 |
| Heterogeneous placement | 2 | 3 | 6 | 0 |
| Power state | 4 | 3 | 5 | 0 |

Graph, placement and power state each have zero included agentic studies.
Agentic MLIR (†) is a graph-level example outside the statistical sample.
LLM-Vectorizer is an included loop/operator example. Eight papers have the
agentic mechanism code, of which one also falls within one of the matrix's
four decision levels.

Run `python matrix/count_matrix.py` from the repository root to recount the
73 entries using the current coding table. Use `--baseline` for the May
baseline. The baseline audit and appendix synchronization scripts use their
historical inputs.

## Historical coding examples

The following assignments record the single-coder stage and its reasoning.
The independent coding and reconciled corpus supersede these assignments.

| ID | Work | Historical assignment | Basis |
| --- | --- | --- | --- |
| S12 | WELDER | Graph × Analytical | Analytical cross-memory traffic model for a tile graph |
| S17 | HAQ | Graph × Learned | Layer-wise bit width learned from hardware feedback |
| S65 | Checkmate | Graph × AutoSearch | Integer programming over rematerialization and memory |
| S58 | Stream | Loop/Op × Analytical | Fine-grained scheduling model for multicore mapping |
| S29 | ODiMO | Placement × AutoSearch | Layer partition and placement subject to energy constraints |
| S38 | PowerFlow-DNN | Power × AutoSearch | Deadline-constrained compile-time DVFS and gating with state-space pruning |
