# Embodied Foundation Models

> **Search focus:** Embodied Foundation Models: Robotics VLM, Vision-Language-Action (VLA), robot foundation models, generalist robot policies, and cross-embodiment learning.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 快速发展；部分操作任务已有开源基线和限定场景真机验证，跨本体、长时任务和开放环境泛化尚未普遍成熟。

该领域已从将视觉语言模型接上动作头的早期VLA探索，发展到VLM-conditioned VLA、通用策略、Diffusion/Flow动作生成、Action-native预训练及WAM协同等多条路线并行。开源模型和跨本体数据显著改善了可复现性，但性能仍依赖数据分布、动作空间、本体适配和闭环评测。理解指令不等于能在未见环境中稳定完成长时物理任务。

## Technology Evolution｜技术路线演进

1. Task-specific imitation policies：围绕单任务/单本体训练行为克隆策略。
2. VLM-conditioned policies：用视觉语言表征理解开放词汇指令并映射为动作。
3. Generalist VLA：跨任务和数据集训练统一策略。
4. Action-native / flow-based policies：把动作作为原生模态联合建模。
5. WAM-connected policies：联合预测未来状态与动作，引入物理动态先验。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（26）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. RynnBrain 1.1

**首次公开：** `2026-07-16` · **论文：** `2026-07-16` · **正式发表：** `—`
**代码开放：** `2026-07-16` · **权重开放：** `2026-07-16`
**类型：** `Embodied Foundation Model Family / VLA Variants`
**项目简介：** A 2B, 9B, and 122B-A10B embodied foundation-model family with spatiotemporal grounding and physically grounded reasoning; includes RynnBrain-VLA variants using a unified cross-embodiment action space.

**核心思想：** Extends the earlier RynnBrain family with contact-point prediction, native 3D grounding for selected sizes, and cross-embodiment VLA variants.

**适用场景：** Embodied perception, localization, 3D grounding, planning, and robot policy initialization.

**局限：** Reported results are tied to the authors' benchmarks and robot setups. Compare the foundation model and post-trained VLA variants as separate interfaces.

