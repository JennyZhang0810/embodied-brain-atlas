#!/usr/bin/env python3
"""Validate Embodied Brain Atlas catalog structure and repository-local links."""
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "resources.json"
ALLOWED = {
    "01-foundation-models", "02-world-models", "03-spatial-intelligence",
    "04-manipulation", "05-perception-diagnosis", "06-agents-harness",
    "07-data-training", "08-simulation-evaluation",
}
errors = []
rows = json.loads(CATALOG.read_text(encoding="utf-8"))
names = [r.get("name", "").strip() for r in rows]
if any(not n for n in names):
    errors.append("Catalog contains an empty resource name.")
if len(names) != len(set(names)):
    errors.append("Catalog contains duplicate canonical resource names.")
for i, r in enumerate(rows, 1):
    if r.get("category") not in ALLOWED:
        errors.append(f"Record {i} ({r.get('name')}): invalid primary category.")
    for field in ("primary_url", "paper_or_project_url", "repository_url", "weights_url"):
        value = r.get(field, "")
        if value and not re.match(r"^https?://", value):
            errors.append(f"Record {i} ({r.get('name')}): {field} is not an HTTP(S) URL.")
    for field in ("description", "key_idea", "use_cases", "limitations"):
        if not str(r.get(field, "")).strip():
            errors.append(f"Record {i} ({r.get('name')}): missing {field}.")
# Check repository-local Markdown links and image references.
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if target and target != "CANONICAL_URL" and not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: broken local link -> {target}")
    for target in re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', text, flags=re.I):
        if target.startswith(("http://", "https://", "data:")):
            continue
        if not (ROOT / target).resolve().exists() and not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: missing image -> {target}")
if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
print(f"OK: {len(rows)} canonical resources; no duplicate names, invalid categories, or broken local Markdown/image links.")
