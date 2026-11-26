# Fresh-reader check: what a cold reader would not understand

Use when a passage is nearly done, and as step 2 of the final checks. Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked).

## Readers

Two readers, each in a fresh context that has not seen the drafting conversation. Take them from `CONTEXT.md`. If `CONTEXT.md` has none yet, propose two from the document type and the venue, ask the user to confirm in one line, and save the answer to `CONTEXT.md`. Defaults to propose from:

| Document type | Reader 1 (also does the style pass) | Reader 2 |
|---|---|---|
| Research article, review, perspective | an expert in the paper's field, as the venue's typical reader | a researcher from a neighbouring field who knows the methods well and checks that they are described correctly and not oversold |
| Grant proposal | a review-panel member from the same panel but outside the applicant's subfield, reading quickly | an expert reviewer in the subfield, checking feasibility and claims about the state of the field |
| Thesis | the external examiner, an expert in the field | a researcher from a neighbouring field, checking that the chapter stands on its own |
| Other | the reader the document is written for, as `CONTEXT.md` describes them | a reader one step outside that group |

Give each reader only: the passage; the document's **heading outline** (or `outline.md`); the reader and venue parts of `CONTEXT.md`; and, for reader 1, `style/anti-patterns.md` for the style pass. Do not give the rest of the document: a cold reader should not know what other sections argue. (For an end-of-writing read of the whole document, give the whole document instead.)

- **With subagents:** one subagent per reader, run in parallel.
- **Without subagents:** do not run the readers here; run only the style pass yourself and label it "same conversation, not independent". For anything longer than one or two sentences, end the passage with `[CHECK? fresh-reader check]` and recommend running this check where subagents are available. Only the user can decide to skip it.

## Reader instructions

1. Read the passage once, as the reader you are given would.
2. Report, with the location (first words of the sentence):
   - sentences you had to read twice, and why;
   - terms or abbreviations used before they are explained, or not explained at all;
   - steps in the argument you could not follow, or that seem to be missing;
   - claims that seem stronger than what the text shows;
   - anything in your own area of expertise that is wrong, vague, or oversold;
   - (grant readers) where you would lower the score, and why;
   - what you think the passage's main point is, in one sentence.
3. **Style pass** (reader 1 only): report the patterns of `style/anti-patterns.md` that remain, with their IDs, following "How to apply this file": *always* and *strong* patterns on one occurrence, *weak alone* patterns only when they cluster. Look first for the patterns that most often survive a rewrite. Report only; do not rewrite.
4. Use the format: Location | Observation (with the pattern ID for the style pass) | Why it matters | Requested action.

## After the readers

Compare the readers' one-sentence summaries with the point the user intended; a mismatch is the most important finding. Present both reports and a merged list of proposed fixes; do not change the text until the user decides, and apply agreed fixes with the fact check after rewrites (`SKILL.md`, "Co-writing rules"). When the check has run, remove the `[CHECK? fresh-reader check]` placeholder. With a working folder, save to the passage's `drafts/` subfolder as `fresh_reader_YYYYMMDD.md`.
