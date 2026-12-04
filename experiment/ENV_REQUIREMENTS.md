# Environment and acceptance checks

For a reproduction of the GPU scan, use an NVIDIA GPU with readable
whole-card power and sufficient memory for the specified models and batch
sizes. The archived runs used a 40 GB A100-PCIe and a 24 GB RTX 4090.
Install a working CUDA build of PyTorch with torchvision, ONNX and
onnxscript, ONNX Runtime GPU, pynvml, pandas and NumPy. Pin the versions
for the platform you are reproducing using the
[environment snapshots](data/environment-snapshots.md).

Check the execution environment before submitting the scan:

```bash
uname -m
nvidia-smi --query-gpu=name,driver_version,memory.total,power.draw --format=csv
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
python -c "import onnxruntime as ort; print(ort.get_available_providers())"
python -c "import onnx, onnxscript, pynvml, pandas, numpy"
```

The power reading must be numeric, CUDA must be available to PyTorch, and
the ORT provider list must include CUDAExecutionProvider. Verify that the
ViT-B/16 export works before measuring, and record the export path with
the driver and runtime versions.

The original setup proposal included TensorRT 8.6 or later and Nsight
Compute counter access as optional extensions. Neither TensorRT outputs
nor DRAM counters contribute to the manuscript comparison. Profiling
permission, when available for an extension experiment, should be checked
on a representative CUDA inference rather than on a host-only command.
