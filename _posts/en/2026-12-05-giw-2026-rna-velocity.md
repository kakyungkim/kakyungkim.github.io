---
layout: single
title: "Reading transcription rates and time lags from single-cell RNA velocity"
date: 2026-12-05 00:00:00 +0900
lang: en
ref: giw-2026-rna-velocity
categories: [Bioinformatics, Research & Community]
tags: [RNA velocity, single-cell, multiomics, AutoBioX, GIW 2026]
permalink: /en/2026/12/05/giw-2026-rna-velocity/
excerpt: "Two models ranked 538 genes similarly by transcription rate (ρ = 0.882). Agreement was weaker for timing. Here is how we tested both, with slides from my GIW talk."
header:
  teaser: /assets/images/posts/giw-2026-rna-velocity/study-overview-en.png
  og_image: /assets/images/posts/giw-2026-rna-velocity/study-overview-en.png
---

{% include lang-switch.html %}

Do genes whose chromatin is already accessible before drug treatment respond sooner? That was the question our PseudoLab AutoBioX team started with. Before we could test it, we needed to know how reliably we could estimate the interval from chromatin opening to the onset of transcription. I presented this work at BIOINFO/GIW ISCB-Asia 2026 on November 18 at Yonsei University.

We used paired measurements of chromatin accessibility and RNA from human blood stem and progenitor cells. Switching models made little difference to which genes ranked highest for transcription rate. The ranking for the delay between chromatin opening and transcription depended on both the model and the definition of delay.

![Schematic of chromatin opening and transcription, alongside four checks on model estimates: agreement across models, shuffling cell pairs, replication across tissues and comparison with measured RNA synthesis.](/assets/images/posts/giw-2026-rna-velocity/study-overview-en.png)

The curves illustrate the order of events a model can represent. We did not observe individual cells moving along them in real time.

## What a snapshot can tell us about change

Transcription produces RNA from a DNA template. Newly made RNA often still contains segments that are removed as it matures. Single-cell RNA sequencing can detect both unspliced and spliced RNA. Consider two cells with similar amounts of mature RNA from one gene. If one cell also has a large pool of unspliced RNA, its mature RNA pool could be about to change at a different rate. RNA velocity models use assumptions about synthesis, splicing and degradation to estimate that change.

We studied 21,878 human blood stem and progenitor cells. For each cell, the dataset pairs RNA counts with an ATAC measurement of which parts of the DNA are accessible. This gives us a chance to ask whether accessible DNA and newly made RNA occur together. Each cell was measured once. Placing cells in an inferred order of progression, called *pseudotime*, does not tell us how many minutes elapsed between two states. [HSPC multiome dataset, GSE209878](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE209878)

## Transcription rate and timing across all 538 genes

MultiVelo and MultiVeloVAE both returned estimates for 538 genes. Each dot on the left is one gene. Its horizontal position gives its rank by transcription rate (α) in MultiVelo. Its vertical position gives its rank in MultiVeloVAE. The closer a dot is to the diagonal, the more closely the two ranks agree.

![Gene ranks for the same 538 genes in two models. Points cluster near the diagonal for transcription rate and spread out for the priming interval.](/assets/images/posts/giw-2026-rna-velocity/gene-ranks-en.png)

The Spearman rank correlation for transcription rate was **0.882**. A value of 1 would mean identical ordering. Both models could overestimate the number of RNA molecules made per minute by a factor of two and still agree perfectly on rank. Checking the scale calls for an independent measurement.

