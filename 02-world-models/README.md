# World Models & Predictive Intelligence

> **Search focus:** World Models for Robotics: video prediction, latent dynamics, action-conditioned prediction, World-Action Models (WAM), and predictive robot control.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 前沿研究活跃，模型和数据规模快速增长；闭环控制收益、物理一致性、实时推理和跨场景迁移仍是主要验证门槛。

世界模型正从以视频生成质量为主，转向强调动作条件预测、物理一致性和下游控制收益。WAM设计包括先预测未来视频再推断动作、联合预测视频与动作、以及仅在潜空间预测动态。人类第一视角视频、跨本体数据和触觉信号正在成为新数据来源。生成合理画面不等于准确预测动作的物理后果。

## Technology Evolution｜技术路线演进

1. Video prediction：从视频学习时空表征和未来帧。
2. Latent dynamics：在潜状态空间学习环境变化。
3. Action-conditioned prediction：以动作作为条件预测干预后的状态。
4. Joint WAM：联合预测未来观察和机器人动作。
5. Actionable world models：检验预测是否改善规划、执行、恢复和数据选择。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（16）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. World Pilot

**首次公开：** `2026-06-10` · **论文：** `2026-06-10` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `WAM-guided VLA Framework`
**项目简介：** Augments a VLA policy with world-action priors through latent steering of perception and action steering of the action generator.

**核心思想：** Uses predicted scene evolution and anticipated trajectories as priors, rather than requiring the WAM to directly control the robot.

**适用场景：** WAM-to-VLA integration and manipulation under visual/geometry shifts.

**局限：** Framework rather than standalone foundation model; reported results are protocol-specific.

**开放状态：** Research paper first submitted 2026-06-10; verify artifacts.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://world-pilot.github.io/) · [论文/技术报告](https://arxiv.org/abs/2606.12403)

### 2. FAWAM

**首次公开：** `2026-06-07` · **论文：** `2026-06-07` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Force-aware World-Action Model`
**项目简介：** A force-aware WAM that encodes historical six-axis force/torque, jointly predicts future actions and end-effector wrenches, and uses predicted wrench trajectories for online residual correction.

**核心思想：** Brings force/torque into perception, prediction and closed-loop execution rather than treating force as an auxiliary input only.

**适用场景：** Contact-rich manipulation and force-aware action prediction.

**局限：** Results are tied to the reported contact-rich tasks, force sensors and robot setup; not a general-purpose manipulation result.

**开放状态：** Paper first submitted 2026-06-07; verify code and weights.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2606.08555)

### 3. Motus

**首次公开：** `2025-12-16` · **论文：** `2026-03` · **正式发表：** `—`
**代码开放：** `2025-12-16` · **权重开放：** `2025-12-16`
**类型：** `Unified Latent Action World Model`
**项目简介：** A unified latent-action world model that learns action-conditioned dynamics and supports robot behavior modeling.

**核心思想：** Uses latent actions to connect video/world modeling with robot action semantics, rather than treating future-frame generation as the only target.

**适用场景：** World modeling, latent action learning and robot policy initialization.

**局限：** CVPR 2026 publication does not by itself establish general real-robot control readiness; inspect code and task protocol.

**开放状态：** CVPR 2026 paper; exact conference date and artifact release should be verified.  
**许可证：** Apache-2.0 (official GitHub repository license; verify third-party component/data terms separately)  
**来源链接：** [项目主页](https://github.com/thu-ml/Motus) · [论文/技术报告](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf)

### 4. ACE Robotics Kairos 3.2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Agent-native World-Action Model`
**项目简介：** A world-action model project emphasizing first-person video pretraining, hierarchical instructions, in-context learning, and robot execution.

**核心思想：** Investigates whether human demonstration video can provide context for adapting to new robot tasks without updating model weights.

**适用场景：** Few-shot manipulation, cross-embodiment research, and agent-to-robot policy interfaces.

**局限：** Reported success rates depend on the exact robot, agent, task, and evaluation protocol; inspect repository release and license before reuse.

