# GitHub Release Checklist

## Repository identity

**Repository name:** `embodied-brain-atlas`

**Description:**

> A curated knowledge map of Embodied AI, robotics foundation models, VLA, world models, robot learning, embodied agents, navigation, manipulation, datasets, and benchmarks.

**Topics:** See [`GITHUB_REPOSITORY_METADATA.md`](GITHUB_REPOSITORY_METADATA.md). The suggested set contains 15 relevant topics.

## Repository presentation

- [ ] Set `README.md` as the default repository landing page.
- [ ] Add the repository description and topics.
- [ ] Set `assets/github-social-preview.jpg` as the repository social preview image (1280 × 640).
- [ ] Check the rendered English README on desktop and mobile.
- [ ] Check the Chinese README and language links.
- [ ] Open all local links and images from the actual GitHub repository.
- [ ] Confirm the repository name, owner, and canonical URL.
- [ ] Review the license for Atlas-authored content separately from linked third-party artifacts.

## Visual system

- **Direction:** editorial research atlas.
- **Palette:** warm ivory, graphite, deep navy, muted steel blue.
- **Typography:** restrained hierarchy with native system fonts.
- **Imagery:** one brand hero, one system map, and project-specific cover images.
- **Structure:** concise landing page, eight technical domains, and three research tools.

## Search and discoverability

- Use the repository description and topics listed above.
- Keep domain names and technical terms in page titles and opening summaries.
- Prefer meaningful project names and descriptive link text.
- Avoid keyword stuffing, unrelated topics, and unsupported claims about search ranking.

## Publication

- [ ] Run `python scripts/validate_catalog.py`.
- [ ] Review the resource release-audit CSV.
- [ ] Confirm all image assets are included in the repository.
- [ ] Inspect the first GitHub Actions run.
- [ ] Publish a versioned release after the repository renders correctly.
