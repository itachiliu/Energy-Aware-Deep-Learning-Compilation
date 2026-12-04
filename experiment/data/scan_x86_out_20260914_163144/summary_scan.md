# Compilation decision-space scan

> Each model, backend, precision, batch size and optimization level has repeated measurements. The table reports mean ± standard deviation.
> Gross energy includes static power. Net energy subtracts idle power. Energy is per batch call.
> Static share is idle power divided by mean power.

| model | backend | prec | batch | opt | lat_ms | p95_ms | qps | P_w | idle_w | J/inf (gross) | J/inf (net) | EDP | static% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobilenetv2 | ort-cuda | fp32 | b1 | 0 | 1.002 ± 0.002 | 1.038 | 997.0 | 100.44 | 54.98 | 0.100695 ± 0.001622 | 0.045584 | 0.000100947 | 54.8 |
| mobilenetv2 | ort-cuda | fp32 | b1 | 1 | 0.973 ± 0.003 | 1.024 | 1026.9 | 104.33 | 62.56 | 0.101541 ± 0.001058 | 0.040654 | 0.000098825 | 60.0 |
| mobilenetv2 | ort-cuda | fp32 | b1 | 2 | 0.991 ± 0.003 | 1.043 | 1009.0 | 103.84 | 62.74 | 0.102862 ± 0.001442 | 0.040712 | 0.000101895 | 60.4 |
| mobilenetv2 | ort-cuda | fp32 | b1 | 99 | 0.977 ± 0.003 | 1.010 | 1023.2 | 103.47 | 62.10 | 0.101068 ± 0.001151 | 0.040407 | 0.000098721 | 60.0 |
| mobilenetv2 | ort-cuda | fp32 | b16 | 0 | 2.489 ± 0.003 | 2.542 | 401.7 | 270.30 | 57.69 | 0.672774 ± 0.013282 | 0.529188 | 0.001674505 | 21.4 |
| mobilenetv2 | ort-cuda | fp32 | b16 | 1 | 2.486 ± 0.002 | 2.546 | 402.1 | 271.48 | 58.29 | 0.674946 ± 0.011896 | 0.530027 | 0.001678036 | 21.4 |
| mobilenetv2 | ort-cuda | fp32 | b16 | 2 | 2.487 ± 0.001 | 2.549 | 402.0 | 271.79 | 58.25 | 0.675882 ± 0.012429 | 0.531027 | 0.001680749 | 21.4 |
| mobilenetv2 | ort-cuda | fp32 | b16 | 99 | 2.485 ± 0.002 | 2.545 | 402.3 | 269.43 | 58.12 | 0.669551 ± 0.009575 | 0.525120 | 0.001663871 | 21.6 |
| mobilenetv2 | torch-compile | fp16 | b1 | - | 2.522 ± 0.009 | 2.698 | 396.5 | 70.40 | 58.07 | 0.177539 ± 0.000567 | 0.031090 | 0.000447720 | 82.5 |
| mobilenetv2 | torch-compile | fp16 | b16 | - | 2.481 ± 0.008 | 2.653 | 403.0 | 106.44 | 56.80 | 0.264084 ± 0.003247 | 0.123176 | 0.000655183 | 53.4 |
| mobilenetv2 | torch-compile | fp32 | b1 | - | 2.516 ± 0.009 | 2.688 | 397.4 | 69.51 | 55.81 | 0.174895 ± 0.002028 | 0.034459 | 0.000440077 | 80.3 |
| mobilenetv2 | torch-compile | fp32 | b16 | - | 2.497 ± 0.007 | 2.656 | 400.4 | 178.70 | 56.90 | 0.446236 ± 0.005902 | 0.304142 | 0.001114334 | 31.8 |
| mobilenetv2 | torch-eager | fp16 | b1 | - | 5.039 ± 0.026 | 5.296 | 198.4 | 70.71 | 59.60 | 0.356310 ± 0.002963 | 0.056015 | 0.001795421 | 84.3 |
| mobilenetv2 | torch-eager | fp16 | b16 | - | 5.019 ± 0.020 | 5.296 | 199.2 | 101.92 | 57.24 | 0.511601 ± 0.004466 | 0.224303 | 0.002567995 | 56.2 |
| mobilenetv2 | torch-eager | fp32 | b1 | - | 4.132 ± 0.010 | 4.359 | 242.0 | 69.69 | 55.78 | 0.287968 ± 0.002873 | 0.057502 | 0.001189888 | 80.0 |
| mobilenetv2 | torch-eager | fp32 | b16 | - | 4.047 ± 0.009 | 4.266 | 247.1 | 173.34 | 56.96 | 0.701509 ± 0.008112 | 0.470978 | 0.002839088 | 32.9 |
| resnet50 | ort-cuda | fp32 | b1 | 0 | 1.379 ± 0.003 | 1.448 | 724.8 | 166.14 | 61.70 | 0.229137 ± 0.001285 | 0.144038 | 0.000316029 | 37.1 |
| resnet50 | ort-cuda | fp32 | b1 | 1 | 1.351 ± 0.005 | 1.430 | 739.6 | 168.89 | 63.78 | 0.228261 ± 0.002209 | 0.142059 | 0.000308499 | 37.8 |
| resnet50 | ort-cuda | fp32 | b1 | 2 | 1.351 ± 0.006 | 1.406 | 739.8 | 168.48 | 63.04 | 0.227630 ± 0.002063 | 0.142454 | 0.000307557 | 37.4 |
| resnet50 | ort-cuda | fp32 | b1 | 99 | 1.352 ± 0.005 | 1.411 | 739.5 | 168.42 | 63.43 | 0.227651 ± 0.001586 | 0.141918 | 0.000307708 | 37.6 |
| resnet50 | ort-cuda | fp32 | b16 | 0 | 5.310 ± 0.004 | 5.439 | 188.3 | 314.02 | 59.23 | 1.667490 ± 0.022196 | 1.352945 | 0.008854610 | 18.9 |
| resnet50 | ort-cuda | fp32 | b16 | 1 | 5.324 ± 0.004 | 5.455 | 187.8 | 315.40 | 59.32 | 1.679094 ± 0.023892 | 1.363298 | 0.008938907 | 18.8 |
| resnet50 | ort-cuda | fp32 | b16 | 2 | 5.315 ± 0.004 | 5.438 | 188.1 | 314.70 | 60.01 | 1.672660 ± 0.021382 | 1.353700 | 0.008890447 | 19.1 |
| resnet50 | ort-cuda | fp32 | b16 | 99 | 5.322 ± 0.002 | 5.449 | 187.9 | 311.83 | 59.51 | 1.659557 ± 0.026102 | 1.342870 | 0.008832187 | 19.1 |
| resnet50 | torch-compile | fp16 | b1 | - | 2.785 ± 0.012 | 2.963 | 359.0 | 78.70 | 59.39 | 0.219151 ± 0.001560 | 0.053759 | 0.000610275 | 75.5 |
| resnet50 | torch-compile | fp16 | b16 | - | 2.692 ± 0.010 | 2.901 | 371.4 | 213.52 | 57.06 | 0.574855 ± 0.011429 | 0.421226 | 0.001547667 | 26.7 |
| resnet50 | torch-compile | fp32 | b1 | - | 3.179 ± 0.012 | 3.394 | 314.5 | 93.40 | 57.41 | 0.296913 ± 0.001581 | 0.114414 | 0.000943910 | 61.5 |
| resnet50 | torch-compile | fp32 | b16 | - | 4.031 ± 0.007 | 4.141 | 248.0 | 289.20 | 60.05 | 1.165892 ± 0.030158 | 0.923819 | 0.004700197 | 20.8 |
| resnet50 | torch-eager | fp16 | b1 | - | 5.704 ± 0.018 | 5.999 | 175.3 | 77.36 | 61.52 | 0.441277 ± 0.007893 | 0.090364 | 0.002517244 | 79.5 |
| resnet50 | torch-eager | fp16 | b16 | - | 5.599 ± 0.026 | 5.901 | 178.6 | 179.23 | 57.77 | 1.003559 ± 0.012035 | 0.680070 | 0.005619258 | 32.2 |
| resnet50 | torch-eager | fp32 | b1 | - | 4.819 ± 0.018 | 5.067 | 207.5 | 86.37 | 58.65 | 0.416181 ± 0.001801 | 0.133591 | 0.002005392 | 67.9 |
| resnet50 | torch-eager | fp32 | b16 | - | 5.050 ± 0.012 | 5.147 | 198.0 | 300.48 | 57.88 | 1.517310 ± 0.028328 | 1.225059 | 0.007661764 | 19.2 |
| vit_b_16 | ort-cuda | fp32 | b1 | 0 | 4.323 ± 0.008 | 4.546 | 231.3 | 165.76 | 62.15 | 0.716581 ± 0.004443 | 0.447927 | 0.003097713 | 37.5 |
| vit_b_16 | ort-cuda | fp32 | b1 | 1 | 2.943 ± 0.009 | 3.093 | 339.8 | 210.42 | 64.16 | 0.619166 ± 0.004561 | 0.430373 | 0.001821916 | 30.5 |
| vit_b_16 | ort-cuda | fp32 | b1 | 2 | 2.684 ± 0.003 | 2.823 | 372.4 | 214.39 | 65.30 | 0.575484 ± 0.003633 | 0.400188 | 0.001544763 | 30.5 |
| vit_b_16 | ort-cuda | fp32 | b1 | 99 | 2.688 ± 0.008 | 2.841 | 372.0 | 213.52 | 63.14 | 0.573841 ± 0.002517 | 0.404160 | 0.001542222 | 29.6 |
| vit_b_16 | ort-cuda | fp32 | b16 | 0 | 19.083 ± 0.019 | 19.382 | 52.4 | 350.26 | 59.55 | 6.684114 ± 0.072439 | 5.547709 | 0.127554484 | 17.0 |
| vit_b_16 | ort-cuda | fp32 | b16 | 1 | 18.239 ± 0.016 | 18.451 | 54.8 | 362.78 | 60.19 | 6.616812 ± 0.063850 | 5.518977 | 0.120684267 | 16.6 |
| vit_b_16 | ort-cuda | fp32 | b16 | 2 | 14.787 ± 0.013 | 14.982 | 67.6 | 387.46 | 60.37 | 5.729295 ± 0.046150 | 4.836575 | 0.084717527 | 15.6 |
| vit_b_16 | ort-cuda | fp32 | b16 | 99 | 14.786 ± 0.022 | 14.986 | 67.6 | 388.01 | 61.01 | 5.737090 ± 0.076297 | 4.834996 | 0.084829205 | 15.7 |
| vit_b_16 | torch-compile | fp16 | b1 | - | 3.811 ± 0.011 | 4.039 | 262.3 | 112.71 | 59.05 | 0.429571 ± 0.002002 | 0.204524 | 0.001637251 | 52.4 |
| vit_b_16 | torch-compile | fp16 | b16 | - | 6.723 ± 0.069 | 6.888 | 148.7 | 416.69 | 64.34 | 2.801055 ± 0.036728 | 2.368455 | 0.018831021 | 15.4 |
| vit_b_16 | torch-compile | fp32 | b1 | - | 3.703 ± 0.013 | 3.918 | 270.0 | 286.02 | 58.91 | 1.059262 ± 0.022717 | 0.841112 | 0.003923022 | 20.6 |
| vit_b_16 | torch-compile | fp32 | b16 | - | 20.755 ± 0.208 | 21.225 | 48.2 | 402.67 | 60.77 | 8.356529 ± 0.088636 | 7.095263 | 0.173436822 | 15.1 |
| vit_b_16 | torch-eager | fp16 | b1 | - | 4.322 ± 0.021 | 4.576 | 231.4 | 110.50 | 60.47 | 0.477550 ± 0.002939 | 0.216199 | 0.002063902 | 54.7 |
| vit_b_16 | torch-eager | fp16 | b16 | - | 5.701 ± 0.061 | 5.800 | 175.4 | 411.91 | 58.27 | 2.347926 ± 0.031745 | 2.015706 | 0.013384880 | 14.2 |
| vit_b_16 | torch-eager | fp32 | b1 | - | 4.176 ± 0.010 | 4.408 | 239.4 | 254.66 | 59.27 | 1.063373 ± 0.014999 | 0.815875 | 0.004440305 | 23.3 |
| vit_b_16 | torch-eager | fp32 | b16 | - | 19.136 ± 0.136 | 19.380 | 52.3 | 394.90 | 60.62 | 7.555846 ± 0.101994 | 6.395826 | 0.144577475 | 15.4 |