**开放状态：** PUBLIC REPOSITORY / OFFICIAL ANNOUNCEMENT; verify model and dataset terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.acerobotics.com/en/news/303.html) · [代码仓库](https://github.com/kairos-agi/kairos32)

### 5. DreamerV3

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Algorithm / Code`
**项目简介：** A model-based reinforcement-learning algorithm that learns a world model and improves behavior through imagined experience.

**核心思想：** A foundational, reproducible reference for latent world models and planning through imagined rollouts.

**适用场景：** Model-based RL and control.

**局限：** Not a robotics foundation model; task and observation design remain important.

**开放状态：** Code available; check dependencies.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://danijar.com/project/dreamerv3/) · [代码仓库](https://github.com/danijar/dreamerv3)

### 6. DreamZero

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World-Action Model`
**项目简介：** A joint-prediction WAM research system built on a pretrained video backbone, predicting future observations and robot actions.

**核心思想：** Connects future video prediction with robot action generation.

**适用场景：** WAM architecture and manipulation policy research.

**局限：** Scores depend on benchmark version, training data, embodiment, and protocol.

**开放状态：** Research project; verify code, weights, and license.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://dreamzero0.github.io/)

### 7. Dyna-2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World-Action Model`
**项目简介：** A WAM pretrained on more than one million hours of egocentric human video, with reported scaling behavior and human-to-robot transfer.

**核心思想：** Tests whether human video can provide scalable physical-interaction priors for robot action prediction.

**适用场景：** Human-video pretraining and WAM scaling research.

**局限：** Claims are developer-reported; inspect task definitions, robot protocols, and independent replication.

**开放状态：** Official research announcement; code/weights access requires separate verification.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.dyna.co/dyna-2)

### 8. GAIA-1

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World Model`
**项目简介：** A generative world model for autonomous driving that predicts future video conditioned on actions and other inputs.

**核心思想：** A domain-specific example of action-conditioned video prediction in a physical environment.

**适用场景：** Driving world models and action-conditioned generation.

**局限：** Driving domain assumptions do not directly transfer to manipulation.

**开放状态：** Research announcement.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://wayve.ai/thinking/introducing-gaia1/)

### 9. Genie

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World Model`
**项目简介：** A generative interactive environment model that creates controllable virtual worlds from visual inputs.

**核心思想：** Relevant to the idea of learning interactive environments and using generated worlds for agent training.

**适用场景：** Interactive environment generation and world-model research.

**局限：** Generated environments are not automatically physically faithful simulators.

**开放状态：** Research announcement; access conditions vary.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/)

### 10. Horizon HWM-0

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World Foundation Model`
**项目简介：** A unified embodied model direction combining embodied understanding, world-state prediction, and action prediction.

**核心思想：** Explores joint learning from human egocentric video, robot data, and simulation experience.

**适用场景：** World modeling, action-conditioned prediction, cross-source embodied pretraining.

**局限：** Human video priors must be grounded in robot action spaces and validated through real-robot experiments.

**开放状态：** PROJECT PAGE / TECHNICAL REPORT; verify code and checkpoint availability.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2612.24933) · [代码仓库](https://horizonrobotics.github.io/HWM/)

### 11. MuZero

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Algorithm / Research`
**项目简介：** A model-based planning method that learns dynamics and value/reward representations without reconstructing the full observation.

**核心思想：** Useful conceptual foundation for learned dynamics and planning.

**适用场景：** Planning and model-based decision making.

**局限：** Original demonstrations are game domains; robotics transfer requires substantial adaptation.

**开放状态：** Paper available.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/1911.08265)

### 12. NVIDIA Cosmos

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World Model Platform`
**项目简介：** A family of world foundation models and tools for generating and reasoning about physical-world video data.

**核心思想：** Connects world-model research with synthetic data and physical AI development workflows.

**适用场景：** World simulation, synthetic data, robotics development.

**局限：** Generated video realism does not by itself guarantee physical or action consistency.

**开放状态：** Check individual model and dataset terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.nvidia.com/en-us/ai/cosmos/) · [代码仓库](https://github.com/NVIDIA/Cosmos)

### 13. NVIDIA GR00T 2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World-Action Model`
**项目简介：** A World-Action Model that jointly predicts future video and robot actions, with research on cross-embodiment transfer and long-horizon manipulation.

