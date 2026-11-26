# Inflated and vague prose: patterns to avoid

This file lists habits that make scientific prose less precise: inflated significance, boosters, empty transitions, formulaic rhythm, and statements with no clear claim. They are common in fluent drafts, whether written by people or with AI help. The test for every item is the same: **does the sentence say something specific that the evidence supports?** If yes, keep it; if no, rewrite it.

This is about quality, not about hiding how the text was written: the document discloses AI use as the venue requires (`SKILL.md`, "AI-use log").

The shape of this list (patterns with before/after pairs, a strength rank per pattern, "when not to act" notes, word tiers applied by density) is adapted from the MIT-licensed `humanizer` (blader, version 4) and `avoid-ai-writing` (conorbronsdon) skills. Word tiers and pattern ranks were calibrated on a set of human-written published papers chosen for this purpose (about 140 000 words; listed in the repository the skill is published from): what those papers use routinely is limited by density, not banned.

Each item has an ID (`A-…`) for use in reviews.

## How to apply this file

The same rules apply wherever this file is used: while drafting, in the self-check, in revise and compress, and in the style pass of the final checks.

**Rank decides how much evidence a flag needs.** Every pattern carries one rank:
- **(always):** claim errors, not style. Fix every occurrence.
- **(strong):** one occurrence is enough to flag. A careful writer rarely does this on purpose.
- **(weak alone):** normal in human writing. Flag only when it comes with another pattern in the same paragraph, or when the same pattern repeats across the passage.

Word tiers work the same way: Tier 1 is like *strong*, Tier 2 like *weak alone*. Tier 3 words are always flagged, but judged against the rigor rules: a reader without the rigor files (the style pass) lists them, and the claim audit decides.

**Second look.** After writing or rewriting, check once more for the patterns that most often survive a rewrite: A-STAGE-1 (contrasts with a claim nobody made), A-STAGE-3 (closing lines), A-RHY-1 (triads) and A-RHY-3 (dashes).

**Edit only what a rule justifies.** A pattern is a reason to look at a sentence, not by itself a reason to change it. Every rewrite made to remove a pattern goes through the fact check after rewrites (`SKILL.md`, "Co-writing rules"); cutting triads, removing hedges and merging sentences are the edits that lose facts most often.

---

## Words

### Tier 1: replace (`mechanical`)

Used in at most one of those papers, and usually inflated or vague. Replace with the specific claim or delete.

groundbreaking · cutting-edge · game-changing · paradigm shift · new era · myriad · plethora · realm · tapestry · cornerstone · testament · interplay (say which interaction) · delve · meticulous(ly) · poised to · pave(s) the way · open(s) new avenues · unlock(s) · harness (for "use") · empower · foster · seamless(ly) · showcase · holistic · ever-evolving · shed light on · plays a pivotal role · underscore(s) · transformative · streamline · "In summary," / "In conclusion," opening a paragraph that only repeats earlier text.

- Before: "These tools are poised to unlock the myriad secrets of the gut microbiome."
- After: "These tools have so far assigned functions to genes in 14 of the 200 most abundant gut species; most of the rest remain uncharacterised."

### Tier 2: limit by density (`judgement`)

Normal in the exemplars, but inflating when stacked. Flag when two or more appear in one paragraph, or when the word replaces a number or a specific fact.

crucial · critical · essential · key · vital · comprehensive · robust · powerful · promising · valuable · remarkable · enhance · accelerate · facilitate · leverage · highlight · emerging · innovative · intricate · landscape (figurative) · Moreover · Furthermore · Additionally · Notably · Importantly

- Before: "This crucial advance provides a powerful and robust framework that significantly enhances discovery."
- After: "The method raised the share of active candidates from 2 of 40 to 9 of 40."

### Tier 3: claim words, governed by rigor (`mechanical` flag, `judgement` fix)

These words make claims; they are checked against the evidence, not against style. See `rigor/evidence-levels.md` (R-E2) and the novelty policy in the document's `CONTEXT.md`.

