# x86-64 RTX 4090 scan

The reported x86-64 scans used an RTX 4090 with NVIDIA driver 580.105.08
and a 450 W power cap. The run CSV records cold-idle power for each
configuration. The reported execution paths are ORT CUDA, PyTorch eager
and torch.compile with Inductor.

Place this job directory under `~/job/`. Prepare an environment with
working CUDA support in PyTorch and ONNX Runtime GPU, then pass its Python
executable in `PYTHON`. See the [environment snapshots](../data/environment-snapshots.md)
for the archived software versions. Adapt the SLURM partition name to
your cluster.

```bash
cd ~
bash -n job/scan_x86_entrypoint.sh
REPS=2 DURATION_S=8 EXTRA_MODELS=0 PYTHON="$HOME/dlxvenv/bin/python" sbatch job/scan_x86.slurm
PYTHON="$HOME/dlxvenv/bin/python" sbatch job/scan_x86.slurm
```

The first submission is a smoke test. For the published settings use
eight 20 s windows and batches 1 and 16. The ORT CUDA path uses FP32 and
optimization levels 0, 1, 2 and 99. Both PyTorch paths use FP32 and FP16.
Compilation time is kept outside the measurement window.

The job produces per-window results, an aggregate CSV, a Markdown summary,
configuration logs and an environment snapshot. Use
[batch2_5models_results.csv](../batch2_5models_results.csv) for the combined
five-model results and the [data directory](../data) for the source scans.
Cross-platform results include differences in runtime versions and model
export. The paper compares energy per batch call using the gross convention.
