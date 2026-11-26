# Citation rules

These rules override every style preference. A sentence that cannot be cited correctly is not written as fact.

## Rules

- **R-C1 Format.** Cite in the manuscript's own format: citation keys when the manuscript uses a `.bib` (`\cite{smith2021}`, `[@smith2021]`), otherwise author–date text in the venue's citation style (`CONTEXT.md`, venue profile; for several citations in one bracket, follow the venue's order). With no manuscript yet, write `Author Year (doi:…)`. Take author, year and key from the source entry, never from memory.
- **R-C2 Sources.** Cite only:
  - an entry of a declared evidence source, looked up in this session (`sources.md`);
  - a reference that carries a valid approval tag in the manuscript's reference list (below);
  - a reference that has just passed the reference check (below).
- **R-C3 Support.** The cited source must support the specific sentence: what it found, in which system, with which evidence (`evidence-levels.md`). A source that is "about the topic" but does not support the claim is not a citation for it. Check against the source's own text, never against your memory of it.
- **R-C4 Gaps.** When a statement needs a citation that no declared source or tagged reference supplies, write `[CITE? <what is needed>]`, e.g. `[CITE? original description of the method]`. Never fill a gap from memory, from another paper's reference list, or from a search result that has not passed the reference check.
- **R-C5 Carry forward.** When restating a claim made elsewhere in the document, carry its citations with it.
- **R-C6 Who proposed it.** A reference the **user** names ("cite Smith et al. 2021 here") goes through the reference check without step 5, because the user's yes is already given; every other step, the journal step and the independent check included, still runs. A reference **you** propose goes through every step. References already in the manuscript are a third case, handled in one batch below.

## Approval tags in the reference list

Every reference the document cites is marked in the manuscript's reference list once it may be cited, so every co-author and every later session can see it:

- **Text reference lists** (a cloud document, Word, Markdown or LaTeX with a hand-written list, pasted text): the entry ends with `[REF-xxxxxx]`, e.g. `[REF-2d088b]`.
- **`.bib` files:** the entry gets a field `verified = {REF-xxxxxx}`. BibTeX and biblatex ignore unknown fields, so it never shows in the output and need not be removed.
- `xxxxxx` is the **first 6 hexadecimal characters of the SHA-256 of the normalised DOI**: lower case, with any `https://doi.org/`, `http://dx.doi.org/` or `doi:` prefix removed, e.g. `10.1038/s41586-021-03819-2` → `REF-2d088b`. Compute it with code: `scripts/doi_code.py <doi>`, relative to the skill folder, which normalises the DOI for you; never by hand. Before writing a tag, check the ledger for the same code on a different DOI; if two different DOIs give the same 6 characters, the second takes 8 (`scripts/doi_code.py --length 8 <doi>`), and its ledger row says so. The full DOI stays in the entry. A reference without a DOI (a book, a report) is tagged `[REF-nodoi]` and its ledger row says how its identity was checked.
- The code ties the tag to its DOI: a tag copied onto the wrong entry is caught by recomputing it. **An entry without a valid tag is unchecked**: treat it as a candidate, not a citable reference.
- **Adding the tag:** when the editing setting allows (`SKILL.md`, "Editing the manuscript"), add it yourself to that entry only; otherwise give the user the entry with its tag to add. Never change or remove another entry.
- **Before submission,** text tags are removed; `.bib` fields may stay. This is safe because the ledger keeps them: see "Restoring tags" below.
- **Ledger.** Each tagged reference also gets a row in the document's `references.md` (never delete rows: the ledger is what makes a stripped tag recoverable) (format in `templates/references.md`): the reference and DOI, its tag, who proposed it, the route (declared source or reference check), what was checked with the result of each step, the date, and the user's yes. The tag says *that* a reference may be cited; the ledger says *why*.

## References already in the manuscript

A user who arrives with a manuscript usually has references in it already, none of them tagged. They are **not** candidates to be put through the full check one by one: the user chose them, so R-C6 applies.

At the **first citation work on such a manuscript** (the first draft, revise or claim audit that touches citations), check them **in one batch**. Say first how many references there are and that you will check them, and for more than about 30, ask the user whether to do it now or only for the references the current passage cites.

The batch runs the **identity and retraction steps only** (steps 1 and 2): for each entry, resolve the DOI and confirm that title, authors, year and journal match it, and check for retractions. The journal, fit and yes steps are skipped: the user chose these references for their own manuscript, and the batch exists so that work can start. Run the batch in a subagent where you can; that subagent is the independent check for these references.

Report it in a few lines: how many passed, which failed and why, which could not be checked, and which have no DOI. Tag the ones that passed and give each a ledger row (route: "already in the manuscript, user-named; identity and retraction only"). Entries with no DOI are tagged `[REF-nodoi]` with a ledger row saying their identity was not verified. Leave the failures untagged, report them, and do not cite them until the user settles each one.

Support is **not** covered by this batch: the claim audit still checks, sentence by sentence, that each cited source supports what it is cited for (R-C3).

## Restoring tags

Tags are stripped at submission, so work that resumes later (a revision, reviewer responses) starts on a manuscript whose references look unchecked. They are not. In the shared start, reconcile the reference list with the ledger: **where an entry's DOI matches a ledger row, restore its tag from the ledger** rather than treating the reference as new. Say in one line how many tags you restored.

Match on the **DOI only**, never on author and year: an entry whose DOI has changed is a different reference and goes through the check again. Entries with no matching ledger row (and no ledger at all, for instance in a co-author's copy of the project) are handled as "References already in the manuscript" above.

## The reference check

Any reference that is not in a declared source and has no valid tag is a **candidate**. Until it passes, the text carries `[CITE? candidate: Author Year, doi:…]`.

1. **Identify.** Find the paper and its DOI. Resolve the DOI (`https://api.crossref.org/works/<doi>`, or PubMed) and check that title, authors, year and journal match what you are about to cite. A DOI that does not resolve, or resolves to a different paper, is a **hard stop**.
2. **Retraction.** Check Crossref update notices (`update-to` / `relation` fields, Retraction Watch data in Crossref) and the PubMed publication type. A retracted paper is a **hard stop**. An expression of concern or a correction is reported to the user.
3. **Journal.** Check the journal on the web: SCImago (quartile, and whether it is indexed at all), the NLM catalogue (MEDLINE indexing), DOAJ for open-access journals, and the Retraction Watch Hijacked Journal Checker.
   - **Hard stop:** the journal is on the Retraction Watch Hijacked Journal Checker, or the publisher's website does not match the ISSN record, or it is indexed in none of SCImago, MEDLINE and DOAJ **and** shows at least two of: a publisher on a widely used predatory-publisher list, a promised review time of days, fees advertised without peer-review information, a fake or unverifiable editorial board, a title that imitates an established journal.
   - **Warning:** a low quartile; or indexed nowhere but with none or one of those signs (say which checks you could not complete). Preprints follow R-E4; a preprint server is not a predatory journal.
4. **Fit.** Say whether the paper supports the sentence (from the abstract or the open text) and whether it is the right kind of source for it (an original report rather than a review citing it, where the venue expects the original).
5. **Ask** (only for references you proposed, R-C6). Show the user: the full reference, the DOI, the result of steps 1–4 with evidence, why the reference is needed, and the sentence it would support. Ask for an explicit yes **for this paper**; a general "add whatever you need" is not a yes. A warning (not a hard stop) may be overridden only by this explicit yes.
6. **Independent check.** Start a **fresh subagent** that has not seen this conversation. Give it only the references as they will be written, their DOIs, and the sentences they support; one subagent may check a batch. Instructions: resolve each DOI itself and check that title, authors, year, journal, volume and pages match the entry; check retractions, corrections and the journal itself; read the abstract (or open text) and say whether the paper supports its sentence. If anything disagrees with steps 1–5, stop and show both versions to the user.
   - **No subagents available:** run the check here, label it "same conversation, not independent", keep the reference as a candidate placeholder, and recommend running the independent check where subagents are available. Only the user can accept the reference without it; record that in the ledger.
7. **Tag.** Only after the check passes, replace the placeholder with the citation, add the approval tag to the reference-list entry (adding the entry if it is new), and add the ledger row.

**A hard stop cannot be overridden:** report it and do not cite the paper, in any form, in this document.

**When a check cannot be run** (no network, a service that will not answer, a paywalled record): that is **not** a hard stop and **not** a pass. Never confuse "resolves to a different paper" with "I could not reach the registry". Say which step you could not run and why, keep the reference as `[CITE? candidate: …]`, and do not tag it. Where another route is open (a DOI resolved through a different registry, the publisher's page, the user's own copy of the paper), use it and record in the ledger which checks were done and which were not. The user may accept such a reference; the ledger row then says "accepted by the user, <step> not checked", and the claim audit lists it.
