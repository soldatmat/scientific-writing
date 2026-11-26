# scientific-writing

A [Claude skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for co-writing scientific documents (research articles, reviews, perspectives, grant proposals and theses) in the natural, life and computational sciences.

The human decides every claim; Claude drafts, checks and proposes. The skill's main job is to keep every claim exactly as strong as its evidence:

- **Never cites from memory.** References come from a library you declare, or pass a reference check: the DOI resolves to the paper, it is not retracted, the journal is not predatory, you say yes, and a fresh agent re-checks it independently. Checked references are marked in your reference list.
- **Claims match their evidence.** Measured results, indirect evidence, model predictions and proposals each have their own wording; every number is traced to a computation or a source; generalisations need support.
- **Unfinished checks stay visible** as placeholders in the text (`[CITE? …]`, `[COUNT? …]`, `[CHECK? …]`).
- **Final checks** when a passage is done: shortening if over the limit, two independent "fresh readers" with a style pass, and an independent claim audit last, on exactly the final text.
- **Modes**, picked by Claude from what you ask: outline, draft, revise, compress, harmonise, claim audit, fresh-reader check, respond to reviewers.
- **Per-document memory** in `writing/<document>/` in your project: settings and the venue's requirements (`CONTEXT.md`), the reference ledger, drafts with claim tables, and an AI-use log for disclosure.

## Install

- **Claude Code:** download the zip from the [latest release](../../releases/latest) and unzip it into `~/.claude/skills/` (you get `~/.claude/skills/scientific-writing/SKILL.md`), or into a project's `.claude/skills/`.
- **claude.ai:** upload the release zip under Settings → Capabilities → Skills (or, for a Team, under the organisation's skills).

It works best where Claude has a working folder (e.g. Claude Code started in your project folder), so drafts and checks persist between sessions. See [`scientific-writing/USER_GUIDE.md`](scientific-writing/USER_GUIDE.md).

## Updates and feedback

Install new versions from the releases; do not edit the installed copy (the skill tells Claude not to). When Claude finds a rule that seems wrong, it notes it in `writing/skill_feedback.md`; please send such suggestions as a GitHub issue.

## Where the rules come from

Derived from a co-writing skill built for a review in preparation (2026). The style rules, claim phrasing and word lists were distilled from a close reading of the published papers below (paragraph and sentence structure, hedging, how evidence and models are described), with word-frequency calibration on about 140 000 words of their text, so that what these human-written papers use routinely is limited by density rather than banned.

<!-- exemplars:start -->
- Yeh et al. (2023) De novo design of luciferases using deep learning. *Nature*. https://doi.org/10.1038/s41586-023-05696-3
- Watson et al. (2023) De novo design of protein structure and function with RFdiffusion. *Nature*. https://doi.org/10.1038/s41586-023-06415-8
- Bushin et al. (2025) Growth-coupled microbial biosynthesis of the animal pigment xanthommatin. *Nature Biotechnology*. https://doi.org/10.1038/s41587-025-02867-7
- Damiani et al. (2025) Computational metabolomics reveals overlooked chemodiversity of alkaloid scaffolds in *Piper fimbriulatum*. *The Plant Journal*. https://doi.org/10.1111/tpj.70086
- Heuckeroth et al. (2024) Reproducible mass spectrometry data processing and compound annotation in MZmine 3. *Nature Protocols*. https://doi.org/10.1038/s41596-024-00996-y
- The DBGI Consortium (2026) The Digital Botanical Gardens Initiative. Preprint. https://doi.org/10.3897/arphapreprints.e222636
- McConnachie et al. (2025) From data to discovery: leveraging big data in plant natural products biosynthesis research. *The Plant Journal*. https://doi.org/10.1111/tpj.70288
- Gharat et al. (2025) Navigating the challenges of engineering composite specialized metabolite pathways in plants. *The Plant Journal*. https://doi.org/10.1111/tpj.70100
- Lyu et al. (2026) The transformative power of structural predictions with AI in plant science. *The Plant Journal*. https://doi.org/10.1111/tpj.70807
- Choudhary et al. (2026) Elucidating and exploring specialised plant metabolism through a pangenomic and pantranscriptomic lens. *The Plant Journal*. https://doi.org/10.1111/tpj.71173
- Smit & Lichman (2022) Plant biosynthetic gene clusters in the context of metabolic evolution. *Natural Product Reports*. https://doi.org/10.1039/d2np00005a
- Weng et al. (2021) Adaptive mechanisms of plant specialized metabolism connecting chemistry to function. *Nature Chemical Biology*. https://doi.org/10.1038/s41589-021-00822-6
- Xu & Gaquerel (2025) Evolution of plant specialized metabolites: beyond ecological drivers. *Trends in Plant Science*. https://doi.org/10.1016/j.tplants.2025.02.010
- Agarwal & McShan (2024) The power and pitfalls of AlphaFold2 for structure prediction beyond rigid globular proteins. *Nature Chemical Biology*. https://doi.org/10.1038/s41589-024-01638-w
<!-- exemplars:end -->

The document-type guidance (grants, theses, perspectives) is drafted from general practice and not yet calibrated on exemplars.

## Acknowledgements

Ideas from these open-source skills shaped this one: [humanizer](https://github.com/blader/humanizer) and [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) (the anti-pattern catalogue, adapted with their MIT notices in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)); [paper-writing-skill](https://github.com/SNL-UCSB/paper-writing-skill) (fixed procedure, style rules and per-paper context as separate layers; independent red-team reading); [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) and [K-Dense scientific skills](https://github.com/K-Dense-AI/claude-scientific-skills) (claim–evidence tables, citation safeguards, venue requirements recorded with their date); [academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) (reader functions across document types; rule precedence); Anthropic's [doc-coauthoring](https://github.com/anthropics/skills) (reader testing).

## Licence

MIT (see [`LICENSE`](LICENSE)); third-party notices in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
