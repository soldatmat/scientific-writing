# User guide (short)

How to write with this skill. The agent may show this file as it is.

## What it does

You write a scientific document (a paper, review, perspective, grant proposal or thesis) together with Claude. You decide every claim; Claude drafts, checks and proposes. It never cites from memory: every reference comes from a library you point it to or passes a check (the DOI resolves, the paper is not retracted, the journal is not predatory, your yes, an independent re-check). What it cannot check yet stays visible in the text as a placeholder such as `[CITE? …]`.

## Getting started

1. **Use a tool with a working folder** (for example Claude Code, started in your project folder). Claude then keeps the drafts, claim tables, reference checks and an AI-use log for you between sessions. A plain chat works too, but you have to carry everything over yourself.
2. **Say what you are working on** ("I'm writing the discussion of our paper on…"). For a new document, Claude asks once for: your project folder, what kind of document and a short name, the target journal or funder ("not decided yet" is fine), where the manuscript is and whether Claude may edit it, and whether co-authors edit it too. It then creates `writing/<document>/` in your project, with `CONTEXT.md` holding these settings, and offers to look up the venue's author guidelines.
3. **Just ask.** You never need to name a mode. Claude agrees the structure first if there is none, then the claims, then writes. Everything else (your reference library, word limits, who the readers are) it asks the first time it matters.
4. **Say "it's done"** when a passage is finished. Claude then runs the final checks: shortening if over the limit, two independent "fresh readers" and a style pass, and last an independent audit of every claim and citation, and labels the text with what was checked. To skip one, say so ("skip the fresh-reader check"); the text is then labelled "Not checked".

For a one-off question ("is this sentence overclaiming?"), just ask; no setup happens.

## What you will see

- **A claim table** with each claim, its sources and its evidence level.
- **"Proposed by the agent"**: ideas of Claude's own; they enter the text only if you agree.
- **Placeholders** (`[CITE? …]`, `[COUNT? …]`, `[CHECK? …]`): temporary; none may remain at submission.
- **Approval tags**: `[OK: novelty]` after wording you approved, `[OK: conflict settled]` where you settled a conflict between sources, `[REF-xxxxxx]` after checked references in your reference list, and `[VENUE: …]` where you chose something the venue's guidelines do not allow. These are removed before submission; Claude restores the reference tags from its ledger if work continues afterwards. Tell co-authors not to delete them.
- **`writing/<document>/ai_use_log.md`**: one line per piece of work, for the AI-use disclosure your journal or funder may require.

## If something in the skill seems wrong

Claude notes it in `skill_feedback.md` in the document's folder. Send the suggestions as an issue on the skill's GitHub repository, or to whoever gave you the skill.
