# Revise mode: improve an existing passage

Use when the user gives an existing passage (from the manuscript or pasted) to improve. Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked). In a shared document, ask whether the passage is the user's own (`SKILL.md`, "Shared documents").

1. **Confirm the passage and its job.** Identify it in the manuscript and state what you read as its point and its place in the section (and, where there is one, in `outline.md`).
2. **Diagnose before editing, in this order:**
   1. the passage's job in the section and the reader function it serves (`document-types/`);
   2. paragraph logic: one point per paragraph, claim first;
   3. claims against evidence (`rigor/evidence-levels.md`); look up every cited source (`rigor/sources.md`);
   4. sentence-level style (`style/style-rules.md`, `style/claim-phrasing.md`, `style/lexicon.md`);
   5. anti-patterns (`style/anti-patterns.md`, flagged by rank: a *weak alone* pattern on its own is not a finding);
   6. venue conventions (`CONTEXT.md`, venue profile) and the terminology list.
   Show the diagnosis briefly, with rule IDs.
3. **Keep the author's claims.** Do not add, remove or strengthen claims. If a claim is weaker or stronger than its evidence, flag it with its mismatch code and propose a change; the user decides. New claims go to "Proposed by the agent".
4. **Edit only what a rule or the user's request justifies.** A detected pattern is not by itself a reason to change a sentence; returning a sentence unchanged is fine. Never replace vague wording with an invented specific (a number, a name, a mechanism) that the evidence does not supply; mark the gap instead.
5. **Keep every citation and every evidence qualifier**, attached to the claim it supports: run the fact check after rewrites (`SKILL.md`, "Co-writing rules") on the revised passage.
6. **Novelty check** (R-E2): list every use of the novelty words and any wording copied from a source, classified as descriptive / novelty / priority, with a proposed rewording for each use the document's policy does not allow. Never reword silently.
7. **Deliver** the output package (`SKILL.md`), with the claim table after the text when it cites, and a short list of what changed and why (rule IDs). With a working folder, save to the passage's `drafts/` subfolder.
8. **Final checks.** Before the revised passage is used, run the final checks in `SKILL.md` (compress if over budget, fresh reader with the style pass, claim audit last). In light mode they run only if the user asks; say at the end what was not checked.
