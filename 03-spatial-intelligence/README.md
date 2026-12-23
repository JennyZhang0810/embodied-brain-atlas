# Spatial Intelligence & Navigation

> **Search focus:** Embodied Navigation and Spatial Intelligence: visual-language navigation (VLN), 3D grounding, semantic mapping, cognitive maps, spatial memory, and active perception.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 语义导航与空间问答已有丰富仿真研究和部分真机验证；跨时段空间记忆、动态场景更新和开放世界长期导航仍在快速研究。

空间智能正从场景识别和语言问答，转向可持续维护的空间状态表示。研究包括3D场景理解、空间关系Grounding、语义地图、对象级记忆、语言/图像目标导航和长时空间记忆。认知地图开始融合地标、路线和全局地图，并利用历史轨迹与失败经验。开放词汇目标理解仍常与底层定位和运动控制分离。

## Technology Evolution｜技术路线演进

1. Geometric mapping：度量地图和几何空间表示。
2. Semantic mapping：对象、区域和语义标签关联地图。
3. Vision-language navigation：语言/图像目标驱动导航。
4. Object-centric spatial memory：记录对象位置、关系和历史变化。
5. Cognitive / active spatial intelligence：结合地标、路线、认知地图与主动观测。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

### 2026 navigation frontier signal

The navigation landscape now includes a distinct generalist VLM-to-navigation route. **LightNav-0** (2026-08) aligns pretrained VLM spatial intent with embodiment-specific trajectories through a shared token interface; **LightNav-0.5** (2026-12-03) scales Real2Sim2Real using procedurally generated worlds and substantially larger navigation interaction data. These should be compared with, not conflated with, earlier cross-embodiment visual policies such as GNM/ViNT/NoMaD, language-reasoning agents such as NavGPT, and memory-centric spatial systems such as BSC-Nav/HM-Nav.

## Key Projects & Models｜代表项目（23）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. LightNav-0.5 Flash

**首次公开：** `2026-12-22` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `On-device Generalist Navigation Model`
**项目简介：** A 0.8B-parameter lightweight LightNav-0.5 variant designed for on-robot inference. The official release reports around 92% of the parent model's average success rate with panoramic input.

**核心思想：** Distills generalist navigation capability into a smaller model for low-power edge deployment.

**适用场景：** On-device generalist navigation and latency-sensitive mobile robots.

**局限：** Vendor-reported results; distinguish benchmark input mode and device throughput.

**开放状态：** Official release announced 2026-12-22. The page offers trial access by contacting the vendor; public code and downloadable checkpoint were not confirmed.  
**许可证：** Proprietary / trial access; no public open-source license identified in the announcement.  
**来源链接：** [项目主页](https://www.lightorigins.cn/news/lightnav-0.5-flash)

### 2. LightNav-0.5

**首次公开：** `2026-12-03` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Generalist Embodied Navigation Model`
**项目简介：** A navigation model trained using Light World Engine, a procedural world-generation pipeline that scales Real2Sim2Real training environments and interaction data. It targets open-world navigation across tasks, environments, and robot embodiments.

**核心思想：** The release emphasizes scaling the diversity of training environments, not merely adding more episodes in existing scenes; the official report describes growth to 10,000+ environments and about 20,000 hours of post-training data.

**适用场景：** Open-world navigation, long-range outdoor navigation, cross-embodiment transfer, large-scale Real2Sim2Real training.

**局限：** Performance numbers are developer-reported on named benchmarks and should be compared only under matching protocols. Distinguish model results from the Light World Engine data-generation contribution.

**开放状态：** Official release announced 2026-12-03. Cloud API availability is described; public source code and downloadable checkpoint were not confirmed.  
**许可证：** Proprietary / API or trial access; do not label open source without a public license and source repository.  
**来源链接：** [项目主页](https://www.lightorigins.cn/blog/lightnav-0.5) · [代码仓库](https://github.com/lightorigins/LightNav-0.5)

### 3. LightNav-0

**首次公开：** `2026-08-31` · **论文：** `2026-08-31` · **正式发表：** `—`
**代码开放：** `2026 (GitHub repository; exact first commit/release date not independently confirmed)` · **权重开放：** `2026 (repository/model release; exact date and checkpoint terms require verification)`
**类型：** `Generalist Embodied Navigation Model`
**项目简介：** A compact generalist navigation model that elicits spatial intelligence from a pretrained VLM. It uses dual-channel pointing to express task/scene/embodiment-agnostic spatial intent and a residual vector-quantized action tokenizer to map that intent to embodiment-specific trajectories.

**核心思想：** Unifies instruction following, open-vocabulary object navigation, and visual tracking through a shared token interface, while targeting zero-shot transfer across tasks, scenes, and robot embodiments.

**适用场景：** Generalist embodied navigation, language/image goal grounding, open-vocabulary object navigation, visual tracking, cross-embodiment navigation research.

**局限：** Claims are tied to the paper's ten simulation settings and reported real-robot evaluations. Check robot adapters, action tokenizer, sensor assumptions, and checkpoint/license terms before adoption.

**开放状态：** PUBLIC GITHUB REPOSITORY AND PAPER; inspect repository license, checkpoint and deployment dependencies.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/lightorigins/LightNav-0) · [论文/技术报告](https://arxiv.org/abs/2608.30935)

### 4. Active Perception Beam Search

**首次公开：** `2026-04-25` · **论文：** `2026-04-25` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Active Perception / Informative Path Planning`
**项目简介：** A beam-search approach for selecting informative robot viewpoints and paths under exploration and sensing constraints.

**核心思想：** Combines node-wise beam search, expected information gain and orientation-aware graph construction to balance exploration and exploitation.

**适用场景：** Active perception, view planning and information-seeking mobile robotics.

**局限：** This is a planning method, not a foundation navigation model; task and graph assumptions matter.

**开放状态：** Paper first submitted 2026-04-25; journal publication metadata pending.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2604.23327)

