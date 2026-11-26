# Draft mode: co-write new text

Use when the user wants new text. Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked).

0. **Structure first.** If the document has no agreed structure (no `outline.md`, no section headings in the manuscript), say so in one line and run `modes/outline.md` first; then come back here for the first passage.
1. **Intake.** Make sure you know:
   - **always:** (1) the point of the passage in one sentence; (2) where it sits (usually found in the manuscript or the outline; confirm it);
   - **suggest, but do not require:** (3) which sources carry it; (4) how strong the conclusion should be; (5) target length.
   Ask only for what is still unclear, one or two questions at a time. Skip what the user has already said.
2. **Evidence.** Search the declared evidence sources (`rigor/sources.md`) for what supports the point. Report supporting sources, contradicting or limiting ones, and any mismatch between the intended strength and the evidence (`rigor/evidence-levels.md`). Where nothing declared supports a claim, say so and offer either the reference check for a source the user names, or a search, which runs only with the user's yes. Raise disagreeing numbers, conflicting sources and any novelty wording for discussion before going on (R-E2, R-E3, R-E7).
3. **Agree the claims.** Iterate with the user until the claims of the passage are settled. For a larger piece (more than about two paragraphs), offer to build the claim table first and confirm it together before any prose.
4. **Topic sentences first** for anything longer than about two paragraphs: write one topic sentence per paragraph and show them in sequence. They should read as the passage's argument on their own. Revise with the user until they do.
5. **Write the prose.** Follow the type file in `document-types/`, the venue profile in `CONTEXT.md`, `style/style-rules.md`, `style/claim-phrasing.md` and `style/lexicon.md`, and avoid `style/anti-patterns.md`. Only agreed claims; your own ideas go to "Proposed by the agent".
6. **Self-check** before showing each version:
   - every claim in the text is in the claim table with its evidence, and every agreed claim in the table appears in the text with its qualifier and citation;
   - the phrasing matches each claim's evidence level (`style/claim-phrasing.md`), and a sentence citing several sources is no stronger than the weakest (R-E1);
   - every citation comes from a declared source, carries an approval tag, or is a placeholder (R-C2);
   - every number is traced (R-E3); every result names its system, and nothing done in a reduced system is written as what happens in the natural context (R-E8); no generalisation without one of the four supports (R-E5);
   - no priority statement or novelty wording outside the document's policy (R-E2), and nothing copied from a source's wording;
   - the word tiers and patterns of `style/anti-patterns.md` by their rank, with the second look for the patterns that most often survive;
   - spelling variant and terminology as `CONTEXT.md` records them.
   Fix what you find; list what you could not fix.
7. **Deliver** the output package (`SKILL.md`). With a working folder, save `text_vN.md`, `claims.md` and `notes.md` in the passage's `drafts/` subfolder; otherwise keep them numbered in the chat.
8. **Iterate.** Each revision is a new version. If the user dropped or changed a claim, update the claim table first; then run the fact check after rewrites (`SKILL.md`, "Co-writing rules") and the self-check of step 6 again.
9. **Final checks.** When the user considers the passage done, run the final checks in `SKILL.md` (compress if over budget, fresh reader with the style pass, claim audit last) before delivering the final version. In light mode they run only if the user asks; say at the end what was not checked.

## Title, abstract and summary statements

Write these **last**, from the finished body, never before it:
- Every statement in an abstract, summary, significance statement, highlights box or grant summary must be a claim the body makes, at the same strength and with the same scope. Nothing appears there that the body does not support.
- Follow the venue profile's limits and required parts (word count, structured headings, a sentence budget).
- A title states the main message or the question, in words the venue's readers know; avoid abbreviations the venue discourages.
- Run the fact check against the body's claim tables: a summary that strengthens a claim (dropping a hedge, a system or a count) is the most common error here.
