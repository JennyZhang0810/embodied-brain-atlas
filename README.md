<p align="center">
  <a href="https://jennyzhang0810.github.io/embodied-brain-atlas/">
    <strong>🌐 Open the Interactive Atlas</strong>
  </a>
</p>

<div align="center">

# EMBODIED BRAIN ATLAS

### The Open Knowledge Map of Embodied AI & Robotics Foundation Models

**A curated research index of embodied AI models, vision-language-action (VLA) systems, world models, robot learning methods, navigation, manipulation, embodied agents, datasets, and benchmarks.**

<p>
  <a href="README_CN.md">简体中文</a> &nbsp;·&nbsp;
  <a href="docs/taxonomy.md">Technical Taxonomy</a> &nbsp;·&nbsp;
  <a href="docs/model-intelligence-matrix.md">Model Matrix</a> &nbsp;·&nbsp;
  <a href="docs/release-timeline.md">Release Timeline</a> &nbsp;·&nbsp;
  <a href="docs/technology-evolution-map.md">Technology Evolution</a>
</p>

</div>

<p align="center">
  <img src="assets/github-readme-hero.svg" alt="Embodied Brain Atlas — Embodied AI and Robotics Foundation Models" width="100%">
</p>

<p align="center">
  <strong>144 curated resources</strong> &nbsp;·&nbsp;
  <strong>8 technical domains</strong> &nbsp;·&nbsp;
  <strong>English & 中文</strong>
</p>

---

## What is Embodied Brain Atlas?

**Embodied Brain Atlas** is a curated knowledge map of the intelligence stack behind embodied AI and intelligent robots. It organizes research on robotics foundation models and the capabilities that connect perception, spatial understanding, world prediction, robot learning, action generation, and agentic execution.

The Atlas covers **Vision-Language Models (VLMs), Vision-Language-Action (VLA) models, World Models and World-Action Models (WAMs), embodied navigation, robot manipulation, spatial intelligence, embodied agents, robot datasets, simulation, and evaluation benchmarks**.

Use the Atlas to discover influential projects, compare technical approaches, follow model and paper releases, and navigate the embodied AI research landscape.

## Explore the 8 technical domains

| ID | Domain | Research topics |
|:--:|---|---|
| **01** | [Embodied Foundation Models](01-foundation-models/README.md) | Robotics VLM, Vision-Language-Action (VLA), robot foundation models, generalist robot policies, cross-embodiment learning |
| **02** | [World Models & Predictive Intelligence](02-world-models/README.md) | World Models, World-Action Models (WAM), video prediction, latent dynamics, action-conditioned prediction |
| **03** | [Spatial Intelligence & Navigation](03-spatial-intelligence/README.md) | Embodied navigation, visual-language navigation (VLN), 3D grounding, semantic mapping, spatial memory, active perception |
| **04** | [Manipulation & Action Generation](04-manipulation/README.md) | Robot manipulation, imitation learning, diffusion policy, grasping, tactile sensing, dexterous manipulation |
| **05** | [Perception, Grounding & Diagnosis](05-perception-diagnosis/README.md) | Multimodal robot perception, 3D scene understanding, object grounding, temporal state estimation, anomaly diagnosis |
| **06** | [Embodied Agents, Harness & Skills](06-agents-harness/README.md) | Embodied agents, robot agents, task planning, tool use, memory, skill orchestration, verification, recovery |
| **07** | [Robot Data & Training](07-data-training/README.md) | Robot learning datasets, robot demonstrations, human egocentric video, teleoperation, UMI, synthetic data |
| **08** | [Simulation & Evaluation](08-simulation-evaluation/README.md) | Robotics simulation, embodied AI benchmarks, long-horizon evaluation, sim-to-real, robustness |

<p align="center">
  <img src="assets/brain-system-map.svg" alt="Embodied AI system map: perception, spatial intelligence, world models, action and agent runtime" width="100%">
</p>

## Featured research projects

A selection of projects across robotics foundation models, world models, embodied navigation, manipulation, and agent systems. Browse each technical domain for the full collection.

