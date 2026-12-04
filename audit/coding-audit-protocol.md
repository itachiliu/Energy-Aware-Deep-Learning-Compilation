# Independent spot check of decision level and mechanism

The 30-item check covers the eligibility and matrix evidence for the
120-study May baseline. It is intended for a reviewer independent of the
author team.

1. Open [the sample sheet](coding-audit-sample30.csv). The sample was selected
   without replacement using seed 20260909.
2. Leave `HeuristicGranularity` and `HeuristicMechanism` concealed. Fill
   `IndependentGranularity` and `IndependentMechanism` using the rubric.
   `Granularity` is the historical name for decision level. Use `Disagreement`
   for notes if needed.
3. Choose Graph, Loop/Op, Placement, Power or Other for decision level.
   Choose Analytical, Learned, AutoSearch, Agentic or Other for mechanism.
4. Run `python audit/audit_coding.py` to compute agreement and Cohen's κ
   by field.
5. If κ is below 0.6, review the disagreements, refine the rubric and repeat
   the check with a new sample of 30 records.

Retain the completed sample sheet, the agreement report and any disagreement
notes. Record the reviewer, date and whether they read the manuscript.
