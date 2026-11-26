# Style rules

House style for scientific writing in the natural, life and computational sciences. Distilled from published research articles and reviews analysed for this purpose (listed in the repository the skill is published from). Worked examples are in `style/examples.md`; how to word each level of evidence is in `style/claim-phrasing.md`; venue conventions are in the document's `CONTEXT.md`; what each document type needs is in `document-types/`. Rigor, the user's instructions, the venue, the document type and the document's own terminology override this file (`SKILL.md`, "Precedence").

Each rule has an ID, a **check type** and a bad/good pair:
- `mechanical`: a script or a careful search could find violations;
- `judgement`: a reader has to decide;
- `craft`: a technique to use where it fits, not a prohibition.

Apply rules with judgement. A sentence that breaks no rule and reads well stays as it is.

---

## Paragraphs (S-PAR)

**S-PAR-1** `craft`: Open the paragraph with its claim, support it with one to three cases, and close with what the cases show or with the specific unknown they leave. Never end a paragraph on a bare citation list.
*Why:* the reader should get the point from the first sentence and the verdict from the last.
- Bad: "One study used method A (Smith 2020). Another used method B (Lee 2022). A third combined both (Kim 2023)."
- Good: "Combining the two methods has outperformed either alone in the three studies that tested it. … Together, these cases show that the gain comes from the second filtering step, not from the first."

**S-PAR-2** `judgement`: One point per paragraph, usually three to seven sentences and no more than about 200 words. Split a paragraph that covers a whole family of methods or several unrelated studies.
*Why:* long multi-point paragraphs hide the argument.

**S-PAR-3** `craft`: For an inference, use a reasoning paragraph: the expectation, the mechanism behind it, then whether it held.
- Good: "If the signal came from shared ancestry rather than function, it should disappear when close relatives are removed. It did not: accuracy fell by only 3 percentage points."

**S-PAR-4** `craft`: For a contested definition, write: the formal definition → where the boundary is unclear, as a short enumerated list → the refinement this document uses.

**S-PAR-5** `craft`: Announce an enumeration with a short sentence, then number the items: "Two bottlenecks stand out. First, … Second, …".

## Sentences (S-SEN)

**S-SEN-1** `judgement`: Keep most sentences between about 15 and 30 words and vary the length. Split any sentence that carries two claims of different evidential strength, and most sentences over 40 words.
- Bad: "The model ranked the candidates and the top hit was active in vitro, which shows that the approach works and could be applied widely."
- Good: "The model ranked the candidates, and the top-ranked one was active in vitro. Whether the approach transfers to other families has not been tested."

**S-SEN-2** `mechanical`: No nested parentheses, and no more than one parenthetical aside per sentence. Move the second aside into its own sentence or a table.

**S-SEN-3** `judgement`: Put the subject and main verb early. Do not open with a long modifier that the reader must hold in memory.
- Bad: "Using a dataset of 4000 sequences collected from public databases and filtered for redundancy at 90% identity, the authors trained…"
- Good: "The authors trained the classifier on 4000 public sequences (filtered at 90% identity)…"

## Voice and person (S-VOI)

**S-VOI-1** `judgement`: Use "we" only for the authors' own scope, judgements and recommendations ("we focus on", "we treat X as", "we recommend"). Never use "we" for results reported by others.
- Bad: "We now know that the two populations interbreed."
- Good: "Genome-wide data show that the two populations interbreed (Lee 2022). We therefore treat them as one species here."

**S-VOI-2** `judgement`: The passive is fine when the actor is obvious or unimportant. Name the actor when it matters who or what produced the result, in particular whether it was a model or an experiment.
- Bad: "The source of the contamination was identified as the upstream refinery."
- Good: "An isotope mixing model ranked the upstream refinery as the likeliest source; sampling of its outflow then confirmed it."

**S-VOI-3** `mechanical`: Do not give models mental verbs ("understands", "knows", "learns the language of", "imagines", "reasons"). Say what the model was trained to predict and what it outputs.
- Bad: "The language model understands what the text means."
- Good: "The language model, trained to predict masked words, produces embeddings that separate the document classes in this dataset."

**S-VOI-4** `judgement`: Make the result the subject when describing a pattern across studies. Make the authors the subject when narrating or judging a single study, or when two studies disagree.
- Good (pattern): "Structure-based searches recovered homologues missed by sequence search in four of the six studies."
- Good (single study): "Lee et al. (2023) tested this directly by …"

## Hedging and certainty (S-HED)

**S-HED-1** `craft`: State the observation plainly; hedge only the explanation, ideally in the same sentence.
- Bad: "The mutant may possibly show reduced activity, which could be due to misfolding."
- Good: "The mutant retained 10% of wild-type activity, possibly because the substitution destabilises the fold."

