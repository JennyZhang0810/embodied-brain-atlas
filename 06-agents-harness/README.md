# Embodied Agents, Harness & Skills

> **Search focus:** Embodied Agents and Robot Agent Systems: task planning, tool use, memory, skill orchestration, execution verification, failure recovery, and agent harnesses.

<sub>Field review baseline: 2026-12-23 · Research-stage assessments are qualitative and evidence-bounded.</sub>

## Field Overview｜领域发展概况

**Current maturity:** 单轮规划和工具调用已有较多框架；长时真实机器人Agent仍处研究和特定场景试点阶段，持续学习与自进化尚无统一成熟范式。

具身Agent从LLM生成动作序列发展为包含任务状态、技能接口、执行反馈、记忆、核验和恢复的运行时系统。路线包括语言模型规划、Code-as-Policy、技能库、Agent OS、多模态长期记忆、执行轨迹诊断和持续改进。近期研究强调可复用技能与验证闭环：观察执行、定位失败、验证修复并沉淀经验。挑战是让改进可控、安全且不引入回归。

## Technology Evolution｜技术路线演进

1. LLM task planning：自然语言目标分解。
2. Grounded skill selection：依据能力和状态选择技能。
3. Harness / Agent OS：管理任务状态、工具、记忆、执行与异常。
4. Evidence-based verification：基于传感器和日志核验结果。
5. Continual / self-evolving agents：更新记忆或技能并通过独立评测控制回归。

## Current Landscape｜当前技术格局

该领域没有适用于所有任务的单一最优方案。比较项目时，应优先核对任务定义、输入输出、数据、本体、闭环评测和开放状态。以下资源按主要归属分类，跨领域关系通过标签和延伸阅读连接。

## Key Projects & Models｜代表项目（13）

按首次公开或论文首次公开时间倒序排列；日期未确认的条目放在末尾。

### 1. EmbodiedSWE / EMBODIEDSWE-BENCH

**首次公开：** `2026-09-23` · **论文：** `2026-09-23` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Coding Agent Benchmark for Robotics`
**项目简介：** A benchmark and framework studying coding agents that solve long-horizon dexterous robot tasks, with tools for converting verified solutions into diverse VLA training trajectories.

**核心思想：** Connects agentic policy engineering to scalable robot-policy supervision, including transfer of generated demonstrations.

**适用场景：** Agentic robot programming, long-horizon dexterous tasks and data generation.

**局限：** Solutions require iterative interaction and can be task-specialized; simulation benchmark success is not equivalent to general robot autonomy.

**开放状态：** Paper first submitted 2026-09-23; verify benchmark and code release.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2609.27308)

### 2. RegenHarness

**首次公开：** `2026-09-23` · **论文：** `2026-09-23` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Evidence-gated Robot Agent Harness`
**项目简介：** A robot-agent runtime that separates proposal, dispatch, observation, verification, commitment and bounded recovery, with versioned memory and regression-gated configuration updates.

**核心思想：** Makes task completion evidence-dependent and constrains recursive improvement to reviewed harness configuration changes rather than unrestricted online weight updates.

**适用场景：** Long-horizon robot execution, verification, recovery and controlled self-improvement.

**局限：** Research claims and real-robot demonstration are paper-reported; inspect artifacts, task scope and safety implementation.

**开放状态：** Paper first submitted 2026-09-23; code/weights availability not confirmed.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2609.27612)

### 3. ABot-AgentOS

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Robotic Agent OS / Multimodal Memory`
**项目简介：** A robotic agent runtime combining scene-conditioned planning, context-isolated skill execution, multi-stage verification, multimodal graph memory, and edge-cloud collaboration.

**核心思想：** Treats long-horizon execution as a runtime problem spanning reasoning, tools, persistent memory, verification, and controlled self-evolution.

**适用场景：** Agent OS, long-horizon tasks, multimodal memory, skill orchestration.

**局限：** Reported scores are author-reported; inspect benchmark subset, implementation, and real-robot coverage.

**开放状态：** Technical report; verify code/dataset links.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2607.10350)

### 4. ASPIRE

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Agentic Skill Programming / Continual Learning`
**项目简介：** NVIDIA research system that writes and refines code-as-policy programs from execution traces and stores validated fixes in a reusable skill library.

