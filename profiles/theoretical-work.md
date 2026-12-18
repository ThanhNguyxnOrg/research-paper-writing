# Profile: theoretical, mathematical, and proof-centered work

Use for papers whose primary contribution is a theorem, proof, formal model, algorithmic analysis, mathematical framework, or theoretical result.

## 1. State the formal contribution

- Define the problem and the objects being studied.
- State the assumptions and scope before presenting the main result.
- Identify whether the contribution is an existence result, characterization, bound, impossibility result, algorithm, reduction, or new framework.
- Explain how the result relates to the closest prior theorems or methods.
- Avoid novelty claims that exceed the literature search.

## 2. Definitions and assumptions

Check that:

- notation is introduced before use and remains consistent;
- all objects, spaces, parameters, constraints, and quantifiers are defined;
- assumptions are explicit, motivated, and not stronger than necessary;
- edge cases and degenerate cases are addressed;
- examples clarify the definitions without being mistaken for proof.

Do not silently add assumptions to make a statement true.

## 3. Theorem and proof quality

- State each theorem precisely, including all conditions and quantifiers.
- Ensure lemmas and propositions are referenced in a logical order.
- Check every inference, implication, boundary condition, and case split.
- Distinguish a proof sketch from a complete proof.
- Identify dependencies on external theorems and cite their correct versions.
- Explain where a proof relies on computational verification, numerical evidence, or a formal proof assistant.
- For algorithms, state input/output, preconditions, termination, correctness, and complexity where relevant.

An agent must not claim to have verified a long or subtle proof unless it has actually checked the argument at the required level.

## 4. Examples, counterexamples, and limits

- Include examples that demonstrate why assumptions matter.
- Use counterexamples to delimit false generalizations.
- State tightness or non-tightness of bounds when relevant.
- Describe computational or practical implications only when justified.
- Distinguish theoretical guarantees from empirical behavior.

## 5. Review questions

1. Are definitions and assumptions complete?
2. Is the main statement precise and scoped?
3. Does each proof step follow from stated assumptions or cited results?
4. Are edge cases and quantifiers handled?
5. Is the novelty claim accurate?
6. Are complexity and algorithmic guarantees justified?
7. Are examples and counterexamples informative?
8. Are proof sketches clearly distinguished from complete proofs?

## Output

Give exact theorem/definition/equation locations for issues. Separate mathematical correctness concerns from exposition problems. Mark proof steps that need expert verification; never conceal uncertainty behind confident wording.
