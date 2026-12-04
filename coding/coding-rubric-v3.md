# Coding rubric v3

This rubric replaces Section 4 of [v2](coding-rubric-v2.md) with object type
and adds two mechanism rules. The v2 coding order, `Other` rules,
decision-level definitions and category criteria continue to apply.

## 1. Object type

The former core, bridge and frontier field mixed the study object with its
importance to the review. The independent coders disagreed on 39 items and
κ was 0.463. In v3, code the object of the methodological contribution.

| Object type | Criterion | Examples |
| --- | --- | --- |
| Compiler stack | A general-purpose or production compiler, runtime or IR stack | TVM, TASO, DNNFusion, MLIR, ONNX Runtime |
| Accelerator | A dedicated accelerator, dataflow architecture, ISA or hardware design space | Timeloop, Accelergy, Eyeriss, ReGate, CoSA |
| Measurement | An energy measurement method, benchmark or reporting convention | MLPerf, RAPL, Chaytan, ACT |
| Model layer | A model architecture, compression method or deployment workload | MCUNet, SparseGPT, quantization work |

When a study spans two types, choose the object to which its contribution
belongs. A dedicated accelerator mapping method implemented in a
general-purpose compiler belongs to Accelerator. A general measurement
method evaluated on one workload belongs to Measurement. The former bridge
group corresponds primarily to the Accelerator and Measurement categories.
Historical CSVs preserve the original labels.

## 2. Mechanism precedence

**M1.** Code a contribution to search, scheduling or autotuning as
`AutoSearch` even if it contains an analytical or learned cost model. Use
`Analytical` or `Learned` when the cost model is itself an independent
contribution.

| Examples | Code | Contribution |
| --- | --- | --- |
| Ansor, MetaSchedule, AutoPhase, FlexTensor, Hidet | `AutoSearch` | Search framework |
| nn-Meter, NeuralPower, NeurstrucEnergy | `Learned` | Reusable learned cost model |
| Timeloop, ZigZag, Mind Mappings | `AutoSearch` | Search of the mapping space |

**M2.** Use `Other` for representation, abstraction or infrastructure with
neither a model nor search. Use `Analytical` when the study provides an
analytical estimate of cost, energy or performance, or a systematic decision rule.

| Examples | Code |
| --- | --- |
| TACO, Sparse Abstract Machine, MLIR sparse tensor support | `Other` |
| Accelergy, layer-wise energy estimation, LLMCarbon, AccelWattch | `Analytical` |

## 3. Scope of recoding

At this stage category and decision-level κ were 0.772 and 0.659. The two
independent sheets reopened only mechanism and object type, with 118 cells
per field in the working sheets. Leave the prefilled worked examples
unchanged. The [coding guide](README.md) identifies the archived inputs.

```bash
python coding/kappa/compute_kappa_v3.py
```

The script reports sample size, agreement and Cohen's κ for both fields.
The calibration target remained κ ≥ 0.6.
