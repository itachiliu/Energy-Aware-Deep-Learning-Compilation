# Energy-Aware Deep Learning Compilation

Reproducibility materials for *A Survey of Energy-Aware Deep Learning Compilation:
From Cost Models to Production Compiler Stacks* (Xincheng He et al.). The survey
covers publications through **30 November 2026**.

## Included papers (131)

[Download CSV](coding/literature-links.csv) · [Coding and screening](#coding-and-screening) · [Evidence and measurement](#evidence-and-measurement)

| ID | Paper | Venue and year | Open version |
| --- | --- | --- | --- |
| S01 | [A method to estimate the energy consumption of deep neural networks](<https://doi.org/10.1109/acssc.2017.8335698>) | Asilomar 2017 |  |
| S02 | [Google Neural Network Models for Edge Devices: Analyzing and Mitigating Machine Learning Inference Bottlenecks](<https://doi.org/10.1109/pact52795.2021.00019>) | PACT 2021 |  |
| S03 | [Accelergy: An architecture-level energy estimation methodology for accelerator designs](<https://ieeexplore.ieee.org/abstract/document/8942149/>) | ICCAD 2019 |  |
| S04 | [Timeloop: A systematic approach to DNN accelerator evaluation](<https://ieeexplore.ieee.org/abstract/document/8695666/>) | ISPASS 2019 |  |
| S05 | [Sparseloop: An analytical approach to sparse tensor accelerator modeling](<https://ieeexplore.ieee.org/abstract/document/9923807/>) | MICRO 2022 |  |
| S06 | [Learning to optimize tensor programs](<https://proceedings.neurips.cc/paper_files/paper/2018/hash/8b5700012be65c9da25f49408d959ca0-Abstract.html>) | NeurIPS 2018 |  |
| S07 | [Ansor: Generating High-Performance tensor programs for deep learning](<https://www.usenix.org/conference/osdi20/presentation/zheng>) | OSDI 2020 |  |
| S08 | [nn-Meter: Towards Accurate Latency Prediction of Deep-Learning Model Inference on Diverse Edge Devices](<https://doi.org/10.1145/3458864.3467882>) | MobiSys 2021 |  |
| S09 | [Compiler-aware AI hardware design for edge devices](<https://doi.org/10.1145/3721888.3722095>) | EdgeSys 2025 | [Open version](<https://tobias-lib.uni-tuebingen.de/xmlui/handle/10900/169583>) |
| S11 | [How to Keep Pushing ML Accelerator Performance? Know Your Rooflines!](<https://doi.org/10.1109/jssc.2025.3553765>) | IEEE JSSC 2025 |  |
| S12 | [WELDER: Scheduling Deep Learning Memory Access via Tile-graph](<https://www.usenix.org/conference/osdi23/presentation/shi>) | OSDI 2023 |  |
| S13 | [TASO: optimizing deep learning computation with automatic generation of graph substitutions](<https://doi.org/10.1145/3341301.3359630>) | SOSP 2019 |  |
| S14 | [Rammer: Enabling holistic deep learning compiler optimizations with rTasks](<https://www.usenix.org/conference/osdi20/presentation/ma>) | OSDI 2020 |  |
| S15 | [AStitch: enabling a new multi-dimensional optimization space for memory-intensive ML training and inference on modern SIMT architectures](<https://doi.org/10.1145/3503222.3507723>) | ASPLOS 2022 |  |
| S16 | [Apollo: Automatic partition-based operator fusion through layer by layer optimization](<https://proceedings.mlsys.org/paper_files/paper/2022/hash/e175e8a86d28d935be4f43719651f86d-Abstract.html>) | MLSys 2022 |  |
| S17 | [HAQ: Hardware-Aware Automated Quantization with Mixed Precision](<https://doi.org/10.1109/cvpr.2019.00881>) | CVPR 2019 |  |
| S18 | [QuantuneV2: Compiler-Based Local Metric-Driven Mixed Precision Quantization for Practical Embedded AI Applications](<https://doi.org/10.1016/j.future.2025.107718>) | FGCS 2025 |  |
| S19 | [TeMCO: Tensor Memory Compiler Optimization across Tensor Decompositions in Deep Learning Inference](<https://doi.org/10.1145/3673038.3673048>) | ICPP 2024 |  |
| S20 | [Understanding Reuse, Performance, and Hardware Cost of DNN Dataflow: A Data-Centric Approach](<https://doi.org/10.1145/3352460.3358252>) | MICRO 2019 |  |
| S21 | [Interstellar: Using Halide's Scheduling Language to Analyze DNN Accelerators](<https://doi.org/10.1145/3373376.3378514>) | ASPLOS 2020 |  |
| S22 | [Heterogeneous Dataflow Accelerators for Multi-DNN Workloads](<https://doi.org/10.1109/hpca51647.2021.00016>) | HPCA 2021 |  |
| S23 | [ROLLER: Fast and efficient tensor compilation for deep learning](<https://www.usenix.org/conference/osdi22/presentation/zhu>) | OSDI 2022 |  |
| S24 | [Hidet: Task-Mapping Programming Paradigm for Deep Learning Tensor Programs](<https://doi.org/10.1145/3575693.3575702>) | ASPLOS 2023 |  |
| S25 | [Learning to optimize halide with tree search and random programs](<https://doi.org/10.1145/3306346.3322967>) | SIGGRAPH 2019 |  |
| S26 | [Tiramisu: A polyhedral compiler for expressing fast and portable code](<https://ieeexplore.ieee.org/abstract/document/8661197/>) | CGO 2019 |  |
| S27 | [The Next 700 Accelerated Layers: From Mathematical Expressions of Network Computation Graphs to Accelerated GPU Kernels, Automatically](<https://doi.org/10.1145/3355606>) | ACM TACO 2019 |  |
| S28 | [Compute-efficient modelling of multi-NPU inference on edge MPSoCs for energy-aware online workload allocation](<https://doi.org/10.1145/3799238>) | ACM TACO 2026 |  |
| S29 | [Precision-Aware Latency and Energy Balancing on Multi-Accelerator Platforms for DNN Inference](<https://doi.org/10.1109/ISLPED58423.2023.10244311>) | ISLPED 2023 | [Open version](<https://arxiv.org/abs/2306.05060>) |
| S30 | [Band: Coordinated Multi-DNN Inference on Heterogeneous Mobile Processors](<https://doi.org/10.1145/3498361.3538948>) | MobiSys 2022 |  |
| S31 | [Optimizing Multi-DNN Inference on Mobile Devices through Heterogeneous Processor Co-Execution](<https://doi.org/10.1109/TMC.2025.3647031>) | TMC 2025 | [Open version](<https://arxiv.org/abs/2503.21109>) |
| S32 | [NEST-C: A Deep Learning Compiler Framework for Heterogeneous Computing Systems with Artificial Intelligence Accelerators](<https://doi.org/10.4218/etrij.2024-0139>) | ETRI J. 2024 |  |
| S33 | [Device Placement Optimization with Reinforcement Learning](<https://proceedings.mlr.press/v70/mirhoseini17a.html>) | ICML 2017 | [Open version](<https://arxiv.org/abs/1706.04972>) |
| S34 | [Placeto: Learning Generalizable Device Placement Algorithms for Distributed Machine Learning](<https://proceedings.neurips.cc/paper_files/paper/2019/hash/71560ce98c8250ce57a6a970c9991a5f-Abstract.html>) | NeurIPS 2019 | [Open version](<https://arxiv.org/abs/1906.08879>) |
| S35 | [DVFS-Aware DNN Inference on GPUs: Latency Modeling and Performance Analysis](<https://doi.org/10.1109/icc52391.2025.11161883>) | ICC 2025 |  |
| S36 | [DVFO: Learning-Based DVFS for Energy-Efficient Edge-Cloud Collaborative Inference](<https://doi.org/10.1109/tmc.2024.3357218>) | TMC 2024 |  |
| S37 | [PowerLens: An Adaptive DVFS Framework for Optimizing Energy Efficiency in Deep Neural Networks](<https://doi.org/10.1145/3649329.3655956>) | DAC 2024 |  |
| S38 | [PowerFlow-DNN: compiler-directed fine-grained power orchestration for end-to-end edge AI inference](<https://doi.org/10.1145/3816440.3818667>) | ISLPED 2026 |  |
| S39 | [ReGate: Enabling Power Gating in Neural Processing Units](<https://doi.org/10.1145/3725843.3756038>) | MICRO 2025 |  |
| S40 | [Energy-Aware Tile Size Selection for Affine Programs on GPUs](<https://doi.org/10.1109/cgo57630.2024.10444795>) | CGO 2024 |  |
| S41 | [AutoPhase: Juggling HLS Phase Orderings in Random Forests with Deep Reinforcement Learning](<https://proceedings.mlsys.org/paper_files/paper/2020/hash/5b47430e24a5a1f9fe21f0e8eb814131-Abstract.html>) | MLSys 2020 |  |
| S42 | [LLM Compiler: Foundation language models for compiler optimization](<https://doi.org/10.1145/3708493.3712691>) | CC 2025 |  |
| S43 | [Compiler-R1: Towards Agentic Compiler Auto-tuning with Reinforcement Learning](<https://proceedings.neurips.cc/paper_files/paper/2025/hash/7fc0aac0d700873ac520af9b05e3f2b6-Abstract-Conference.html>) | NeurIPS 2025 | [Open version](<https://arxiv.org/abs/2506.15701>) |
| S44 | [PolyMorphous: An MLIR-Based Polyhedral Compiler with Loop Transformation Primitives](<https://doi.org/10.1109/IPDPS64566.2025.00041>) | IPDPS 2025 |  |
| S45 | [An Exploration of Prompting LLMs to Generate Energy-efficient Code](<https://ieeexplore.ieee.org/abstract/document/11039299>) | GREENS (ICSE workshop) 2025 | [Open version](<https://pure.uva.nl/ws/files/356928847/An_exploration_of_prompting_LLMs_to_generate_energy-efficient_code.pdf>) |
| S46 | [MLComp: a methodology for machine learning-based performance estimation and adaptive selection of Pareto-optimal compiler optimization sequences](<https://doi.org/10.23919/DATE51398.2021.9474158>) | DATE 2021 | [Open version](<https://arxiv.org/abs/2012.05270>) |
| S47 | [Zeus: Understanding and Optimizing GPU Energy Consumption of DNN Training](<https://www.usenix.org/conference/nsdi23/presentation/you>) | NSDI 2023 | [Open version](<https://arxiv.org/abs/2208.06102>) |
| S48 | [Perseus: Reducing Energy Bloat in Large Model Training](<https://doi.org/10.1145/3694715.3695970>) | SOSP 2024 | [Open version](<https://arxiv.org/abs/2312.06902>) |
| S49 | [A Case for Efficient Accelerator Design Space Exploration via Bayesian Optimization](<https://doi.org/10.1109/islped.2017.8009208>) | ISLPED 2017 |  |
| S50 | [Multi-objective hardware-aware neural architecture search with Pareto rank-preserving surrogate models](<https://doi.org/10.1145/3579853>) | ACM TACO 2023 |  |
| S51 | [Multi-objective software-hardware co-optimization for HD-PIM via noise-aware Bayesian optimization](<https://doi.org/10.1145/3676536.3676682>) | ICCAD 2024 |  |
| S52 | [NeuralPower: Predict and deploy energy-efficient convolutional neural networks](<http://proceedings.mlr.press/v77/cai17a.html>) | ACML 2017 |  |
| S53 | [Synergy: An energy measurement and prediction framework for convolutional neural networks on Jetson TX1](<https://research.manchester.ac.uk/en/publications/synergy-an-energy-measurement-and-prediction-framework-for-convol/>) | PDPTA 2018 |  |
| S54 | [NeurstrucEnergy: A bi-directional GNN model for energy prediction of neural networks in IoT](<https://www.sciencedirect.com/science/article/pii/S235286482200181X>) | Digital Commun. Netw. 2024 |  |
| S55 | [ZigZag: Enlarging joint architecture-mapping design space exploration for DNN accelerators](<https://ieeexplore.ieee.org/abstract/document/9360462/>) | IEEE TC 2021 |  |
| S56 | [Cosa: Scheduling by constrained optimization for spatial accelerators](<https://ieeexplore.ieee.org/abstract/document/9499855/>) | ISCA 2021 |  |
| S57 | [Mind mappings: enabling efficient algorithm-accelerator mapping space search](<https://doi.org/10.1145/3445814.3446762>) | ASPLOS 2021 |  |
| S58 | [Stream: Design space exploration of layer-fused DNNs on heterogeneous dataflow accelerators](<https://ieeexplore.ieee.org/abstract/document/10713407/>) | IEEE TC 2025 |  |
| S59 | [Tenset: A large-scale program performance dataset for learned tensor compilers](<https://openreview.net/forum?id=aIfp8kLuvc9>) | NeurIPS D&amp;B 2021 |  |
| S60 | [TLP: A Deep Learning-Based Cost Model for Tensor Program Tuning](<https://doi.org/10.1145/3575693.3575737>) | ASPLOS 2023 |  |
| S61 | [DNNFusion: accelerating deep neural networks execution with advanced operator fusion](<https://doi.org/10.1145/3453483.3454083>) | PLDI 2021 |  |
| S62 | [PET: Optimizing tensor programs with partially equivalent transformations and automated corrections](<https://www.usenix.org/conference/osdi21/presentation/wang>) | OSDI 2021 |  |
| S63 | [EINNET: Optimizing tensor programs with Derivation-Based transformations](<https://www.usenix.org/conference/osdi23/presentation/zheng>) | OSDI 2023 |  |
| S64 | [Optimizing CNN model inference on CPUs](<https://www.usenix.org/conference/atc19/presentation/liu-yizhi>) | USENIX ATC 2019 |  |
| S65 | [Checkmate: Breaking the memory wall with optimal tensor rematerialization](<https://proceedings.mlsys.org/paper_files/paper/2020/hash/0b816ae8f06f8dd3543dc3d9ef196cab-Abstract.html>) | MLSys 2020 |  |
| S66 | [Capuchin: Tensor-based GPU Memory Management for Deep Learning](<https://doi.org/10.1145/3373376.3378505>) | ASPLOS 2020 |  |
| S67 | [FlexTensor: An Automatic Schedule Exploration and Optimization Framework for Tensor Computation on Heterogeneous System](<https://doi.org/10.1145/3373376.3378508>) | ASPLOS 2020 |  |
| S68 | [Chameleon: Adaptive code optimization for expedited deep neural network compilation](<https://iclr.cc/virtual_2020/poster_rygG4AVFvH.html>) | ICLR 2020 | [Open version](<https://arxiv.org/abs/2001.08743>) |
| S69 | [Efficient automatic scheduling of imaging and vision pipelines for the GPU](<https://dl.acm.org/doi/abs/10.1145/3485486>) | OOPSLA 2021 |  |
| S70 | [TensorIR: An Abstraction for Automatic Tensorized Program Optimization](<https://doi.org/10.1145/3575693.3576933>) | ASPLOS 2023 | [Open version](<https://arxiv.org/abs/2207.04296>) |
| S71 | [Tensor program optimization with probabilistic programs](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/e894eafae43e68b4c8dfdacf742bcbf3-Abstract-Conference.html>) | ASPLOS 2022 |  |
| S72 | [Eyeriss v2: A flexible accelerator for emerging deep neural networks on mobile devices](<https://ieeexplore.ieee.org/abstract/document/8686088/>) | JETCAS 2019 |  |
| S73 | [The tensor algebra compiler](<https://doi.org/10.1145/3133901>) | OOPSLA 2017 |  |
| S74 | [Format abstraction for sparse tensor algebra compilers](<https://doi.org/10.1145/3276493>) | OOPSLA 2018 |  |
| S75 | [SparseTIR: Composable Abstractions for Sparse Compilation in Deep Learning](<https://doi.org/10.1145/3582016.3582047>) | ASPLOS 2023 |  |
| S76 | [Compiler Support for Sparse Tensor Computations in MLIR](<https://doi.org/10.1145/3544559>) | ACM TACO 2022 |  |
| S77 | [The Sparse Abstract Machine](<https://doi.org/10.1145/3582016.3582051>) | ASPLOS 2023 |  |
| S78 | [Sparse GPU kernels for deep learning](<https://ieeexplore.ieee.org/abstract/document/9355309/>) | SC 2020 |  |
| S79 | [Learning N:M Fine-grained Structured Sparse Neural Networks From Scratch](<https://openreview.net/forum?id=K9bw7vqp_s>) | ICLR 2021 | [Open version](<http://arxiv.org/abs/2102.04010>) |
| S80 | [Channel Permutations for N:M Sparsity](<https://proceedings.neurips.cc/paper/2021/hash/6e8404c3b93a9527c8db241a1846599a-Abstract.html>) | NeurIPS 2021 |  |
| S81 | [Sparsegpt: Massive language models can be accurately pruned in one-shot](<https://proceedings.mlr.press/v202/frantar23a.html>) | ICML 2023 |  |
| S82 | [MCUNet: Tiny deep learning on IoT devices](<https://proceedings.neurips.cc/paper_files/paper/2020/hash/86c51678350f656dcc7f490a43946ee5-Abstract.html>) | NeurIPS 2020 |  |
| S83 | [MCUNetV2: Memory-Efficient Patch-based Inference for Tiny Deep Learning](<https://proceedings.neurips.cc/paper_files/paper/2021/hash/1371bccec2447b5aa6d96d2a540fb401-Abstract.html>) | NeurIPS 2021 |  |
| S84 | [On-device training under 256kb memory](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/90c56c77c6df45fc8e556a096b7a2b2e-Abstract-Conference.html>) | NeurIPS 2022 |  |
| S85 | [PULP-NN: accelerating quantized neural networks on parallel ultra-low-power RISC-V processors](<https://pmc.ncbi.nlm.nih.gov/articles/PMC6939244/>) | Phil. Trans. A 2020 |  |
| S86 | [CMix-NN: Mixed low-precision CNN library for memory-constrained edge devices](<https://ieeexplore.ieee.org/abstract/document/9049084/>) | IEEE TCAS-II 2020 |  |
| S87 | [TensorFlow Lite Micro: Embedded machine learning for TinyML systems](<https://proceedings.mlsys.org/paper/2021/hash/6c44dc73014d66ba49b28d483a8f8b0d-Abstract.html>) | MLSys 2021 |  |
| S88 | [DORY: Automatic end-to-end deployment of real-world DNNs on low-cost IoT MCUs](<https://ieeexplore.ieee.org/abstract/document/9381618/>) | IEEE TC 2021 |  |
| S89 | [MicroNets: Neural network architectures for deploying TinyML applications on commodity microcontrollers](<https://proceedings.mlsys.org/paper_files/paper/2021/hash/c4d41d9619462c534b7b61d1f772385e-Abstract.html>) | MLSys 2021 |  |
| S90 | [Memory-driven mixed low precision quantization for enabling deep network inference on microcontrollers](<https://proceedings.mlsys.org/paper_files/paper/2020/hash/0c8abcf158ed12d0dd94480681186fda-Abstract.html>) | MLSys 2020 |  |
| S91 | [Sparse: Sparse architecture search for cnns on resource-constrained microcontrollers](<https://proceedings.neurips.cc/paper_files/paper/2019/hash/044a23cadb567653eb51d4eb40acaa88-Abstract.html>) | NeurIPS 2019 |  |
| S92 | [Differentiable Neural Network Pruning to Enable Smart Applications on Microcontrollers](<https://doi.org/10.1145/3569468>) | ACM IMWUT 2022 |  |
| S93 | [Buffer sizes reduction for memory-efficient CNN inference on mobile and embedded devices](<https://ieeexplore.ieee.org/abstract/document/9217809/>) | DSD 2020 |  |
| S94 | [SMAUG: End-to-End Full-Stack Simulation Infrastructure for Deep Learning Workloads](<https://doi.org/10.1145/3424669>) | ACM TACO 2020 |  |
| S95 | [Prediction-Based power oversubscription in cloud platforms](<https://www.usenix.org/conference/atc21/presentation/kumbhare>) | USENIX ATC 2021 |  |
| S96 | [The Impact of GPU DVFS on the Energy and Performance of Deep Learning: an Empirical Study](<https://doi.org/10.1145/3307772.3328315>) | ACM e-Energy 2019 |  |
| S97 | [GPGPU Power Modeling for Multi-domain Voltage-Frequency Scaling](<https://doi.org/10.1109/hpca.2018.00072>) | IEEE HPCA 2018 |  |
| S98 | [AccelWattch: A Power Modeling Framework for Modern GPUs](<https://doi.org/10.1145/3466752.3480063>) | MICRO 2021 |  |
| S99 | [Verified instruction-level energy consumption measurement for NVIDIA GPUs](<https://doi.org/10.1145/3387902.3392613>) | ACM CF 2020 |  |
| S100 | [Characterizing Power Management Opportunities for LLMs in the Cloud](<https://doi.org/10.1145/3620666.3651329>) | ASPLOS 2024 |  |
| S101 | [Splitwise: Efficient Generative LLM Inference Using Phase Splitting](<https://doi.org/10.1109/isca59077.2024.00019>) | ISCA 2024 |  |
| S102 | [DynamoLLM: Designing LLM Inference Clusters for Performance and Energy Efficiency](<https://doi.org/10.1109/hpca61900.2025.00102>) | HPCA 2025 |  |
| S103 | [IR2Vec: LLVM IR Based Scalable Program Embeddings](<https://doi.org/10.1145/3418463>) | ACM TACO 2020 |  |
| S104 | [CompilerGym: Robust, performant compiler optimization environments for AI research](<https://ieeexplore.ieee.org/abstract/document/9741258/>) | CGO 2022 |  |
| S105 | [NeuroVectorizer: end-to-end vectorization with deep reinforcement learning](<https://doi.org/10.1145/3368826.3377928>) | CGO 2020 |  |
| S106 | [COMPASS: An Agent for MLIR Compilation Pass Pipeline Generation](<https://doi.org/10.1007/978-3-031-98208-8_13>) | TASE 2025 |  |
| S107 | [LLM-Vectorizer: LLM-Based Verified Loop Vectorizer](<https://doi.org/10.1145/3696443.3708929>) | CGO 2025 |  |
| S108 | [Finding Missed Code Size Optimizations in Compilers using Large Language Models](<https://doi.org/10.1145/3708493.3712686>) | CC 2025 |  |
| S109 | [MLPerf inference benchmark](<https://ieeexplore.ieee.org/abstract/document/9138989/>) | ISCA 2020 |  |
| S110 | [MLPerf training benchmark](<https://proceedings.mlsys.org/paper_files/paper/2020/hash/411e39b117e885341f25efb8912945f7-Abstract.html>) | MLSys 2020 |  |
| S111 | [MLPerf Tiny Benchmark](<https://openreview.net/forum?id=8RxxwAut1BI>) | NeurIPS D&amp;B 2021 | [Open version](<http://arxiv.org/abs/2106.07597>) |
| S112 | [MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from µWatts to MWatts for Sustainable AI](<https://doi.org/10.1109/hpca61900.2025.00092>) | HPCA 2025 |  |
| S113 | [RAPL in Action: Experiences in Using RAPL for Power Measurements](<https://doi.org/10.1145/3177754>) | ACM TOMPECS 2018 |  |
| S114 | [An experimental comparison of software-based power meters: focus on CPU and GPU](<https://doi.org/10.1109/ccgrid57682.2023.00020>) | IEEE/ACM CCGrid 2023 |  |
| S115 | [A Comparative Study of Methods for Measurement of Energy of Computing](<https://doi.org/10.3390/en12112204>) | Energies 2019 |  |
| S116 | [Profiling energy consumption of deep neural networks on NVIDIA Jetson Nano](<https://ieeexplore.ieee.org/abstract/document/9290876/>) | IGSC Workshops 2020 |  |
| S117 | [Chasing carbon: The elusive environmental footprint of computing](<https://ieeexplore.ieee.org/document/9407142/>) | HPCA 2021 |  |
| S118 | [ACT: designing sustainable computer systems with an architectural carbon modeling tool](<https://doi.org/10.1145/3470496.3527408>) | ISCA 2022 |  |
| S119 | [Llmcarbon: Modeling the end-to-end carbon footprint of large language models](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/6b4ac044095525631df38e20919b45d2-Abstract-Conference.html>) | ICLR 2024 |  |
| S120 | [Clover: Toward Sustainable AI with Carbon-Aware Machine Learning Inference Service](<https://doi.org/10.1145/3581784.3607034>) | SC 2023 |  |
| S121 | [Power Hungry Processing: Watts Driving the Cost of AI Deployment?](<https://doi.org/10.1145/3630106.3658542>) | FAccT 2024 |  |
| S122 | [MATCHA: Efficient Deployment of Deep Neural Networks on Multi-Accelerator Heterogeneous Edge SoCs](<https://doi.org/10.1145/3770743.3804120>) | DAC 2026 |  |
| S123 | [AccelCIM: Systematic Dataflow Exploration for SRAM Compute-in-Memory Accelerator](<https://doi.org/10.1145/3770743.3806387>) | DAC 2026 |  |
| S124 | [Enabling Spatially Fine-Grained DVFS in Neural Processing Units for Energy-Efficient LLM Serving](<https://platformxlab.github.io/papers/enpu-micro26.pdf>) | MICRO 2026 | [Open version](<https://arxiv.org/abs/2607.16473>) |
| S125 | [Versat-AI: An ONNX-to-SoC Compiler for Model-Agnostic CGRA Edge Inference](<https://doi.org/10.3390/jlpea16030036>) | JLPEA 2026 |  |
| S126 | [Energy-efficient large language models](<https://doi.org/10.1016/j.future.2026.108483>) | FGCS 2026 |  |
| S127 | [CIRBench: Evaluating Large Language Models as LLVM IR Optimizers](<https://proceedings.mlr.press/v306/yang26m.html>) | ICML 2026 |  |
| S128 | [LAKSA: An MLIR-based Higher-Level Synthesis Compiler for Edge Inference](<https://cfaed.tu-dresden.de/publications?pubId=3909>) | CASES 2026 |  |
| S129 | [ECCO: Evidence-Driven Causal Reasoning for Compiler Optimization](<https://proceedings.mlr.press/v306/pan26f.html>) | ICML 2026 |  |
| S130 | [SemRep: Generative Code Representation Learning with Code Transformations](<https://proceedings.mlr.press/v306/li26fj.html>) | ICML 2026 |  |
| S131 | [EcoMLC: An Energy-Efficient Machine Learning Compilation Framework via Cache Reuse and Frequency Scaling](<https://doi.org/10.1145/3856827>) | ACM TACO 2026 |  |
| S132 | [Compilation Tells Energy: Rethinking Power Modeling for DNN Accelerator Agile Design](<https://doi.org/10.1145/3770743.3804177>) | DAC 2026 |  |

## Coding and screening

- [Study-level coding](coding/coding-131-through-2026-11.csv) and
  [coding guide](coding/README.md)
- [Screening flow](methodology/prisma_counts-through-2026-11.csv),
  [June–November screening ledger](methodology/update_2026-06-01_2026-11-30.csv)
  and [search documentation](methodology/README.md)
- [Decision-level and mechanism matrix](matrix/README.md)
- [May baseline supplementary index](docs/supplementary-material-en.pdf)

The same study IDs and BibTeX keys identify papers in the link index, coding
table and Supplement S1. The publication link identifies the included version.
The index gives an additional open version when one was identified. The corpus
comprises 120 studies from the May baseline and 11 from the June–November
update. The screening flow is 285 identified records, 263 after deduplication,
194 after title and abstract screening, and 131 included.

## Evidence and measurement

| Directory | Contents |
| --- | --- |
| [Coding](coding/README.md) | Corpus coding, the codebook and the May baseline agreement records |
| [Matrix](matrix/README.md) | 73 studies meeting both axes, with counts and the recount script |
| [Ecosystem](ecosystem/README.md) | Evidence for the 21 production compiler and deployment entries and the six dedicated mapping/DSE tools |
| [Audit](audit/README.md) | Baseline consistency checks and the independent spot-check protocol |
| [Experiment](experiment/README.md) | Protocol, results, measurement and plotting scripts, and archived run logs for Section 4.4 and Supplement S3 |

No public documentation for the 21 production entries identifies energy, power
or EDP as a default compile-time objective. The six selected mapping and DSE
tools use energy-related search objectives.

The measurement archive covers 36 runnable configurations on the A100-PCIe and
80 on the RTX 4090, with eight 20 s windows per configuration. The
[run archive](experiment/data/raw-measurement-logs.zip) contains 117 log files.

## Reproduce the counts

```bash
python matrix/count_matrix.py
python matrix/count_matrix.py --baseline
```

The first command recounts the current 73 matrix entries. The second checks the
68 baseline entries. The [coding guide](coding/README.md) and [audit guide](audit/README.md)
explain the historical inputs and their relationship to the current manuscript.
Historical coding values and measurement outputs retain their original wording
and format so they can be checked against the original records.

## Citation and license

Please cite the survey when using the corpus, coding or benchmark data. This
repository’s own data, documentation and scripts are distributed under
[CC BY 4.0](LICENSE). Linked papers are governed by their respective licenses.

The manuscript-dependent checks in `audit/audit_scope_appendix_consistency.py`,
`audit/crosscheck_appendix.py` and `coding/kappa/sync_appendix_from_final.py`
expect the corresponding manuscript sources in a sibling `manuscript/`
directory.