**S-HED-2** `mechanical`: At most one hedge per claim. Remove stacked hedges ("could potentially suggest", "may possibly indicate").

**S-HED-3** `judgement`: Certainty follows the evidence. A forecast is never worded more strongly than a result. Use "will" only for what is certain or committed; use "can" or "may" for benefits that depend on uptake or further work.
- Bad: "These models will transform the field."
- Good: "If the accuracy holds on independent test sets, these models could replace the first round of screening."

**S-HED-4** `craft`: Label speculation once, then write it plainly. "This is speculative, but …" is better than a hedge in every clause.

**S-HED-5** `craft`: When the literature is thin, say how thin ("a single study", "two studies, both from one laboratory") instead of adding hedges.

**S-HED-6** `craft`: Anchor fast-changing statements in time: "at the time of writing", or an access date for database counts.

## Evidence in prose (S-EVI)

See `style/claim-phrasing.md` for the verbs to use at each evidence level.

**S-EVI-1** `judgement`: Name the kind of evidence in the clause, then choose the verb that matches it. If two claims rest on different kinds of evidence, give them separate clauses or sentences.
- Bad: "The survey revealed the source of the outbreak."
- Good: "Contact tracing placed the market among the ten likeliest sites; sequencing of isolates from its stalls then showed that they carried the outbreak strain."

**S-EVI-2** `judgement`: Keep predicted and measured results apart, and name the predictor in the predicted one.
- Bad: "The screen identified 300 new antibiotics."
- Good: "The model predicted 300 candidate compounds; 12 were synthesised and 5 inhibited bacterial growth."

**S-EVI-3** `judgement`: Treat absence carefully. Before reading "no examples" as a biological finding, consider sampling, and do not read a null computational result as a negative experimental one.
- Good: "No such case has been reported from the deep sea, which more likely reflects how little of it has been sampled than a real absence."

**S-EVI-4** `judgement`: Give every general claim its scope: which organisms, which families, which kind of evidence.

**S-EVI-5** `mechanical`: "It is well established", "it is widely known" and similar phrases must be followed by a citation, or deleted.

## Citations in prose (S-CIT)

**S-CIT-1** `mechanical`: Attach each citation to the specific claim it supports, including one per item in a list, rather than collecting them at the end of the sentence.

**S-CIT-2** `craft`: When studies disagree, give both readings and the methodological reason they differ, side by side.
- Good: "Using a larger outgroup, a later analysis placed the duplication earlier (Kim 2024); the two results differ mainly in taxon sampling."

**S-CIT-3** `craft`: Hand adjacent topics to existing reviews in one sentence instead of summarising them.
- Good: "Model architectures are reviewed elsewhere (Lee 2023); here we focus on cases in which a model's output led to an experimentally tested result."

## Numbers (S-NUM)

**S-NUM-1** `mechanical`: Give counts as N of M (or N/M) with the criterion defined, not as a bare percentage or "most".
- Bad: "Most candidates were active."
- Good: "Four of 23 candidates were active (defined as product detected above background)."

**S-NUM-2** `craft`: Report a screening campaign as an attrition chain: 6000 sequences → 95 synthesised → 55 expressed → 12 active.

**S-NUM-3** `judgement`: Every score comes with its metric's name and what the threshold means; every fold change with its baseline and system; every rate with "defined as …" at first use.
- Bad: "The model was highly confident."
- Good: "The predicted complex had an interface score of 0.85 (scores above 0.8 are usually treated as reliable)."

**S-NUM-4** `judgement`: Round numbers that only show scale ("more than 200 000"), and give ranges rather than false precision when values vary.

**S-NUM-5** `judgement`: Support every performance claim with the numbers before and after. Do not write "improved" or "outperformed" alone.

## Introducing and comparing methods (S-MET)

**S-MET-1** `craft`: Introduce a method in one or two clauses: name (abbreviation), citation, what goes in and what comes out, and why that fits the problem. Leave architecture out unless the argument needs it.
- Bad: "X, a 650-million-parameter transformer with rotary embeddings, was used."
- Good: "X (Lee 2022), which predicts a function label from sequence alone, was used to rank the 400 candidates."

**S-MET-2** `craft`: Compare methods on stated criteria (accuracy on a shared benchmark, cost, the range where each fails). Credit shared strengths first, then state the difference and what it costs or saves.

**S-MET-3** `judgement`: When reporting a confidence score, say what it measures and what it does not promise.

