# Harmonise mode: consistency across sections

Use to make several sections consistent: sections written by different co-authors, chapters of a thesis written years apart, or the parts of a grant. Mainly near the end of writing; it can be run earlier as a check. Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked). **Compare sections, never authors:** never attribute differences to people.

1. **Scope.** Confirm which sections to compare (default: the whole document).
2. **Check, across the sections:**
   - **Terms:** the same concept under different names; terms used against the terminology list; candidate terms for the list.
   - **Abbreviations:** defined more than once, used before definition, or defined and never used again.
   - **Tense:** how results are reported and how the state of the field is described.
   - **Certainty:** hedging and verbs for evidence of similar strength (`style/claim-phrasing.md`).
   - **Same source, different strength:** a source described at different evidence levels, systems or scopes in different places (look it up again).
   - **Level of detail:** methods, numbers and tool names given for some sources but not for comparable ones.
   - **Citations:** density, format and order (R-C1); the same claim cited differently in two places (R-C5).
   - **Conventions** from the venue profile and the document type: spelling variant, italics and nomenclature, numbers and units, heading style.
   - **Novelty wording, approval tags and venue overrides** (R-E2): the novelty check across all sections, with a list of all `[OK: …]` tags and `[VENUE: …]` markers; the same finding called new in one place and described by context in another.
   - **Duplication and contradiction:** the same result presented twice, or claims that conflict between sections.
   - **Promises kept:** what the introduction, aims or abstract promise is delivered in the body, and the conclusions claim nothing the body does not show.
3. **Report** as a table: Issue | Locations (section and first words of the sentence) | Proposed common choice | Rule or terminology entry. Do not rewrite the sections. Each fix lands in a specific section: in a shared document it goes in as a suggested change by a person; otherwise it is applied as the editing setting allows, with the fact check after rewrites.
4. **Suggest terminology entries** for recurring terms without a definition.
5. With a working folder, save the report to `drafts/YYYYMMDD-harmonise/report.md`.
