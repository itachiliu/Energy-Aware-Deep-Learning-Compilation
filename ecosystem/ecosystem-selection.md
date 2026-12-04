# Production stacks included in Table 2

The cohort consists of 21 compilation or deployment entries with a paper or
official release by May 2026 and a production execution path documented
publicly. Evidence comes from papers, official documentation and public
source code. The manuscript reports documentation access dates separately from
the eligibility cutoff.

| # | System or component | Manuscript citation key | Evidence used |
| --- | --- | --- | --- |
| 1 | TVM | `chen_tvm_2018` | Public source and the TVM paper |
| 2 | Ansor (TVM) | `zheng_ansor_2020` | The Ansor paper and [legacy ProgramMeasurer source](https://apache.googlesource.com/tvm/+/fb43fc85774b4d1e65a8ce7451fb09d00e648c45/src/auto_scheduler/measure.cc), which uses execution time |
| 3 | TVM Unity / Relax | `tvm_unity` | Official documentation and repository |
| 4 | TorchInductor | `ansel_pytorch_2024` | The PyTorch 2 paper and official implementation |
| 5 | Triton | `triton` | Official repository |
| 6 | XLA | `openxla` | ProfileGuidedLatencyEstimator and the GPU Speed-of-Light cost model |
| 7 | IREE | `iree` | Official documentation and repository |
| 8 | TensorRT | `nvidia_tensorrt` | Official documentation and public peripheral components |
| 9 | TensorRT-LLM | `nvidia_trtllm` | Open-source repository with a dependency on the closed TensorRT runtime |
| 10 | OpenVINO | `intel_openvino` | Official documentation and repository |
| 11 | ONNX Runtime | `onnxruntime` | Official documentation and repository |
| 12 | LiteRT / NNAPI | `google_tflite` | Deprecated NNAPI runtime preference `ANEURALNETWORKS_PREFER_LOW_POWER` |
| 13 | Core ML | `apple_coreml` | Documentation for device-class selection through `MLComputeUnits` |
| 14 | ExecuTorch | `executorch` | Official documentation and repository |
| 15 | MNN | `mnn` | Official repository |
| 16 | NCNN | `ncnn` | Official repository |
| 17 | Paddle Lite | `paddlelite` | Official repository |
| 18 | MLC-LLM | `mlcllm` | Official repository for its Relax and TensorIR-based stack |
| 19 | Qualcomm AI Engine Direct | `qualcomm_qnn` | Vendor documentation for the runtime preference `htp_performance_mode` |
| 20 | MediaTek NeuroPilot | `mediatek_neuropilot` | Official vendor documentation |
| 21 | Huawei CANN | `huawei_cann` | Official vendor documentation |

## Other candidates and capabilities

| Candidate | Reason for separate treatment |
| --- | --- |
| vLLM and similar serving runtimes | Continuous batching and KV-cache scheduling take place during serving. |
| TensorRT-LLM serving optimizations | Serving-time capabilities are distinct from the compilation path evaluated in Table 2. |
| MileStone, DualScale and AutoPass | See the [baseline preprint log](../methodology/2026-preprint-tracking.md) for their version and window status. |
| TorchDynamo | The graph-capture front end uses TorchInductor for the backend decisions represented in the table. |

None of these 21 entries documents energy, power or energy-delay product as a
default compile-time objective. The six dedicated mapping and design-space
exploration tools form a separately selected comparison group.
