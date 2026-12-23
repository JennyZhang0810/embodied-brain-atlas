# Completeness Audit — 2026-12-23

## Executive conclusion

The catalog is **not complete and should not be described as comprehensive**. This pass corrected duplicate aliases and added newly identified resources, but full global completeness is not provable and many entries still need primary-source verification.

## Current snapshot

- Unique canonical resources: 131
- Primary technical domains: 8
- Duplicate canonical names: 0
- Entries with no first-public or paper date recorded: 116
- Entries still pending manual verification: 131

## Additions from this audit

- Navigation: LightNav-0.5 Flash (2026-12-22).
- Foundation models: GR00T N1.7 and RynnVLA-002 (release details still need primary artifact checks).
- World models: WLA-0 and World Pilot.
- Data: AIRoA MoMa 5k; Egocentric-100K, Hy-Embodied-0.5 UMI and SynGrasp-1B surfaced in a late-2026 secondary inventory, but canonical cards/licenses remain unconfirmed.
- Evaluation: MAGMA-Bench and EmboCoach-Bench.

## Remaining gaps by domain

1. Foundation models: inventory more 2025–2026 VLA variants (UniVLA, CoWVLA, AtomVLA, NORA-1.5, Motus, DUST) and separate model family, checkpoint, and post-training variant.
2. World models: investigate Fast-WAM, World2Act, WLA-0, World Pilot and other WAM-guided VLA approaches; distinguish standalone models from integration frameworks.
3. Spatial intelligence: strengthen active perception, object-centric spatial memory, 3D grounding, outdoor/UAV navigation and dynamic-scene updates.
4. Manipulation: expand contact-rich manipulation, bimanual policies, tactile sensing, dexterous skills, mobile manipulation and recovery.
5. Perception/diagnosis: expand temporal diagnosis, OCR/instrument reading, state estimation, open-vocabulary 3D grounding and evidence-grounded anomaly analysis.
6. Agents/harness: expand execution-time scheduling, asynchronous inference, memory benchmarks, skill verification, recovery and self-evaluation.
7. Data/training: confirm canonical dataset cards, modality schemas, collection embodiments, splits and licenses for late-2026 datasets.
8. Simulation/evaluation: expand dynamic-task, long-horizon, multi-robot, continual-learning and real-world evaluation protocols.

## Data quality findings

- Date fields exist for all records, but most individual dates remain unknown or pending. Schema coverage is not date verification.
- Code and checkpoint release dates are not yet confirmed for most projects.
- Some primary URLs are papers or project pages, not direct code/checkpoint links.
- Code, weights and dataset licenses must be checked separately.
- Benchmark scores from incompatible protocols must not be compared.
- A paper date, announcement date, repository creation date and checkpoint release date are distinct events.

## Release gate

Do not call the repository comprehensive until canonical sources, duplicate cleanup, date evidence, code/weights/data access, licenses, domain coverage and actual GitHub rendering have been reviewed.


## Second release-audit pass — 2026-12-23

### Additional primary-source research added
- Foundation / VLA: UniVLA, NORA-1.5, AtomVLA.
- World models: Motus, FAWAM.
- Spatial intelligence: X-Nav and active-perception beam search.
- Manipulation: UniDex and DexJoCo.
- Agent/harness: RegenHarness and EmbodiedSWE / EMBODIEDSWE-BENCH.
- Data: TacClaw-Infinity.
- Evaluation: Bench2Dex.
- Perception/diagnosis: CIPHER and FISHER/RMIS.

### Important interpretation corrections
- NORA-1.5 is a VLA with world-model/action preference reward post-training; it is not itself a standalone WAM.
- AtomVLA is a VLA post-training framework using a predictive latent world model; do not list it as a pure world model.
- World Pilot is a WAM-guided VLA integration framework, not a standalone foundation model.
- FAWAM is a force-aware WAM and belongs in world models, while TouchWAM is a tactile manipulation/WAM crossover.
- EmbodiedSWE evaluates coding agents that develop robot policies; it is distinct from benchmarks evaluating an agent executing a user task.
- FISHER/RMIS is industrial time-series diagnosis support, not a visual perception model.

### Still not release-ready
The new entries have primary papers or official pages identified, but code/weight/data licenses are not fully verified. Many legacy records also have missing publication and artifact dates. Do not advertise all records as fully verified.


## Release-audit snapshot after second pass

- Canonical resources: 146
- Records with first-public or paper date recorded: 30
- Records without a confirmed first-public or paper date: 116
- Records with code release date recorded: 4
- Records with weights release date recorded: 4
- All resource rows have date fields, but blank values remain unknown/pending.
- Duplicate canonical names after cleanup: 0

The current record count is an index size, not a completeness score. The remaining 116 missing dates and sparse code/weight release metadata are a release-blocking quality gap if the project intends to advertise every entry as fully timestamped.


## Finalization pass — release metadata snapshot

- Canonical resources: 146
- Records with first-public or paper date: 31
- Records with code release date recorded: 5
- Records with weights release date recorded: 5
- Unknown code/weights dates remain blank; access restrictions are described in `availability_notes`, not misrepresented as dates.
- Motus official repository reports pretrained checkpoints and training code initially released 2025-12-16.
- RynnBrain 1.1 official repository reports 1.1 checkpoints and technical report released 2026-07-16.
- LightNav-0.5 Flash official announcement (2026-12-22) describes vendor trial access, not a public code/weight license.
- GR00T N1.7 remains flagged for license reconciliation; do not infer commercial rights from announcement wording alone.


## Link and chronology UI correction — 2026-12-23

- Resource pages now expose separate labeled links for project pages, papers/technical reports, code repositories, and model weights when those URLs exist.
- Removed dead `#` fallbacks from the interactive preview; resources without a known source show a clear missing-source label instead of a fake link.
- All eight domain resource sections and the release timeline are sorted newest-first by first public/announcement or paper date. Undated resources are grouped at the end.
- Added primary-source-backed dates for Nav2 (2018-12-17 initial Navigation2 announcement), ORB-SLAM3 (2020-07-23 preprint; official v1.0 date 2021-12-22), and RTAB-Map (open-source since 2013).
- Current dated coverage: 34/146 records have a known first-public/paper/formal-publication date; 112 remain undated. Code dates: 6; weights dates: 5.
