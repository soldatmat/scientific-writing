# Claim phrasing: wording each level of evidence

How to word a claim so that it is exactly as strong as its evidence. The levels (E1–E4) and rules (R-E…) are defined in `rigor/evidence-levels.md`; this file only says how each is phrased. The verb ladder was distilled from the exemplar papers. **If this file and the rigor files disagree, the rigor files win.**

Examples are invented; they are not findings from any real source.

## The verb ladder

| Evidence | Preferred | Avoid |
|---|---|---|
| **E1 measured** (an experiment or observation with the result characterised) | the finding in present tense: *binds*, *converts X to Y*, *is required for*, *increases*; the experiment in past tense: *showed*, *measured*, *was confirmed by* + method | *proved*, *established beyond doubt* |
| **E2 indirect** (partial, correlative or inferred) | *is consistent with*, *suggests*, *indicates*, *supports*, *points to*, *is associated with* | *showed*, *demonstrated*, *causes* |
| **E3 model output** (prediction, simulation, score, ranking) | the model *predicted*, *ranked*, *scored*, *placed*, *clustered*, *simulated*, *estimated*; the prediction was *tested*, *confirmed* or *not confirmed* | a model *showed*, *revealed*, *discovered*, *identified*, *understood*, *demonstrated* |
| **E4 proposal or speculation** | *may*, *could*, *probably*, *we propose*, *we expect*, *one possibility is* | *will*, *must*, *clearly* |

Rule of thumb: **people and experiments show; models predict; authors propose.**

## Each level in a sentence

| Level | Wording |
|---|---|
| **E1** | *"The purified protein hydrolysed the ester (product identified by mass spectrometry)."* *"Removing the predator increased seedling survival from 12% to 48% in the fenced plots."* Name the method nearby. |
| **E2** | *"Expression of the gene rose with temperature in all four populations, consistent with a role in heat tolerance."* *"The sediment layer is consistent with a flood deposit; its age was not independently dated."* Never "catalyses" or "causes" for this level. |
| **E3** | *"The climate model projected a 12% decline in summer flow by 2060 under the high-emission scenario."* *"A classifier ranked the compound first among 400; growth assays then confirmed that it inhibits the strain."* Always name the predictor. |
| **E4** | *"The shift may reflect competition for the same nesting sites; this has not been tested."* Label speculation once and then write it plainly (S-HED-4). |

## Name the system; "can" is not "does" (R-E8)

| Evidence from | Wording |
|---|---|
| a reduced or artificial system (purified protein, cell line, heterologous host, simulation, benchmark, laboratory population) | *"in vitro, the purified enzyme converted X to Y"*, *"when expressed in yeast"*, *"in the simulation"*, *"on the benchmark set"* |
| the natural context (the native organism, a field population, the deployed setting) | *"silencing the gene in the native host reduced Y in its roots"*, *"in the monitored wild population"*: only this supports what happens **there** |

A result in a reduced system supports what something **can** do: *"can convert"*, *"is able to"*, *"performs well on the benchmark"*. What it **does** in its natural context needs evidence from that context; otherwise write *"its role in* [the organism / the field / clinical use] *has not been tested"*.

## Observation plain, explanation hedged

State the measured fact without a hedge; put the hedge on the explanation, in the same sentence or the next.
- *"The treated plots lost 40% less soil, probably because the cover crop keeps the surface rough through winter."*
- Not: *"The treatment may reduce soil loss, which could suggest a role for surface roughness."*

Use one hedge per claim. Thin evidence is described by count (*"in a single study"*), not by more hedges.

## Several sources in one sentence

A sentence is only as strong as its weakest cited source (R-E1). If one source measured the effect and another only inferred it, either word the sentence at the weaker level or split it:
- *"The drug lowered blood pressure in a randomised trial (Author 2021); in a second study, its use correlated with lower pressure across a patient registry (Author 2023)."*

## Describing what a model did

- Subject: the model, the prediction, or the authors who used it. Verbs: *predicted*, *ranked*, *scored*, *placed*, *grouped*, *modelled*, *simulated*.
- Give what goes in and what comes out (*"from sequence alone"*, *"from satellite imagery"*, *"from the predicted structure"*), and a number with its metric when the source reports one.
- Never mental verbs (*understands*, *knows*, *learns the language of*, *imagines*).

## Preliminary data (grants)

Keep the level and say it is preliminary, with its scale: *"In a pilot with two donors, the treatment halved cytokine release (preliminary data, Figure 2)."* Planned work is a commitment (*"We will measure…"*); what it is expected to show is a prediction (*"We expect…"*, *"If the hypothesis holds, …"*) (S-HED-3).

## Document-specific evidence categories

When `CONTEXT.md` defines its own categories (`rigor/evidence-levels.md`), it also says how each may be worded. Use that wording; when it is silent, follow the nearest level above and say so.

## Conveying what was new, without novelty or priority claims

Rule R-E2 and the document's novelty policy decide when novelty wording is allowed. By default, describe what was found and its context, and let the reader draw the conclusion. When the argument depends on something having been new, raise it with the user first:
- *"The method resolves X at Y resolution, which the techniques available at the time could not (Author 2024)"*, only when a cited source supports it;
- *"Before this study, no [kind of result] had been reported for [system] (Author 2023)"*, with the citation that supports the earlier state;
- never copy "first" or "novel" from a source's abstract or title: rephrase it;
- *"to our knowledge"* does not make a priority claim acceptable;
- in a grant, novelty of the proposed work is stated directly (*"This project will be the first to measure…"*), while claims about the state of the field still need a citation (R-E2).
