# Manipulation & Action Generation

> **Search focus:** Robot Manipulation and Action Generation: imitation learning, diffusion policies, grasping, tactile manipulation, bimanual control, and dexterous robotics.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 结构化抓取、取放和部分装配已有较成熟方案；开放物体、接触丰富操作、灵巧手和长时移动操作仍处研究与试点并行阶段。

操作研究从单一抓取和短时模仿学习扩展到多步骤操作、双臂协同、灵巧手、接触丰富任务和通用策略。VLA与Diffusion/Flow策略生成动作序列；WAM将未来状态与动作联系起来；触觉研究补足视觉对滑移、接触力和遮挡的不足。数据规模、动作接口和末端执行器差异仍决定迁移能力。

## Technology Evolution｜技术路线演进

1. Geometry-based grasping：基于点云、位姿和抓取候选。
2. Imitation learning：从遥操作示范学习动作。
3. Sequence policies：ACT、Diffusion Policy等预测动作块/序列。
4. Generalist VLA：融合视觉语言知识与多任务机器人数据。
5. Tactile / WAM manipulation：联合触觉、未来状态和动作反馈。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（17）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. DexJoCo

**首次公开：** `2026-05-15` · **论文：** `2026-05-15` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dexterous Manipulation Benchmark`
**项目简介：** A MuJoCo benchmark and toolkit with 11 task-oriented dexterous manipulation tasks, including tool use, bimanual coordination and long-horizon execution.

**核心思想：** Targets dexterous-hand capabilities not well represented by parallel-gripper benchmarks and provides a common evaluation pipeline.

**适用场景：** Dexterous hand policy evaluation and robustness testing.

**局限：** Simulation benchmark; does not establish real-robot performance or contact fidelity on hardware.

**开放状态：** Paper first submitted 2026-05-15; project page: https://dexjoco.github.io.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2605.16257)

### 2. UniDex

**首次公开：** `2026-03-23` · **论文：** `2026-03-23` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dexterous Robot Foundation Suite`
**项目简介：** A suite combining a dataset across eight dexterous hands, a unified Function-Actuator-Aligned action space, a VLA policy and a portable human-data capture setup.

**核心思想：** Maps functionally similar actuators into shared coordinates to enable cross-hand skill transfer from egocentric human data.

**适用场景：** Dexterous manipulation, tool use and cross-hand policy transfer.

**局限：** Human-to-robot retargeting and hand-specific calibration remain necessary; inspect supported hands and dataset terms.

**开放状态：** Paper first submitted 2026-03-23; artifact licenses require review.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2603.22264)

### 3. Amazon FAR-1 Manipulation

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Manipulation Policy / Research`
**项目简介：** A manipulation policy direction built on FAR-1, including logistics-oriented picking, scanning, and placing tasks.

**核心思想：** Connects a robot-native multimodal foundation model to a defined workcell workflow and evaluation over many unseen products.

**适用场景：** Logistics manipulation, object generalization, scanning and placement workflows.

**局限：** Results depend on the workcell, robot hardware, product distribution, and human intervention protocol.

**开放状态：** OFFICIAL RESEARCH RELEASE; verify deployment and artifact availability.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://far.amazon/blog/far-1-manipulation/)

### 4. AnyGrasp

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / SDK`
**项目简介：** A grasp detection system for generating 6-DoF grasps from point clouds.

**核心思想：** A practical reference for geometry-based grasp proposal and cluttered-scene grasping.

**适用场景：** Grasp detection and robotic picking.

**局限：** Check access terms, supported sensors, and commercial licensing.

**开放状态：** Code/SDK availability and license need verification.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://graspnet.net/anygrasp.html) · [代码仓库](https://github.com/graspnet/AnyGrasp)

### 5. Contact-GraspNet

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A 6-DoF grasp generation model that predicts grasps from point clouds.

**核心思想：** Useful for geometry-driven grasping baselines and grasp proposal generation.

**适用场景：** Grasping from RGB-D/point clouds.

**局限：** Grasp proposal quality depends on object geometry and sensor data.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://contactgraspnet.github.io/) · [代码仓库](https://github.com/NVlabs/contact_graspnet)

### 6. DexGraspNet

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset`
**项目简介：** A large-scale dataset for dexterous grasp synthesis and learning.

**核心思想：** Important resource for studying multi-finger grasp planning and dexterous manipulation.

**适用场景：** Dexterous hand grasping.

**局限：** Simulation and hand-model assumptions may differ from physical hardware.

**开放状态：** Dataset/code; inspect license.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://pku-epic.github.io/DexGraspNet/) · [代码仓库](https://github.com/PKU-EPIC/DexGraspNet)

### 7. Diffusion Policy

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Algorithm / Code`
**项目简介：** A visuomotor policy learning method that models action sequences with conditional diffusion.

**核心思想：** A widely used baseline for multimodal, high-dimensional robot action prediction.

**适用场景：** Manipulation, imitation learning, action sequence generation.

**局限：** Data quality, action horizon, and control frequency matter.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://diffusion-policy.cs.columbia.edu/) · [代码仓库](https://github.com/real-stanford/diffusion_policy)

### 8. FurnitureBench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A benchmark for real-world furniture assembly with robotic manipulation.

**核心思想：** Adds long-horizon, contact-rich assembly tasks to manipulation evaluation.

**适用场景：** Assembly and long-horizon manipulation.

