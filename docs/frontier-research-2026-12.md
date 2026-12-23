# Frontier Research Notes — December 2026

Selected recent work relevant to embodied brain research. This is a curated reading list, not a ranking. A research announcement does not imply public code or weights.

## Foundation models
- [RynnBrain](https://arxiv.org/abs/2602.14979) — open embodied spatiotemporal foundation-model family with navigation/planning/VLA variants.
- [Hy-Embodied-VLM-1.0](https://huggingface.co/tencent/Hy-Embodied-VLM-1.0) — action-centric embodied VLM; model card reports weights and inference code.
- [HY-VLA-0.5](https://huggingface.co/tencent) — VLA release ecosystem associated with UMI data.
- [Physical Intelligence π₁](https://www.pi.website/blog/pi1) — action-native multimodal robot model.

## World-action models
- [WorldMemory](https://worldmemory-anonymous.github.io/) — memory-augmented WAM for history-dependent long-horizon manipulation.
- [Dyna-2](https://www.dyna.co/dyna-2) — WAM trained on over one million hours of egocentric human video; inspect transfer protocol and release terms.
- [DreamZero](https://dreamzero0.github.io/) — joint future-video/action prediction.
- [NVIDIA GR00T 2](https://research.nvidia.com/labs/gear/gr00t-2/) — WAM and agentic control.
- [HWM-0](https://horizonrobotics.github.io/HWM/) — embodied understanding, world prediction, and action prediction.
- [Praxis-1](https://runway.com/research/praxis-1-video-pretraining-to-robot-control) — video pretraining to robot control.
- [TouchWAM](https://arxiv.org/abs/2612.09653) — tactile predictive-and-reactive dexterous WAM.

## Spatial intelligence and memory
- [BSC-Nav](https://www.nature.com/articles/s41467-026-74358-5) — structured spatial memory inspired by landmarks, route knowledge, and cognitive maps.
- [HM-Nav](https://www.nature.com/articles/s44172-026-00767-5) — dynamic knowledge-graph memory for long-term object navigation.
- [REAL / REAL-Bench](https://github.com/Sage-PhysicalAI/REAL) — interactive open-world mobile manipulation with intent clarification and real-robot evaluation.

## Agents, skills, and continual learning
- [Toward Agentic Robotics: Harness Design Study](https://arxiv.org/abs/2611.34778) — large-scale study of robot-use-agent harness configurations.
- [ASPIRE](https://research.nvidia.com/labs/gear/aspire/) — iterative code-as-policy skill discovery and repair from execution traces.
- [LYRA](https://github.com/BAAI-Humanoid/LYRA) — human-guided lifelong skill learning and reusable code-generated skills.
- [ABot-AgentOS](https://arxiv.org/abs/2607.10350) — agent runtime with multimodal lifelong memory, verification, and self-evolution.
- [VASO](https://arxiv.org/abs/2606.05395) — formal verification-guided self-evolving robot skill contracts.
- [EmbodiedCLBench](https://arxiv.org/abs/2610.13021) — continual-learning benchmark for self-evolving embodied agents.

## Tactile manipulation
- [T-Rex](https://tactile-reactive-dexterous.github.io/) — tactile-reactive dexterous manipulation.
- [TouchWAM](https://arxiv.org/abs/2612.09653) — unified tactile and action prediction.

## Interpretation
A common direction is the shift from isolated model inference toward systems that maintain state, predict consequences, observe execution, and use feedback. Paper results, public checkpoints, real-robot demonstrations, and production deployment remain distinct evidence levels.


## Watchlist — primary source not yet confirmed
The December 22 daily-paper digest also lists **SwiftWAM** and **AsyncRUA**. They are not included as catalog resources yet because the digest is a secondary index and the canonical paper/project URLs were not confirmed during this iteration. Add them only after locating primary sources.


## Completeness-audit additions — 23 December 2026

- [LightNav-0.5 Flash](https://www.lightorigins.cn/news/lightnav-0.5-flash) — 22 Dec 2026, 0.8B on-device navigation variant.
- [WLA-0](https://arxiv.org/abs/2606.05979) — joint world-language-action modeling.
- [World Pilot](https://arxiv.org/abs/2606.12403) — WAM priors routed into VLA perception and action.
- [MAGMA-Bench](https://arxiv.org/abs/2610.13534) — dynamic long-horizon embodied-agent benchmark.
- [EmboCoach-Bench](https://arxiv.org/abs/2601.21570) — benchmark for agents that develop embodied policies.
- [AIRoA MoMa 5k](https://huggingface.co/datasets/airoa-org/airoa-moma-5k) — task-structured real-world mobile-manipulation dataset.
- [Late-2026 robot data inventory](https://research.nvidia.com/labs/srl/projects/vla-iclr-2027/) — includes Egocentric-100K, Hy-Embodied-0.5 UMI, and SynGrasp-1B; canonical dataset cards and licenses remain to be verified.


## Additional primary-source findings — 23 December 2026

### VLA and foundation models
- [UniVLA](https://arxiv.org/abs/2505.06111) — task-centric latent actions for cross-embodiment policies.
- [NORA-1.5](https://arxiv.org/abs/2511.14659) — flow-matching action expert and world-model/action preference rewards.
- [AtomVLA](https://arxiv.org/abs/2603.08519) — latent world-model-guided subtask-aware VLA post-training.

### World-action and force-aware models
- [Motus](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf) — unified latent-action world model.
- [FAWAM](https://arxiv.org/abs/2606.08555) — force-aware world-action modeling with execution-time correction.

### Spatial intelligence and active perception
- [X-Nav](https://arxiv.org/abs/2507.14731) — cross-embodiment end-to-end mobile navigation.
- [Active Perception Beam Search](https://arxiv.org/abs/2604.23327) — information-seeking path planning for mobile robots.

### Dexterous manipulation and data
- [UniDex](https://arxiv.org/abs/2603.22264) — cross-hand dexterous foundation suite and unified action space.
- [DexJoCo](https://arxiv.org/abs/2605.16257) — task-oriented dexterous manipulation benchmark.
- [TacClaw-Infinity](https://arxiv.org/abs/2610.20320) — large-scale vision-tactile-language-action dataset.

### Agents and system benchmarks
- [RegenHarness](https://arxiv.org/abs/2609.27612) — evidence-gated robot agent harness and bounded self-improvement.
- [EmbodiedSWE](https://arxiv.org/abs/2609.27308) — coding agents for long-horizon dexterous robotics.
- [Bench2Dex](https://bench2dex.github.io/) — bimanual dexterous manipulation benchmark with simulated visuo-tactile sensing.

### Industrial diagnosis and process reasoning
- [CIPHER](https://arxiv.org/abs/2506.08462) — hybrid VLA-style process reasoning and constrained machine action in a 3D-printer case.
- [FISHER / RMIS](https://arxiv.org/abs/2507.16696) — multimodal industrial time-series representation and diagnosis benchmark.
