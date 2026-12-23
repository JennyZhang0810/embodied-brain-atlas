# Simulation & Evaluation

> **Search focus:** Embodied AI Simulation and Evaluation: robotics simulators, embodied AI benchmarks, long-horizon tasks, sim-to-real transfer, robustness, and system-level evaluation.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 常见导航和操作仿真器及基准已形成成熟生态；跨基准可比性、长时Agent评测、世界模型闭环评估和Sim-to-Real仍是开放问题。

仿真与评测从提供物理环境发展为模型训练、世界预测、Agent闭环执行和长时任务验证的基础设施。物理仿真仍是运动与接触交互核心；新环境加入语言指令、开放词汇对象、长时任务和可程序化场景。评测从单项成功率扩展到泛化、恢复、人工干预、安全、任务跨度和真机一致性。最大风险是把仿真分数误读为真实部署能力。

## Technology Evolution｜技术路线演进

1. Physics simulation：几何、动力学、碰撞和传感器模拟。
2. Task benchmarks：标准化导航、抓取、操作和家庭任务。
3. Generalization benchmarks：未见物体、场景、任务组合和本体。
4. Long-horizon agent benchmarks：多阶段任务、记忆、恢复和持续学习。
5. System-level evaluation：成功率、证据、干预、安全和部署条件。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（25）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. Bench2Dex

**首次公开：** `2026-12` · **论文：** `2026-12` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Bimanual Dexterous Manipulation Benchmark`
**项目简介：** A simulation benchmark covering 12 dexterous hands and 26 bimanual tasks, with teleoperated demonstrations and simulated fingertip visuo-tactile sensing.

**核心思想：** Provides a shared interface for evaluating bimanual coordination and tactile-aware policies across heterogeneous hands.

**适用场景：** Bimanual dexterous policy evaluation, visuo-tactile learning and robustness.

**局限：** Simulation benchmark; compare only under matching hand models, sensor simulation and perturbation protocols.

**开放状态：** Project page observed 2026-12-23; formal paper date and code/license need confirmation.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://bench2dex.github.io/)

### 2. MAGMA-Bench

**首次公开：** `2026-10-09` · **论文：** `2026-10-09` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Long-horizon Dynamic Embodied Agent Benchmark`
**项目简介：** An architecture-agnostic benchmark for persistent task reasoning in dynamic multi-robot environments, including interruptions, failures, mission updates and heterogeneous robot capabilities.

**核心思想：** Tests long-horizon reasoning under online perturbations rather than clean single-episode completion.

**适用场景：** Agent memory, task-state tracking, recovery and multi-robot coordination.

**局限：** Benchmark conclusions are bounded by its environment and task protocol.

**开放状态：** Research paper 2026-10-09; authors report benchmark and task-level examples; verify artifacts.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2610.13534)

### 3. EmboCoach-Bench

**首次公开：** `2026-01-29` · **论文：** `2026-01-29` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Agentic Embodied Policy Development Benchmark`
**项目简介：** A benchmark of 32 RL/IL tasks evaluating whether LLM agents can iteratively engineer embodied policies using executable code and environment feedback.

**核心思想：** Measures policy-development agents, not only agents executing robot tasks.

**适用场景：** Agentic policy engineering and simulation-in-the-loop optimization.

**局限：** Do not conflate with task-execution or navigation success benchmarks.

**开放状态：** Research paper first submitted 2026-01-29; verify code and benchmark access.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2601.21570)

### 4. Habitat 3.0

**首次公开：** `2024-03-12` · **论文：** `2024-03-12` · **正式发表：** `2024`
**代码开放：** `2024 (exact tag date not confirmed)` · **权重开放：** `Not applicable`
**类型：** `Embodied AI Simulation Platform`
**项目简介：** A simulation platform for collaborative human-robot tasks in home environments, including social navigation and social rearrangement with human-in-the-loop interfaces.

**核心思想：** Extends embodied simulation to human-robot collaboration, rather than evaluating isolated robot navigation alone.

**适用场景：** Human-aware navigation, collaborative embodied tasks, simulation and evaluation.

**局限：** Simulator results depend on assets, physics, task design, and human interaction model; simulation does not prove real-world safety.

**开放状态：** PUBLIC RESEARCH PLATFORM AND CODE; check component-specific licenses and version compatibility.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://aihabitat.org/) · [论文/技术报告](https://ai.meta.com/research/publications/habitat-30-a-co-habitat-for-humans-avatars-and-robots/) · [代码仓库](https://github.com/facebookresearch/habitat-sim)

### 5. BEHAVIOR-1K

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A large-scale benchmark for household activities and long-horizon embodied tasks.

**核心思想：** Provides a broad task taxonomy and evaluation setting for everyday activities.

**适用场景：** Long-horizon embodied tasks.

**局限：** Household tasks differ from industrial work and safety-critical deployment.

**开放状态：** Benchmark and simulator resources.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://behavior.stanford.edu/)

### 6. CALVIN

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A benchmark for language-conditioned long-horizon robot manipulation.

**核心思想：** Evaluates multi-step task execution and language grounding.

**适用场景：** Long-horizon manipulation.

**局限：** Task environment and action interface are benchmark-specific.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://calvin.cs.uni-freiburg.de/) · [代码仓库](https://github.com/mees/calvin)

### 7. EmbodiedCLBench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Continual Learning Benchmark`
**项目简介：** A benchmark for continual learning in self-evolving embodied agents through compositional generalization from basic tasks to unseen advanced tasks.

