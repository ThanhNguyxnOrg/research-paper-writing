# Core principles: write to communicate research faithfully

## 1. Scientific writing is an argument, not a decoration layer

A paper should enable a reader to understand what question was asked, why it matters, what was done, what was found, what the evidence supports, and what remains uncertain. Editing is successful when it improves the reader's ability to reconstruct the author's reasoning without changing the research itself.

Gopen and Swan's reader-expectation approach is especially useful: readers rely on sentence subjects, syntactic closure, emphasis positions, and the flow from familiar to new information. It supports concrete editing decisions—keep important subject–verb relationships visible, place key new information where the sentence naturally emphasizes it, and connect each sentence to the context already established. It is not a license to flatten complex scientific ideas or force every sentence into one template.

## 2. Make the contribution explicit and proportionate

A reader should not have to infer the main contribution from a long list of technical details. State the contribution plainly in the abstract and introduction, then make the methods and results substantiate it.

A useful internal test is whether the central contribution can be described in a short paragraph or a few precise sentences. This is a diagnostic, not a universal requirement to use a numbered contribution list or a fixed sentence count.

Separate:

- **Problem:** the question or limitation being addressed.
- **Contribution:** what this work adds (method, dataset, theory, evidence, analysis, benchmark, or synthesis).
- **Evidence:** what observations, proofs, experiments, or analysis substantiate it.
- **Implication:** what follows from the evidence, within its limits.

Do not label a contribution “novel,” “first,” “comprehensive,” “general,” or “state of the art” unless the literature and study design justify that characterization.

## 3. Claim strength must track evidence strength

Use a claim–evidence ledger. For every important statement, classify it as:

| Claim type | Evidence usually needed | Common overreach |
|---|---|---|
| Descriptive | Valid measurement or documented source | Generalizing beyond sampled data |
| Comparative | Fair baseline, same conditions, appropriate metric | “Outperforms all methods” from a narrow comparison |
| Causal | Design/identification strategy that supports causality | Treating correlation or ablation as causal proof |
| Mechanistic | Direct evidence for the proposed mechanism, or careful triangulation | Inferring mechanism from performance alone |
| Theoretical | Stated assumptions and valid derivation/proof | Hiding assumptions or extending a theorem beyond its domain |
| Generalization | Representative settings or explicit external-validity argument | Treating one benchmark as universal evidence |
| Implication | Evidence plus a reasoned interpretation | Claiming deployment or societal effects not studied |

Where support is incomplete, narrow the claim, state the conditions, or identify the missing evidence. Do not hide null or contradictory results that materially affect the argument.

## 4. Keep experiments aligned with the claimed contribution

The experiments, analyses, proofs, and qualitative evidence should collectively answer the research questions and support the paper's central claims. Side analyses can be valuable, but they should not crowd out evidence needed to establish the main contribution.

Ask of each major experiment:

- Which claim or research question does it address?
- Why is this dataset, setting, baseline, metric, or comparison appropriate?
- What result would count against the hypothesis?
- Are uncertainty, variability, negative cases, and failure modes visible where relevant?
- Can the reader distinguish the primary analysis from exploratory analysis?

## 5. The standards hierarchy

Every rule in this skill should be interpreted at one of three levels:

### Level A — integrity and fidelity requirements

Examples: do not fabricate; cite sources accurately; report methods and results truthfully; disclose material limitations; respect confidentiality, consent, and authorship; do not misrepresent uncertainty. These apply across disciplines, subject to relevant ethical and legal specifics.

### Level B — field-, design-, and venue-dependent standards

Examples: IMRaD conventions, statistical reporting, qualitative methodology, structured abstracts, blinded review, page limits, reference formatting, data statements, artifact badges, reporting checklists. Identify the applicable standard and its current version.

### Level C — local style preferences

Examples: target paragraph length, a particular font/color palette, `main.tex` naming, Overleaf/Dropbox preferences, preferred location of related work, or a lab-specific visual style. Treat these as optional unless the user or project explicitly adopts them.

Never promote a Level C preference into a universal rule. Local writing and presentation preferences may be useful in a particular group or project, but should remain optional rather than being built into the default behavior for every scientific paper.

## 6. Be reader-centered without oversimplifying

Assume readers are intelligent but not inside the authors' heads. Define specialized terms when they first become necessary, connect each paragraph to the preceding argument, and avoid unnecessary terminology. Do not remove technical precision simply to make prose shorter.

A practical reader test:

1. Can the reader identify the subject of each paragraph?
2. Is the relation between adjacent sentences explicit?
3. Does the paragraph make one main move, or does it contain multiple unrelated moves?
4. Does the next paragraph answer a question raised by the current one?
5. Can a competent reader outside the immediate project follow the central argument?

## 7. Revision should improve the manuscript, not merely its score

Prioritize substantive fixes over cosmetic changes. A short paper with a clear argument and sufficient evidence is better than a longer paper padded to satisfy a reference-count or page-count heuristic. Do not optimize blindly against a numerical writing score or a model's preferred prose pattern.

## Source anchors

- Gopen & Swan (1990), *The Science of Scientific Writing* — reader expectations and sentence-level information flow.
- Booth et al. (2023), *The Craft of Research*, 5th ed. — research questions, arguments, evidence, and reader objections.
- Nosek et al. (2015), *Promoting an open research culture* — transparency and openness as research-system practices.
- See [`../sources/source-to-guidance.md`](../sources/source-to-guidance.md) for scope and implementation notes.
