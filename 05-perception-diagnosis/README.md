# Perception, Grounding & Diagnosis

> **Search focus:** Robot Perception and Grounding: multimodal perception, 3D scene understanding, object grounding, temporal state estimation, instrument reading, and anomaly diagnosis.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 通用检测、分割、OCR和多模态问答工具链相对成熟；具体设备异常诊断、时序状态判断和低误报应用仍依赖领域数据、校准和人工复核。

具身感知从单帧检测、分类和分割，扩展到多模态、对象级、空间化和时序化状态理解。VLM提升开放词汇识别能力，但工业诊断需要稳定读取局部证据、比较历史状态、理解设备上下文并给出可追溯结论。异常检测、OCR、深度/位姿、视频跟踪、触觉和多传感器融合是关联但不同的方向。看懂图片不等于可靠判断设备异常。

## Technology Evolution｜技术路线演进

1. Task-specific perception：检测、分割、OCR、深度和位姿。
2. Open-vocabulary perception：文本提示识别开放类别。
3. Multimodal grounding：融合图像、语言、几何和设备上下文。
4. Temporal state understanding：跨帧追踪状态和变化趋势。
5. Evidence-grounded diagnosis：将判断绑定局部证据、历史基线和置信度。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（14）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. FISHER / RMIS

**首次公开：** `2025-07-21` · **论文：** `2025-07-21` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Industrial Multimodal Time-series Foundation Model`
**项目简介：** A foundation model for representing industrial time-series signals across multiple modalities, accompanied by the RMIS benchmark.

**核心思想：** Uses teacher-student self-distillation over external audio/music data and studies transfer across industrial signal modalities and sampling rates.

**适用场景：** Industrial signal anomaly detection, fault diagnosis and multimodal time-series representation.

**局限：** Not a visual perception model; include as a supporting diagnostic intelligence resource, and inspect data/license terms.

**开放状态：** Paper first submitted 2025-07-21; authors report open-source release, verify repo and data terms.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2507.16696)

### 2. CIPHER

**首次公开：** `2025-06-10` · **论文：** `2025-06-10` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Hybrid VLA for Industrial Process Understanding and Control`
**项目简介：** A hybrid vision-language-action framework for manufacturing that combines a process expert, quantitative regression, retrieval-augmented knowledge and physics-informed reasoning.

**核心思想：** Addresses the gap between flexible foundation-model reasoning and the quantitative precision required in industrial processes.

**适用场景：** Industrial process monitoring, state interpretation, explanation and constrained machine actions.

**局限：** Demonstrated on a specific 3D-printer process; not a general industrial anomaly-diagnosis model.

**开放状态：** Paper first submitted 2025-06-10; commercial-grade claims are paper-described, deployment scope is narrow.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2506.08462)

### 3. AnomalyCLIP

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Anomaly Detection Model`
**项目简介：** A CLIP-based anomaly detection approach that learns object-agnostic representations for zero-shot anomaly localization.

**核心思想：** Targets generalizable anomaly representations rather than relying only on normal/defect labels for each category.

**适用场景：** Zero-shot industrial anomaly detection and localization.

**局限：** Generalization is bounded by training data, object types, and image acquisition conditions.

**开放状态：** Public research repository/paper; verify license.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/zqhang/AnomalyCLIP) · [论文/技术报告](https://arxiv.org/abs/2310.18961)

### 4. AnomalyGPT

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Multimodal Anomaly Diagnosis Model`
**项目简介：** A multimodal large-language-model approach for industrial anomaly detection and explanation, combining visual anomaly evidence with language-based reasoning.

**核心思想：** Connects anomaly localization and natural-language explanation, illustrating the move from anomaly scores toward evidence-grounded diagnosis.

**适用场景：** Industrial visual anomaly detection, defect description, anomaly reasoning.

**局限：** Performance and reliability depend on domain, anomaly types, reference data, and evaluation protocol; not a substitute for calibrated inspection systems.

**开放状态：** Research code/paper; verify current maintenance and license.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/CASIA-IVA-Lab/AnomalyGPT) · [论文/技术报告](https://arxiv.org/abs/2308.15366)

### 5. Depth Anything V2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A monocular depth estimation model family with strong generalization.

**核心思想：** Useful as a perception component for scene geometry and spatial reasoning.

**适用场景：** Depth estimation and 3D scene understanding.

**局限：** Monocular depth scale ambiguity and domain shift remain.

**开放状态：** Code and weights.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://depth-anything-v2.github.io/) · [代码仓库](https://github.com/DepthAnything/Depth-Anything-V2)

### 6. FoundationPose

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A foundation model for 6D object pose estimation and tracking.

**核心思想：** Useful for object-centric localization and manipulation grounding.

**适用场景：** 6D pose estimation and tracking.

**局限：** Object registration, sensor calibration, and domain shift matter.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://nvlabs.github.io/FoundationPose/) · [代码仓库](https://github.com/NVlabs/FoundationPose)

### 7. GroundingDINO

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** Open-set object detection grounded by text prompts.

**核心思想：** Useful for flexible object localization before downstream robot interaction.

**适用场景：** Open-vocabulary detection and grounding.

**局限：** Prompt sensitivity and precise geometry require additional processing.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/IDEA-Research/GroundingDINO)

