# ARM64 A100 scan

The archived A100 run uses the included `scan.slurm` and
`scan_entrypoint.sh` scripts. Its model matrix covers MobileNetV2,
ResNet-50 and ViT-B/16 with ONNX Runtime CUDA and PyTorch eager. The earlier
standalone TensorRT path is a historical setup proposal. The published
scan uses the two execution paths described above.

From the cluster login node, put this job directory under `~/job/` and
provide the CUDA, PyTorch and ORT environment from the
[recorded configuration](../data/environment-snapshots.md). Then submit:

```bash
cd ~
bash -n job/scan_entrypoint.sh
sbatch job/scan.slurm
squeue -u "$USER"
```

See the [scan guide](../SCAN_SUPPLEMENT.md) for the parameter matrix and
result files. For the actual A100 output, see
[`scan_out_20260908_012226_v2`](../data/scan_out_20260908_012226_v2).
