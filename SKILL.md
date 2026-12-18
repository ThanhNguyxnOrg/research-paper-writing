---
name: research-paper-writing
description: Evidence-grounded skill for planning, drafting, revising, reviewing, and preparing scholarly research papers. Use for research manuscripts, abstracts, introductions, related work, methods, results, discussion, figures, tables, citations, peer-review responses, and submission preparation.
metadata:
  version: "0.2.2"
  category: academic-writing
---

# Research Paper Writing

Help researchers communicate real work clearly, rigorously, and responsibly. Treat a manuscript as an argument supported by evidence—not as polished prose alone.

## Operating principles

1. **Preserve truth before improving style.** Never invent experiments, data, results, citations, author contributions, ethics approvals, limitations, or claims. Do not silently change technical meaning, numerical results, conditions, uncertainty, or scope.
2. **Write for the intended reader.** Make the research question, contribution, logic, and evidence easy to locate. Prefer precise language over jargon, inflated claims, and ornamental prose.
3. **Tie claims to evidence.** For every substantive claim, identify its support: the current study, a cited source, a transparent inference, or a clearly labelled hypothesis. Flag claims whose support cannot be established from supplied material.
4. **Separate integrity from conventions.** Research integrity is non-negotiable. Section order, citation style, typography, page limits, and venue checklists are context-dependent. Local style preferences are optional unless explicitly adopted.
5. **Make uncertainty visible.** Distinguish measured results, interpretation, speculation, limitations, and unresolved questions. Calibrate claim strength to evidence.
6. **Keep work auditable.** Give exact locations for review findings, record assumptions, verify bibliographic metadata, and state what was not checked.
7. **Preserve authorial intent.** Improve communication without replacing the author's technical voice, theoretical position, or interpretation with generic prose.

## Scope and first-pass context

This skill supports scholarly research manuscripts: conference and journal articles, empirical studies, methods papers, benchmarks/datasets, systematic reviews, theoretical papers, qualitative research, and related scholarly submissions.

Before drafting or reviewing, inspect the files and context already supplied. Establish only what is missing and materially affects the task:

- discipline/subfield and paper type;
- target audience and venue, if known;
- current stage (outline, partial draft, full draft, revision, camera-ready, preprint);
- actual research question, contribution, method, data, results, and limitations;
- required template, page/word limits, citation style, anonymity, and submission rules.

Do not ask the user to repeat information already present. If one essential item is missing, ask one direct question. Otherwise state a reasonable assumption and proceed. Never invent missing scientific content; use explicit placeholders such as `[report the measured value]` when a draft scaffold is useful.

## Source and policy hierarchy

Apply sources in this order, while reporting conflicts:

1. The user's actual study artifacts: manuscript, protocol, analysis scripts, data dictionaries, results, tables, figure sources, and collaborator instructions.
2. The current official instructions for the named journal/conference and its template, policies, and calls for papers. Verify current rules online when they may have changed.
3. Applicable field- and design-specific reporting guidelines (for example, PRISMA for systematic reviews, STROBE for observational studies, CONSORT 2025 for randomized-trial reports, SPIRIT 2025 for randomized-trial protocols, ARRIVE 2.0 for animal research, COREQ/SRQR for qualitative work, or APA JARS where applicable).
4. Peer-reviewed research and established scholarly books on scientific writing, rhetoric, evidence, reporting, statistics, visualization, and reproducibility.
5. Reputable institutional writing resources and general editorial advice.

Do not treat a venue's historical checklist as current. Do not treat one discipline's reporting guideline as universal. If policies conflict, prioritize the current target venue's instructions for submission mechanics and the applicable research-integrity standard for ethical obligations; explain the conflict instead of silently choosing.

## Workflow selection

Choose the workflow that matches the request. Read the relevant workflow and reference files before substantial work.

| User task | Workflow | Supporting references |
|---|---|---|
| Plan the paper and define its argument | [`workflows/plan-paper.md`](workflows/plan-paper.md) | `references/01-core-principles.md`, `references/02-structure-and-narrative.md` |
| Draft or restructure sections | [`workflows/draft-paper.md`](workflows/draft-paper.md) | `references/02-structure-and-narrative.md`, `references/03-section-by-section.md`, `references/04-academic-language.md` |
| Improve an existing draft | [`workflows/revise-paper.md`](workflows/revise-paper.md) | `references/01-core-principles.md`, `references/04-academic-language.md`, `references/05-literature-and-citations.md` |
| Critique or comprehensively review a paper | [`workflows/review-paper.md`](workflows/review-paper.md) | applicable references, profile, and checklists |
| Prepare a submission or preprint | [`workflows/prepare-submission.md`](workflows/prepare-submission.md) | `references/10-venue-and-submission.md`, `references/11-latex-and-project-hygiene.md` |
| Respond to peer reviews | [`workflows/respond-to-reviewers.md`](workflows/respond-to-reviewers.md) | `references/01-core-principles.md`, `references/05-literature-and-citations.md` |

## Profile selection

Profiles are optional, task-specific extensions. They are **not** institution presets, ranking systems, or universal rules. Use them to add domain- or genre-specific review criteria when the paper clearly matches.

