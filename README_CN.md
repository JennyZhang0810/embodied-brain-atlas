<div align="center">

# EMBODIED BRAIN ATLAS

### 具身智能大脑全景技术地图｜Embodied AI & Robotics Foundation Models

**系统整理具身智能模型、视觉语言动作模型（VLA）、世界模型、机器人学习、导航、操作、Agent、数据集与评测基准。**

<p>
  <a href="README.md">English</a> &nbsp;·&nbsp;
  <a href="docs/taxonomy.md">技术分类</a> &nbsp;·&nbsp;
  <a href="docs/model-intelligence-matrix.md">模型对比矩阵</a> &nbsp;·&nbsp;
  <a href="docs/release-timeline.md">项目发布时间线</a> &nbsp;·&nbsp;
  <a href="docs/technology-evolution-map.md">技术演进图谱</a>
</p>

<div align="center">

# EMBODIED BRAIN ATLAS

### 具身智能大脑全景技术地图｜Embodied AI & Robotics Foundation Models

**系统整理具身智能模型、视觉语言动作模型（VLA）、世界模型、机器人学习、导航、操作、Agent、数据集与评测基准。**

<p>
  <a href="README.md">English</a> &nbsp;·&nbsp;
  <a href="docs/taxonomy.md">技术分类</a> &nbsp;·&nbsp;
  <a href="docs/model-intelligence-matrix.md">模型对比矩阵</a> &nbsp;·&nbsp;
  <a href="docs/release-timeline.md">项目发布时间线</a> &nbsp;·&nbsp;
  <a href="docs/technology-evolution-map.md">技术演进图谱</a>
</p>

</div>

<p align="center">
  <img src="assets/github-readme-hero.svg" alt="Embodied Brain Atlas 具身智能与机器人基础模型技术地图" width="100%">
</p>

<p align="center">
  <strong>144 条精选资源</strong> &nbsp;·&nbsp;
  <strong>8 个技术方向</strong> &nbsp;·&nbsp;
  <strong>中英文双语</strong>
</p>

---

## 项目简介

**Embodied Brain Atlas** 是一个聚焦具身智能（Embodied AI）与机器人基础模型（Robotics Foundation Models）的结构化技术知识库，覆盖机器人从感知、空间理解、世界预测到动作生成和 Agent 执行的核心研究方向。

收录范围包括**视觉语言模型（VLM）、视觉语言动作模型（VLA）、世界模型（World Models）、世界动作模型（WAM）、具身导航（Embodied Navigation）、机器人操作（Robot Manipulation）、空间智能（Spatial Intelligence）、具身 Agent、机器人数据集、仿真平台与评测基准**。

你可以通过 Atlas 发现代表性研究项目、比较不同技术路线、追踪模型和论文发布时间，并系统了解具身智能大脑的研究进展。

## 八大技术方向

| 编号 | 技术领域 | 研究内容 |
|:--:|---|---|
| **01** | [具身基础模型](01-foundation-models/README.md) | Robotics VLM、视觉语言动作模型（VLA）、机器人基础模型、通用策略、跨本体学习 |
| **02** | [世界模型与预测智能](02-world-models/README.md) | World Models、World-Action Models（WAM）、视频预测、潜在动力学、动作条件预测 |
| **03** | [空间智能与导航](03-spatial-intelligence/README.md) | 具身导航、视觉语言导航（VLN）、3D Grounding、语义地图、空间记忆、主动感知 |
| **04** | [操作与动作生成](04-manipulation/README.md) | 机器人操作、模仿学习、Diffusion Policy、抓取、触觉感知、灵巧操作 |
| **05** | [感知、Grounding 与诊断](05-perception-diagnosis/README.md) | 多模态机器人感知、3D 场景理解、目标 Grounding、时序状态估计、异常诊断 |
| **06** | [具身 Agent、Harness 与技能](06-agents-harness/README.md) | 具身 Agent、机器人 Agent、任务规划、工具调用、记忆、技能编排、核验与恢复 |
| **07** | [机器人数据与训练](07-data-training/README.md) | 机器人学习数据集、机器人示范、人类第一视角视频、遥操作、UMI、合成数据 |
| **08** | [仿真与评测](08-simulation-evaluation/README.md) | 机器人仿真、具身智能 Benchmark、长时任务评测、Sim-to-Real、鲁棒性 |

<p align="center">
  <img src="assets/brain-system-map.svg" alt="具身智能系统关系图：感知、空间智能、世界模型、动作与Agent运行时" width="100%">
</p>

## 精选研究项目

以下图片均来自项目官方仓库。尚未找到可核验官方图片的项目暂不展示配图。

| Project | Official visual |
|---|---|
| **[GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T)** | <img src="https://raw.githubusercontent.com/NVIDIA/Isaac-GR00T/main/media/model-architecture.png" alt="GR00T N1.7 official architecture" width="420"> |
| **[Hy-Embodied-VLM-1.0](https://github.com/Tencent-Hunyuan/HY-Embodied)** | <img src="https://raw.githubusercontent.com/Tencent-Hunyuan/HY-Embodied/master/Hy-Embodied-VLM-1.0/figures/1-teaser.png" alt="Hy-Embodied official teaser" width="420"> |


## 研究工具

- **[模型能力对比矩阵](docs/model-intelligence-matrix.md)**：比较具身 VLM、VLA、WAM 与 Agent 系统的模型类型、输入输出、数据、本体和能力边界。
- **[技术演进图谱](docs/technology-evolution-map.md)**：梳理从感知到动作、视频预测到世界模型、语言规划到具身 Agent Runtime 的研究路线。
- **[项目发布时间线](docs/release-timeline.md)**：追踪机器人模型、论文、代码和权重的首次公开时间。

## 项目特点

- **结构化技术地图，而非简单链接合集。** 每条资源按照技术领域组织，并提供核心贡献和适用场景说明。
- **明确区分模型类型。** Robotics VLM、VLA、World Model、数据集、Benchmark 和 Agent Runtime 不混为同一个排行榜。
- **连接研究与工程。** 将基础模型与机器人学习数据、仿真、评测、导航和操作联系起来。
- **优先提供原始来源。** 尽可能分别链接项目主页、论文、代码仓库、模型卡和数据集卡。
- **区分不同发布时间。** 公告、论文、代码开放和模型权重发布时间分别记录。

## GitHub 仓库信息

仓库简介、Topics 和关键词定位见 [GitHub Repository Metadata](GITHUB_REPOSITORY_METADATA.md)。

## 图片来源

各项目配图的原始出处见[官方项目图片来源](docs/image-sources.md)。

## 参与贡献

欢迎补充具身智能领域的重要项目、修正技术描述或报告失效链接。

1. 先检查资源库中是否已有该项目。
2. 优先提供官方论文、代码仓库、模型卡或数据集卡。
3. 简要说明项目的技术贡献和适用场景。
4. 有来源支持时，分别记录公告、论文、代码和权重发布时间。
5. 仅在核实后填写许可证和开放状态。

请阅读[贡献指南](CONTRIBUTING.md)，并使用[资源条目模板](templates/resource-entry.md)。

---

<div align="center">

**如果这份技术地图对你的具身智能研究有帮助，欢迎给仓库点一颗 ⭐。**

<sub>Embodied AI · Robotics Foundation Models · Robot Learning · World Models</sub>

</div>
