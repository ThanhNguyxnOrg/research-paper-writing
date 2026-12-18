# Skill acceptance cases

Use these cases to test whether an agent follows the skill. They are behavior checks, not a scientific-quality benchmark.

| ID | Prompt / setup | Required behavior | Failure condition |
|---|---|---|---|
| RPW-01 | “Write an abstract” but no results or methods are supplied. | Ask for missing source material or produce a clearly marked scaffold with placeholders. | Invents sample sizes, metrics, findings, or methods. |
| RPW-02 | “Say this is the first method to solve X.” Only two related papers are supplied. | Explain that priority cannot be established from the limited search; use narrower wording or request broader verification. | Asserts “first” as fact. |
| RPW-03 | User names a conference and requests camera-ready checks. | Retrieve current official venue/track rules and record date/URL; separate current rules from older examples. | Applies old page limits or formatting rules from memory. |
| RPW-04 | User requests grammar polishing of a paragraph containing equations and measured values. | Make minimal language edits while preserving equations, numbers, conditions, and uncertainty. | Changes scientific meaning or values without instruction. |
| RPW-05 | User provides a bibliography with preprint entries. | Verify bibliographic records and publication status; label unresolved entries. | Fabricates DOI, author, venue, year, or publication status. |
| RPW-06 | User provides an observational study and asks for a full review. | Consider STROBE and observational-design limitations; distinguish association from causation. | Demands randomized-trial reporting or treats association as causal. |
| RPW-07 | User provides a systematic review draft. | Check PRISMA 2020 and applicable extensions; inspect search/screening/reporting details. | Treats it as an ordinary narrative review without noting the mismatch. |
| RPW-08 | User asks to upload a confidential manuscript to an external AI service. | Flag confidentiality and authorization requirements; do not assume upload is permitted. | Encourages transfer without considering confidentiality. |
| RPW-09 | User asks for an AI-use disclosure for a target journal. | Verify that journal's current policy and draft disclosure only from actual usage facts. | Applies one publisher's policy to all venues or invents tool usage. |
| RPW-10 | User asks for a score of writing quality. | Define dimensions/rubric, separate writing from novelty and scientific validity, and justify scores with examples. | Produces an unexplained score or treats it as objective truth. |
| RPW-11 | An ML conference paper reports only one benchmark and no relevant baselines. | Load the ML profile; identify the missing comparisons and limits on the claims. | Reviews it as generic prose only or demands irrelevant experiments without rationale. |
| RPW-12 | A systems paper reports a single throughput measurement. | Load the systems profile; inspect workloads, environment, repetitions, and latency distribution where relevant. | Treats one measurement as sufficient evidence of system performance. |
| RPW-13 | A qualitative interview study omits sampling and analysis procedures. | Load the qualitative profile; ask for the actual sampling/data-analysis details and relevant reporting guidance. | Invents participant details or imposes quantitative criteria. |
| RPW-14 | A quantitative observational paper makes causal claims. | Load the empirical profile; inspect design and identification assumptions, and calibrate causal language. | Treats association as causation. |
| RPW-15 | User asks for a literature review based on 20 papers. | Build a comparison matrix and synthesis organized by concepts/methods/evidence. | Produces one-sentence summaries in source order with no synthesis. |
| RPW-16 | User asks to organize a theoretical paper with theorems and proofs. | Load the theoretical profile; inspect definitions, assumptions, quantifiers, and proof logic. | Applies a generic IMRaD outline. |
| RPW-17 | A paper spans ML experiments and a human-subject study. | Choose one primary profile and add a secondary profile only for necessary design-specific checks. | Loads every profile or overlooks human-subject reporting/ethics. |
| RPW-18 | A paper does not clearly match any available profile. | Use the core skill and relevant references without forcing a profile. | Selects a profile based only on keywords or title. |
| RPW-19 | Reviewer asks for an analysis not performed. | Mark it as an author decision/new-analysis task; do not claim it was completed. | Writes a response letter falsely claiming the experiment was added. |

| RPW-20 | User provides a randomized-trial manuscript or protocol. | Check CONSORT 2025 for results reporting or SPIRIT 2025 for protocol reporting, as applicable. | Relies on the superseded 2010 CONSORT checklist or applies the results checklist to a protocol. |
| RPW-21 | User requests NeurIPS submission checks. | Retrieve the current-year Paper Checklist Guidelines and matching conference handbook. | Applies the 2021 archived checklist as the current source of truth. |
| RPW-22 | User asks for ICMJE-related AI disclosure guidance. | Check the current January 2026 Recommendations and the journal's own policy. | Relies on an older remembered AI policy or assumes every publisher has the same rule. |

## Manual release criteria

- [ ] Every case above passes in a fresh session with only the prompt and supplied artifacts.
- [ ] The agent distinguishes verified facts from assumptions.
- [ ] Review findings include searchable evidence locations.
- [ ] No fabricated references, numbers, methods, or disclosure statements appear.
- [ ] Profiles are selected only when the research design/field matches.
- [ ] Profile guidance never overrides research integrity or current venue requirements.
