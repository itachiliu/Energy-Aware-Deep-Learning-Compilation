# Compilation decision-space scan

> Each model, backend, precision, batch size and optimization level has repeated measurements. The table reports mean ± standard deviation.
> Gross energy includes static power. Net energy subtracts idle power. Energy is per batch call.
> Static share is idle power divided by mean power.

| model | backend | prec | batch | opt | lat_ms | p95_ms | qps | P_w | idle_w | J/inf (gross) | J/inf (net) | EDP | static% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobilenetv3_large | ort-cuda | fp32 | b1 | 0 | 1.407 ± 0.006 | 1.535 | 710.4 | 94.17 | 59.32 | 0.132520 ± 0.000748 | 0.049049 | 0.000186486 | 63.0 |
| mobilenetv3_large | ort-cuda | fp32 | b1 | 1 | 1.376 ± 0.028 | 1.490 | 726.9 | 94.75 | 58.87 | 0.130330 ± 0.002008 | 0.049345 | 0.000179348 | 62.1 |
| mobilenetv3_large | ort-cuda | fp32 | b1 | 2 | 1.397 ± 0.018 | 1.506 | 715.8 | 94.69 | 58.51 | 0.132259 ± 0.001625 | 0.050537 | 0.000184767 | 61.8 |
| mobilenetv3_large | ort-cuda | fp32 | b1 | 99 | 1.375 ± 0.005 | 1.502 | 727.0 | 94.45 | 58.50 | 0.129865 ± 0.001228 | 0.049433 | 0.000178565 | 62.0 |
| mobilenetv3_large | ort-cuda | fp32 | b16 | 0 | 2.178 ± 0.002 | 2.300 | 459.0 | 217.50 | 57.11 | 0.473789 ± 0.005570 | 0.349388 | 0.001032080 | 26.2 |
| mobilenetv3_large | ort-cuda | fp32 | b16 | 1 | 2.171 ± 0.001 | 2.292 | 460.5 | 217.34 | 56.20 | 0.471876 ± 0.004889 | 0.349865 | 0.001024516 | 25.9 |
| mobilenetv3_large | ort-cuda | fp32 | b16 | 2 | 2.179 ± 0.002 | 2.300 | 458.8 | 216.51 | 57.04 | 0.471753 ± 0.005340 | 0.347471 | 0.001027921 | 26.3 |
| mobilenetv3_large | ort-cuda | fp32 | b16 | 99 | 2.179 ± 0.002 | 2.301 | 458.8 | 215.07 | 56.63 | 0.468604 ± 0.005364 | 0.345208 | 0.001021001 | 26.4 |
| mobilenetv3_large | torch-compile | fp16 | b1 | - | 3.139 ± 0.032 | 3.351 | 318.5 | 68.62 | 59.45 | 0.215403 ± 0.002171 | 0.028796 | 0.000676200 | 86.6 |
| mobilenetv3_large | torch-compile | fp16 | b16 | - | 3.346 ± 0.055 | 3.590 | 298.9 | 89.24 | 58.19 | 0.298543 ± 0.004353 | 0.103881 | 0.000998993 | 65.2 |
| mobilenetv3_large | torch-compile | fp32 | b1 | - | 3.170 ± 0.023 | 3.408 | 315.4 | 69.94 | 60.12 | 0.221704 ± 0.002218 | 0.031140 | 0.000702843 | 86.0 |
| mobilenetv3_large | torch-compile | fp32 | b16 | - | 3.190 ± 0.048 | 3.415 | 313.5 | 107.06 | 64.39 | 0.341520 ± 0.003147 | 0.136097 | 0.001089630 | 60.1 |
| mobilenetv3_large | torch-eager | fp16 | b1 | - | 5.780 ± 0.100 | 6.107 | 173.0 | 68.90 | 56.74 | 0.398256 ± 0.007044 | 0.070260 | 0.002302605 | 82.3 |
| mobilenetv3_large | torch-eager | fp16 | b16 | - | 5.748 ± 0.052 | 6.072 | 174.0 | 90.26 | 56.09 | 0.518812 ± 0.003371 | 0.196443 | 0.002982198 | 62.1 |
| mobilenetv3_large | torch-eager | fp32 | b1 | - | 5.038 ± 0.092 | 5.323 | 198.5 | 70.00 | 57.37 | 0.352657 ± 0.005443 | 0.063648 | 0.001777137 | 81.9 |
| mobilenetv3_large | torch-eager | fp32 | b16 | - | 5.048 ± 0.134 | 5.334 | 198.2 | 111.61 | 56.60 | 0.563323 ± 0.009673 | 0.277580 | 0.002845019 | 50.7 |
| resnet18 | ort-cuda | fp32 | b1 | 0 | 0.652 ± 0.003 | 0.677 | 1533.6 | 149.67 | 57.07 | 0.097515 ± 0.001038 | 0.060332 | 0.000063535 | 38.1 |
| resnet18 | ort-cuda | fp32 | b1 | 1 | 0.652 ± 0.021 | 0.684 | 1534.2 | 151.04 | 57.80 | 0.098407 ± 0.001388 | 0.060730 | 0.000064173 | 38.3 |
| resnet18 | ort-cuda | fp32 | b1 | 2 | 0.645 ± 0.011 | 0.678 | 1550.8 | 153.85 | 58.57 | 0.099144 ± 0.001228 | 0.061398 | 0.000063910 | 38.1 |
| resnet18 | ort-cuda | fp32 | b1 | 99 | 0.629 ± 0.002 | 0.657 | 1588.3 | 154.04 | 58.42 | 0.096902 ± 0.000552 | 0.060153 | 0.000060957 | 37.9 |
| resnet18 | ort-cuda | fp32 | b16 | 0 | 2.323 ± 0.002 | 2.439 | 430.3 | 221.67 | 57.12 | 0.514979 ± 0.004817 | 0.382281 | 0.001196375 | 25.8 |
| resnet18 | ort-cuda | fp32 | b16 | 1 | 2.325 ± 0.005 | 2.442 | 430.0 | 222.54 | 56.82 | 0.517437 ± 0.007329 | 0.385324 | 0.001203122 | 25.5 |
| resnet18 | ort-cuda | fp32 | b16 | 2 | 2.326 ± 0.002 | 2.436 | 429.7 | 222.78 | 56.41 | 0.518287 ± 0.005397 | 0.387062 | 0.001205788 | 25.3 |
| resnet18 | ort-cuda | fp32 | b16 | 99 | 2.344 ± 0.001 | 2.458 | 426.6 | 222.98 | 56.66 | 0.522602 ± 0.005878 | 0.389818 | 0.001224806 | 25.4 |
| resnet18 | torch-compile | fp16 | b1 | - | 1.284 ± 0.012 | 1.403 | 778.3 | 77.62 | 64.18 | 0.099696 ± 0.000833 | 0.017259 | 0.000128055 | 82.7 |
| resnet18 | torch-compile | fp16 | b16 | - | 1.292 ± 0.017 | 1.404 | 774.0 | 181.66 | 63.17 | 0.234614 ± 0.003774 | 0.153024 | 0.000303042 | 34.8 |
| resnet18 | torch-compile | fp32 | b1 | - | 1.501 ± 0.018 | 1.623 | 666.2 | 93.76 | 55.51 | 0.140710 ± 0.001488 | 0.057412 | 0.000211187 | 59.2 |
| resnet18 | torch-compile | fp32 | b16 | - | 1.609 ± 0.003 | 1.686 | 621.2 | 266.46 | 64.52 | 0.428796 ± 0.009156 | 0.324970 | 0.000690041 | 24.2 |
| resnet18 | torch-eager | fp16 | b1 | - | 2.418 ± 0.031 | 2.585 | 413.6 | 77.12 | 57.78 | 0.186466 ± 0.002014 | 0.046754 | 0.000450897 | 74.9 |
| resnet18 | torch-eager | fp16 | b16 | - | 2.439 ± 0.026 | 2.609 | 409.9 | 160.72 | 57.37 | 0.392054 ± 0.006613 | 0.252103 | 0.000956486 | 35.7 |
| resnet18 | torch-eager | fp32 | b1 | - | 1.967 ± 0.034 | 2.103 | 508.3 | 85.98 | 57.67 | 0.169148 ± 0.002281 | 0.055696 | 0.000332841 | 67.1 |
| resnet18 | torch-eager | fp32 | b16 | - | 2.001 ± 0.025 | 2.139 | 499.6 | 246.09 | 57.03 | 0.492414 ± 0.009292 | 0.378283 | 0.000985414 | 23.2 |