For the plot on the right, the two methods define timing differently. MultiVelo estimates a priming interval during which chromatin has begun to open and transcription has yet to start. MultiVeloVAE supplies a proxy derived from the rates of opening and transcription. Comparing the priming interval with the magnitude of that proxy gave a rank correlation of **0.364**. When we instead used the length of MultiVelo’s later phase in which chromatin is open and transcription is under way, the correlation with the same proxy was **0.163**. Both values appear in the slides. As a simple illustration, the models shared 78 of their top 100 genes for transcription rate. They shared 49 when we ranked genes by the priming interval in one model and the rate-based timing proxy in the other. Which genes seem to have the longest delays depends in part on which interval you mean. [Public analysis code and result tables](https://github.com/biospin/velocity-reliability-map)

## How the estimates compare with measured RNA synthesis

After the talk, the chair asked whether we had an independent check on either estimate. For transcription rate, we could compare estimates from blood stem and progenitor cells with RNA synthesis measured in K562 leukemia cells. In the first experiment, the rank correlation was 0.262 for the MultiVelo rate and 0.410 for mean RNA abundance in the blood cells.

Slide 10 reports almost no correlation in a second K562 experiment. That analysis matched genes across two different genome builds. After matching them on GRCh38, we found modest positive correlations. The figure compares both models and RNA abundance on the same non-housekeeping genes within each experiment. For the 157 genes in the second experiment, correlations were 0.270 for MultiVelo, 0.250 for MultiVeloVAE and 0.309 for RNA abundance alone. Both experiments still leave open how accurate the rates are in the blood cells themselves. [Corrected analysis and results](https://github.com/biospin/velocity-reliability-map/blob/main/results/external_rate_validation_schwalb_grch38.md)

![Spearman correlations and 95% confidence intervals against two K562 RNA synthesis measurements. RNA abundance tracked synthesis better than either model in the first experiment and about as well in the second.](/assets/images/posts/giw-2026-rna-velocity/k562-synthesis-en.png)

## What we could check about timing

We had no direct measurements of the delay. We could, however, test how much the ranking depended on pairing each cell’s chromatin with its own RNA. Within each lineage, we shuffled the ATAC profiles among cells and refit MultiVelo. Each RNA profile lost its original chromatin partner, while the overall chromatin patterns of that lineage remained. After one shuffle, the ordering of genes by the duration of the coupled phase still resembled the original ordering (ρ = 0.72). That left us with little basis for attributing a particular gene’s fitted interval to the chromatin measurement paired with its RNA.

We also compared methods within other datasets. In human bone marrow mononuclear cells and in embryonic mouse brain, gene ranks were again more consistent across methods for transcription rate than for timing. Each system contributed one sample, leaving differences between donors untested. If I were building a new predictor, I would start with RNA abundance and check whether adding the estimated rate improved predictions on held-out data. For a study that depends on elapsed time, I would look for measurements collected over time.

## GIW slides and project notes

In the PDF, page 5 defines the intervals, page 6 compares ranks and page 10 shows the comparison with measured synthesis. The PDF opens directly in a browser.

[Open the slides as a PDF](/assets/decks/giw-2026-rna-velocity/giw-2026-rna-velocity.pdf) · [Download the PowerPoint](/assets/decks/giw-2026-rna-velocity/giw-2026-rna-velocity.pptx)

Three earlier AutoBioX posts document the analysis in Korean.

- How a question about drug response led us to test chromatin timing first. [The original priming question](https://pseudo-lab.com/blog/27e9bb07-1fb5-495f-afbd-7545dce540ed)
- Why we compared methods on the same cells and shuffled chromatin profiles within lineages. [Designing the RNA velocity benchmark](https://pseudo-lab.com/blog/e603ff0b-85f9-4759-ab66-9afb24a6264e)
- How we tested whether relationships learned in some blood cell lineages predicted transcription rates in a held-out lineage. [Predicting transcription rate](https://pseudo-lab.com/blog/89af6475-d8bc-483a-8a52-ee8c3b05ebc2)

## ML4H 2026 poster presentation

My co-author Geongyu Lee will present this work as a Findings poster at ML4H 2026 in Sydney on Monday, December 7. You can find him at poster 70 in Ionic during the second poster session, from 3:10 to 4:10 p.m. Sydney time. [Poster assignments](https://docs.google.com/spreadsheets/d/13q9oUtmPjraLbHqAz8llRpVbEB5GRwlZyautGeDqCys/edit?usp=sharing) / [Conference schedule](https://ml4h.ahli.cc/attend/schedule/)

My AutoBioX teammates and I carried out this research with support from the Korean Ministry of Science and ICT. Thank you to everyone who asked questions after the talk. I’m grateful to PseudoLab for bringing our team together and to the National IT Industry Promotion Agency (NIPA) for supporting our team’s activities.