**核心思想：** Turns perception, planning, grasp, trajectory, and collision traces into failure diagnosis, program repair, and reusable skills.

**适用场景：** Robot skill discovery, feedback-driven debugging, cross-task skill reuse.

**局限：** Research demonstrations are not proof of a general production runtime; inspect safety gates.

**开放状态：** Official research project; verify repository/artifact availability.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://research.nvidia.com/labs/gear/aspire/)

### 5. Code as Policies

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research / Framework`
**项目简介：** A method for generating executable robot policies as code from language instructions.

**核心思想：** Important early reference for language-to-program robot control and compositional tool use.

**适用场景：** Task planning, tool use, robot program synthesis.

**局限：** Generated code requires sandboxing, validation, and safety constraints.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://code-as-policies.github.io/) · [代码仓库](https://github.com/google-research/google-research/tree/master/code_as_policies)

### 6. Inner Monologue

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research`
**项目简介：** A language-conditioned robot planning approach that incorporates environmental feedback into reasoning.

**核心思想：** Useful reference for feedback-aware task planning and execution monitoring.

**适用场景：** Closed-loop language planning.

**局限：** Feedback quality and perception errors affect reasoning.

**开放状态：** Research project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://innermonologue.github.io/)

### 7. LYRA

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Lifelong Skill Learning Framework`
**项目简介：** A human-guided lifelong robot skill learning framework that distills feedback into modular reusable skills and incrementally extends code-generated robot behaviors.

**核心思想：** Combines external skill memory, retrieval-augmented code generation, and human hints for long-horizon tasks.

**适用场景：** Reusable robot skills and human-guided self-improvement.

**局限：** Human guidance remains part of the loop; validate robustness beyond reported tasks.

**开放状态：** Public research repository; check license and hardware dependencies.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/BAAI-Humanoid/LYRA)

### 8. SayCan

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research`
**项目简介：** A language-model-based robot planning approach that grounds candidate actions in affordance/value functions.

**核心思想：** Shows how language reasoning can be constrained by robot skill feasibility.

**适用场景：** High-level task planning and skill selection.

**局限：** Depends on available skills and calibrated affordance estimates.

**开放状态：** Research project.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://say-can.github.io/)

### 9. Toward Agentic Robotics: Harness Design Study

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Large-scale Empirical Study / Robot-use Agent Harness`
**项目简介：** A large-scale study evaluating robot-use-agent harness configurations across simulation benchmarks, VLMs, and VLA/WAM checkpoints.

**核心思想：** Shows that harness design is not neutral: the same underlying models can produce substantially different results depending on policy-code structure, tools, and when the VLM is invoked.

**适用场景：** Agent harness architecture, tool/policy-code design, VLM-to-VLA/WAM coordination, reproducible agent evaluation.

**局限：** Results depend on selected benchmarks, models, harness search space, and rollout budget; do not treat the reference recipe as universal.

**开放状态：** RECENT RESEARCH PAPER (November 2026); inspect supplementary material and reference implementation.  
**许可证：** Not individually verified; consult upstream terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2611.34778)

### 10. Unitree RobotSkills

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Skill Library`
**项目简介：** An open skill library that packages robot skill descriptions and executable tools for agent integration.

**核心思想：** A concrete example of skills as reusable, discoverable units rather than prompt-only recipes.

**适用场景：** Agent-to-robot tool use and skill packaging.

**局限：** Verify which skills have end-to-end hardware validation.

**开放状态：** Open-source repository; inspect per-skill validation.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://github.com/unitreerobotics/unitree_robotskills)