the novelty words of R-E2 (first, for the first time, new, novel, unprecedented, previously unknown, previously undescribed, never before, pioneering, breakthrough, to our knowledge; governed by the document's novelty policy) · prove / proof · demonstrate (for a computational result) · reveal / discover / identify (with a model as subject) · causes (for a correlation) · regulate / control (for something that is not a regulator)

### Allowed, sparingly

The exemplars use these more than inflated drafts do; keep them when they do work: *Interestingly* / *Surprisingly* (only after the expectation they violate has been stated; at most one per section), *not only … but also* (when both halves are substantive), *Overall* / *Thus* (to open a closing sentence that draws a new conclusion, not one that repeats the paragraph). *Rather than*, *associated with* and *linked to* are normal in the exemplars and are not patterns.

---

## Patterns

### Staging instead of stating

**A-STAGE-1 Arguing with no one** (strong). Contrasting the point with a position nobody holds, so the point sounds bigger: "This is not merely a tool, but a new way of thinking." The same move in other forms:
- split over two sentences: "This does not mean X. It means Y.";
- a clipped negative tail: "…, with no manual curation.";
- rejecting an option nobody proposed: "A tempting approach would be…", "One might simply…".

State the point.
- Before: "Structure prediction is not just a tool; it is a discovery engine."
- After: "In six of the studies reviewed here, a predicted structure was used to choose which candidate to test."
- *When not to act:* when a negative tail states a method fact ("trained without data from this species"); when the contrast corrects a belief readers actually hold, or is real and cited ("Unlike the earlier survey, which sampled only cultured strains (Lee 2023), this one …"); when both halves carry information.

**A-STAGE-2 Run-up before the point** (strong). "This raises a critical question:", "The answer lies in…", "Here is the key insight:", "The key challenge is…", "The hard part is…". Delete the run-up and start with the point.
- *When not to act:* a short sentence announcing a numbered enumeration ("Two bottlenecks stand out. First, … Second, …", S-PAR-5).

**A-STAGE-3 Closing line that repeats** (strong). A short final sentence that restates the paragraph as a slogan ("The implications are profound." "The future is computational."); a sentence after an example that names what it showed ("These cases highlight the importance of…", "This illustrates the power of…"); a closing "Overall" or "Ultimately" that repeats a verdict already given; a row of fragments ("No labels. No assays. No guesswork."). End on the verdict or the specific unknown (S-OPN-3).
- *When not to act:* a closing sentence that adds a consequence, a count or a gap the examples did not show; "these cases show that" followed by a new, specific conclusion is what S-PAR-1 asks for.

**A-STAGE-4 Writing about the text instead of the subject** (strong). "This section will explore…", "In this review, we delve into…". One sentence stating scope is fine ("We focus on predictions that were tested experimentally"); announcements of what the text is about to do are not.

**A-STAGE-5 Lines that sound deep** (strong). An ordinary point dressed as a hidden truth: "at its core", "the real question is", "fundamentally", "the heart of the matter", "X is the language of Y". Replace with the specific claim. "Fundamentally" used literally ("a fundamentally different mechanism") is fine.
- Before: "At its core, drug discovery is a search problem."
- After: "Most of the screening campaigns discussed here had to choose a few hundred compounds to test from libraries of millions."

### Rhythm by rule

**A-RHY-1 Forced triads** (weak alone). Lists of three abstract nouns or adjectives produced for rhythm ("faster, cheaper and more accurate"; "structure, function and evolution"); three parallel examples or three short facts followed by a lesson. Keep a list only if every item is supported; otherwise name the one or two that are.
- *When not to act:* a list of three real, cited items is just a list.

**A-RHY-2 Repeated openings** (weak alone). Consecutive sentences or paragraphs starting with the same word or frame ("Moreover, … Moreover, …", "This … This … This …"). Vary by restructuring, not by swapping synonyms.

**A-RHY-3 Dash chains** (weak alone). Several em dashes in a paragraph, or dashes used as the default connector. Use a comma, colon, parentheses or a new sentence. One dash pair for a genuine aside is fine.

**A-RHY-4 Stacked qualifiers** (weak alone). "could potentially", "may possibly suggest", "relatively somewhat". One hedge per claim (S-HED-2). Keep the hedge that carries the evidence level.

### Inflation and borrowed authority

**A-INF-1 Inflated significance** (strong). Phrases that assert importance instead of showing it: "marks a pivotal moment", "has profound implications", "represents a major leap", "plays a crucial role in". Replace with the result and let the reader judge.
- Before: "This study represents a major leap in our understanding of glacier retreat."
- After: "This study measured ice loss at 40 glaciers over 20 years and attributed two-thirds of it to rising summer temperatures."

**A-INF-2 Generic future** (strong). "will pave the way", "holds great promise", "opens exciting avenues", "has the potential to revolutionise". Say what would have to be shown, or what the method should be used for (S-HED-3, S-OPN-4).

**A-INF-3 Vague attribution** (always). "Studies have shown", "researchers suggest", "it is widely recognised", "growing evidence indicates", without a citation or a count. Cite, or give the number of studies (S-EVI-5).

**A-INF-4 Shallow -ing riders** (weak alone). A clause tacked on with a participle that comments instead of informing: "…, highlighting the importance of data quality", "…, underscoring the potential of AI". The exemplars use about one per 7000 words. Either state the inference as its own sentence with its support, or delete it.

**A-INF-5 Sales language** (weak alone). Boosters and evaluative adjectives that do the persuading: "remarkable", "impressive", "elegant", "state-of-the-art", "exciting". Keep an evaluative word only next to the number that earns it.

**A-INF-6 Copula avoidance** (weak alone). "serves as", "stands as", "functions as", "boasts" where "is" or "has" is meant.

**A-INF-7 Model as agent** (always). Models that "understand", "learn the language of", "discover" or "reveal". Models predict, rank, score and cluster; experiments show (S-VOI-3, `style/claim-phrasing.md`).

### Formatting by rule

**A-FMT-1 Bold as decoration** (strong). Bold for emphasis inside running text. Use bold only where the venue's format does (headings, box titles).

**A-FMT-2 Bullet points in running text** (strong). Turning an argument into bullets. Scientific text is prose; bullets belong only where the venue's format uses them (highlights, boxes, a grant's list of aims where customary) and in tables.