**开放状态：** 2026 TECHNICAL REPORT; verify exact code, checkpoint, and license availability.  
**许可证：** Apache-2.0 (official repository; check each Hugging Face/ModelScope artifact card for model-specific terms)  
**来源链接：** [项目主页](https://github.com/alibaba-damo-academy/RynnBrain) · [论文/技术报告](https://arxiv.org/abs/2607.17977)

### 2. Hy-Embodied-VLM-1.0

**首次公开：** `2026-07-15` · **论文：** `2026-07-15` · **正式发表：** `—`
**代码开放：** `2026-07-15` · **权重开放：** `2026-07-15`
**类型：** `Embodied VLM`
**项目简介：** Tencent Robotics X embodied VLM using a mixture-of-experts design, organized around action-relevant state understanding, action-transition reasoning, and sequential adaptive reasoning.

**核心思想：** Action-centric embodied understanding, rather than image captioning alone.

**适用场景：** Embodied scene understanding and physical-world agent perception.

**局限：** A VLM is not a low-level controller; verify downstream action interfaces and model terms.

**开放状态：** Weights and inference code are provided on Hugging Face; official repository includes Transformers and vLLM inference guidance.  
**许可证：** Check the model card for artifact-specific license terms; repository and model weights must be reviewed separately.  
**来源链接：** [项目主页](https://huggingface.co/tencent/Hy-Embodied-VLM-1.0) · [论文/技术报告](https://arxiv.org/abs/2607.12894) · [代码仓库](https://github.com/Tencent-Hunyuan/HY-Embodied)

### 3. RynnVLA-002

**首次公开：** `2026-07` · **论文：** `2026-07` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Vision-Language-Action Model Variant`
**项目简介：** A VLA variant in the RynnBrain research family, reported as a post-trained model for robot action generation.

**核心思想：** Separates embodied spatiotemporal foundation understanding from downstream VLA post-training and action output.

**适用场景：** VLA comparison and spatially grounded robot action generation.

**局限：** Exact checkpoint, action schema, training data and supported embodiments require primary-source review.

**开放状态：** Listed in RynnBrain 1.1 technical report; verify distinct artifact.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2607.17977)

### 4. HY-VLA-0.5

**首次公开：** `2026-06-15` · **论文：** `2026-06-15` · **正式发表：** `—`
**代码开放：** `2026-06-15` · **权重开放：** `2026-06-15`
**类型：** `VLA Model`
**项目简介：** Tencent Robotics X VLA built on the HY-Embodied-0.5 MoT backbone, integrating a flow-matching action expert, compact multi-frame memory encoder, and delta-chunk action representation decoupled from embodiment-specific kinematics.

**核心思想：** Treats the VLA as a complete robot-learning stack spanning UMI data collection, pretraining, supervised fine-tuning, preference/RL post-training, asynchronous inference, and real-robot deployment.

**适用场景：** Dexterous manipulation, cross-embodiment policy learning, UMI demonstration learning, real-world robot deployment.

**局限：** Reported results and transfer claims are author-reported and tied to the RoboTwin 2.0 and named real-robot setups. The exact dataset card and model checkpoint terms must be checked separately.

**开放状态：** Official code, UMI-trained weights, and dataset artifacts are linked from the Tencent repository/model cards. Dataset and model artifacts have separate cards and terms.  
**许可证：** Model card: Apache-2.0 for the Hy-Embodied-0.5-VLA-UMI artifact; verify code repository and dataset artifact terms independently.  
**来源链接：** [项目主页](https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI) · [论文/技术报告](https://arxiv.org/abs/2606.14409) · [代码仓库](https://github.com/Tencent-Hunyuan/HY-Embodied)

### 5. WLA-0

**首次公开：** `2026-06-04` · **论文：** `2026-06-04` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World-Language-Action Model`
**项目简介：** Jointly predicts textual subtasks, subgoal images, and robot actions from instructions, images, and robot states.

**核心思想：** Combines semantic task decomposition and fine-grained physical dynamics in an autoregressive model.

**适用场景：** Long-horizon manipulation and joint world/language/action modeling.

**局限：** Results are protocol-specific; code and weights need separate verification.

**开放状态：** Research paper first submitted 2026-06-04; artifact status pending.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2606.05979)

### 6. GR00T N1.7

**首次公开：** `2026-04-17` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `2026-04-17` · **权重开放：** `2026-04-17`
**类型：** `Humanoid Vision-Language-Action Model`
**项目简介：** A generalist humanoid VLA model that combines a vision-language backbone with a diffusion-transformer action head for continuous robot action generation. The N1.7 release adds a newer VLM backbone and expanded pretraining data.

**核心思想：** Combines semantic visual-language reasoning with continuous action denoising, and supports embodiment/task adaptation through post-training.

**适用场景：** Humanoid manipulation and embodied policy research.

**局限：** Benchmark claims are tied to stated LIBERO and hardware protocols. Code and weights use different licenses; commercial use is subject to the NVIDIA Open Model License rather than being unrestricted open source.

**开放状态：** Official GitHub repository now identifies GR00T N1.7 as General Availability and provides pretrained weights, reference code, fine-tuning/inference support, and benchmark materials.  
**许可证：** Code: Apache-2.0. Model weights: NVIDIA Open Model License. Official repository describes commercial use under the model license; review the full license and restrictions before a specific deployment.  
**来源链接：** [项目主页](https://github.com/NVIDIA/Isaac-GR00T)

### 7. AtomVLA

**首次公开：** `2026-03-09` · **论文：** `2026-03-09` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `World-model-guided VLA post-training`
**项目简介：** A subtask-aware VLA post-training framework that uses a predictive latent world model to score candidate action chunks against subtask goals.

**核心思想：** Connects LLM task decomposition, latent future-state prediction and policy optimization to reduce long-horizon instruction-grounding errors.

**适用场景：** Long-horizon manipulation and world-model-based VLA post-training.

**局限：** Reported benchmark scores are protocol-specific; real-robot evidence and released artifacts should be checked separately.

**开放状态：** Paper first submitted 2026-03-09; authors state planned release, not proof of current public weights.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2603.08519)

### 8. NORA-1.5

**首次公开：** `2025-11-18` · **论文：** `2025-11-18` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Vision-Language-Action Model`
**项目简介：** A VLA model based on the NORA backbone with a flow-matching action expert and preference-based post-training.

**核心思想：** Uses an action-conditioned world model and action-deviation reward to construct preference signals for DPO adaptation.

**适用场景：** VLA reliability, reward-guided post-training and target-embodiment adaptation.

**局限：** Its reported gains are specific to evaluated embodiments and benchmarks; reward-model bias and transfer cost need examination.

**开放状态：** Paper first submitted 2025-11-18; checkpoint/license must be verified.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2511.14659)

### 9. UniVLA

**首次公开：** `2025-05-09` · **论文：** `2025-05-09` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Cross-embodiment VLA`
**项目简介：** A cross-embodiment VLA framework that learns task-centric latent actions from internet-scale video and decodes them into robot-specific actions.

**核心思想：** Uses latent action representations to exploit heterogeneous embodiments and human videos without requiring dense robot action labels for all pretraining data.

**适用场景：** Cross-embodiment policy learning, human-video transfer and generalist manipulation/navigation.

**局限：** Do not interpret its reported gains as universal transfer; embodiment decoders and target-robot adaptation remain important.

**开放状态：** Paper first submitted 2025-05-09; code/weights dates need separate verification.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2505.06111)

