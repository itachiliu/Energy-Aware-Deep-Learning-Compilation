# Evidence for production compiler objectives

Table 2 of the paper compares 21 representative general-purpose and
production compilation and deployment entries eligible by May 2026. An entry
qualifies when public evidence identifies energy, power or EDP in a default
compile-time objective, search criterion or pass decision. No entry met
that criterion.

`ecosystem-selection.md` records, for every row, the evidence hierarchy used
(paper > official documentation > public source code), the exact documentation
or source location that can be checked, the position on runtime low-power
preferences versus compile-time objectives, and the candidates that were
considered and excluded. Excluded candidates include vLLM-style serving-time
continuous batching runtimes, 2026 preprints, and the Dynamo front end of
`torch.compile`.

The control group is the dedicated mapping and DSE toolchain: 6 of 6 write
energy, power or EDP directly into the search objective.
