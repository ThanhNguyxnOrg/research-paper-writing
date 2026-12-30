#!/usr/bin/env python3
"""Validate the structure and internal Markdown links of this Agent Skill."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md", "README.md",
    "references/01-core-principles.md",
    "references/02-structure-and-narrative.md",
    "references/03-section-by-section.md",
    "references/04-academic-language.md",
    "references/05-literature-and-citations.md",
    "references/06-figures-and-tables.md",
    "references/07-methods-results-and-statistics.md",
    "references/08-reproducibility-and-transparency.md",
    "references/09-research-integrity-and-ai.md",
    "references/10-venue-and-submission.md",
    "references/11-latex-and-project-hygiene.md",
    "workflows/plan-paper.md", "workflows/draft-paper.md",
    "workflows/revise-paper.md", "workflows/review-paper.md",
    "workflows/prepare-submission.md", "workflows/respond-to-reviewers.md",
    "profiles/README.md", "profiles/ml-conference.md",
    "profiles/computing-systems.md", "profiles/empirical-research.md",
    "profiles/qualitative-research.md", "profiles/systematic-review.md",
    "profiles/theoretical-work.md",
    "sources/bibliography.md", "sources/source-to-guidance.md",
    "tests/acceptance-cases.md",
    "checklists/planning.md", "checklists/claims-and-citations.md",
    "checklists/figures-and-results.md", "checklists/section-review.md",
    "checklists/pre-submission.md",
    "examples/abstract-skeleton.md", "examples/claim-calibration.md",
    "examples/paragraph-revision.md", "examples/review-report-template.md",
    "CHANGELOG.md", "NOTICE.md", "LICENSE", "LICENSE-CODE", "VALIDATION.txt",
    "assets/README.md", "assets/brand.png", "assets/logo-512.png",
    "assets/logo-256.png", "assets/logo-128.png",
    "assets/theme.jpg", "assets/social-preview.jpg",
]
errors = []
for item in REQUIRED:
    if not (ROOT / item).is_file():
        errors.append(f"Missing required file: {item}")

skill = ROOT / "SKILL.md"
if skill.exists():
    content = skill.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter")
    else:
        match = re.match(r"---\n(.*?)\n---\n", content, re.S)
        if not match:
            errors.append("Could not parse YAML frontmatter fence")
        else:
            fm = match.group(1)
            name = re.search(r"(?m)^name:\s*([^\s]+)\s*$", fm)
            desc = re.search(r"(?m)^description:\s*(.+)$", fm)
            if not name:
                errors.append("Frontmatter missing name")
            else:
                value = name.group(1).strip("'").strip('"')
                if value != ROOT.name:
                    errors.append(f"Skill name '{value}' must match directory '{ROOT.name}'")
                if len(value) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
                    errors.append("Skill name violates Agent Skills naming constraints")
            if not desc or not desc.group(1).strip():
                errors.append("Frontmatter missing non-empty description")
            elif len(desc.group(1).strip()) > 1024:
                errors.append("Frontmatter description exceeds 1024 characters")
            version = re.search(r'(?m)^\s*version:\s*"?([^"\s]+)"?\s*$', fm)
            if not version:
                errors.append("Frontmatter missing metadata.version")
            else:
                expected = version.group(1)
                readme = ROOT / "README.md"
                if readme.exists() and f"Version `{expected}`" not in readme.read_text(encoding="utf-8"):
                    errors.append(f"README.md does not state Version `{expected}`")
                changelog = ROOT / "CHANGELOG.md"
                if changelog.exists() and not re.search(
                    rf"(?m)^## \[?{re.escape(expected)}\]?\b", changelog.read_text(encoding="utf-8")
                ):
                    errors.append(f"CHANGELOG.md has no ## {expected} entry")

social = ROOT / "assets/social-preview.jpg"
if social.exists() and social.stat().st_size >= 1_000_000:
    errors.append("assets/social-preview.jpg must stay under the 1 MB GitHub limit")

link_re = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    content = md.read_text(encoding="utf-8")
    for raw in link_re.findall(content):
        target = raw.strip().split()[0].strip("<>")
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (md.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"Link escapes skill directory: {md.relative_to(ROOT)} -> {target}")
            continue
        if not resolved.exists():
            errors.append(f"Broken local link: {md.relative_to(ROOT)} -> {target}")

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

md_count = len(list(ROOT.rglob("*.md")))
print("VALIDATION PASSED")
print(f"Skill: {ROOT.name}")
print(f"Markdown files: {md_count}")
print(f"Required files checked: {len(REQUIRED)}")
print("Frontmatter, version consistency, assets, and internal Markdown links: OK")
