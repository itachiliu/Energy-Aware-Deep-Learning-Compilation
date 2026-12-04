# Coding rubric v2

This rubric was used for independent assessment after v1 assigned `Other`
whenever a category did not suggest a default code for each axis. Under v1,
mechanism agreement was 43.8% (κ = 0.29).

## 0. Coding order

1. Identify the mechanism used to choose precision, a schedule, a placement,
   a power state or a code transformation.
2. Code the object of that decision as a computation graph, a loop or
   operator, placement, or a power state. Decision level and mechanism are
   independent fields.
3. Assign one of the ten categories based on the contribution. Resolve
   category conflicts using Section 3.
4. For historical v2 records, use Section 4 to code the role in the survey.
   The [v3 rubric](coding-rubric-v3.md) replaces this field with object type.

## 1. When to use Other

`Other` means inapplicable. For the mechanism field, it covers studies that
neither introduce nor apply one of the four mechanisms, including benchmarks,
measurement protocols, manually implemented library kernels, representation
and lowering infrastructure, and hardware modeling with no compiler decision.
For the level field, it covers topics outside the four compiler decision
objects, including measurement methods, data sets, end-to-end simulation
infrastructure, architectural modeling and carbon accounting.

| Mechanism used | Code |
| --- | --- |
| Bayesian or evolutionary search, MILP, design-space exploration or schedule search | `AutoSearch` |
| Reinforcement learning or neural networks for placement, vectorization or precision | `Learned` |
| An analytical model used to predict energy or latency and to select a configuration | `Analytical` |
| An LLM or an agent that generates code, rewrites it or selects passes | `Agentic` |

## 2. Definitions

| Decision level | Definition |
| --- | --- |
| `Graph` | A choice at computation graph level, including fusion, graph rewriting, graph-level rematerialization or precision assignment. The choice itself must operate on the graph. |
| `Loop/Op` | Tiling, scheduling, kernel generation or loop vectorization for a loop nest or operator. A library call by itself does not imply a loop-level optimization decision. |
| `Placement` | Assignment of an operator, subgraph or model to a device or partition. Portability across backends alone does not supply a placement decision. |
| `Power` | Selection of frequency, voltage, a power cap or a power-gating state. Measuring power alone does not constitute a state decision. |
| `Other` | None of the four decision objects applies. |

| Mechanism | Definition |
| --- | --- |
| `Analytical` | An analytical or white-box cost model or a systematic rule-based decision |
| `Learned` | A learned cost model, reinforcement-learning policy or neural predictor |
| `AutoSearch` | Search such as ILP, Bayesian optimization, evolutionary search or autotuning |
| `Agentic` | Compiler decisions driven by an LLM or agent |
| `Other` | None of the four mechanisms applies |

## 3. Category conflicts

| Conflict | Decision criterion |
| --- | --- |
| Modeling / Pareto | Use Modeling when the cost model is the contribution, and Pareto when the work contributes a multi-objective trade-off or frontier search. |
| Pareto / Measurement | Use Pareto for trade-off and frontier methods, and Measurement for a measurement method, benchmark or reporting convention. |
| Pareto / Power | Use Pareto for a multi-objective method, and Power when the focus is DVFS or power-cap orchestration. |
| Modeling / Measurement | Use Modeling for a new model or estimator, and Measurement for a measurement method or a comparison of such methods. |
| Modeling / Loop | Use Modeling for a reusable cost model, and Loop for a specific scheduling or code generation system. |
| Graph / Pareto | Use Graph for graph transformations or rewrite search, and Pareto for multi-objective trade-offs. |
| Modeling / AI4C | Use Modeling for a cost model, and AI4C for learning- or LLM-driven compiler decision methods. |
| Modeling / Sparse | Use Modeling for an energy or performance model, and Sparse for compiler support for sparsity. |

## 4. Historical scope labels

| English label | Criterion |
| --- | --- |
| Core | Main methodological evidence for a section, concerning a general-purpose or production compiler stack or its direct support |
| Bridge | Relevant methodological evidence from dedicated accelerator mapping/DSE, architectural modeling or measurement infrastructure, or work partly within scope |
| Frontier | Trend or outside-window evidence without a role in the chapter's methodological argument |

The scope label reflects the role in the article, independent of publication
date. Framework documentation used to establish the ecosystem is outside the
statistical sample. The raw coding sheets retain the original labels.

## 5. Calibration

Review each disputed field in the calibration sheet, record the agreed value
and rationale, and add recurrent decision rules to the rubric. Recode the
corpus and rerun the agreement computation. The calibration target was κ ≥ 0.6
for each field. See the [coding guide](README.md) for the archived sheets and
scripts.

## 6. Relationship to v1

Independent rechecking did not reproduce the v1 values of 0.87 for category
and 0.79 for scope. The recheck found 0.706 and 0.258, respectively. From v2,
the reported agreement values are tied to the documented independent coding
round and the applicable rubric.
