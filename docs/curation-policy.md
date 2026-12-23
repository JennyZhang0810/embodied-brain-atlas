# Curation Policy

## Inclusion
Include resources that directly support embodied intelligence research or engineering: embodied foundation models, world models, spatial models, manipulation/diagnosis models, embodied agents, robot skills, task runtimes, robot datasets, simulators, benchmarks, and brain-to-robot interfaces. Commercial embodied-AI products may be included as references when technically relevant.

## Required metadata
Canonical source; one primary category; resource type; what it is; key idea; inputs/outputs where relevant; useful scenarios; limitations; code/weights/paper/data/access status; license; verification state.

## Evidence hierarchy
1. Official repository, paper, model card, dataset card, or product documentation.
2. Official lab/company technical announcement.
3. Peer-reviewed paper or reputable proceedings.
4. Secondary reporting only when primary sources are unavailable.

## Availability labels
`CODE`, `WEIGHTS`, `PAPER`, `DATASET`, `BENCHMARK`, `RESEARCH`, `PARTNER ACCESS`, `COMMERCIAL`, `VERIFY`. A paper is not code. Public weights do not imply commercial rights.

## Verification states
- `seed_entry_pending_manual_review`: annotated, not fully checked.
- `link_checked`: canonical source opened and reachable.
- `metadata_checked`: release, version, license, and access inspected.
- `reproduced_or_tested`: artifact actually run/tested with environment and scope documented.

Avoid unsupported “SOTA”, “best”, or “production-ready” claims. Distinguish simulation, lab demo, pilot, and production use. Prefer quality over volume.


## Domain-page standard
Every primary domain page begins with:
1. Current field stage and maturity statement.
2. Main technical routes and evolution.
3. Current landscape and evidence boundaries.
4. Representative resources with technical annotations.
5. Atlas Insight and open challenges.
6. Further reading.

Field-stage summaries must be reviewed periodically and distinguish established capabilities, active research, early demonstrations, and unverified claims.


## No placeholder expertise
Do not fill technical fields with generic statements that look like research findings. If inputs/outputs, training data, embodiment, or evaluation are not documented in the primary source or have not been extracted, write `Not yet normalized in the Atlas record` and keep the source link. A generic caution is not an Atlas Insight; meaningful insight must identify a specific architectural trade-off, evidence boundary, or adoption implication.


## Research watchlist
Candidates without a canonical primary source, artifact page, or license evidence belong in `docs/research-watchlist.md`, not in the curated catalog. A secondary inventory may identify a lead but is not sufficient evidence for a full resource entry.
