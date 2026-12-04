# Criterion-first adjudication of the May baseline

The earlier reconciliation resolved 31 of 96 disputed fields. Of the 65
remaining fields, one reconciliation sheet repeated all 65 original values
from coder A and the other repeated 63 original values from coder B.

1. Each coder independently chooses an option for the 12 recurrent
   disagreements in `adjudication-round3-rules.csv`. These cover 47 of the 65
   disputed fields.
2. Each coder fills the `round3` column for all 65 fields in their own sheet.
   Apply the selected rule where it covers the case and judge the other 18
   cases individually.
3. Compare the rule choices and use the adjudication script to find field
   values that conflict with an agreed rule.

## Recurrent disagreements

| Rule | Field | Disagreement | Count | Record |
|---|---|---|---:|---|
| R1 | category | Graph -> Pareto | 3 | S17 S18 S19 |
| R2 | category | Heterogeneous -> Pareto | 2 | S22 S29 |
| R3 | category | Loop -> AI4C | 2 | S25 S68 |
| R4 | category | Loop -> Pareto | 2 | S56 S57 |
| R5 | decision level | Other -> Loop/Op | 10 | S41 S42 S43 S45 S46 S78 S85 S86 S106 S108 |
| R6 | decision level | Other -> Graph | 7 | S79 S80 S81 S82 S89 S91 S92 |
| R7 | decision level | Loop/Op -> Other | 2 | S74 S76 |
| R8 | mechanism | Analytical -> AutoSearch | 9 | S15 S18 S19 S30 S32 S64 S66 S90 S102 |
| R9 | mechanism | AutoSearch -> Learned | 3 | S46 S68 S80 |
| R10 | object_type | Measurement -> Accelerator | 3 | S35 S97 S98 |
| R11 | object_type | Compiler stack -> Model layer | 2 | S18 S93 |
| R12 | object_type | Compiler stack -> Accelerator | 2 | S37 S86 |

## Case-specific disagreements

| Record | Field | Reconciliation 1 | Reconciliation 2 |
|---|---|---|---|
| S01 | decision level | Other | Graph |
| S02 | object_type | Accelerator | Measurement |
| S118 | category | Modeling | Measurement |
| S118 | mechanism | Analytical | Other |
| S120 | category | Pareto | Power |
| S120 | decision level | Graph | Power |
| S21 | category | Loop | Modeling |
| S58 | category | Heterogeneous | Modeling |
| S58 | decision level | Placement | Loop/Op |
| S59 | mechanism | Learned | Other |
| S64 | category | Graph | Loop |
| S64 | decision level | Graph | Loop/Op |
| S77 | object_type | Accelerator | Compiler stack |
| S79 | mechanism | Other | Learned |
| S81 | mechanism | Other | Analytical |
| S84 | mechanism | AutoSearch | Analytical |
| S90 | category | TinyML | Pareto |
| S91 | category | TinyML | Sparse |


## Reconciliation scripts

```bash
python coding/kappa/apply_adjudication3.py
python coding/kappa/apply_adjudication3.py --write
python coding/kappa/sync_appendix_from_final.py --write
python matrix/count_matrix.py --baseline
```

The first command reports disagreements without applying new decisions.
Fields that could not be reconciled by the criteria were adjudicated by the
first author. The original coder sheets retain the historical labels.