### 5. X-Nav

**首次公开：** `2025-07-18` · **论文：** `2025-07-18` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Cross-embodiment End-to-end Navigation Policy`
**项目简介：** A two-stage framework that distills expert navigation policies across randomized wheeled and quadrupedal embodiments into a single visual/proprioceptive policy.

**核心思想：** Targets end-to-end cross-embodiment navigation without requiring a separately tuned embodiment-specific dynamics model at inference.

**适用场景：** Cross-embodiment mobile robot navigation and policy distillation.

**局限：** Accepted 2025 paper; scope is wheeled and quadrupedal mobile navigation, not semantic long-horizon planning by itself.

**开放状态：** Paper first submitted 2025-07-18; accepted October 2025 per manuscript.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2507.14731)

### 6. GNM: A General Navigation Model to Drive Any Robot

**首次公开：** `2022-10` · **论文：** `2022-10` · **正式发表：** `2023 (ICRA)`
**代码开放：** `2022-2023 (repository history requires exact verification)` · **权重开放：** `Public pretrained models linked by project page; exact release date not confirmed`
**类型：** `Cross-embodiment Visual Navigation Policy`
**项目简介：** A general-purpose goal-conditioned visual navigation policy trained on diverse robot datasets, designed to transfer across robots and environments.

**核心思想：** Established an early cross-embodiment navigation-model direction, learning a reusable visual navigation policy rather than building a separate model for each robot.

**适用场景：** Visual goal-conditioned navigation, cross-robot policy transfer, navigation foundation-model research.

**局限：** The original scope is visual goal-conditioned navigation; it is not equivalent to open-vocabulary semantic navigation or a full high-level embodied agent.

**开放状态：** PUBLIC RESEARCH PROJECT AND CODE; verify checkpoint and deployment dependencies.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://general-navigation-models.github.io/) · [论文/技术报告](https://sites.google.com/view/drive-any-robot) · [代码仓库](https://github.com/robodhruv/visualnav-transformer)

### 7. ORB-SLAM3

**首次公开：** `2020-07-23` · **论文：** `2020-07-23` · **正式发表：** `2021 (IEEE Transactions on Robotics)`
**代码开放：** `2021-12-22 (v1.0 release date in official README)` · **权重开放：** `未确认`
**类型：** `SLAM`
**项目简介：** A visual, visual-inertial, and multi-map SLAM system for monocular, stereo, and RGB-D cameras.

**核心思想：** Widely used visual SLAM reference for localization and mapping research.

**适用场景：** Visual SLAM and multi-map localization.

**局限：** Sensor calibration, environment texture, motion blur, and compute affect performance.

**开放状态：** Official source repository and paper are public. Check GPL-3.0 obligations before integrating into proprietary products.  
**许可证：** GPL-3.0 (official repository; review obligations before proprietary integration)  
**来源链接：** [项目主页](https://github.com/UZ-SLAMLab/ORB_SLAM3) · [论文/技术报告](https://arxiv.org/abs/2007.11898)

### 8. Nav2

**首次公开：** `2018-12-17` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Framework`
**项目简介：** The ROS 2 navigation stack for mobile robots, including planning, control, localization integration, and behavior trees.

