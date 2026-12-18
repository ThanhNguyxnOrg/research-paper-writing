# Methods, results, and statistical reporting

## 1. Methods: report what was actually done

The method section should allow readers to assess the validity of the work and, where appropriate, reproduce or audit it. Report the details that can materially affect the results, not every implementation trivia.

Depending on the design, include:

- research design and setting;
- population, sample, dataset, materials, and inclusion/exclusion criteria;
- collection or curation procedures;
- variables, constructs, instruments, measures, and operational definitions;
- treatment/intervention or model architecture/algorithm;
- preprocessing, filtering, normalization, and data splits;
- comparison baselines and selection rationale;
- training, tuning, validation, and test procedures;
- metrics and statistical analysis plan;
- software, hardware, environment, versions, parameters, and randomization details;
- ethics, consent, registration, and safety information where applicable.

Distinguish pre-specified procedures from exploratory or post hoc work. State deviations. Do not retrofit a tidy protocol that was not followed.

## 2. Results: make the evidence inspectable

For each major research question:

- state the finding;
- identify the population/data/condition and metric;
- provide appropriate numerical or qualitative evidence;
- report relevant uncertainty or variation;
- compare against the appropriate baseline or reference;
- point to the supporting figure, table, proof, or appendix;
- note null, negative, mixed, or failure cases where they materially affect the conclusions.

Avoid unqualified “better” or “significant” when the comparison, metric, statistical meaning, or practical relevance is unclear. Report absolute values and effect sizes when helpful, not just relative percentages.

## 3. Statistical claims require statistical context

Do not equate a p-value with the probability that a hypothesis is true, the size of an effect, or the probability that a result is due to chance. The ASA statement on p-values warns against reducing scientific reasoning to a threshold alone.

Where appropriate to the design and field, report:

- effect size and uncertainty interval;
- sample size and unit of analysis;
- statistical model and assumptions;
- test statistic and p-value with appropriate precision;
- multiple-comparison handling;
- missing-data treatment;
- model diagnostics and sensitivity/robustness analyses;
- whether tests were planned or exploratory.

Do not force a confidence interval or a particular test into a design where it is not meaningful. Follow the field's accepted reporting standard.

## 4. Baselines and comparisons

A comparative claim depends on fair experimental conditions. Check that methods are compared on appropriate data, splits, metrics, tuning budgets, compute budgets, and evaluation protocols. Report important deviations and constraints. Avoid selecting baselines only because they make the proposed method look favorable.

## 5. Limitations and failure cases

A limitations section should identify meaningful threats to validity and boundaries on interpretation. Include limitations of data, sampling, measurement, assumptions, compute, evaluation, confounding, robustness, generalization, and external validity as relevant.

Show failure cases when they help readers understand system behavior or the boundary of a claimed capability. Failure cases are not merely decorative examples; explain what they reveal and whether they change the paper's claims.

## 6. Research-design-specific reporting

Use a reporting guideline aligned to the actual study design. Examples include:

- PRISMA for systematic reviews and meta-analyses;
- CONSORT for randomized trials;
- STROBE for observational studies;
- ARRIVE for animal research;
- CARE for case reports;
- SRQR/COREQ for qualitative research;
- TRIPOD for prediction-model studies;
- APA JARS for relevant quantitative, qualitative, and mixed-methods reporting.

These tools guide what to report. They do not replace sound research design, venue instructions, or disciplinary judgment. Check the current guideline and applicable extensions.

## Source anchors

- Wasserstein & Lazar (2016), “The ASA's Statement on p-Values: Context, Process, and Purpose.” DOI: 10.1080/00031305.2016.1154108.
- APA Style, [Journal Article Reporting Standards](https://apastyle.apa.org/jars).
- NeurIPS, [Paper Checklist Guidelines](https://neurips.cc/Conferences/2021/PaperInformation/PaperChecklist) (archived venue-specific example; verify current conference rules).
- EQUATOR Network, [Reporting Guidelines](https://www.equator-network.org/).
