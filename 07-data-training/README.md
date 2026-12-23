# Robot Data & Training

> **Search focus:** Robot Learning Data and Training: robot demonstration datasets, teleoperation, human egocentric video, UMI data, synthetic data, and cross-embodiment training.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 公开数据集和工具链显著增多，采集方式日益多样；统一动作协议、质量控制、许可追踪和跨本体可迁移性仍不成熟。

具身数据生态从少量单本体遥操作示范扩展到跨本体轨迹、人类第一视角视频、UMI采集、仿真和合成示范。数据小时数不等于有效动作监督：同步视觉、本体状态、动作、触觉、任务语义和成功标签决定训练价值。跨本体标准化、数据许可和人类视频到机器人动作迁移是核心议题。

## Technology Evolution｜技术路线演进

1. Single-robot demonstrations：单本体遥操作和模仿学习数据。
2. Multi-task datasets：跨任务和场景示范。
3. Cross-embodiment datasets：不同机器人统一格式和动作映射。
4. Human egocentric video：学习物理交互先验。
5. Synthetic / simulation data：仿真、生成和重放扩大覆盖。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（10）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. TacClaw-Infinity

**首次公开：** `2026-10-14` · **论文：** `2026-10-14` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Vision-Tactile-Language-Action Dataset`
**项目简介：** A large-scale structured dataset collected with a tactile-enabled UMI-style handheld interface, synchronizing visual observations, fingertip tactile signals and end-effector trajectories.

**核心思想：** Adds contact-centric segmentation, subtask descriptions and spatial grounding to large-scale tactile manipulation demonstrations.

**适用场景：** Tactile manipulation, cross-embodiment policy learning and VTLA pretraining.

**局限：** Dataset scale and cross-embodiment claims are author-reported; verify access, privacy, splits and license.

**开放状态：** Paper first submitted 2026-10-14; dataset release/license requires verification.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2610.20320)

### 2. Hy-Embodied-0.5-VLA-UMI Dataset

**首次公开：** `2026-06-15` · **论文：** `2026-06-15` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `Not applicable`
**类型：** `UMI Human Demonstration Dataset`
**项目简介：** The dataset artifact associated with Tencent's Hy-Embodied-0.5-VLA stack, providing UMI-collected human demonstrations for dexterous manipulation and VLA learning.

**核心思想：** Provides synchronized human-collected manipulation demonstrations for training and evaluating VLA policies, connecting data collection with the model's action representation.

**适用场景：** UMI-based VLA training, dexterous manipulation, cross-embodiment learning and robot data research.

**局限：** Dataset card and artifact terms govern access and use; inspect exact version, splits, sensor schema and any restrictions before training or redistribution.

**开放状态：** Official Tencent Hugging Face dataset card identified; dataset-specific access and license terms apply.  
**许可证：** Dataset card reports artifact-specific license; verify current card terms before reuse or redistribution.  
**来源链接：** [项目主页](https://huggingface.co/datasets/tencent/Hy-Embodied-0.5-VLA-Data) · [论文/技术报告](https://arxiv.org/abs/2606.14409) · [代码仓库](https://github.com/Tencent-Hunyuan/HY-Embodied)

### 3. AIRoA MoMa 5k

**首次公开：** `2025-09` · **论文：** `2025-09` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Real-world Mobile Manipulation Dataset`
**项目简介：** A task-structured real-robot mobile-manipulation dataset with 1.18M primitive-action episodes, 180M+ frames and about 5,025 recorded hours in its public release.

**核心思想：** Preserves primitive actions and higher-level task sequence metadata alongside RGB, robot state, base actions, force-torque history and end-effector pose.

**适用场景：** Mobile manipulation policy training and long-horizon task learning.

**局限：** Dataset card describes success-only/train-only public artifact; check terms and collection embodiment.

**开放状态：** Public dataset card; dataset-specific terms apply.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://huggingface.co/datasets/airoa-org/airoa-moma-5k) · [论文/技术报告](https://arxiv.org/abs/2509.25032)