<table>
<tr><td width="50%" valign="top"><a href="https://github.com/alibaba-damo-academy/RynnBrain"><img src="assets/project-covers/rynnbrain-1-1.jpg" alt="RynnBrain 1.1" width="100%"></a><h3><a href="https://github.com/alibaba-damo-academy/RynnBrain">RynnBrain 1.1</a></h3><p>A 2B, 9B, and 122B-A10B embodied foundation-model family with spatiotemporal grounding and physically grounded reasoning; inclu…</p></td><td width="50%" valign="top"><a href="https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI"><img src="assets/project-covers/hy-vla-0-5.jpg" alt="HY-VLA-0.5" width="100%"></a><h3><a href="https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI">HY-VLA-0.5</a></h3><p>Tencent Robotics X VLA built on the HY-Embodied-0.5 MoT backbone, integrating a flow-matching action expert, compact multi-fram…</p></td></tr>
<tr><td width="50%" valign="top"><a href="https://www.lightorigins.cn/news/lightnav-0.5-flash"><img src="assets/project-covers/lightnav-0-5-flash.jpg" alt="LightNav-0.5 Flash" width="100%"></a><h3><a href="https://www.lightorigins.cn/news/lightnav-0.5-flash">LightNav-0.5 Flash</a></h3><p>A 0.8B-parameter lightweight LightNav-0.5 variant designed for on-robot inference. The official release reports around 92% of t…</p></td><td width="50%" valign="top"><a href="https://github.com/NVIDIA/Isaac-GR00T"><img src="assets/project-covers/gr00t-n1-7.jpg" alt="GR00T N1.7" width="100%"></a><h3><a href="https://github.com/NVIDIA/Isaac-GR00T">GR00T N1.7</a></h3><p>A generalist humanoid VLA model that combines a vision-language backbone with a diffusion-transformer action head for continuou…</p></td></tr>
<tr><td width="50%" valign="top"><a href="https://github.com/thu-ml/Motus"><img src="assets/project-covers/motus.jpg" alt="Motus" width="100%"></a><h3><a href="https://github.com/thu-ml/Motus">Motus</a></h3><p>A unified latent-action world model that learns action-conditioned dynamics and supports robot behavior modeling.</p></td><td width="50%" valign="top"><a href="https://arxiv.org/abs/2505.06111"><img src="assets/project-covers/univla.jpg" alt="UniVLA" width="100%"></a><h3><a href="https://arxiv.org/abs/2505.06111">UniVLA</a></h3><p>A cross-embodiment VLA framework that learns task-centric latent actions from internet-scale video and decodes them into robot-…</p></td></tr>
<tr><td width="50%" valign="top"><a href="https://arxiv.org/abs/2609.27612"><img src="assets/project-covers/regenharness.jpg" alt="RegenHarness" width="100%"></a><h3><a href="https://arxiv.org/abs/2609.27612">RegenHarness</a></h3><p>A robot-agent runtime that separates proposal, dispatch, observation, verification, commitment and bounded recovery, with versi…</p></td><td width="50%" valign="top"><a href="https://arxiv.org/abs/2610.20320"><img src="assets/project-covers/tacclaw-infinity.jpg" alt="TacClaw-Infinity" width="100%"></a><h3><a href="https://arxiv.org/abs/2610.20320">TacClaw-Infinity</a></h3><p>A large-scale structured dataset collected with a tactile-enabled UMI-style handheld interface, synchronizing visual observatio…</p></td></tr>
</table>

## Research tools

- **[Model Intelligence Matrix](docs/model-intelligence-matrix.md)** — compare embodied VLM, VLA, WAM, and agent systems by model family, inputs, outputs, data, embodiment, and limitations.
- **[Technology Evolution Map](docs/technology-evolution-map.md)** — trace research directions from perception to action, video prediction to world models, and language planning to embodied agent runtimes.
- **[Release Timeline](docs/release-timeline.md)** — follow the first public release of robotics models, papers, code, and model weights.

## Why use this Atlas?

- **A structured map, not a link dump.** Each resource is organized by technical domain and accompanied by a concise explanation of its contribution and use cases.
- **Clear model taxonomy.** Robotics VLMs, VLA policies, world models, datasets, benchmarks, and agent runtimes are distinguished rather than mixed into one leaderboard.
- **Research-to-engineering context.** The Atlas connects foundation models with robot learning data, simulation, evaluation, navigation, and manipulation.
- **Source-oriented references.** Project pages, papers, repositories, model cards, and dataset cards are linked separately when available.
- **Release information.** Announcement dates, paper dates, code releases, and model-weight availability are treated as separate facts.

## Repository metadata

See [GitHub Repository Metadata](GITHUB_REPOSITORY_METADATA.md) for the repository description, topics, and search positioning.

## Contributing

Help improve the embodied AI research map by adding a relevant project, correcting a technical description, or reporting a broken link.

1. Check whether the project is already listed.
2. Prefer the official paper, repository, model card, or dataset card.
3. Explain the technical contribution and intended use.
4. Record announcement, paper, code, and weight dates separately when supported by a source.
5. Include license and access details only when verified.

See the [Contribution Guide](CONTRIBUTING.md) and [Resource Entry Template](templates/resource-entry.md).

---

<div align="center">

**If this knowledge map is useful to your embodied AI research, consider giving the repository a ⭐.**

<sub>Embodied AI · Robotics Foundation Models · Robot Learning · World Models</sub>

</div>
