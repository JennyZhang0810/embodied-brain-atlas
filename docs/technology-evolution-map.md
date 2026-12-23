# Embodied Brain Technology Evolution Map

This map describes **parallel and interacting research trajectories**, not a single inevitable sequence. A new model family does not simply replace the previous one; different interfaces remain useful for different tasks.

## 1. From perception models to action-relevant foundation models

| Stage / route | Main question | Typical technical form | What changed | Remaining gap |
|---|---|---|---|---|
| Task-specific perception | What is in the image? | Detection, segmentation, OCR, pose | Reliable task-bounded perception | Limited open-world semantics and task context |
| Vision-language models | What does the scene mean? | VLM / MLLM | Open-vocabulary semantics and instruction understanding | Weak physical grounding and action consequence modeling |
| Embodied VLM | What matters for acting? | Action-centric VLM, spatial-temporal foundation model | State understanding, transition reasoning, spatial grounding | Does not necessarily output executable robot actions |
| VLA | What action should the robot take? | Vision-language-action policy | Direct mapping from observations/instructions to robot action | Data, embodiment, long-horizon reliability, recovery |
| Action-native / generalist policies | How can actions be modeled across tasks? | Action tokens, action chunks, diffusion/flow policies | Better continuous action modeling and cross-task reuse | Control frequency, transfer, safety, distribution shift |

## 2. From video generation to world-action modeling

| Research route | Prediction target | Role of action | Potential value | Main unresolved test |
|---|---|---|---|---|
| Video generation | Future pixels/video | Often absent or indirect | Learn visual dynamics and generate scenarios | Physical consistency and controllability |
| Latent world model | Future latent state | May condition dynamics | Efficient state prediction and planning | Whether latent state preserves task-relevant physics |
| Action-conditioned world model | Future state given action | Explicit input/condition | Predict consequences of interventions | Accuracy under action/model mismatch |
| Joint World-Action Model | Future observation and action | Jointly predicted | Couple prediction and policy generation | Does joint prediction improve closed-loop control? |
| Memory-augmented WAM | Historical state + future state + action | Uses current and past context | Long-horizon tasks with history dependence | Memory drift, retrieval quality, compute and latency |
| Tactile / multimodal WAM | Future visual, tactile and action state | Includes contact feedback | Contact-rich manipulation and reflex correction | Cross-sensor and cross-hand transfer |

## 3. From language planning to embodied agent runtimes

| Route | Core abstraction | Feedback loop | Main contribution | Remaining gap |
|---|---|---|---|---|
| LLM task planning | Natural-language subgoals | Sparse observation | Flexible task decomposition | Plans may not be executable |
| Grounded skill selection | Skill + affordance | Observe after skill execution | Selects from robot capabilities | Skill coverage and feasibility estimation |
| Code-as-Policy | Executable program | Program execution feedback | Compositional reusable behaviors | Code safety, debugging, state grounding |
| Agent Harness / Agent OS | Task state + tools + memory + skills | Continuous execution monitoring | Separates model reasoning from runtime control | Interface contracts and robust long-horizon operation |
| Verification and recovery | Preconditions/postconditions/evidence | Verify, retry, recover, hand off | Makes completion observable and auditable | Verification coverage and false confidence |
| Continual / self-evolving agent | Memory, skill updates, evaluation gates | Learn from failures and regression tests | Reuses experience and improves over time | Safe updates, catastrophic regression, permission boundaries |

## 4. Spatial intelligence: from maps to cognitive memory

| Route | Representation | Capability | Main limitation |
|---|---|---|---|
| Geometric mapping | Metric map / point cloud | Where is free space? | Limited semantic understanding |
| Semantic mapping | Objects / regions / labels | What is located where? | Map update and object identity |
| Scene graphs | Entities and relations | How are objects related? | Graph consistency and dynamic changes |
| Vision-language navigation | Language/image goal grounding | Where should I go? | Partial observability and long-term memory |
| Cognitive spatial memory | Landmarks, routes, allocentric map, experience | What do I know about this place over time? | Memory update, stale facts, cross-site transfer |

## 5. Cross-cutting trend: from model capability to system capability

A recurring direction across all four trajectories is the move from a model that produces an answer or action to a system that:
- maintains an explicit task and world state;
- chooses when and where to observe;
- predicts the consequences of actions;
- invokes typed skills and tools;
- verifies physical outcomes using evidence;
- recovers from failures and escalates when uncertain;
- stores experience and updates behavior under controlled evaluation.

This does **not** mean every product needs one giant end-to-end model. Hybrid systems—foundation models, specialized policies, deterministic controllers, memory, and verification—remain a practical and often safer design.

## 6. What to watch next

1. Unified action/state representations across embodiments.
2. WAM evaluation based on closed-loop utility, not video quality alone.
3. Memory systems that distinguish stable facts, transient state, and task episodes.
4. Asynchronous model inference and safe action execution under latency.
5. Active perception and information-seeking behavior.
6. Temporal diagnosis and evidence-grounded state estimation.
7. Skill-level verification, formal constraints, and safe continual improvement.
8. Better benchmarks for long-horizon, multi-stage, real-robot tasks.

## How to use this map

Start from the product task, identify the capability gap, locate the relevant research route, then compare models using the [Model Intelligence Matrix](model-intelligence-matrix.md) and the [Evaluation Framework](evaluation-framework.md).