### 4. AgiBot World

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset`
**项目简介：** A large-scale dataset and benchmark initiative for robot manipulation and embodied learning.

**核心思想：** Important industry dataset effort with real robot trajectories and task diversity.

**适用场景：** Generalist manipulation and data-centric robotics.

**局限：** Coverage, licenses, and evaluation protocol should be inspected per release.

**开放状态：** Check release-specific dataset terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://agibot-world.com/) · [代码仓库](https://github.com/OpenDriveLab/AgiBot-World)

### 5. ALOHA Dataset

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset / Platform`
**项目简介：** Bimanual teleoperation platform and demonstrations supporting imitation learning research.

**核心思想：** A reproducible data collection reference for bimanual manipulation.

**适用场景：** Bimanual imitation learning.

**局限：** Task set and hardware are specialized.

**开放状态：** Code and data resources.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://tonyzhaozh.github.io/aloha/) · [代码仓库](https://github.com/tonyzhaozh/aloha)

### 6. BridgeData V2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset`
**项目简介：** A dataset of robot manipulation demonstrations collected across diverse objects and environments.

**核心思想：** Useful for imitation learning and language-conditioned manipulation research.

**适用场景：** Manipulation policy learning.

**局限：** Dataset/task distribution differs from industrial workcells.

**开放状态：** Dataset page; inspect terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://rail-berkeley.github.io/bridgedata/)

### 7. DROID

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset`
**项目简介：** A large-scale in-the-wild robot manipulation dataset with diverse scenes and tasks.

**核心思想：** Useful for studying data diversity, teleoperation, and real-world manipulation generalization.

**适用场景：** Manipulation learning and data scaling.

**局限：** Dataset composition and robot setup should be inspected before use.

**开放状态：** Dataset access and license conditions apply.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://droid-dataset.github.io/)

### 8. Open X-Embodiment

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset / Ecosystem`
**项目简介：** A large cross-embodiment robotics dataset and collaborative effort for generalist robot learning.

**核心思想：** Important reference for cross-robot data standardization and generalist policy training.

**适用场景：** Multi-robot policy learning.

**局限：** Dataset heterogeneity and embodiment/action alignment are central challenges.

**开放状态：** Dataset and research.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robotics-transformer-x.github.io/) · [代码仓库](https://github.com/google-deepmind/open_x_embodiment)

### 9. RoboNet

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Dataset`
**项目简介：** A multi-robot dataset for learning robot manipulation from diverse experiences.

**核心思想：** Early reference for multi-robot learning and data aggregation.

**适用场景：** Cross-robot representation learning.

**局限：** Dataset age and sensor/action heterogeneity limit direct reuse.

**开放状态：** Research dataset.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robotics.cs.washington.edu/robust/)

### 10. UMI

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Data Collection Method`
**项目简介：** A low-cost universal manipulation interface for collecting human demonstrations transferable to robot policies.

**核心思想：** Important data collection method for scaling manipulation demonstrations without teleoperating every robot.

**适用场景：** Human demonstration capture and policy learning.

**局限：** Transfer requires calibration, embodiment mapping, and task constraints.

**开放状态：** Hardware/software resources; verify terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://umi-gripper.github.io/)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 动作与观测时间同步
- 不同本体坐标系和控制频率对齐
- 数据质量、标签和失败样本覆盖
- 人类视频到机器人动作的本体鸿沟
- 授权、隐私和数据可追溯治理

## Questions for Technical Review｜阅读项目时建议追问

- 数据包含哪些同步模态？
- 是否跨本体，动作空间如何标准化？
- 是否覆盖失败、恢复和异常状态？
- 许可是否允许训练、再分发和商用？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [Open X-Embodiment](https://robotics-transformer-x.github.io/)
- [DROID dataset](https://droid-dataset.github.io/)
- [2026 robot VLA/WAM research and data economy overview](https://research.nvidia.com/labs/srl/projects/vla-iclr-2027/)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)