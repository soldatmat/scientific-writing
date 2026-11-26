# Examples: before and after

Illustrations of the style rules (`S-…`), claim phrasing, anti-patterns (`A-…`) and rigor rules (`R-…`), spread across fields on purpose: the rules are not specific to any one discipline. **The content is invented** (no real findings; authors shown as "Author Year"). Never reuse these sentences as statements about real work. Every "after" that reports someone's result carries a citation, as real text must (S-CIT-1).

---

**1. A model is not an experiment** (S-EVI-1, claim phrasing E3, A-INF-7)
- Before: "A deep-learning model discovered new antibiotics."
- After: "A graph neural network ranked 48 000 library compounds by predicted growth inhibition of *Enterococcus faecalis*; of the 120 top-ranked compounds tested, 9 had minimum inhibitory concentrations below 8 µg/mL (Author 2024)."

**2. Name the system; "can" is not "does"** (R-E8, MISMATCH-SYSTEM)
- Before: "The drug clears senescent cells in ageing tissue."
- After: "In cultured human fibroblasts, the drug killed senescent cells and spared proliferating ones; whether it does so in ageing tissue has not been tested (Author 2023)."

**3. Correlation is not cause** (claim phrasing E2, MISMATCH-LEVEL)
- Before: "Farmland run-off causes larger cyanobacterial blooms."
- After: "Across 30 lakes, peak cyanobacterial biomass was higher where more of the catchment was farmland, consistent with nutrient run-off (Author 2022); in the one mesocosm experiment that added phosphorus directly, biomass rose threefold (Author 2024)."

**4. Simulation output is a prediction, with its terms defined** (claim phrasing E3, S-MET-5)
- Before: "The model shows that the ice shelf will collapse by 2080."
- After: "Under the SSP5-8.5 scenario, the ice-sheet model projected loss of more than 90% of the shelf's area (its definition of collapse) between 2070 and 2095 in 14 of its 20 ensemble members (Author 2025)."

**5. Counts, not adjectives** (S-NUM-1, A-INF-5)
- Before: "The new catalyst was remarkably successful across substrates."
- After: "The catalyst gave isolated yields above 80% for 17 of the 24 substrates tested, and below 5% for all four with an ortho substituent (Author 2026)."

**6. Attrition chain, with each filter and the predictor named** (S-NUM-2, S-EVI-2)
- Before: "Filtering narrowed millions of variants down to the disease genes."
- After: "Of the 4.6 million variants called across the six genomes, 3100 were rare (allele frequency below 0.1%) and protein-altering; the missense-tolerance predictor VarTol (Author 2023) scored 290 of them as damaging, and 12 segregated with the disease in the families studied (Author 2025)."

**7. Observation plain, explanation hedged** (S-HED-1)
- Before: "The mutant strain may possibly grow more slowly, which could perhaps suggest a metabolic defect."
- After: "In minimal medium, the *Escherichia coli* mutant doubled every 95 minutes instead of 60, probably because the substitution lowers methionine synthesis (Author 2022)."

**8. Concede, then bound** (S-LIM-1)
- Before: "The sensor is a powerful tool for detecting the toxin in the environment."
- After: "The sensor's detection limit was 1 nM in buffer (Author 2023). In river water its response to a 10 nM spike fell by half; solid-phase extraction of the samples restored 85% of it in the same study, so field use needs that step."

**9. Aim criticism at the exact claim** (S-LIM-6)
- Before: "Mouse models are useless for studying this disease."
- After: "None of the three mouse models tested at 18 months reproduced the progressive hearing loss that defines the human condition (Author 2021; Author 2024), so they cannot test treatments aimed at that stage."

**10. A key category defined by stated criteria** (S-ARG-1)
- Before: "We include predictions that were later confirmed."
- After: "We count a prediction as experimentally confirmed when (1) the predicted property was measured on the predicted material and (2) the measurement was made after the prediction was published."

**11. Thin literature by count, not by hedges** (S-HED-5)
- Before: "It could perhaps be the case that this approach may work in other soils."
- After: "A single study has applied the approach outside temperate grassland, in two tropical soils; it raised measured soil carbon in one of them and had no detectable effect in the other (Author 2025)."

**12. Generalisation needs support** (R-E5, MISMATCH-SCOPE)
- Before: "Most labs now use long-read sequencing for genome assembly (Author 2022; Author 2023)."
- After (a count from a stated source): "Of the 412 animal genome assemblies the consortium released in 2025, 371 used long reads (consortium report, accessed 2026-03-01)."
- After (scoped down): "Both recent assemblies in *Drosophila* used long reads (Author 2022; Author 2023)."

