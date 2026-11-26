# Evidence levels

Every claim has a strength, and the strength may never exceed what its sources show. This file defines the kinds of evidence and the rules that tie claims to them; how each kind is **phrased** (verbs and hedges) is in `style/claim-phrasing.md`.

## Kinds of evidence

Classify the evidence behind each claim from the source itself (its text, or the evidence fields of a declared curated table), not from memory or from the source's own summary of its importance.

| Level | Evidence | Typical wording strength |
|---|---|---|
| **E1 measured** | an experiment or observation with the result characterised: a measured quantity, an identified product, a solved structure, a statistically tested effect | the finding stated as fact, with the method and system named |
| **E2 indirect** | partial, correlative or inferred evidence: an association, a product not fully characterised, a genetic or phenotypic effect without the mechanism, an observation in a related system | *is consistent with*, *suggests*, *indicates* |
| **E3 model output** | a prediction, simulation, score, ranking or classification, however good the model | the model *predicted*, *ranked*, *placed*; the prediction was *tested*, *confirmed* or *not confirmed* |
| **E4 proposal** | an argument, hypothesis or speculation, the authors' or the cited source's | *may*, *could*, *we propose* |

- **A claim with parts takes each part's own level.** "The model ranked the gene first (E3), and the purified enzyme converted X to Y (E1)" is two claims; keep them apart in the sentence (`style/style-rules.md`, S-EVI-1).
- **Preliminary data** in a grant (the authors' own, unpublished) keeps its level but is always labelled preliminary, with the scale (n, replicates, system).
- **Uncertain classification:** if you cannot tell the level from the source, say so, use the lower level, and raise it with the user.
- **Never re-grade a source to fit the sentence.** If you believe a declared table's evidence field is wrong, say so to the user as a suggestion, and keep writing to it as it stands unless it conflicts with itself or with another source (R-E7).

## Document-specific evidence categories

Some documents need finer categories (a clinical review might grade study design; a methods review might grade how much each conclusion rested on the model rather than on the experiment). The user may define them in `CONTEXT.md`: name and order of the categories, where each source's category comes from (a field of a curated table, or the source's text), and how each may be worded. They then work like the levels above: a claim's wording may not exceed its category, R-E1 applies across sources, and the claim audit reports mismatches as MISMATCH-CATEGORY. Never invent categories the user has not defined.

## Rules

