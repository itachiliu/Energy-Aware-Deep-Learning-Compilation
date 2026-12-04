# Measurement environments

The first run used an ARM64 host and an A100-PCIe 40 GB GPU. The second used
an x86-64 host and an RTX 4090 24 GB GPU. See the [environment snapshots](data/environment-snapshots.md)
for the archived software and driver details, and the
[experiment guide](README.md) for the final configuration counts.

The A100 run used ONNX Runtime CUDA and PyTorch eager. The RTX 4090 run also
tested torch.compile with Inductor. The x86-64 run used the native
torchvision ViT-B/16 export. The A100 run used the equivalent
decomposed-attention export. The driver, runtime version and export
differences are part of the platform comparison.

The setup planning originally considered TensorRT, INT8 and single-token
language-model decoding. They were outside the final scan. DRAM counters
were also unavailable on the measured platforms. The final protocol
compares the successfully measured configurations at batch sizes 1 and 16,
using eight 20 s windows per configuration, whole-card GPU power and
latency that includes host overhead.

- [Environment and acceptance checks](ENV_REQUIREMENTS.md)
- [ARM64 measurement job](job/README_job.md)
- [x86-64 measurement job](job/README_x86.md)
- [Configuration matrix and outputs](SCAN_SUPPLEMENT.md)

For details of the original setup proposals, see the archived repository
history for this file.
