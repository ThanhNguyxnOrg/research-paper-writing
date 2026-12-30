# Changelog

## 0.2.2 — 2026-12-18 — Brand assets and stronger validation

- Added `assets/` with the transparent logo (`brand.png`, plus 512/256/128 px sizes), theme banner (`theme.jpg`), and a 1280x640 social preview (`social-preview.jpg`, under 1 MB) for GitHub Settings.
- Show the theme banner at the top of the README and document the assets folder.
- Strengthened the validator: it now also requires checklists, examples, license/notice files, and brand assets; checks description length, version consistency across `SKILL.md`, `README.md`, and this changelog, and the social-preview size limit.

## 0.2.1 — Refresh standards and automate validation

- Updated randomized-trial reporting from CONSORT 2010 to CONSORT 2025 and added SPIRIT 2025 for trial protocols.
- Replaced the archived NeurIPS 2021 checklist reference with the current checklist guidance and 2026 Main Track Handbook.
- Refreshed ICMJE references to its January 2026 Recommendations.
- Added peer-reviewed resources on scientific writing, publication, and peer review.
- Added acceptance cases for current reporting standards.
- Added GitHub Actions validation on pushes and pull requests.

## 0.2.0 — Restore and formalize profiles

- Restored the profile system as optional research-type and field-specific guidance.
- Added profiles for ML conferences, computing systems, empirical research, qualitative research, systematic reviews, and theoretical work.
- Integrated profile selection and precedence rules into `SKILL.md`.
- Expanded the source register with institutional research-writing resources from multiple universities.
- Added acceptance cases for profile selection and updated the structural validator.

## 0.1.0 — Initial foundation

- Added Agent Skills-compatible `SKILL.md` for research-paper writing.
- Added source-grounded references for argument structure, academic language, citations, figures, methods, statistics, reproducibility, research integrity, AI use, and submission.
- Added task workflows for planning, drafting, revising, reviewing, submission, and reviewer responses.
- Added operational checklists and neutral, placeholder-based examples.
- Added bibliography and source-to-guidance traceability.
- Added a local validator for required files and internal links.

## [0.2.3] - 2026-12-30

### Bug Fixes and Performance

- accept bracketed changelog headings in validator (#6) ([20629f1](https://github.com/ThanhNguyxnOrg/research-paper-writing/commit/20629f1e3e5e2aa2bb6fc7a688764694caaf37d0))

### Other changes

- fix(ci): disable Node version file, cache, and install for publish (#5) ([05ec3c3](https://github.com/ThanhNguyxnOrg/research-paper-writing/commit/05ec3c3a91d517f79eafdfb242a182710670a3b5))