**S-MET-4** `judgement`: If a method has not been applied in the domain under discussion, say so in the same sentence that describes its promise; flag evidence imported from another system.
- Good: "The model has been validated on European river catchments; whether it performs as well in monsoon climates, where gauge records are sparse, is untested."

**S-MET-5** `craft`: Define a technical term once, by what it does, at first use. Collect several related definitions in a box or table rather than scattering them.

## Limitations and criticism (S-LIM)

**S-LIM-1** `craft`: Grant, then bound. Credit the specific achievement with evidence, then name the specific limit or failure, then the workaround if one exists, in the same paragraph.
- Good: "Structure prediction recovered the correct fold for all 30 targets. It placed active-site side chains less reliably (8 of 30 within 1 Å), so docking on these models needs experimental confirmation."

**S-LIM-2** `judgement`: Criticise by a measurable cost or a named failure mode, not with an evaluative adjective.
- Bad: "The older method is cumbersome."
- Good: "The older method needs a purified protein for every candidate, which limits screens to tens of genes."

**S-LIM-3** `judgement`: Put a limitation next to the claim it qualifies, not in a separate paragraph pages later.

**S-LIM-4** `judgement`: Apply the same directness to methods the document favours as to those it criticises. Do not soften a limitation with "however, fortunately…".

**S-LIM-5** `craft`: Turn a limitation into a rule the reader can apply or a test that would settle it.
- Good: "Until benchmark sets include monsoon catchments, a forecast for such a catchment should be treated as indicative, not as a flood warning."

**S-LIM-6** `judgement`: Aim criticism at the exact claim the evidence contradicts, not at the whole approach.
- Bad: "Computational prediction is unreliable."
- Good: "The evidence does not support the claim that the prediction alone identified the target; it narrowed the list from 40 candidates to 6."

## Transitions and cohesion (S-TRA)

**S-TRA-1** `judgement`: Connect sentences and paragraphs by repeating key terms and by comparing cases ("Unlike the first screen, …"), not by stock adverbs. Use "Moreover", "Furthermore" and "Additionally" sparingly, and never at the start of consecutive sentences.

**S-TRA-2** `craft`: Open a section with a one-clause recap of the previous one and a pivot to the new question. Where possible, let the limitation at the end of one section motivate the next.
- Good: "The cases above show what models can rank; whether a ranking was decisive depends on how the candidates were then tested."

**S-TRA-3** `craft`: Reuse a few anchor cases across sections and point back to them ("the outbreak described above") rather than introducing a new example every time.

## Openings and closings (S-OPN)

**S-OPN-1** `craft`: Open the document, and each major section, with the stake or capability, then the gap, then a one-sentence diagnosis, before naming any method.

**S-OPN-2** `craft`: Where possible, write headings as claims ("Structure prediction narrows candidates but rarely decides them") rather than topics ("Structure prediction"). Check the venue's heading conventions first.

**S-OPN-3** `judgement`: End a section with a verdict or with the specific unknown. Never end on "further studies are needed" or "will provide novel insights".
- Bad: "More research is needed to understand this."
- Good: "Whether the model would have ranked the gene first without its three close homologues in the training set is unknown."

**S-OPN-4** `judgement`: Write the outlook as named directions, each paired with what would make progress possible. End with the role a method should play, not with a forecast.

**S-OPN-5** `judgement`: At most one rhetorical flourish (a memorable closing image or sentence) in the whole document.

## Argument across the whole document (S-ARG)

Mainly for reviews and perspectives (`document-types/`); S-ARG-2, S-ARG-6 and S-ARG-8 apply to any document.

**S-ARG-1** `craft`: Adopt one explicit definition of the document's key category, state it as numbered criteria, and sort cases by it. Repeat the criterion where cases are tabulated.
- Good: "We count a result as replicated when (1) an independent group repeated the measurement and (2) the two estimates agree within their stated uncertainties."

**S-ARG-2** `craft`: Before judging a body of work, state what a hypothesis predicts, then check each prediction against the literature. Include the null hypothesis.

**S-ARG-3** `craft`: Group cases by strength of evidence and announce the boundary: "Beyond these experimentally supported cases, several studies proposed candidates from computation alone."

**S-ARG-4** `craft`: Present a typology with one worked example per type.

**S-ARG-5** `judgement`: Synthesise rather than catalogue. Every case serves the section's claim. Give one study its own paragraph only when it carries the argument.

**S-ARG-6** `craft`: Present the strongest evidence against the document's position fairly before answering it.

**S-ARG-7** `craft`: Audit resources or methods against one stated criterion applied to all of them, and say which pass.
- Good: "Of the six databases, two release their underlying predictions for download."

**S-ARG-8** `craft`: Measure a result against a baseline: what a simpler method or a different field achieves on the same task.