**核心思想：** Tests whether agents accumulate and recombine prior task experience, and whether added experience yields meaningful improvement.

**适用场景：** Continual learning and self-evolving embodied agents.

**局限：** Simulation benchmark results do not establish safe online learning on physical robots.

**开放状态：** Authors report code and dataset; verify artifacts/license.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://pku-value-lab.github.io/EmbodiedCLBench-homepage) · [论文/技术报告](https://arxiv.org/abs/2610.13021)

### 8. EmbodiedWorldBench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Long-horizon Embodied Agent Benchmark`
**项目简介：** A benchmark for long-horizon embodied agent execution across indoor, outdoor, and hybrid scenes, including navigation, search, dialogue, and dynamic events.

**核心思想：** Evaluates task traces and completion in multi-stage interactive environments, complementing short-horizon model benchmarks.

**适用场景：** Agent runtime, memory, tool use, long-horizon planning.

**局限：** Check benchmark version, scene access, scoring, and data leakage controls.

**开放状态：** Benchmark described in ABot-AgentOS paper; verify separate code release.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2607.10350)

### 9. Gazebo

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** An open-source robotics simulator with physics, sensors, and ROS integration.

**核心思想：** Useful for ROS-based system integration and robot simulation.

**适用场景：** Robot system simulation and integration.

**局限：** Physics/sensor fidelity depends on model and plugin configuration.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://gazebosim.org/) · [代码仓库](https://github.com/gazebosim/gz-sim)

### 10. Genesis

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A general-purpose physics simulation platform designed for robotics and embodied AI workloads.

**核心思想：** A newer simulation ecosystem focused on high-performance simulation and differentiable workflows.

**适用场景：** Robot simulation, synthetic data, policy training.

**局限：** Physics fidelity and feature maturity vary by simulator backend and task.

**开放状态：** Open-source project; check current license.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://genesis-world.readthedocs.io/) · [代码仓库](https://github.com/Genesis-Embodied-AI/Genesis)

### 11. Habitat Challenge

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A set of embodied navigation and rearrangement challenges built around Habitat.

**核心思想：** Useful for standardized navigation and embodied agent comparison.

**适用场景：** Navigation and rearrangement.

**局限：** Scores depend on challenge version and simulator configuration.

**开放状态：** Challenge resources.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://aihabitat.org/challenge/2023/)

### 12. Habitat-Sim

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A high-performance 3D simulator for embodied AI research.

**核心思想：** Common simulator for navigation and embodied agent research.

**适用场景：** Indoor navigation and embodied AI.

**局限：** Simulator task realism and robot dynamics scope differ from physical robots.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://aihabitat.org/) · [代码仓库](https://github.com/facebookresearch/habitat-sim)

### 13. iGibson

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A simulation environment for interactive household tasks and embodied AI.

**核心思想：** Provides interactive indoor environments for navigation and manipulation research.

**适用场景：** Household robotics and embodied tasks.

**局限：** Household domain and simulator assumptions need consideration.

**开放状态：** Open-source simulator.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://svl.stanford.edu/igibson/) · [代码仓库](https://github.com/StanfordVL/iGibson)

### 14. LIBERO

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A benchmark suite for lifelong robot learning and language-conditioned manipulation.

**核心思想：** Useful for evaluating knowledge transfer and continual learning in manipulation.

**适用场景：** Manipulation and lifelong learning.

**局限：** Benchmark success is not a direct measure of industrial readiness.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://libero-project.github.io/) · [代码仓库](https://github.com/Lifelong-Robot-Learning/LIBERO)

### 15. MuJoCo

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Physics Engine`
**项目简介：** A physics engine for robotics, biomechanics, and model-based control.

**核心思想：** A widely used efficient physics simulation engine.

**适用场景：** Robot dynamics, control, RL.

**局限：** Contact modeling and sim-to-real fidelity require task-specific validation.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://mujoco.org/) · [代码仓库](https://github.com/google-deepmind/mujoco)

### 16. NVIDIA Isaac Sim

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A robotics simulation application built on Omniverse for physically based simulation and synthetic data generation.

**核心思想：** A major industrial-grade simulation ecosystem for robot development.

**适用场景：** Robot simulation, synthetic data, digital twins.

**局限：** Compute requirements and licensing need review.

**开放状态：** Platform terms apply.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://developer.nvidia.com/isaac/sim) · [代码仓库](https://github.com/isaac-sim/IsaacSim)

### 17. OpenEQA

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Embodied Question Answering Benchmark`
**项目简介：** A benchmark for evaluating embodied agents' ability to answer questions about environments through embodied observation and exploration.