**核心思想：** Uses predicted future visual states together with action generation to model how physical interactions unfold.

**适用场景：** Humanoid and robot manipulation research, action-conditioned prediction, and agent-to-policy orchestration.

**局限：** Reported metrics are tied to NVIDIA's robots, tasks, data, and evaluation protocol; do not compare directly with unrelated benchmarks.

**开放状态：** OFFICIAL MODEL/RESEARCH RELEASE; verify exact checkpoint and license terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://research.nvidia.com/labs/gear/gr00t-2/)

### 14. Runway Praxis-1

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Video-to-Action World-Action Model`
**项目简介：** A video foundation model adapted to robot control through a separate action expert that predicts robot actions alongside future video.

**核心思想：** Transfers video pretraining into action-conditioned future prediction and robot control.

**适用场景：** World-action model research and video-pretraining transfer to manipulation.

**局限：** Future visual prediction errors can affect action quality; results depend on robot adapters and benchmark setup.

**开放状态：** OFFICIAL RESEARCH PAGE; verify current weights and code release terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://runway.com/research/praxis-1-video-pretraining-to-robot-control) · [代码仓库](https://runway.com/product/robotics)

### 15. V-JEPA 2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / Research`
**项目简介：** A video-based world model trained to learn physical dynamics and support planning-oriented prediction.

**核心思想：** Important research direction for learning world representations from video rather than only labeled robot trajectories.

**适用场景：** Physical prediction and world-model research.

**局限：** Representation quality and downstream robot action grounding remain separate problems.

**开放状态：** Code and model availability by release.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://ai.meta.com/research/vjepa/) · [代码仓库](https://github.com/facebookresearch/vjepa2)

### 16. WorldMemory

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Memory-Augmented World-Action Model`
**项目简介：** A WAM architecture that uses a recurrent visual memory to support both historical recall and future-scene prediction, then generates robot actions from a bounded memory representation.

**核心思想：** Unifies past-state recall and future prediction inside a visual dynamics model, targeting long-horizon manipulation where earlier events affect later actions.

**适用场景：** Long-horizon manipulation, history-dependent action selection, memory-augmented world modeling.

**局限：** Reported benchmark and real-robot results are tied to the authors' tasks and protocols; inspect the public project release, training data, and checkpoint terms.

**开放状态：** RECENT RESEARCH PROJECT (December 2026); project page and artifact availability should be rechecked.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://worldmemory-anonymous.github.io/)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

A further emerging direction is **memory-augmented WAM**: models such as WorldMemory explicitly connect historical recall with future-state prediction. This matters because long-horizon tasks may depend on events that occurred many steps earlier, not only the current observation. It remains an early research direction and should be evaluated separately from short-horizon predictive control.

## Open Challenges｜尚未解决的问题

- 长时预测误差累积
- 视觉合理性与物理正确性不一致
- 动作与视频时间尺度对齐
- 闭环推理延迟和算力开销
- 视频/仿真先验向真实本体迁移

## Questions for Technical Review｜阅读项目时建议追问

- 预测对象是像素、潜变量、几何还是对象级状态？
- 动作是输入条件、预测输出还是联合生成模态？
- 预测误差如何影响闭环控制？是否估计不确定性？
- 收益是否体现在真实任务而非仅视频质量？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [WAM design overview](https://developer.nvidia.com/blog/pretrained-to-imagine-fine-tuned-to-act-the-rise-of-world-action-models/)
- [WAMology empirical study](https://mbreuss.github.io/)
- [World Models for Embodied Intelligence survey](https://arxiv.org/abs/2609.16697)
- [Dyna-2](https://www.dyna.co/dyna-2)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)