**13. No priority statement; novelty by context, or with the user's yes for that use** (R-E2)
- Before: "This is the first report of magnetic order in this family of compounds."
- Before: "This novel approach uncovered an unprecedented magnetic phase."
- After (context instead of priority): "The compound orders magnetically below 40 K; the two other members of its structural family studied so far stay paramagnetic down to 2 K (Author 2021; Author 2026)."
- After (novelty wording the user approved for this use): "This new route [OK: novelty] gives the compound in three steps instead of seven (Author 2026)."

**14. Introduce a method by what it does and why it fits** (S-MET-1)
- Before: "We employed a state-of-the-art transformer architecture with hundreds of millions of parameters."
- After: "ProteinScore (PS; Author 2023) scores whether a missense mutation is tolerated from the protein sequence alone, so it can be applied to the many genes in the panel without a structure; we used PS to rank the 900 variants found in patients."

**15. Say what the confidence score means, and what it does not** (S-MET-3, S-NUM-3)
- Before: "The structure prediction was highly confident."
- After: "The structure-prediction model gave the residues lining the predicted pocket per-residue confidence scores above 90 (on a 0–100 scale; Author 2024); the score does not say whether the pocket keeps this shape when a ligand binds."

**16. Pattern versus single study as subject** (S-VOI-4)
- Pattern: "Remote sensing underestimated forest loss in five of the seven regions where ground surveys exist (Author 2021; Author 2022; Author 2024)."
- Single study: "Author et al. (2024) tested this by resurveying 200 plots that the satellite product had classified as intact."

**17. Section ending** (S-OPN-3, A-STAGE-3)
- Before: "The implications of these findings are profound, and further research will undoubtedly reveal more."
- After: "Whether the size-exclusion filter would work for viruses with segmented genomes was not tested in any of these studies."

**18. Outlook as a direction, not a forecast** (S-OPN-4, A-INF-2)
- Before: "Machine learning will revolutionise materials discovery and pave the way for a new era."
- After: "Prospective tests (predict first, then synthesise a fixed number of top-ranked and random candidates) would show how much a model adds; the two studies that did this found 4 of 20 top-ranked candidates active against none of 20 random ones (Author 2023), and 6 of 25 against 1 of 25 (Author 2025)."

**19. Inflated words replaced by facts** (word tiers 1 and 2 of `style/anti-patterns.md`, claim phrasing E3)
- Before: "This groundbreaking study harnesses cutting-edge single-cell technology to unlock the intricate landscape of tumour heterogeneity."
- After: "This study sequenced RNA from 40 000 cells of eight colorectal tumours; clustering grouped them into 11 states, three of which were present in all eight tumours (Author 2024)."

**20. A grant aim: hypothesis first, committed plan, hedged outcome** (S-HED-3, `document-types/grant.md`)
- Before: "We will hopefully try to show that the pathway definitely controls drought tolerance."
- After: "Aim 2. Hypothesis: the pathway is required for drought tolerance. We will knock out each of the four pathway genes by CRISPR–Cas9 and compare survival with the parent line after 21 days without water in the greenhouse. If the hypothesis holds, survival of the knockouts should fall below 40%, against the parent line's 80% (preliminary data, Figure 3). If single knockouts are buffered by redundancy, we will generate the quadruple mutant."

**21. Conflicting sources: ask, do not choose** (R-E7, MISMATCH-CONFLICT, `[CHECK? …]`)
- The situation: the methods section of a cited paper gives the incubation at 30 °C, its figure legend at 37 °C, and the sentence being written depends on which.
- Not this: picking the likelier one, or writing "around 30–37 °C" as if the source gave a range.
- In the text, until the user settles it: "The reaction ran at [CHECK? 30 °C in the methods, 37 °C in the figure legend of Author 2024] for two hours."
- After the user checks the paper and settles it: "The reaction ran at 37 °C [OK: conflict settled] for two hours (Author 2024)."

**22. Absence of evidence is not evidence of absence** (S-EVI-3)
- Before: "The parasite does not occur in alpine populations."
- After: "The parasite has not been reported in alpine populations, though only two of the 40 surveys were done above 1500 m (Author 2023)."

**23. Arguing with no one** (A-STAGE-1)
- Before: "Sequencing is not merely a cataloguing exercise; it is a window into evolution."
- After: "Sequencing these 40 isolates showed that the resistance allele arose three times independently (Author 2025)."
- *Note:* a contrast is fine when someone really holds the other position and it is cited: "Unlike the earlier survey, which sampled only cultured strains (Author 2019), this one sequenced the whole community."