### 10. ALOHA / ACT

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Method / Code`
**项目简介：** An accessible teleoperation and imitation-learning stack, including Action Chunking with Transformers.

**核心思想：** A practical entry point for learning chunked action prediction and low-cost bimanual data collection.

**适用场景：** Imitation learning and bimanual manipulation.

**局限：** Task-specific demonstrations; hardware setup matters.

**开放状态：** Code available; hardware bill of materials varies.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://tonyzhaozh.github.io/aloha/) · [代码仓库](https://github.com/tonyzhaozh/aloha)

### 11. Amazon FAR-1

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Robot-native Multimodal Foundation Model`
**项目简介：** A robot-native autoregressive any-to-any model covering text, images, depth, segmentation masks, and robot actions.

**核心思想：** Unifies semantic and geometric perception with action-related representations as a foundation for downstream robot policies.

**适用场景：** Research on robot perception, spatial grounding, depth, segmentation, and foundation models for navigation/manipulation.

**局限：** A foundation model is not by itself a validated general-purpose robot product. Downstream policies, embodiment adapters, and deployment protocols matter.

**开放状态：** TECHNICAL REPORT; check official release for code and weight availability.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://far.amazon/FAR_1_tech_report.pdf)

### 12. BC-Z

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research`
**项目简介：** A language-conditioned behavior cloning approach for generalizing robot skills across tasks.

**核心思想：** Useful reference for language-conditioned imitation learning before the recent VLA wave.

**适用场景：** Multi-task manipulation and behavior cloning.

**局限：** Not a general-purpose foundation model; task and robot scope are defined by the study.

**开放状态：** Research project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://sites.google.com/view/bc-z/home)

### 13. GPT-Ada / OpenAI Voyager

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Frontier Model / Restricted Preview`
**项目简介：** OpenAI's Voyager program introduced GPT-Ada to selected partners and demonstrated multi-step physical interaction across simulated and real robot settings.

**核心思想：** A notable signal that general frontier models may participate in physical task reasoning, active observation, simulation-assisted trial, and feedback-driven adjustment.

**适用场景：** Industry watching, research on general-purpose reasoning for robotics, and comparison of active perception and task feedback loops.

**局限：** Not a generally open-source model or public self-serve robotics API. Public materials do not provide full architecture, weights, or a complete independently reproducible task score.

**开放状态：** RESEARCH / PARTNER ACCESS; not open source. Check current program access and terms.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://openai.com/index/voyager/)

