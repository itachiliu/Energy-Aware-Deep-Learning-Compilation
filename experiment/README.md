# Illustrative GPU measurement

This folder holds everything needed to reproduce and audit the small-scale
validation experiment of the paper.

**Design.** Hardware is fixed within each run. The variables are compilation
decisions (the ONNX Runtime graph optimisation level, and the precision and
execution mode of PyTorch), the batch size, and the model, chosen to span
different memory-access profiles. Every configuration is measured over eight
20 s steady-state windows under one protocol.

**Coverage.** The first measurement run was on an NVIDIA A100-PCIe 40GB with 3
models, ORT graph optimisation levels 0/1/2/99 at batch 1 and 16, plus eager
FP32/FP16, giving 36 runnable configurations. The second run used an RTX 4090 24 GB
and extended the same matrix to 5 models, adding `torch.compile` (Inductor), for
80 configurations.

**Hypotheses.** H1: FLOPs are not an adequate proxy for energy. H2: the
latency-optimal configuration is not necessarily the energy-optimal one. H3:
the energy difference across compilation stacks or decisions is partly explained
by precision, kernel selection and memory-access profile.

| Path | Contents |
|---|---|
| `ENV_AND_EXPERIMENT.md` | Environment, job layout and experiment log |
| `ENV_REQUIREMENTS.md` | Required packages and acceptance commands |
| `SCAN_SUPPLEMENT.md` | Supplement describing the configuration scan |
| `batch2_5models_results.csv` | Aggregated second-batch results, the complete configuration matrix quoted in the paper |
| `data/` | Per-scan result tables and summaries, `environment-snapshots.md`, and `raw-measurement-logs.zip` holding the 117 per-run measurement logs |
| `job/` | The measurement pipeline: the two SLURM entry points and the Python modules they call |
| `scripts/` | Plotting scripts for Figures 4–5 |
| `scan_latex_fragment.tex` | The table fragment used in the paper |

The job package keeps the code path that produced the reported numbers:
`scan.slurm` and `scan_x86.slurm` drive `scan_entrypoint.sh` and
`scan_x86_entrypoint.sh`, which call `export_scan_models.py` / `fetch_models.py`,
`run_scan_all.py`, the three `measure_*.py` modules, `power.py` and
`summarize_scan.py`. Environment probes, the Nsight Compute harness and the
earlier TensorRT-only path are not included because none of them contributed to
the reported results.

**Measurement conventions.** J/inf (gross) is average power divided by
throughput and includes static power; J/inf (net) additionally subtracts the
cold idle level. Power is whole-card GPU power through NVML / `nvidia-smi`,
which excludes host CPU and memory. DRAM byte counts are not collected
first-hand because unprivileged access to the performance counters was refused
on both platforms; the relevant mechanism attribution therefore rests on
literature evidence. The GPUs used their default frequency policy. Temperature and SM clocks were
monitored after warm-up.

**Energy per GMAC.** The five-model comparison in Supplement S3 uses the
RTX 4090 at batch size 1 with ORT CUDA FP32 and extended graph optimization.
Use 0.22 GMACs for MobileNetV3-Large. Its archived `flops_approx_g` field
records 0.44 GFLOPs using two operations per MAC. The other four entries in
that comparison already use the nominal MAC count.
