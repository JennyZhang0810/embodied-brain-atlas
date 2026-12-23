# Catalog Schema

The JSON and CSV files are structured indexes for search, comparison, timelines, and future website generation.

## Release and publication dates

| Field | Meaning |
|---|---|
| `first_announced_date` | First public project/model announcement date |
| `paper_first_public_date` | First public preprint or paper release date |
| `formal_publication_date` | Formal conference/journal publication, if applicable |
| `code_release_date` | First public source-code release date |
| `weights_release_date` | First public checkpoint/weights release date |
| `latest_major_update_date` | Most recent major model or project version update |
| `date_evidence` | Primary source used to establish dates |
| `date_verification` | Whether the date is exact, approximate, or pending |

Dates are not interchangeable. A paper date must not be presented as a model launch date. If the exact code/weights release date is unavailable, state the known year/month or leave it unknown.

## Other fields
- `name`: canonical resource name.
- `category`: exactly one primary brain-domain category.
- `type`: model, paper, dataset, benchmark, simulator, framework, runtime, etc.
- `description`: factual summary.
- `key_idea`: main technical contribution.
- `inputs_outputs`, `training_data`, `embodiment`, `evaluation`: technical metadata.
- `use_cases`, `limitations`, `atlas_insight`: practical interpretation.
- `primary_url`, `repository_url`, `paper_or_project_url`, `weights_url`: source/artifact links.
- `availability_notes`, `license`, `verification_status`, `last_verified`: access and curation status.

A public paper or project page does not imply public code, weights, data, or commercial-use rights.


## Release audit export

`release-audit.csv` is a review-oriented export containing canonical name, category, primary source, public/paper date, code/weights date, license and verification status. It is intended for manual review and issue tracking, not as a replacement for the full catalog.