**核心思想：** A production-oriented navigation baseline; distinguishes dependable navigation infrastructure from learned semantic navigation.

**适用场景：** Indoor/outdoor mobile robot navigation.

**局限：** Requires configuration, maps/localization stack, and robot-specific tuning.

**开放状态：** ROS 2 Navigation framework; initial Crystal release announced 2018-12-17. Current releases are tracked in the official repository.  
**许可证：** Apache-2.0 (ROS 2 Navigation2 package metadata; verify third-party dependencies separately)  
**来源链接：** [项目主页](https://docs.nav2.org/) · [代码仓库](https://github.com/ros-navigation/navigation2)

### 9. RTAB-Map

**首次公开：** `2013` · **论文：** `2013` · **正式发表：** `2013 (IEEE Transactions on Robotics; loop-closure paper)`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `SLAM / Mapping`
**项目简介：** An RGB-D, stereo, and lidar graph-based SLAM library with ROS integration.

**核心思想：** Useful for practical mapping and multi-sensor mobile robotics.

**适用场景：** RGB-D mapping, lidar mapping, ROS integration.

**局限：** Parameter tuning and sensor synchronization are important.

**开放状态：** Open-source since 2013. Official project page records papers and release history; component and ROS wrapper licenses should be checked separately.  
**许可证：** BSD (ROS package overview; confirm exact component/repository LICENSE for version used)  
**来源链接：** [项目主页](https://introlab.github.io/rtabmap/) · [代码仓库](https://github.com/introlab/rtabmap)

### 10. AI2-THOR

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulator`
**项目简介：** An interactive 3D environment for embodied AI research with object interactions and indoor navigation.

**核心思想：** Useful for testing semantic navigation and object-centric tasks.

**适用场景：** Indoor navigation and interaction.

**局限：** Visual/physics realism and task coverage differ from real sites.

**开放状态：** Open-source simulator.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://ai2thor.allenai.org/) · [代码仓库](https://github.com/allenai/ai2thor)

### 11. Amazon FAR-1 Navigation

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Navigation Model / Research`
**项目简介：** An open-world navigation model covering point, image, object, person-following, and language-conditioned navigation tasks.

**核心思想：** Extends navigation beyond fixed coordinate goals toward semantic goals and exploration in environments that are not fully pre-mapped.

**适用场景：** Open-world navigation research and comparison of semantic navigation task definitions.

**局限：** Benchmark and hardware conditions are specific to the release; do not infer universal navigation readiness.

**开放状态：** OFFICIAL RESEARCH RELEASE; check code/weight access separately.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://far.amazon/blog/far-1-navigation/)

### 12. BSC-Nav

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Spatial Cognition Framework`
**项目简介：** A brain-inspired navigation framework building structured spatial memory from egocentric trajectories and contextual cues.

**核心思想：** Combines landmark, route, and allocentric cognitive-map representations instead of purely reactive visual reasoning.

**适用场景：** Long-horizon navigation, semantic spatial memory, active embodied QA.

**局限：** Validate map maintenance, dynamic-scene updates, and transfer beyond reported tasks.

**开放状态：** Open-access research paper; inspect supplementary artifacts.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.nature.com/articles/s41467-026-74358-5)

### 13. ConceptGraphs

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Framework`
**项目简介：** Open-vocabulary 3D scene graphs built from RGB-D observations and foundation models.

**核心思想：** Useful for object-centric spatial memory and semantic scene representation.

**适用场景：** 3D scene understanding and object-goal navigation.

**局限：** Scene graph consistency and object identity tracking remain challenging.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://concept-graphs.github.io/) · [代码仓库](https://github.com/concept-graphs/concept-graphs)

### 14. GOAT-Bench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A benchmark for open-vocabulary object-goal navigation in diverse environments.

**核心思想：** Tests navigation toward semantically specified objects rather than only fixed coordinates.

**适用场景：** Object-goal navigation and embodied perception.

**局限：** Benchmark results depend on simulator, object categories, and scene splits.

**开放状态：** Benchmark and code.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://goat-bench.github.io/) · [代码仓库](https://github.com/Goat-bench/GoatBench)

### 15. Habitat-Lab

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Embodied AI Framework`
**项目简介：** A modular framework for embodied AI research, including navigation, rearrangement, and task evaluation in simulation.

**核心思想：** Important environment for reproducible embodied navigation and agent research.

**适用场景：** Navigation, rearrangement, embodied agents.

**局限：** Simulation results require careful transfer validation.

**开放状态：** Open-source research framework.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://aihabitat.org/) · [代码仓库](https://github.com/facebookresearch/habitat-lab)

### 16. HM-Nav

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Memory-Augmented Navigation`
**项目简介：** A human-like memory architecture combining multi-view perception, dynamic knowledge graphs, and experience-driven trajectory optimization.

**核心思想：** Uses accumulated semantic-spatial associations and failure experience to reduce repeated search.

**适用场景：** Long-term object navigation and spatial memory.

**局限：** Check stale-object handling, memory updates, and cross-environment transfer.

**开放状态：** Research paper; verify code/data access.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.nature.com/articles/s44172-026-00767-5)

### 17. NavGPT

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research`
**项目简介：** A language-model-based vision-and-language navigation agent.

**核心思想：** A reference for using LLM reasoning to interpret navigation instructions and observations.

**适用场景：** Vision-language navigation and embodied reasoning.

**局限：** Language reasoning does not replace low-level navigation and safety control.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://navgpt.github.io/) · [代码仓库](https://github.com/GengzeZhu/NavGPT)

### 18. NoMaD

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A goal-conditioned navigation model using diffusion-based action/waypoint prediction.

**核心思想：** Useful for goal-conditioned navigation in changing environments.

**适用场景：** Visual navigation and exploration.

**局限：** Results depend on training environments and robot configuration.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://general-navigation-models.github.io/) · [代码仓库](https://github.com/robodhruv/visualnav-transformer)

### 19. OpenBot

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Platform / Research`
**项目简介：** An open-source low-cost mobile robot platform for autonomy and robotics education/research.

**核心思想：** Useful bridge between algorithms and physical mobile robot prototyping.

**适用场景：** Mobile robot navigation and edge deployment.

**局限：** Low-cost platform capabilities differ from industrial robots.

**开放状态：** Open hardware/software; check component licenses.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.openbot.org/) · [代码仓库](https://github.com/ob-f/OpenBot)

### 20. REAL / REAL-Bench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Open-world Mobile Manipulation Agent / Benchmark`
**项目简介：** A sim-to-real-consistent framework for interactive open-world mobile manipulation, combining visual exploration, tools, and clarification of ambiguous instructions.

**核心思想：** Makes exploration and intent alignment part of embodied task execution.

**适用场景：** Open-world spatial reasoning and mobile manipulation.

**局限：** Reported real-world success is tied to the authors' robot and episode protocol.

**开放状态：** Public research repository; inspect code and license.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/Sage-PhysicalAI/REAL)

