# Workflow: review a research paper

## Goal

Provide an exhaustive, evidence-based review of the requested dimensions, with actionable locations and clear limits on what was inspected.

## Review scope

Confirm or infer the review scope: writing/presentation, scientific logic, methods, statistics, reproducibility, reporting completeness, venue compliance, or a full review. Clearly separate writing quality from novelty, impact, and scientific validity.

## Preparation

1. Read the complete manuscript, not a sample.
2. Inspect the compiled PDF and source files where available.
3. Read bibliography and relevant data/code/figure sources.
4. Identify target venue and applicable reporting guidelines.
5. Record missing artifacts and any checks that cannot be performed.

## Review passes

### Pass A — contribution and narrative

- Is the research question clear and important within its context?
- Is the gap accurately represented?
- Are contributions specific and proportionate?
- Does each main section advance the argument?

### Pass B — claim and evidence alignment

- Is every central claim supported by study evidence or a valid citation?
- Are experimental settings, assumptions, and scope stated?
- Are causal/mechanistic/generalization claims justified?
- Are negative, mixed, or failure results omitted where that omission misleads?

### Pass C — methods and results

- Are design, data, samples, measures, procedures, baselines, metrics, and analysis sufficiently reported?
- Are statistical results interpretable and appropriately contextualized?
- Are uncertainty, sample size, exclusions, and multiple comparisons addressed where relevant?
- Are results consistent across abstract, text, figures, tables, and supplements?

### Pass D — literature and citations

- Are key related works covered and fairly represented?
- Are citations precise and balanced?
- Are references real, correctly attributed, and correctly versioned?
- Are citations and bibliography entries cross-linked?

### Pass E — figures and tables

- Does each visual have a clear purpose?
- Is the encoding accurate and legible?
- Are units, samples, uncertainty, captions, legends, and source data clear?
- Does each figure agree with the text and source values?

### Pass F — language and structure

- Are paragraphs coherent and transitions explicit?
- Are terms and abbreviations consistent?
- Are sentence structure and emphasis easy to follow?
- Does the prose avoid vague, inflated, or ungrounded statements?

### Pass G — integrity, reproducibility, and venue rules

- Are ethics, authorship, conflicts, and AI disclosures handled according to current policy?
- Are data/code/materials and procedural details reported as required?
- Are current venue formatting and submission rules met?

## Severity model

- **Critical:** possible fabrication, serious factual contradiction, unsupported central conclusion, major integrity/confidentiality concern, or a defect that makes the main claim unevaluable.
- **Major:** material gap in reasoning, methods, evidence, statistics, reporting, or visual interpretation.
- **Minor:** localized clarity, consistency, completeness, or presentation issue that does not change the core conclusion.
- **Editorial:** grammar, punctuation, formatting, or typographic correction.

Avoid labelling a stylistic preference as a defect. Include confidence and whether author confirmation is required.

## Finding format

~~~text
[Severity] [Confidence] Category — Location
Search: "exact searchable excerpt" or Figure/Table identifier
Finding: what is wrong and why it matters.
Recommendation: concrete action or question.
Verification: confirmed from [artifact/source] | requires author confirmation.
~~~

Use page/section/figure numbers as additional locators, not as the only locator. Avoid long verbatim excerpts; use only the fragment needed to identify the issue.

## Report structure

1. Scope, artifacts inspected, and limitations.
2. Executive summary: main strengths and highest-priority issues.
3. Findings ranked by severity.
4. Section-by-section strengths and weaknesses.
5. Citation/reference verification status.
6. Venue/reporting checklist status.
7. Prioritized action plan.

Do not say “the paper passed” if important checks were impossible. Do not assign numeric scores unless requested and a transparent rubric is defined.