- **R-E1 Weakest citation.** A claim is only as strong as the weakest source it cites, on every axis (level, system, scope, and any document-specific category). A sentence citing one measured and one indirect result for the same claim is written at the indirect level, or split into two claims.
- **R-E2 Novelty and priority.** Words that claim something was new (*first, for the first time, new, novel, unprecedented, previously unknown, previously undescribed, never before, pioneering, breakthrough, to our knowledge*) and priority statements ("the first demonstration of…", "for the first time" about who did something first) are factual claims about the whole literature, which no single source establishes.
  - **Policy** (in `CONTEXT.md`, one of `papers` or `grant`, proposed from the document type and the venue profile at the first novelty wording):
    - **`papers`** (the default; research articles, reviews, perspectives, theses): never propose novelty wording yourself; prefer contextual wording (`style/claim-phrasing.md`, "Conveying what was new"). If the user wants it, or it is in existing text: show the claim, its evidence and the venue's guidance, and keep it only after an **explicit yes for that use**, recorded as `[OK: novelty]` right after the phrase (`SKILL.md`, "Approval tags"). If the venue profile records a ban on priority statements as a **hard** requirement, follow `SKILL.md`, "Venue requirements": do not write one on request alone; if the user insists after seeing the rule, it carries a `[VENUE: …]` marker. "To our knowledge" does not make a priority statement acceptable.
    - **`grant`:** novelty wording about the **proposed work** ("a new approach to…", "this project will be the first to…") is part of the genre and needs no tag. Claims about the **state of the field** ("no method yet does X", "this has never been tested") need evidence (a citation, or a search the user agreed to) and the user's yes, recorded as `[OK: novelty]`.
  - **Contextual wording** ("a reaction not described in this family at the time") must also be supported by a cited source, and be the same kind of novelty (first in one group of organisms is not the same as a new mechanism).
  - **A source's own novelty words are never copied.** "First" or "novel" in a paper's abstract is its authors' claim, not an established fact: rephrase it as context, or raise it with the user.
  - **Descriptive uses are not claims:** "a new candidate list", "the first step of the pathway".
  - **Novelty check** (in revise, compress, harmonise and the claim audit): find every use of the words above and any wording copied from a source; classify each as *descriptive*, *novelty* or *priority*; report a table: Location | Wording | Class | Status (descriptive / approved / allowed by the grant policy / needs the user's yes / reword: priority). Existing text is flagged with a proposed rewording, never changed silently.
- **R-E3 Numbers.** Every number comes from one of: a computation with code in this session on a declared source or the authors' results (state the file and the computation); a cited source (state where in it); or the user (labelled "from the user"). Never reuse a number from memory, from an earlier draft or from the manuscript without tracing it again. Never count by reading records by eye. If no route can give the number here, write `[COUNT? <what to count>]`. **If a traced number disagrees with the manuscript, a draft, or anything else, stop and discuss it with the user before using either number.**
- **R-E4 Preprints.** A preprint is flagged as one in the text, in the form the venue uses. When citing one, check whether a peer-reviewed version now exists and tell the user if it does.
- **R-E5 Generalisations.** A sentence about a whole field or body of work ("X is widely used", "most studies find", "growing evidence shows", "Y remains poorly understood") must do one of:
  1. cite a source that itself makes the general claim (a review, meta-analysis, survey or database statistic);
  2. give a count from a stated source (R-E3);
  3. be scoped down to what is cited ("in the three studies that tested it");
  4. be marked as the authors' own judgement ("We argue that…"), where the document type allows it and only for a position the user stated or approved.
  Otherwise propose one of these rewrites; the user chooses. Citing two or three papers does not support "most" or "the field".
- **R-E6 Counter-evidence.** Sources that contradict or limit a claim, found in the declared sources or in a search the user agreed to, are reported to the user (`SKILL.md`, "Co-writing rules"). Leaving them out of the prose is the user's decision, not yours.
- **R-E7 Conflicting sources: stop and ask.** If two sources, or two fields or passages of one source, or a source and the manuscript, give conflicting facts for what the sentence needs (a number, a level, a system, a result), do not pick one. Show both with where each comes from, suggest checking the original, and write `[CHECK? <what>]` until the user settles it; then replace it with the settled fact followed by `[OK: conflict settled]`. A source that is only thin, not contradictory, is written to as it stands.
- **R-E8 Name the system; "can" is not "does".** State the system each result comes from (e.g. purified protein *in vitro*, a cell line, a heterologous host, the native organism, a field population, a simulation, a benchmark dataset) unless the sentence already makes it unambiguous. A result in a reduced or artificial system supports what something **can** do; a claim about what it **does** in its natural context (the organism, the population, the deployed setting) needs evidence from that context. Flag any step from the first to the second.

## Mismatch types (used by the claim audit)

| Code | Mismatch |
|---|---|
| **MISMATCH-LEVEL** | the wording is stronger than the evidence level (a prediction written as a finding, an indirect result as measured, a proposal as established) |
| **MISMATCH-SYSTEM** | the system is not named where needed, or a result in a reduced system is written as what happens in the natural context (R-E8) |
| **MISMATCH-SCOPE** | a claim generalised beyond its sources (R-E5), or several sources merged above the weakest (R-E1) |
| **MISMATCH-COUNT** | a number not traced, not matching its source, or counted by eye (R-E3) |
| **MISMATCH-CITE** | a citation missing; not from a declared source or a tagged reference; author, year or key not matching the source; an approval tag not matching its DOI, or the same code on two entries (`[REF-nodoi]` excepted); or the source not supporting the sentence (R-C1–R-C4) |
| **MISMATCH-NOVEL** | a priority statement the policy forbids; novelty wording without `[OK: novelty]` where the policy requires it; unsupported or wrong-kind contextual novelty; a source's novelty words copied (R-E2) |
| **MISMATCH-CONFLICT** | a claim resting on conflicting sources without `[OK: conflict settled]` (R-E7) |
| **MISMATCH-CATEGORY** | the wording exceeds a document-specific evidence category (above) |