**局限：** Real robot hardware and assembly task setup are demanding.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://clvrai.com/furniturebench/) · [代码仓库](https://github.com/clvrai/furniture-bench)

### 9. GraspNet-1Billion

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset / Benchmark`
**项目简介：** A large-scale dataset and benchmark for 6-DoF grasp detection.

**核心思想：** Provides standardized data and evaluation for general grasp detection.

**适用场景：** Grasp detection research.

**局限：** Synthetic/real data distribution and sensor assumptions matter.

**开放状态：** Dataset and benchmark terms apply.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://graspnet.net/)

### 10. LeRobot

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Framework / Dataset Tools`
**项目简介：** Hugging Face's open-source toolkit for real-world robotics, datasets, policies, and hardware integration.

**核心思想：** A practical bridge between robot data, policy training, and deployment.

**适用场景：** Data collection, imitation learning, robot policy deployment.

**局限：** Hardware support and policy maturity vary by version.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://huggingface.co/lerobot) · [代码仓库](https://github.com/huggingface/lerobot)

### 11. ManiSkill

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Simulator`
**项目简介：** A GPU-parallelized robotics simulator and benchmark suite for manipulation learning.

**核心思想：** Combines simulation throughput with standardized manipulation tasks.

**适用场景：** Manipulation RL, imitation learning, benchmarking.

**局限：** Benchmark success does not guarantee hardware deployment.

**开放状态：** Open-source project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://maniskill.ai/) · [代码仓库](https://github.com/haosulab/ManiSkill)

### 12. Meta-World

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark`
**项目简介：** A benchmark suite for multi-task and meta-reinforcement learning in robotic manipulation.

**核心思想：** Useful for comparing multi-task policy learning and task adaptation.

**适用场景：** Manipulation RL and meta-learning.

**局限：** Simulation tasks are simplified relative to real-world manipulation.

**开放状态：** Open-source benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://metaworld.farama.org/) · [代码仓库](https://github.com/Farama-Foundation/Metaworld)

### 13. RLBench

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Benchmark / Simulator`
**项目简介：** A benchmark and simulation environment for learning robotic manipulation tasks.

**核心思想：** Provides diverse language-conditioned manipulation tasks and demonstrations.

**适用场景：** Manipulation learning and task generalization.

**局限：** Task assets and simulation assumptions differ from real-world settings.

**开放状态：** Code and benchmark.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://sites.google.com/view/rlbench) · [代码仓库](https://github.com/stepjam/RLBench)

### 14. robomimic

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Framework`
**项目简介：** A framework for robot learning from demonstration datasets, including imitation and offline RL methods.

**核心思想：** Useful for controlled comparisons across imitation-learning algorithms.

**适用场景：** Demonstration learning and offline RL.

**局限：** Results depend on dataset quality and task setup.

**开放状态：** Open-source framework.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robomimic.github.io/) · [代码仓库](https://github.com/ARISE-Initiative/robomimic)

### 15. robosuite

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Simulation Framework`
**项目简介：** A modular simulation framework for robot learning and manipulation built around MuJoCo.

**核心思想：** Useful for building reproducible manipulation tasks and collecting simulation trajectories.

**适用场景：** Manipulation, grasping, multi-arm tasks.

**局限：** Simulation-to-real gap and asset quality need attention.

**开放状态：** Open-source framework.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robosuite.ai/) · [代码仓库](https://github.com/ARISE-Initiative/robosuite)

### 16. T-Rex: Tactile-Reactive Dexterous Manipulation

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Tactile Manipulation Policy / Dataset`
**项目简介：** A tactile-reactive manipulation project with tactile-rich data and a variable-rate mixture-of-transformers architecture.

**核心思想：** Addresses asynchronous high-frequency tactile signals alongside visual-language-action streams.

**适用场景：** Dexterous manipulation and tactile policy learning.

**局限：** Sensor setup and dataset coverage constrain transfer.

**开放状态：** Project page reports paper/code/data; verify each artifact.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://tactile-reactive-dexterous.github.io/)

### 17. TouchWAM

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Tactile World-Action Model`
**项目简介：** A predictive-and-reactive tactile dexterous WAM using cross-embodiment tactile representations, visual-tactile estimation, future prediction, and tactile reflex correction.

**核心思想：** Treats touch as a high-frequency action-relevant modality and corrects actions when measured contact differs from prediction.

**适用场景：** Dexterous manipulation and contact-rich action generation.

**局限：** Results depend on sensor protocol, hand embodiment, benchmark, and released artifacts.

**开放状态：** Recent technical report; verify linked data/checkpoints and license.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2612.09653)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 接触动力学和遮挡下状态估计
- 灵巧手高维动作空间
- 真实示范数据成本与覆盖
- 跨物体和跨末端执行器迁移
- 动作策略与安全控制器协同

## Questions for Technical Review｜阅读项目时建议追问

- 成功是抓起物体还是完整工序完成？
- 动作表示是否匹配机器人控制接口？
- 是否包含触觉、力觉和接触状态？
- 失败后如何识别滑移、卡滞和状态变化？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [TouchWAM (2026)](https://arxiv.org/abs/2612.09653)
- [T-Rex tactile-reactive manipulation](https://tactile-reactive-dexterous.github.io/)
- [Diffusion Policy](https://diffusion-policy.cs.columbia.edu/)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)