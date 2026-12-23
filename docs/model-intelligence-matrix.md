# Model Intelligence Matrix

A structured comparison of representative embodied-brain models and agent systems. This is **not a leaderboard**. Rows belong to different model families and should not be ranked by one shared score.

## How to read this matrix

- Compare models only within a similar task family, action interface, embodiment, and evaluation protocol.
- “Not public” or “release-specific” means the primary source does not provide enough normalized detail here; it is not an invitation to infer.
- A foundation VLM, a VLA policy, a WAM, and an agent harness solve different parts of the system. A strong result in one does not imply the others are solved.
- Checkpoint availability, code availability, and commercial-use rights are separate questions.

## Representative model/system matrix

| Model / system | Family | Inputs | Outputs / interface | Data / training basis | Embodiment / scope | What it contributes | Main caveat |
|---|---|---|---|---|---|---|---|
| RT-1 | VLA / robot policy | Vision + language + robot state (task setup dependent) | Robot action tokens / policy outputs | Large-scale real-robot demonstrations | Single-family robot setup; task-specific | Historical foundation for scaling robot data and transformer policies | Research system; not a current open general-purpose product |
| RT-2 | VLA / research | Vision + language | Robot action tokens | Web-scale VLM knowledge plus robot trajectories | Google robot setup | Demonstrated transfer of semantic knowledge into robot actions | Research result; not a public general-purpose checkpoint |
| OpenVLA | VLA / open model | RGB image + language instruction | Discretized robot action representation | 970k real-world demonstrations from Open X-Embodiment | Multiple embodiments represented in training; adapter/fine-tuning matters | Open reproducible VLA baseline with released code/checkpoints | Task and action-space coverage bound transfer; not universally zero-shot |
| Octo | Generalist policy | Image observations + language/goal conditioning | Robot action sequence | Large heterogeneous robot trajectory mixture | Multiple robot datasets/embodiments | Flexible generalist policy and fine-tuning reference | Performance depends on embodiment/action mapping and data distribution |
| OpenPI / π0 | Flow-based VLA / policy family | Vision + language + robot state (implementation dependent) | Continuous action chunks via flow-based generation | Robot demonstrations; model-specific training mixture | Supported embodiments vary by release | Important reference for action generation using flow matching | Check exact checkpoint, action interface, and access/license |
| π₁ | Action-native robot model | Multimodal context including vision/language and robot interaction history | Continuous robot actions | Physical Intelligence training data; exact full composition not public | Reported multi-task robot deployments | Emphasizes action as a native modality and longer-horizon task behavior | Public technical report does not expose all training and deployment details |
| RDT-1B | Diffusion Transformer policy | Visual observations, language/task context, robot state depending setup | Continuous action sequence | Heterogeneous robot manipulation data | Bimanual and manipulation settings | Large diffusion-transformer policy for cross-task manipulation | Action schema and robot setup must match |
| Hy-Embodied-VLM-1.0 | Embodied VLM / agent backbone | Image/video and language; model card defines supported formats | Reasoning/state descriptions rather than native low-level control by itself | Embodied pretraining and post-training data pipeline | Physical-world agent use; downstream skills needed | Action-centric capability taxonomy: state understanding, transition reasoning, sequential adaptation | Not equivalent to an end-to-end VLA controller |
| RynnBrain 1.1 | Embodied spatiotemporal foundation model | Egocentric visual input and task/context prompts | Spatial-temporal grounding, reasoning, localization/planning; VLA variants are separate | Embodied video/robot data; exact mixtures require paper inspection | Variants target navigation, planning, VLA and spatial reasoning | Unifies spatiotemporal grounding and physically grounded reasoning across model scales | Compare each variant separately; don't treat foundation VLM and VLA variant as same interface |
| FAR-1 | Robot-native multimodal foundation model | Text, images, depth, segmentation masks and other embodied modalities | Multimodal representations including action-related outputs | Amazon's robot-native multimodal training pipeline | Specific research robot/workflow context | Any-to-any multimodal design includes geometry and action modalities | Check artifact access and task-specific downstream policy requirements |
| NVIDIA GR00T 2 | World-Action Model | Visual context and robot/task information (release-specific) | Future visual prediction and robot actions | NVIDIA robot data and training pipeline | Humanoid/robot manipulation research settings | Explicitly couples future world prediction with action generation | Reported metrics are protocol- and embodiment-specific |
| DreamZero | World-Action Model | Visual observations and action context | Joint future observation/video and robot action prediction | Video/robot training pipeline; inspect paper for exact mixture | Research manipulation setups | Jointly models future visual states and actions | Check exact release and benchmark protocol |
| Dyna-2 | World-Action Model | Large-scale egocentric video plus robot/action context for transfer | World/action prediction; exact interface is paper-defined | Reported >1M hours egocentric human video pretraining | Human-to-robot transfer experiments | Highlights human video scaling as a source of physical interaction priors | Developer-reported transfer must be checked against task protocol and replication |
| TouchWAM | Tactile World-Action Model | Visual observations, tactile signals/latents, robot state | Future video, actions and tactile latents; reactive tactile correction | Reported 8,048 hours unified tactile/visual data | Cross-hand and tactile sensor protocols | Shows tactile signals can be integrated into predictive-and-reactive WAM | Highly task-, sensor-, and embodiment-dependent; not a general manipulation score |
| Code as Policies | Language-to-program robot agent | Language instruction and scene/context observations | Executable policy code / tool sequences | LLM code generation plus available robot APIs | Depends on exposed robot skills and APIs | Foundational reference for code-based compositional robot behavior | Generated programs require sandboxing, validation, and safety constraints |
| ASPIRE | Agentic skill programming / harness | Task goals, perception/planning traces, execution feedback | Code-as-policy skills, repairs and reusable skill library | Iterative robot exploration and execution traces | Research environments and supported robots | Treats failure traces as material for skill discovery and repair | Research demonstration; must inspect independent validation and safety gates |
| LYRA | Lifelong skill learning framework | Human feedback, task descriptions, execution context | Reusable code-generated skills and skill memory | Human-guided robot experience | Reported manipulation setups | Combines retrieval, human hints and incremental skill extension | Human guidance remains part of the loop |
| ABot-AgentOS | Embodied agent runtime / OS research | Multimodal observations, task context, memory and tools | Plans, skill invocations, verification and persistent memory | Research tasks and agent interaction traces | Research environments; verify real-robot scope | Frames embodied intelligence as runtime + memory + verification, not model-only | Reported results and system scope need protocol-level inspection |