### 21. ViNT

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A general navigation model trained across diverse environments and robot platforms.

**核心思想：** Useful reference for cross-domain visual navigation policies.

**适用场景：** Visual navigation and waypoint prediction.

**局限：** Requires robot-specific control and localization integration.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://sites.google.com/view/visualnav-transformer) · [代码仓库](https://github.com/robodhruv/visualnav-transformer)

### 22. VLMaps

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Framework`
**项目简介：** A framework for building language-grounded maps from visual observations.

**核心思想：** Connects open-vocabulary visual features with robot navigation and spatial reasoning.

**适用场景：** Language-grounded navigation and semantic mapping.

**局限：** Map quality and grounding depend on perception backbone and scene coverage.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://vlmaps.github.io/) · [代码仓库](https://github.com/vlmaps/vlmaps)

### 23. VLN-CE

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Research`
**项目简介：** Continuous-environment vision-and-language navigation tasks and baselines.

**核心思想：** Helps separate language grounding from discrete graph navigation.

**适用场景：** Vision-language navigation evaluation.

**局限：** Benchmark protocol and simulator version must be recorded.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2004.02857) · [代码仓库](https://github.com/jacobkrantz/VLN-CE)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 部分可观测环境中的空间状态维护
- 对象身份与位置随时间变化
- 语义目标歧义和开放词汇Grounding
- 跨视角、跨楼层、跨站点空间记忆
- 空间推理与安全运动执行闭环

## Questions for Technical Review｜阅读项目时建议追问

- 空间表示是度量地图、拓扑图、场景图还是对象级记忆？
- 对象移动后记忆如何更新和失效？
- 语言目标如何Ground到具体空间对象？
- 长期任务能否避免重复搜索和关系漂移？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [BSC-Nav, Nature Communications (2026)](https://www.nature.com/articles/s41467-026-74358-5)
- [HM-Nav, Communications Engineering (2026)](https://www.nature.com/articles/s44172-026-00767-5)
- [FAR-1 Navigation](https://far.amazon/blog/far-1-navigation/)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)