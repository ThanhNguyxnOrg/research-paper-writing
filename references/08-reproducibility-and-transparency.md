# Reproducibility, transparency, and research artifacts

## 1. Connect claims to the artifacts that generated them

For computational or data-driven research, a reader should be able to identify how the main results were produced. Sandve et al.'s reproducible-computational-research guidance emphasizes recording the full workflow, tools and versions, scripts, intermediate results, and the link between statements and underlying results.

For relevant results, preserve or document:

- source data and data provenance;
- inclusion/exclusion rules and preprocessing;
- code, scripts, notebooks, and configuration;
- software/library versions and environment;
- random seeds and nondeterministic components where relevant;
- parameters, hyperparameters, and model checkpoints;
- experiment commands, logs, compute resources, and runtime;
- intermediate and final outputs;
- the mapping from reported numbers/figures to source artifacts.

The right level of detail depends on the research type and venue. Reproducibility is not a promise that every result will be exactly identical under every environment; explain known sources of variation.

## 2. Apply FAIR thinking where useful

The FAIR principles—Findable, Accessible, Interoperable, Reusable—were developed for scientific data stewardship and explicitly include data, algorithms, tools, and workflows as research objects.

Use the principles as a design lens:

- **Findable:** stable identifiers, descriptive metadata, clear repository location.
- **Accessible:** documented access conditions, including controlled or restricted access when public access is not possible.
- **Interoperable:** documented formats, schemas, and dependencies.
- **Reusable:** licenses, provenance, versioning, metadata, and sufficient documentation.

FAIR does not mean every dataset must be open. Legal, privacy, safety, consent, and contractual constraints may require controlled access; explain the restriction and provide safe metadata or alternatives where possible.

## 3. Data and code availability

Follow the current venue's policy. If public release is appropriate, provide a stable location and license. If release is restricted, state what is unavailable and why, and explain how qualified access might be requested if permitted. Avoid statements like “available upon request” when the venue requires a repository or when policy prohibits that route.

Cite datasets, software, and models appropriately. Record version identifiers and persistent references when available. A code repository link alone is not a reproducibility plan.

## 4. Computational reporting

For computational experiments, consider reporting:

- hardware/accelerator model and count;
- compute provider or cluster context when relevant;
- total or per-run compute where feasible;
- training/inference details and tuning budgets;
- data splits and leakage controls;
- dependencies and environment setup;
- exact commands or scripts to reproduce key results;
- any known deterministic or nondeterministic behavior.

Use an appropriate artifact or reproducibility checklist for the field/venue. Do not mechanically copy an ML checklist into a paper where its questions do not apply.

## 5. Open science and transparent reporting

Open materials, protocols, preregistration, and transparent analysis decisions can strengthen trust and reuse. They are not universally feasible or ethically appropriate in every study. Distinguish what is openly available from what is restricted, and do not imply openness where only a summary is public.

## Source anchors

- Sandve et al. (2013), “Ten Simple Rules for Reproducible Computational Research,” *PLOS Computational Biology*. DOI: 10.1371/journal.pcbi.1003285.
- Wilkinson et al. (2016), “The FAIR Guiding Principles for scientific data management and stewardship,” *Scientific Data*. DOI: 10.1038/sdata.2016.18.
- Nosek et al. (2015), “Promoting an open research culture,” *Science*. DOI: 10.1126/science.aab2374.
- Smith et al. (2016), “Software citation principles,” *PeerJ Computer Science*. DOI: 10.7717/peerj-cs.86.
- NeurIPS, [Paper Checklist](https://neurips.cc/public/guides/PaperChecklist) (venue-specific; verify year and track).
