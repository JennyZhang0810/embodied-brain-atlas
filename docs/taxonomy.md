# Taxonomy and Scope

Embodied Brain Atlas focuses on the **intelligence layer** of embodied systems. It is organized into eight primary technical domains focused on embodied-brain research.

| ID | Domain | Includes | Boundary |
|---|---|---|---|
| 01 | Embodied Foundation Models | Robotics VLM, VLA, generalist policies, action-native and cross-embodiment models | Robot datasets belong in Robot Data & Training |
| 02 | World Models & Predictive Intelligence | Video prediction, latent dynamics, WAM/WFM, action-conditioned prediction | General-purpose physics engines are included only as supporting infrastructure |
| 03 | Spatial Intelligence & Navigation | Spatial grounding, 3D scene understanding, semantic mapping, VLN, open-world navigation, spatial memory | Low-level locomotion and motor control are out of scope |
| 04 | Manipulation & Action Generation | Grasping, imitation learning, manipulation policies, diffusion policies, dexterous/bimanual action | Hardware product catalogs are out of scope |
| 05 | Perception, Grounding & Diagnosis | Detection, segmentation, depth, 6D pose, tracking, tactile perception, multimodal state understanding, anomaly/defect diagnosis | Generic CV resources are included only when materially relevant to robot perception |
| 06 | Embodied Agents, Harness & Skills | Planning, tool use, memory, skill registries, verification, recovery, self-evaluation, continual improvement, brain runtime | General LLM agent frameworks require explicit physical-task integration |
| 07 | Robot Data & Training | Robot demonstrations, human video, teleoperation, cross-embodiment datasets, data collection, synthetic data | General non-robot datasets are out of scope |
| 08 | Simulation & Evaluation | Embodied simulation, world-model environments, benchmarks, long-horizon evaluation, robustness and safety | General-purpose simulators are included when they support embodied model training/evaluation |

## Cross-cutting capabilities
`Spatial Intelligence`, `Active Perception`, `Temporal Reasoning`, `World Prediction`, `Action Generation`, `Memory`, `Tool Use`, `Skill Orchestration`, `Verification`, `Self-evaluation`, `Continual Learning`, `Cross-embodiment`, `Sim-to-Real`.

Each resource has exactly one primary category. Use tags and cross-links for secondary relationships; do not duplicate the same project.