### 11. VASO

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Formal Verification for Self-Evolving Skills`
**项目简介：** A verification-guided evolution framework for LLM-generated robot skill contracts, using model checking and counterexample traces.

**核心思想：** Moves skill improvement beyond execution-trace critique by checking temporal safety specifications.

**适用场景：** Safety-aware skill evolution and formal verification.

**局限：** Formal guarantees depend on modeled state space and correctness of specifications.

**开放状态：** Research paper; verify code availability.  
**许可证：** Not individually verified; consult upstream source, code, weights, and dataset terms.  
**来源链接：** [项目主页](https://arxiv.org/abs/2606.05395)

### 12. VoxPoser

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Research / Code`
**项目简介：** A method that uses language models and 3D value maps to compose robot manipulation skills.

**核心思想：** Connects language reasoning with spatial representations and motion planning.

**适用场景：** Task planning and spatially grounded manipulation.

**局限：** Requires reliable 3D perception and skill primitives.

**开放状态：** Code and paper.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://voxposer.github.io/) · [代码仓库](https://github.com/huangwl18/VoxPoser)

### 13. X-Humanoid Pelican-VL / Kaiwu Harness

**首次公开：** `日期待补充` · **论文：** `—` · **正式发表：** `—`
**代码开放：** `未确认` · **权重开放：** `未确认`
**类型：** `Embodied Model / Harness Research`
**项目简介：** A multimodal embodied model and recursive-improvement harness spanning text sandboxes, multimodal simulation, world-model environments, and physical calibration.

**核心思想：** Uses evidence-based failure attribution and constrained updates with independent checks as part of a model-improvement loop.

**适用场景：** Embodied model development, simulation-based evaluation, data flywheels, and harness research.

**局限：** A model-development self-improvement loop is not automatically equivalent to a production robot task runtime or fully autonomous online learning system.

**开放状态：** OFFICIAL PRODUCT/RESEARCH DESCRIPTION; verify public code and model access.  
**许可证：** Not individually verified; consult upstream code, weights, and dataset terms.  
**来源链接：** [项目主页](https://www.x-humanoid.com/en/pelican-v-l)

## Atlas Insight｜本领域技术观察

- 不以参数规模、宣传视频或单一榜单分数替代任务级证据。
- 区分研究论文、实验室演示、限定场景试点和规模化部署。
- 关注模型输入输出、本体、数据、运行时和失败恢复。

A major 2026 research signal is that **harness design itself is an experimental variable**: tool choice, policy-code structure, skill interfaces, and when to invoke a VLM can materially change the performance of the same underlying VLA/WAM. This argues for evaluating the complete agent-policy system rather than comparing base models alone.

## Open Challenges｜尚未解决的问题

- 语言计划与物理状态Grounding
- 长任务状态一致性和上下文管理
- 技能失败诊断与安全恢复
- 记忆污染和错误经验固化
- 自进化独立验证、回归测试和权限控制

## Questions for Technical Review｜阅读项目时建议追问

- 技能是否有输入、输出、前置和后置条件？
- Agent能否判断物理动作成功而非仅工具调用成功？
- 记忆存什么、何时检索更新淘汰？
- 自我改进是否有权限边界、独立验证和回滚？


## Evidence Anchors｜领域进展参考

以下资料用于支撑本页对技术路线和发展阶段的概括。具体结论仍以原始论文、技术报告和项目文档为准。

- [ABot-AgentOS (2026)](https://arxiv.org/abs/2607.10350)
- [ASPIRE](https://research.nvidia.com/labs/gear/aspire/)
- [LYRA](https://github.com/BAAI-Humanoid/LYRA)
- [VASO](https://arxiv.org/abs/2606.05395)
- [EmbodiedCLBench](https://arxiv.org/abs/2610.13021)

## Further Reading｜延伸阅读

- [Taxonomy](../docs/taxonomy.md)
- [Evaluation Framework](../docs/evaluation-framework.md)
- [Curation Policy](../docs/curation-policy.md)
- [Learning Paths](../docs/learning-paths.md)