**核心思想：** Evaluates information gathering and environment understanding rather than static image QA alone.

**适用场景：** Embodied perception, active observation, memory, and spatial reasoning.

**局限：** Benchmark scores depend on simulator/scene split and question protocol; not a full task-execution benchmark.

**开放状态：** Public benchmark/code; inspect dataset terms.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/facebookresearch/open-eqa) · [论文/技术报告](https://open-eqa.github.io/)

### 18. PyBullet

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Physics Engine`
**项目简介：** A Python-accessible physics simulation engine commonly used in robotics and reinforcement learning.

**核心思想：** A lightweight entry point for robot dynamics and manipulation prototyping.

**适用场景：** Robot simulation and control prototyping.

**局限：** Not a substitute for validating high-fidelity contact and sensor behavior.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://pybullet.org/) · [代码仓库](https://github.com/bulletphysics/bullet3)

### 19. RoboCasa

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Simulator`
**项目简介：** A large-scale simulation benchmark for household robot manipulation.

**核心思想：** Useful for evaluating generalization across household tasks and scenes.

**适用场景：** Manipulation and task generalization.

**局限：** Simulation-only results require physical validation.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robocasa.ai/) · [代码仓库](https://github.com/robocasa/robocasa)

### 20. RoboMimic

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Dataset Tools`
**项目简介：** Tools and datasets for benchmarking robot learning from demonstrations.

**核心思想：** Supports consistent evaluation of imitation and offline learning methods.

**适用场景：** Imitation learning and offline RL.

**局限：** Dataset and task versions should be recorded.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robomimic.github.io/) · [代码仓库](https://github.com/ARISE-Initiative/robomimic)

### 21. RoboTwin 2.0

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Simulator`
**项目简介：** A benchmark for bimanual manipulation with diverse task and domain settings.

**核心思想：** Useful for evaluating generalization and robustness in dual-arm manipulation.

**适用场景：** Bimanual manipulation and sim-to-real research.

**局限：** Check version-specific task definitions and randomization protocol.

**开放状态：** Project resources.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robotwin-platform.github.io/)

### 22. SAPIEN

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A physics-rich simulation platform for articulated object manipulation and embodied AI.

**核心思想：** Useful for manipulation, articulation, and benchmark environments.

**适用场景：** Manipulation and articulated object tasks.

**局限：** Asset quality and simulator settings affect reproducibility.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://sapien.ucsd.edu/) · [代码仓库](https://github.com/haosulab/SAPIEN)

### 23. ThreeDWorld

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A 3D interactive physical simulation platform for embodied AI research.

**核心思想：** Useful for embodied perception, interaction, and physical reasoning studies.

**适用场景：** Embodied AI and interactive simulation.

**局限：** Task design and physics scope differ from dedicated robot simulators.

**开放状态：** Open-source research simulator.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://tdw.mit.edu/) · [代码仓库](https://github.com/threedworld-mit/tdw)

### 24. WAMology: What Matters in World Action Modeling?

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Empirical Study / Evaluation`
**项目简介：** A large-scale empirical study comparing WAM design choices across benchmarks and closed-loop trials.

**核心思想：** Moves WAM comparison from isolated architecture claims toward controlled ablations across core design choices.

**适用场景：** WAM architecture selection and evaluation design.

**局限：** Conclusions are bounded by selected models, benchmarks, compute budgets, and design.

**开放状态：** Research study; follow linked paper and artifacts.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://mbreuss.github.io/)

### 25. Webots

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** A robot simulator supporting multiple robot models, sensors, and controller interfaces.

**核心思想：** Useful for robotics education, prototyping, and system integration.

**适用场景：** Mobile robots, manipulators, multi-robot simulation.

**局限：** Simulation fidelity depends on models and configuration.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://cyberbotics.com/) · [代码仓库](https://github.com/cyberbotics/webots)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 仿真物理与真实接触差异
- 基准任务和成功标准不统一
- 长时任务评测成本高
- 数据泄漏和训练测试污染
- 安全、恢复和人工介入指标缺乏统一

## Questions for Technical Review｜阅读项目时建议追问

- 测试环境是否与训练环境隔离？
- 成功标准是否包含完整闭环和必要证据？
- 是否报告试验次数、失败分布和人工干预？
- 仿真结果是否有真机验证？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [EmbodiedCLBench](https://arxiv.org/abs/2610.13021)
- [REAL / REAL-Bench](https://github.com/Sage-PhysicalAI/REAL)
- [ManiSkill](https://maniskill.ai/)
- [Habitat](https://aihabitat.org/)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)