### 14. GR00T N1

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / Research`
**项目简介：** NVIDIA's open foundation-model direction for humanoid robot reasoning and skills.

**核心思想：** Useful reference for humanoid-focused VLA and synthetic-data pipelines.

**适用场景：** Humanoid manipulation and whole-body tasks.

**局限：** NVIDIA ecosystem and supported embodiment assumptions matter.

**开放状态：** Check model and software terms separately.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://developer.nvidia.com/isaac/gr00t) · [代码仓库](https://github.com/NVIDIA/Isaac-GR00T)

### 15. Octo

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A generalist robot policy pretrained on diverse robot trajectories and designed for flexible goal conditioning.

**核心思想：** A useful reference for multi-task robot policy pretraining and fine-tuning.

**适用场景：** Generalist manipulation and policy research.

**局限：** Performance depends on task distribution and embodiment compatibility.

**开放状态：** Code and checkpoints; verify artifact license.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://octo-models.github.io/) · [代码仓库](https://github.com/octo-models/octo)

### 16. OpenPI / π0

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / Codebase`
**项目简介：** Physical Intelligence's public codebase for π-family robot policies and related training/inference workflows.

**核心思想：** Useful reference for flow-based action generation and adapting generalist policies to supported robot setups.

**适用场景：** Generalist manipulation research and policy adaptation.

**局限：** Hardware/data requirements and supported embodiments must be checked per release.

