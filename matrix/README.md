# Decision-level and mechanism matrix

The matrix counts studies by compiler decision level
(Graph, Loop/Op, Placement, Power) and mechanism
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

Graph, placement and power state each have zero included agentic studies.
The dagger marks Agentic MLIR, a graph-level example discussed outside the sample.

| File | Role |
|---|---|
| `matrix-counts-4x4.md`, `matrix-counts-4x4.tex` | The counts in the two formats used by the paper |
| `matrix-empty-cells.md` | Empty-cell rules and earlier coding notes |
| `count_matrix.py` | Recounts the 131-study corpus. Use `--baseline` to check the 68 entries from the May baseline. |