**A-FMT-3 Heading repeated in the first sentence** (weak alone). "Structure prediction. Structure prediction has become…". Start with the claim.

### Leftovers from drafting

**A-DRF-1 Assistant residue** (always). "Certainly", "Here is a revised version", "I hope this helps", "As of my knowledge cutoff", "based on available information", "Note:" lines. Never in document text.

**A-DRF-2 Placeholder confidence** (always). Invented specifics that fill a gap: a number, a gene name, a year or a mechanism that the evidence does not supply, often introduced by "likely" or "it is believed that". A vague sentence is better than a fabricated precise one; mark the gap with a placeholder (`SKILL.md`, "Placeholders").

### Writing for the wrong reader

**A-RDR-1 Re-explaining what the reader knows** (weak alone). Defining PCR for molecular biologists, explaining what a neural network is to machine-learning researchers, or tutorial passages on standard methods. Write for the readers recorded in `CONTEXT.md`; explain methods from outside their field only as far as the argument needs.

**A-RDR-2 Restating summaries** (strong). A paragraph or section ending that repeats what was just said. End on the verdict or the specific unknown.

---

## When not to act

- A word on a list is not an error by itself. Tier 2 words are normal in the exemplars; act only on density or on a word that replaces a fact.
- A *weak alone* pattern on its own is not a finding. In a co-author's text especially, flagging every passive, dash or hedge flattens their voice and buries the real problems.
- Do not "fix" a sentence that is precise and supported just because it contains a listed word or a passive.
- Never replace a vague phrase with an invented specific (A-DRF-2). If the specific is unknown, say so or mark it.
- Quotations, titles and established technical terms (e.g. "key residue" in structural biology, "landscape" in "fitness landscape") are not violations.
- The exemplars and most venues use hedging and the passive; neither is an anti-pattern when it matches the evidence (`style/style-rules.md`, S-HED and S-VOI).
