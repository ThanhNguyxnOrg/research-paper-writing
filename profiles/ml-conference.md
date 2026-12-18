# Profile: machine-learning conference papers

Use for empirical or methodological papers in machine learning, AI, computer vision, NLP, and closely related data-centric fields, especially when submitted to selective conferences. Do not use it merely because a paper mentions a model.

## 1. Contribution and positioning

- State whether the primary contribution is a method, theory, dataset, benchmark, analysis, application, or evaluation.
- Compare against the closest prior work, not only broad or outdated baselines.
- Distinguish a genuinely new capability from a combination, scale-up, implementation change, or evaluation improvement.
- Make novelty claims proportional to the literature search and clearly delimit the setting.
- Explain why the contribution matters beyond a small metric change.

## 2. Data and evaluation design

Check:

- data source, licenses, provenance, preprocessing, filtering, and exclusions;
- dataset splits and whether they are subject-, group-, time-, or source-independent as required;
- duplicate, near-duplicate, temporal, test-set, and pretraining contamination risks;
- train/validation/test separation and any use of validation data for selection;
- benchmark relevance, representativeness, and known limitations;
- whether the evaluation protocol matches the claim.

Do not claim generalization from a narrow benchmark without a defensible external-validity argument.

## 3. Baselines and comparisons

- Include strong, relevant, and fairly configured baselines.
- Explain why selected baselines are appropriate and identify missing comparisons.
- Use comparable data, compute budgets, tuning effort, and evaluation protocols where possible.
- Report important deviations from baseline authors' recommended configurations.
- Do not compare a tuned proposed method against deliberately weak or untuned alternatives.
- Separate improvements due to method design from improvements due to scale, data, or compute.

## 4. Methods and implementation detail

Report enough information to understand and reproduce the method, as applicable:

- architecture, objective/loss, optimization, training schedule, and hyperparameters;
- initialization, pretrained checkpoints, data augmentation, and sampling;
- model selection and early stopping;
- number of runs, random seeds, and variance across runs;
- software/framework versions, hardware, accelerator, memory, and compute budget;
- inference settings, decoding, post-processing, and deployment constraints.

Do not require every detail for every paper; explain which details are material to the claims.

## 5. Results, ablations, and robustness

- Match each experiment to a research question or claim.
- Report relevant metrics and their definitions, aggregation, and uncertainty.
- Use appropriate statistical analysis; distinguish statistical significance from practical importance.
- Include ablations that isolate the contribution of major components when the claim depends on them.
- Test sensitivity to meaningful design choices, data shifts, noise, distribution changes, or resource constraints where relevant.
- Inspect representative successes, failures, and important subgroups.
- Avoid cherry-picking seeds, tasks, metrics, and checkpoints.

## 6. Limitations, ethics, and reproducibility

- State what the model does not solve and where it is likely to fail.
- Consider privacy, bias, misuse, safety, environmental cost, and downstream impact when relevant.
- Document data/model licenses and usage constraints.
- Provide code, configs, checkpoints, evaluation scripts, or artifact instructions when feasible and permitted.
- Distinguish an artifact that exists from one that has been independently evaluated.
- Follow the current venue's checklist and disclosure rules.

## 7. Review questions

1. Does the paper's evidence support its claimed contribution?
2. Are the strongest relevant baselines and protocols included?
3. Could leakage or contamination explain the results?
4. Are data, tuning, compute, and random variation described?
5. Do ablations actually isolate the stated components?
6. Are results robust beyond one favorable metric or seed?
7. Are limitations and compute/data constraints visible?
8. Could a competent reader reproduce the central evaluation from the description?

## Output

Report critical/major issues separately from venue-specific checklist items and optional experiments. Do not turn a missing optional ablation into a fatal defect without explaining why it is necessary to support the paper's central claim.

## 7. Current-year venue requirements

- Retrieve the current conference-year handbook, author instructions, paper checklist, and supplement rules.
- For NeurIPS, use the [current Paper Checklist Guidelines](https://neurips.cc/public/guides/PaperChecklist) and the matching year's Main Track Handbook. For the 2026 cycle, see the [2026 Main Track Handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook).
- Record the conference year, track, date checked, and official URLs.
- Do not treat an archived checklist from a previous year as the current submission policy.