## Family-level interpretation

### 1. Embodied VLM / foundation backbone
Examples: Hy-Embodied-VLM, RynnBrain, FAR-1.

These models strengthen physical-world perception, spatial/temporal grounding, and action-relevant reasoning. They are useful backbones for downstream embodied agents, but they should not automatically be described as closed-loop robot controllers.

### 2. VLA / generalist action policies
Examples: RT-1/RT-2, OpenVLA, Octo, OpenPI/π0, π₁, RDT-1B.

The central comparison is not only parameter count. It is the action representation, training data, embodiment mixture, adaptation cost, control frequency, and closed-loop success under a stated protocol.

### 3. World-Action Models
Examples: GR00T 2, DreamZero, Dyna-2, TouchWAM.

WAMs make future state prediction part of action modeling. Their key test is whether prediction improves closed-loop action selection, recovery, and task success—not whether generated video looks plausible.

### 4. Agent / Harness / skill systems
Examples: Code as Policies, ASPIRE, LYRA, ABot-AgentOS.

These systems organize task decomposition, skill invocation, memory, execution feedback, and verification. Their performance depends heavily on harness design and the capabilities exposed by the robot.

## Recommended comparison protocol

For a rigorous model comparison, record:
1. Exact model version and checkpoint.
2. Task definition and success condition.
3. Input modalities and observation frequency.
4. Output action space and control frequency.
5. Robot embodiment and calibration assumptions.
6. Training data and adaptation/fine-tuning.
7. Simulation and real-robot trial counts separately.
8. End-to-end success, recovery, intervention, and safety metrics.
9. P50/P95 inference latency and hardware.
10. Code, weights, dataset, and commercial license separately.