### 8. Open3D

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Perception / Grounding Resource`
**项目简介：** An open-source library for point-cloud, mesh, registration, and 3D geometry processing.

**核心思想：** Provides reusable geometry primitives for spatial perception and grounding pipelines.

**适用场景：** Point-cloud processing, registration, 3D visualization, and geometry workflows.

**局限：** A geometry library is not a complete perception or navigation model.

**开放状态：** PUBLIC REPOSITORY; verify license and version.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/isl-org/Open3D)

### 9. PCL (Point Cloud Library)

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Perception / Grounding Resource`
**项目简介：** A library for point-cloud filtering, registration, segmentation, and 3D feature extraction.

**核心思想：** A mature geometry-processing toolkit for spatial perception pipelines.

**适用场景：** Point-cloud processing and geometric perception.

**局限：** API/dependency complexity and sensor calibration require attention.

**开放状态：** PUBLIC OPEN-SOURCE PROJECT; inspect license and build requirements.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/PointCloudLibrary/pcl)

### 10. RoboPoint

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `3D Grounding Model`
**项目简介：** A vision-language model that grounds natural-language instructions to 3D points for robotic manipulation.

**核心思想：** Connects language instructions to actionable spatial locations rather than only object labels or bounding boxes.

**适用场景：** 3D grounding and manipulation target localization.

**局限：** Grounding accuracy depends on camera geometry, point-cloud quality, and object visibility.

**开放状态：** Public research project; verify code and license.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/wentaoyuan/RoboPoint) · [论文/技术报告](https://robo-point.github.io/)

### 11. Segment Anything 2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A promptable segmentation model for images and videos.

**核心思想：** Useful for object masks, tracking-assisted perception, and data annotation.

**适用场景：** Segmentation and video object tracking.

**局限：** Masks alone do not provide metric geometry or semantic state.

**开放状态：** Code and model; license per release.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://ai.meta.com/sam2/) · [代码仓库](https://github.com/facebookresearch/sam2)

### 12. SpatialVLM

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Spatial Reasoning VLM`
**项目简介：** A vision-language model direction focused on metric and relational spatial reasoning from visual observations.

**核心思想：** Represents the transition from semantic image understanding toward explicit spatial reasoning useful for embodied tasks.

**适用场景：** Spatial question answering, object relations, embodied scene understanding.

**局限：** Spatial language answers should be checked against geometric measurements and robot coordinate frames.

**开放状态：** Research project; verify exact canonical paper and code availability.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2401.08540)

### 13. Tactile Perception / TACTO

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Perception / Grounding Resource`
**项目简介：** A vision-based tactile sensing simulator for generating tactile observations in robot learning.

**核心思想：** Extends visual perception into contact-state and tactile feedback research.

**适用场景：** Tactile perception, contact-rich manipulation, and sim-to-real studies.

**局限：** Simulation fidelity and sensor-specific calibration affect transfer to physical tactile sensors.

**开放状态：** PUBLIC REPOSITORY; verify maintenance and license.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/facebookresearch/tacto)

### 14. WinCLIP

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Zero-/Few-shot Anomaly Detection`
**项目简介：** A CLIP-based method for zero- and few-shot industrial anomaly classification and segmentation.

**核心思想：** Shows how vision-language pretraining can reduce dependence on large task-specific anomaly datasets.

**适用场景：** Industrial defect detection and segmentation.

**局限：** Prompt design, category coverage, and domain shift affect performance; inspect benchmark and data conditions.

**开放状态：** Public research code and paper; check license.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://github.com/caoyunkang/WinClip) · [论文/技术报告](https://arxiv.org/abs/2303.14814)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 小目标、反光、遮挡、低照度和视角变化
- OCR/仪表读数可靠性
- 异常样本稀缺与类别不平衡
- 跨时间状态一致性和误报漏报权衡
- 证据可追溯与人工复核

## Questions for Technical Review｜阅读项目时建议追问

- 输出是类别、数值、位置、状态还是诊断结论？
- 判断基于单帧还是时间窗口？
- 能否定位证据区域并提供复核依据？
- 如何区分正常波动、瞬时异常和持续异常？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [AnomalyGPT](https://arxiv.org/abs/2308.15366)
- [AnomalyCLIP](https://arxiv.org/abs/2310.18961)
- [SpatialVLM](https://arxiv.org/abs/2401.08540)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)