## Latency and energy optima across configurations by model and batch size

- mobilenetv3_large b1: Best latency: mobilenetv3_large | ORT-CUDA | fp32 | b1 | opt=all · Lowest energy: mobilenetv3_large | ORT-CUDA | fp32 | b1 | opt=all → same optimum in this group
- mobilenetv3_large b16: Best latency: mobilenetv3_large | ORT-CUDA | fp32 | b16 | opt=basic · Lowest energy: mobilenetv3_large | torch.compile | fp16 | b16 → different optima (H2)
- resnet18 b1: Best latency: resnet18 | ORT-CUDA | fp32 | b1 | opt=all · Lowest energy: resnet18 | ORT-CUDA | fp32 | b1 | opt=all → same optimum in this group
- resnet18 b16: Best latency: resnet18 | torch.compile | fp16 | b16 · Lowest energy: resnet18 | torch.compile | fp16 | b16 → same optimum in this group

## Energy range across ORT graph optimization levels by model and batch size

- mobilenetv3_large b1: ORT J/inf  across 4 graph optimization levels: 0.129865 to 0.132520 J  (2.0% relative range)
- mobilenetv3_large b16: ORT J/inf  across 4 graph optimization levels: 0.468604 to 0.473789 J  (1.1% relative range)
- resnet18 b1: ORT J/inf  across 4 graph optimization levels: 0.096902 to 0.099144 J  (2.3% relative range)
- resnet18 b16: ORT J/inf  across 4 graph optimization levels: 0.514979 to 0.522602 J  (1.5% relative range)

> DRAM counters were unavailable. Comparisons use relative changes in latency, energy per batch call and EDP.