## Primary sources

- [OpenVLA — PMLR paper](https://proceedings.mlr.press/v270/kim25c.html)
- [Hy-Embodied-VLM-1.0 — technical report](https://arxiv.org/abs/2607.12894)
- [Hy-Embodied official repository](https://github.com/Tencent-Hunyuan/HY-Embodied)
- [RynnBrain 1.0](https://arxiv.org/abs/2602.14979)
- [RynnBrain 1.1](https://arxiv.org/abs/2607.17977)
- [RynnBrain 1.1](https://arxiv.org/abs/2607.17977)
- [TouchWAM](https://arxiv.org/abs/2612.09653)
- [WAMology](https://mbreuss.github.io/)
- [NVIDIA GR00T research](https://research.nvidia.com/labs/gear/gr00t-2/)

## Editorial note

This matrix is a living comparison framework. It intentionally leaves some implementation details unresolved where the primary source or release artifacts have not yet been checked. Do not treat qualitative descriptions as a substitute for reproducing the original evaluation.

## Navigation model comparison addendum

| Model | First public date | Core approach | Key distinction |
|---|---:|---|---|
| GNM | 2022-10 | Cross-embodiment visual goal-conditioned policy | Early general navigation model |
| ViNT | 2023-06 | Transformer visual navigation foundation model | Cross-environment visual goal navigation |
| NoMaD | 2023-10 | Diffusion-based navigation and exploration policy | Unifies goal-directed and exploratory behavior |
| NavGPT | 2023-05-26 | LLM-based high-level VLN reasoning | Explicit language reasoning over textualized observations |
| LightNav-0 | 2026-08-31 | VLM spatial intent + unified token/action interface | Generalist navigation across tasks and embodiments |
| LightNav-0.5 | 2026-12-03 | Procedural Real2Sim2Real scaling + generalist navigation | Environment diversity as a major scaling axis |
| BSC-Nav | 2026-06-27 | Structured cognitive spatial memory | Landmark, route, and survey knowledge |
| HM-Nav | 2026 | Dynamic knowledge-graph memory | Long-term object navigation and experience-driven search |

These are not directly rankable: they use different goal interfaces, environments, robots, and evaluation protocols.

## Release-audit additions — 23 December 2026

| Model / system | Family | Inputs | Outputs / interface | Data / training basis | Embodiment / scope | What it contributes | Main caveat |
|---|---|---|---|---|---|---|---|
| UniVLA | Cross-embodiment VLA | Vision/language and video-derived latent action context | Robot actions via embodiment decoder | Internet-scale video plus robot data | Multiple embodiments via action decoding | Task-centric latent actions reduce dependence on densely action-labelled robot data | Target embodiment decoder and adaptation remain important |
| NORA-1.5 | VLA with preference post-training | Vision, language, robot observations | Flow-matching action chunks | NORA backbone plus world-model/action preference signals | Evaluated simulation and real-robot setups | Uses action-conditioned world model and action deviation for DPO preferences | Reward-model and embodiment-specific limits |
| AtomVLA | World-model-guided VLA post-training | Visual observations, instruction, subtask context | Candidate action chunks | Predictive latent world model and offline post-training | Reported Galaxea R1 Lite real-robot experiments | Scores actions against fine-grained subtask goals in latent space | Post-training framework, not a standalone WAM |
| Motus | Unified latent-action world model | Video/visual context and latent action | Predicted latent dynamics / action-related representations | Video and robot data; inspect paper | Research model | Connects latent actions with world modeling | Closed-loop robot utility and artifacts need protocol review |
| FAWAM | Force-aware WAM | Visual and six-axis force/torque history | Future actions and end-effector wrench prediction | Force-aware contact-rich data | Contact-rich robot tasks | Integrates force into perception, prediction and online correction | Task/sensor-specific evidence |
| RegenHarness | Robot agent harness | Task context, skill/tool outputs, execution evidence | Dispatch, verification, commitment, bounded recovery | Execution traces and versioned memory | Reported quadruped real-world deployment | Evidence-gated task completion and controlled harness self-improvement | Research report; verify code and reproducibility |
| EmbodiedSWE | Coding-agent benchmark for robotics | Task specification, code tools, simulator feedback | Executable robot policies and generated demonstrations | Simulation interaction traces | Dexterous simulation and selected real-robot transfer | Converts coding-agent solutions into VLA training data | Policy-development agent, not a normal task-execution agent |
| UniDex | Dexterous robot foundation suite | Egocentric video, RGB-D, human hand poses | Unified hand action space and VLA actions | 50K+ trajectories across eight hands (paper-reported) | Multiple dexterous hand embodiments | Function-Actuator-Aligned Space enables cross-hand transfer | Human-to-robot retargeting and hardware calibration matter |
| DexJoCo | Dexterous manipulation benchmark | Simulated observations and task goals | Dexterous hand actions | 1.1K trajectories reported | MuJoCo dexterous-hand tasks | 11 tasks including tool use, bimanual and long-horizon | Simulation-only evidence |
| TacClaw-Infinity | Vision-tactile-language-action dataset | RGB, fingertip tactile, end-effector trajectories | Synchronized multimodal demonstrations | 10K+ hours / 1M episodes reported by authors | Multiple robots targeted through cross-embodiment transfer | Large structured tactile demonstration resource | Access, license, data quality and transfer require validation |
| Bench2Dex | Bimanual dexterous benchmark | Vision, proprioception, simulated fingertip tactile | Bimanual dexterous actions | 1.3K teleoperated demonstrations reported | 12 simulated dexterous hands | Standardizes bimanual and visuo-tactile evaluation | Simulation benchmark; inspect fidelity and task protocol |
| X-Nav | Cross-embodiment navigation policy | Visual and proprioceptive observations | Executable navigation commands | Distilled expert policies over randomized embodiments | Wheeled and quadrupedal robots | Single policy across different mobile robot embodiments | Not a semantic long-horizon agent by itself |
| Active Perception Beam Search | Active perception planner | Map/graph, sensor/viewpoint information | Informative paths and sensing viewpoints | Graph-based planning setup | Mobile robot exploration and view planning | Optimizes information gain under path constraints | Planning method, not a foundation model |
| CIPHER | Hybrid VLA/process reasoning | Visual/textual process observations and expert knowledge | Quantitative state estimates and machine instructions | Process expert, regression, RAG | Demonstrated on a 3D printer process | Combines foundation-model reasoning with quantitative process constraints | Single industrial case; not general anomaly model |
| FISHER / RMIS | Industrial time-series foundation model / benchmark | Multimodal industrial time-series | Representations and diagnosis outputs | Teacher-student self-distillation over audio/music data | Industrial signal modalities | Cross-modal time-series representation and diagnosis | Supporting diagnostic intelligence, not visual perception |


## Release and artifact notes

- **Motus:** the official repository records an initial release of pretrained checkpoints and training code on 2025-12-16. Its CVPR 2026 paper date is later than the initial code/checkpoint release.
- **RynnBrain 1.1:** the official repository records release of the 1.1 report and 2B/9B/122B-A10B checkpoints on 2026-07-16.
- **LightNav-0.5 Flash:** the official 2026-12-22 announcement describes vendor trial access. It should not be labeled open-source or open-weights without a public repository, downloadable checkpoint, and license.
- **GR00T N1.7:** treat commercial-use status as unresolved until the relevant model-card, checkpoint, and code licenses are reconciled.

Sources: [Motus repository](https://github.com/thu-ml/Motus), [RynnBrain repository](https://github.com/alibaba-damo-academy/RynnBrain), [LightNav-0.5 Flash announcement](https://www.lightorigins.cn/news/lightnav-0.5-flash), [NVIDIA GR00T repository](https://github.com/NVIDIA/Isaac-GR00T).