**开放状态：** Code available; model access and license vary by artifact.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.pi.website/) · [代码仓库](https://github.com/Physical-Intelligence/openpi)

### 17. OpenVLA

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A 7B open vision-language-action model for generalist robot manipulation, with training and fine-tuning resources.

**核心思想：** A practical open VLA baseline; useful for studying how pretrained vision-language representations are adapted to robot action prediction.

**适用场景：** Manipulation research, policy fine-tuning, reproducible VLA baselines.

**局限：** Embodiment, action representation, and dataset coverage constrain transfer.

**开放状态：** Code and checkpoints; verify current license and supported setups.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://openvla.github.io/) · [代码仓库](https://github.com/openvla/openvla)

### 18. OpenVLA-OFT

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Fine-tuning Framework`
**项目简介：** An optimized fine-tuning and inference direction for OpenVLA policies.

**核心思想：** Useful for studying action chunking, parallel decoding, and practical VLA adaptation.

**适用场景：** VLA fine-tuning and inference optimization.

**局限：** Performance depends on the base checkpoint and supported hardware.

**开放状态：** Code release; verify checkpoint and license.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://openvla-oft.github.io/) · [代码仓库](https://github.com/moojink/openvla-oft)

### 19. Physical Intelligence π₁

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Action-native Robot Model`
**项目简介：** A multimodal robot model that treats actions as a native modality in joint vision, language, video, and action training.

**核心思想：** Targets longer-horizon tasks by combining instruction understanding, subtask reasoning, and continuous robot action prediction.

**适用场景：** Generalist manipulation research and long-horizon robot policy evaluation.

**局限：** Task-horizon metrics are not equivalent to end-to-end success rates or unattended industrial operating time; access and embodiment support vary.

**开放状态：** OFFICIAL TECHNICAL REPORT / MODEL ANNOUNCEMENT; check code, weights, and access terms separately.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.pi.website/download/pi1.pdf) · [代码仓库](https://www.pi.website/blog/pi1)

### 20. RDT-1B

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A 1B-parameter diffusion transformer for bimanual manipulation, trained on heterogeneous robot data.

**核心思想：** Important example of scaling diffusion-based action generation with multi-robot data.

**适用场景：** Bimanual manipulation and diffusion-policy research.

**局限：** Requires compatible action/state conventions and robot setup.

**开放状态：** Code/checkpoints availability should be checked at release.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://rdt-robotics.github.io/) · [代码仓库](https://github.com/thu-ml/RoboticsDiffusionTransformer)

### 21. RoboAgent

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / Research`
**项目简介：** A multi-task robot manipulation policy trained from diverse real-world demonstrations.

**核心思想：** Useful for examining multi-task generalist manipulation and language conditioning.

**适用场景：** Multi-task robot manipulation.

**局限：** Task and embodiment coverage depend on the published setup.

**开放状态：** Research project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robopen.github.io/)

### 22. RoboFlamingo

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model`
**项目简介：** A vision-language-action research model combining visual-language pretraining with robot action prediction.

**核心思想：** A representative early open research baseline connecting large vision-language models to manipulation policies.

**适用场景：** Language-conditioned manipulation research.

**局限：** Research implementation and task coverage are narrower than current generalist policies.

**开放状态：** Research code; inspect dependencies and task setup.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://roboflamingo.github.io/) · [代码仓库](https://github.com/RoboFlamingo/RoboFlamingo)

### 23. RT-1

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Paper / Model`
**项目简介：** A transformer-based real-world robotics model trained on large-scale robot demonstrations.

**核心思想：** Historically important large-scale demonstration learning baseline.

**适用场景：** Robot policy learning and data scaling studies.

**局限：** Older architecture; not a current universal policy.

**开放状态：** Project page and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robotics-transformer1.github.io/)

### 24. RT-2

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research`
**项目简介：** A vision-language-action approach that transfers web-scale semantic knowledge into robotic actions.

**核心思想：** Established the influential idea of connecting web-scale VLM knowledge with robot action tokens.

**适用场景：** Conceptual reference for VLA and semantic generalization.

**局限：** Research system; not an open deployable package.

**开放状态：** Research publication; model weights not generally open.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://robotics-transformer2.github.io/)

### 25. RynnBrain

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Open Embodied Spatiotemporal Foundation Model`
**项目简介：** An open embodied foundation-model family designed for egocentric understanding, spatiotemporal localization, physically grounded reasoning, and physics-aware planning, with task-oriented variants for navigation, planning, and VLA.

**核心思想：** Treats spatial-temporal grounding and physical reasoning as central foundation capabilities rather than adding them only at the downstream policy stage.

**适用场景：** Embodied perception and reasoning, spatial localization, navigation/planning backbones, and downstream VLA adaptation.

**局限：** Benchmark breadth and model-family claims must be read against the paper's task definitions and evaluation setup; verify each checkpoint's license and supported use.

**开放状态：** PAPER / OPEN-SOURCE MODEL FAMILY REPORTED BY AUTHORS; verify official code, checkpoint, and license links.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2602.14979)

### 26. VIMA

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Model / Benchmark`
**项目简介：** A transformer-based robot manipulation framework conditioned on multimodal prompts.

**核心思想：** A useful reference for multimodal prompting and compositional manipulation tasks.

**适用场景：** Simulation-based manipulation and generalization.

**局限：** Simulation benchmark and task distribution are specific.

**开放状态：** Research project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://vimalabs.github.io/)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

## Open Challenges｜尚未解决的问题

- 跨本体动作表示和坐标系对齐
- 高质量、长尾、可授权的真实机器人数据
- 长时任务误差累积和异常恢复
- 推理延迟、动作频率与安全控制协调

## Questions for Technical Review｜阅读项目时建议追问

- 动作输出是离散token、动作块、关节目标、末端位姿还是轨迹？
- 跨本体能力是零样本、少样本还是混合数据训练？
- 数据包含哪些机器人、传感器、频率和任务分布？
- 是否有真机闭环评测和失败恢复？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [Hy-Embodied-VLM-1.0 model card](https://huggingface.co/tencent/Hy-Embodied-VLM-1.0)
- [OpenVLA paper](https://proceedings.mlr.press/v270/kim25c.html)
- [π₁ technical report](https://www.pi.website/download/pi1.pdf)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)


## Additional recent release: RynnBrain 1.1

**Type:** Embodied Foundation Model Family / VLA Variants  
**What it is:** A 2B, 9B, and 122B-A10B model family with spatiotemporal grounding and physically grounded reasoning; includes RynnBrain-VLA variants using a unified cross-embodiment action space.

**Key idea:** Adds contact-point prediction, native 3D grounding for selected sizes, and cross-embodiment VLA variants.

**Use cases:** Embodied perception, localization, 3D grounding, planning, and robot policy initialization.

**Limitations:** Reported results are tied to the authors' benchmarks and robot setups. Compare foundation and post-trained VLA variants as separate interfaces.

**Primary source:** [RynnBrain 1.1 technical report](https://arxiv.org/abs/2607.17977)  
**Availability:** Technical report; verify exact code, checkpoint, and license availability.  
**Verification:** `seed_entry_pending_manual_review`