## Latency and energy optima across configurations by model and batch size

- mobilenetv2 b1: Best latency: mobilenetv2 | ORT-CUDA | fp32 | b1 | opt=basic · Lowest energy: mobilenetv2 | ORT-CUDA | fp32 | b1 | opt=disable → different optima (H2)
- mobilenetv2 b16: Best latency: mobilenetv2 | torch.compile | fp16 | b16 · Lowest energy: mobilenetv2 | torch.compile | fp16 | b16 → same optimum in this group
- resnet50 b1: Best latency: resnet50 | ORT-CUDA | fp32 | b1 | opt=extended · Lowest energy: resnet50 | torch.compile | fp16 | b1 → different optima (H2)
- resnet50 b16: Best latency: resnet50 | torch.compile | fp16 | b16 · Lowest energy: resnet50 | torch.compile | fp16 | b16 → same optimum in this group
- vit_b_16 b1: Best latency: vit_b_16 | ORT-CUDA | fp32 | b1 | opt=extended · Lowest energy: vit_b_16 | torch.compile | fp16 | b1 → different optima (H2)
- vit_b_16 b16: Best latency: vit_b_16 | torch-eager | fp16 | b16 · Lowest energy: vit_b_16 | torch-eager | fp16 | b16 → same optimum in this group

## Energy range across ORT graph optimization levels by model and batch size

- mobilenetv2 b1: ORT J/inf  across 4 graph optimization levels: 0.100695 to 0.102862 J  (2.2% relative range)
- mobilenetv2 b16: ORT J/inf  across 4 graph optimization levels: 0.669551 to 0.675882 J  (0.9% relative range)
- resnet50 b1: ORT J/inf  across 4 graph optimization levels: 0.227630 to 0.229137 J  (0.7% relative range)
- resnet50 b16: ORT J/inf  across 4 graph optimization levels: 1.659557 to 1.679094 J  (1.2% relative range)
- vit_b_16 b1: ORT J/inf  across 4 graph optimization levels: 0.573841 to 0.716581 J  (24.9% relative range)
- vit_b_16 b16: ORT J/inf  across 4 graph optimization levels: 5.729295 to 6.684114 J  (16.7% relative range)

> DRAM counters were unavailable. Comparisons use relative changes in latency, energy per batch call and EDP.
