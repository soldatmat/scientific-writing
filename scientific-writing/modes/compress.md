# Compress mode: cut text to a target

Use when a passage, section or document must get shorter. Run the shared start in `SKILL.md` first (in light mode there is no shared start and no setup: work on what the user pasted, and say at the end what could not be checked).

1. **Target.** Take the target from the user or from the limits in `CONTEXT.md`. If neither gives one, ask; if the venue is not decided and the user has no target, say there is nothing to compress against and stop. Count the current length with code where you can (otherwise ask the user for their editor's count, or estimate and say so) and state the cut needed (number and percentage). **Count as the venue does** (venue profile): which parts count (often the abstract, main text, figure legends and table titles) and which do not (often references, words inside tables and figures, boxes, the title page). For a page limit, estimate words per page from the venue's template and say it is an estimate. If the venue profile does not say how to count, ask.
2. **Inventory first** (the fact check after rewrites, `SKILL.md`, "Co-writing rules"). List every claim in the text with its citations, evidence qualifiers, numbers, approval tags and placeholders. This list must survive the cut unless the user agrees to drop an item.
3. **Cut in this order**, stopping when the target is reached:
   1. Throat-clearing and announcements ("It is worth noting that", "In this section we discuss").
   2. Explanations the document's readers already know (`CONTEXT.md`, readers; the type file).
   3. Shorter sentences: remove redundant clauses and stacked qualifiers (keep the qualifier that carries the evidence level).
   4. Merge paragraphs that make the same point; keep the strongest example.
   5. Replace generic adjectives with the number or the fact, or delete them.
   6. Move dense comparisons into a table or a figure suggestion, within the venue's limits on figures and tables.
   7. Only then propose dropping claims, as a list for the user to choose from; never drop one silently.
4. **Check the inventory.** Every claim, citation and evidence qualifier from step 2 is still present (or the user agreed to drop it). Every result still names its system (R-E8). Run the novelty check (R-E2): shortening must not introduce "first", "new" or "novel" as claims, a common shortcut when cutting context.
5. **Deliver** the output package (`SKILL.md`) with the new length, the inventory check and the list of cuts by type; when compress runs as step 1 of the final checks, pass the text on to the fresh-reader check instead. With a working folder, save to the passage's `drafts/` subfolder.
