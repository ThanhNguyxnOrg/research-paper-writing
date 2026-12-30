<p align="center">
  <img src="assets/theme.jpg" alt="Research Paper Writing — Write Better. Research Deeper." width="100%" />
</p>

# Research Paper Writing

An evidence-grounded Agent Skill for planning, drafting, revising, reviewing, and preparing scholarly research papers.

It helps an AI agent communicate real research clearly and rigorously while preserving scientific meaning, evidence, uncertainty, and author accountability.

## What it does

- Plans the paper's question, contribution, argument, and evidence.
- Drafts and improves abstracts and manuscript sections.
- Reviews structure, academic language, related work, methods, results, figures, tables, and citations.
- Checks research integrity, reporting completeness, reproducibility, and responsible AI use.
- Prepares submissions and point-by-point reviewer responses.
- Applies specialized profiles for distinct research designs and fields.

## Repository structure

```text
research-paper-writing/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── NOTICE.md
├── LICENSE
├── LICENSE-CODE
├── references/       # core writing, evidence, methods, figures, integrity, and submission guidance
├── workflows/        # planning, drafting, revision, review, submission, rebuttal
├── profiles/         # optional genre- and field-specific guidance
├── checklists/       # planning, claims, figures, sections, and submission
├── examples/         # illustrative patterns and review templates
├── sources/          # bibliography and source-to-guidance map
├── tests/            # behavioral acceptance cases
├── scripts/          # local validation
├── assets/           # logo, theme banner, and social preview
└── .github/workflows/ # automatic validation on push and pull request
```

## Profiles

Profiles are optional extensions selected by the paper's actual research design or field. They are not institution- or university-specific styles. The core skill explains when to load them.

Available profiles:

- Machine-learning conference papers
- Computing and software systems papers
- Quantitative and mixed-method empirical research
- Qualitative research
- Systematic and scoping reviews
- Theoretical and proof-centered work

Do not load all profiles for every task. Use the smallest set that matches the manuscript.

## Use as an Agent Skill

The repository root is itself a skill directory because it contains `SKILL.md` with Agent Skills-compatible YAML frontmatter. Install it with:

```bash
npx @thanhnguyxn/research-paper-writing
# or for Codex
npx @thanhnguyxn/research-paper-writing codex
```

Or clone it directly:

```bash
git clone https://github.com/ThanhNguyxnOrg/research-paper-writing .claude/skills/research-paper-writing
# or for Codex
git clone https://github.com/ThanhNguyxnOrg/research-paper-writing .agents/skills/research-paper-writing
```

Place or clone it into the skill-discovery directory supported by your agent, then start a new session or reload skills as required.

The format follows the [Agent Skills specification](https://agentskills.io/specification). Common layouts include:

- Claude Code: `.claude/skills/research-paper-writing/`
- Codex: `.agents/skills/research-paper-writing/`

Check each agent's current documentation for its discovery path. Do not rename the folder without updating the `name` field in `SKILL.md`.

## Typical use

1. Provide the manuscript and relevant research artifacts.
2. Specify paper type, discipline, and target venue when known.
3. Ask for a focused task: plan, draft, revise, review, prepare submission, or respond to reviewers.
4. Verify all scientific changes and check current venue requirements before submission.

## Validation

Run:

```bash
python scripts/validate_skill.py
```

The validator checks required files (including checklists, examples, and brand assets), skill frontmatter and description length, folder/name consistency, version consistency across `SKILL.md`, this README, and `CHANGELOG.md`, the social-preview size limit, and internal Markdown links. GitHub Actions runs it on pushes and pull requests. It does not prove scientific correctness or behavior across every agent.

## Sources

The source register contains peer-reviewed research, scholarly books, reporting standards, publication policies, and selected university research-writing resources. The source-to-guidance map explains how these materials inform the skill and where their scope is limited.

## License

- Original documentation and other original non-code materials in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
- Source code and workflow/configuration code in `scripts/` and `.github/workflows/` are licensed under the [MIT License](LICENSE-CODE).

These licenses apply only to material the project has the right to license. Third-party works cited or linked in the bibliography are not relicensed by this repository; their respective rights and terms remain in force. See [NOTICE.md](NOTICE.md) for attribution and scope details.

## Status

Version `0.2.2`. This is a maintainable research-writing skill, not a universal style template. Field guidance and venue policies must be checked against current authoritative instructions when used.
