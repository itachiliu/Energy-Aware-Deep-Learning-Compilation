# Compilation decision-space scan

The scan shares the whole-card power sampling and measurement protocol in
`job/power.py`. The default configuration matrix includes MobileNetV2,
ResNet-50 and ViT-B/16. ORT CUDA EP uses FP32 with graph optimization levels
0, 1, 2 and 99 at batch sizes 1 and 16. PyTorch eager uses FP32 and FP16 at
both batch sizes. This gives 24 ORT configurations and 12 eager
configurations. Each configuration has eight 20 s steady-state windows.

`EXTRA_MODELS=1` adds ResNet-18 and MobileNetV3-Large. The original
three-model scan took approximately 2 hours, with 3–3.5 hours budgeted for
the extended scan. See the [experiment documentation](README.md) for the
two archived measurement runs and their exact execution paths.

```bash
cd ~
bash -n job/scan_entrypoint.sh
sbatch job/scan.slurm
squeue -u "$USER"
REPS=8 BATCHES=1,16 GRAPH_OPTS=0,1,2,99 EXTRA_MODELS=0 sbatch job/scan.slurm
```

| Output | Contents |
| --- | --- |
| `results_scan.csv` | One row per model, backend, precision, batch, optimization level and repetition |
| `results_scan_agg.csv` | Aggregated configurations |
| `summary_scan.md` | Ranked configurations, latency–energy divergences and ORT optimization ranges |
| `logs/` | Configuration logs and failure log |
| `env/snapshot.txt` | Software and GPU environment |

Energy and EDP are per batch call. To report energy per input, divide by
batch size. Net energy subtracts the cold idle measurement. The static share
is idle power divided by average measured power. Both published runs lack
DRAM counter data due to restricted performance-counter access.