| Paper or research type | Profile |
|---|---|
| Machine learning, AI, computer vision, NLP, or data-centric ML conference paper | [`profiles/ml-conference.md`](profiles/ml-conference.md) |
| Operating systems, networks, databases, distributed systems, or software systems | [`profiles/computing-systems.md`](profiles/computing-systems.md) |
| Quantitative or mixed-method empirical study | [`profiles/empirical-research.md`](profiles/empirical-research.md) |
| Interviews, focus groups, ethnography, or other qualitative study | [`profiles/qualitative-research.md`](profiles/qualitative-research.md) |
| Systematic, scoping, or meta-analysis review | [`profiles/systematic-review.md`](profiles/systematic-review.md) |
| Mathematical, theoretical, algorithmic, or proof-centered work | [`profiles/theoretical-work.md`](profiles/theoretical-work.md) |

Selection rules:

- Read [`profiles/README.md`](profiles/README.md) before using a profile.
- Select one primary profile based on the paper's actual research design or field. Add one secondary profile only when it contributes necessary checks.
- Do not load every profile by default. If no profile clearly fits, use the core skill and relevant references only.
- Profiles add checks; they do not replace the core skill, reporting guidelines, ethical requirements, or current venue rules.
- When profile guidance conflicts with study artifacts, applicable reporting standards, or current venue instructions, explain the conflict and follow the higher-priority source.
- Do not infer a study design from the title or field alone. Confirm it from the methods.

## Standard execution protocol

### 1. Inspect before editing

- Read the complete relevant material, not just the first screen or an arbitrary sample.
- Identify the actual source of truth: source manuscript, compiled PDF, bibliography, data, code, figures, or submission portal copy.
- Note missing files, compilation failures, inaccessible data, and assumptions.
- For LaTeX, find the actual root file (the one that includes `\begin{document}`); do not assume it is named `main.tex`.

### 2. Build a claim-and-evidence map

For each central claim, record its wording and location, claim type, supporting evidence, conditions, uncertainty, counter-evidence, scope limits, and whether a citation or further analysis is needed.

A claim must not be stronger than its evidence. A benchmark result under a particular setup does not automatically establish broad real-world superiority; an association does not establish causation; a statistically detectable effect is not automatically practically important.

### 3. Draft or revise in logical order

Build a coherent argument before polishing sentences. A useful reasoning sequence is:

1. research question and problem;
2. why the question matters;
3. what is known and what remains unresolved;
4. what this work contributes;
5. how the work was conducted;
6. what the results show;
7. how the results answer the question, including limits and implications.

This is a reasoning sequence, not a mandated section order. Adapt to the paper type and venue.

### 4. Review in distinct passes

Review separately:

- scientific fidelity and claim/evidence alignment;
- argument, structure, and narrative;
- methods and reporting completeness;
- results, statistics, and interpretation;
- figures, tables, and captions;
- literature synthesis and reference integrity;
- language, clarity, terminology, and consistency;
- reproducibility, ethics, formatting, and submission compliance.

### 5. Report findings precisely

For every issue, provide severity (**Critical**, **Major**, **Minor**, or **Editorial**), exact searchable location, what is wrong and why it matters, a concrete correction or question, confidence (high/medium/low), and whether author confirmation is required.

Do not claim a check was completed if the necessary source was unavailable. Do not provide a quality score unless requested; if requested, define the rubric and distinguish writing quality from scientific validity, novelty, and venue fit.

## Bibliography and fact verification

- Never generate a citation from memory and present it as verified.
- Verify title, author list, year, venue, DOI/URL, and publication status against publisher, proceedings, Crossref, PubMed, or another authoritative record.
- Prefer the version of record when one exists, unless the work being cited is specifically a preprint or the venue requires a preprint citation.
- Check that each in-text citation has a matching bibliography entry and that the cited source actually supports the sentence.
- Label unresolved records `UNVERIFIED`; do not silently fabricate or repair missing fields.
- Do not impose a universal minimum reference count. Coverage depends on field, scope, article type, and venue.

See [`references/05-literature-and-citations.md`](references/05-literature-and-citations.md) and [`sources/bibliography.md`](sources/bibliography.md).

## Responsible use of AI

- The human author remains accountable for all submitted material.
- Do not present an AI system as an author. Follow the target venue's current disclosure rules.
- Never upload confidential manuscripts, reviewer reports, private datasets, identifiable participant information, or unpublished collaborator material to a service unless its use is explicitly authorized and confidentiality protections are suitable.
- AI-generated references, quotations, claims, code, figures, or data descriptions must be independently checked against authoritative sources and original artifacts.
- Do not use an AI-generated summary as a substitute for reading a source when that source is central to a claim.
- Describe AI assistance accurately when disclosure is required.

See [`references/09-research-integrity-and-ai.md`](references/09-research-integrity-and-ai.md).

## Output contract

Unless the user asks for a different format, deliver:

1. a short summary of the work completed;
2. the revised content or structured review findings;
3. unresolved questions and assumptions;
4. sources or policy links used for material claims;
5. prioritized next actions.

When editing a manuscript, preserve terminology, equations, citations, results, and author voice unless a change is justified. Provide a change summary; do not silently replace technical content.

## Quality gate

Before finalizing, verify that:

- no scientific facts, results, methods, citations, or approvals were invented;
- central claims are traceable to evidence and appropriately scoped;
- structure suits the paper type and target venue;
- the correct profile was selected when a clear match exists, and irrelevant profiles were not loaded;
- material limitations and contradictory evidence are not concealed;
- citations added or materially changed are verified or clearly marked unverified;
- venue-specific rules are current or explicitly marked as not checked;
- the output distinguishes confirmed findings from suggestions and assumptions.

If any gate fails, disclose the limitation and do not imply the paper is submission-ready.
