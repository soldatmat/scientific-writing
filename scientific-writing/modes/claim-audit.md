# Claim audit mode: claims and citations against the evidence

Use to check a passage's claims and citations. This mode applies the rigor rules only; it does not judge style. In the final checks it runs last, on the text that will be used (`SKILL.md`). Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked).

## Run it independently

The audit must be done by a reviewer that did not write the text, because a drafting agent tends to approve its own work.
- **With subagents:** start a fresh subagent. Give it only: the passage (with its approval tags and placeholders); the claim table if one exists (`claims.md`); the manuscript's reference list; the ledger `references.md`; `CONTEXT.md` (for the declared sources, the novelty policy and any document-specific evidence categories); the rigor files (`rigor/*.md`); `style/claim-phrasing.md`; the path to `scripts/doi_code.py`; and the instruction to read the declared sources itself. Do not give it the drafting conversation.
- **Without subagents:** run it here and label the report "same conversation, not independent". For a passage longer than one or two sentences, add `[CHECK? independent claim audit]` at its end and recommend running the audit where subagents are available.

## Procedure (for the reviewer)

1. **Split the passage into claims.** One row per claim: a statement about the world, the literature, a method, the authors' own results, or a number.
2. **For each claim:**
   - find every cited source: in a declared source (`rigor/sources.md`), or in the reference list with an approval tag. A source that is neither is `MISMATCH-CITE`, **except** references that were already in the manuscript and have not yet been through the batch check (`rigor/citation-rules.md`, "References already in the manuscript"): report those once, as a batch to run, not as a finding per sentence;
   - check that the author, year or key in the text match the source entry (`MISMATCH-CITE` otherwise);
   - read what the source says for this claim: the paper's text, its abstract via the DOI, or the evidence fields of a curated table. If nothing readable is available, the claim is *not assessable* and gets `[CHECK? support: …]`;
   - judge **support**: supported / partly supported / unsupported / not assessable;
   - name each **mismatch** with its code from `rigor/evidence-levels.md` (MISMATCH-LEVEL, MISMATCH-SYSTEM, MISMATCH-SCOPE, MISMATCH-COUNT, MISMATCH-CITE, MISMATCH-NOVEL, MISMATCH-CONFLICT, MISMATCH-CATEGORY);
   - check every number against its trace (R-E3): recompute with code from the stated file, or find it in the cited source; a number with no trace is `MISMATCH-COUNT`;
   - if sources, or a source and the manuscript, conflict for this claim, it is `MISMATCH-CONFLICT` unless it carries `[OK: conflict settled]` (R-E7).
3. **Approval tags in the reference list:** for each cited reference, check that the tag exists, that its code matches the DOI (`scripts/doi_code.py`), that no other entry has the same code (`[REF-nodoi]` excepted), and that the ledger has its row. A reference cited without a valid tag is `MISMATCH-CITE`.
4. **Novelty check** (R-E2): list every use of the novelty words with its class, against the document's policy in `CONTEXT.md`. List every approval tag in the passage (`[OK: …]`) separately so the user sees them; check that each still sits on the phrase it was given for.
5. **Flag every placeholder** (`[CITE? …]`, `[CITE? candidate: …]`, `[COUNT? …]`, `[CHECK? …]`) and every `[VENUE: …]` marker, with the rule each one names, so the user sees before submission what still stands open.
6. **Report** each finding as: Location (first words of the sentence) | Claim | Evidence found (source and passage or field, quoted) | Support | Mismatch code | Proposed fix. Quote the evidence; a finding without quoted evidence is not reported.
7. **Do not rewrite the passage.** Propose fixes; the user decides.

When the audit has run, remove the `[CHECK? independent claim audit]` placeholder from the passage. With a working folder, save the report to the passage's `drafts/` subfolder as `claim_audit_YYYYMMDD.md`.
