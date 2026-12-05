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
  teaser: /assets/images/posts/giw-2026-rna-velocity/gene-ranks-en.png
  og_image: /assets/images/posts/giw-2026-rna-velocity/gene-ranks-en.png
---

{% include lang-switch.html %}

In one cell, the DNA around a gene is accessible. In another, we find plenty of RNA from that gene. How much time passed between the DNA opening and the gene starting to produce RNA? A collection of cells lets us see both states. Finding the interval between them is harder.

Our AutoBioX team at PseudoLab came to this question through drug response. We wanted to know whether a gene whose DNA was already accessible before treatment might respond earlier. Before using a model’s timing estimate to test that idea, we needed to know how much the estimate depended on the model. I presented our comparison at BIOINFO/GIW ISCB-Asia on November 18 at Yonsei University. Two models largely agreed on which genes had higher transcription rates. They agreed much less on which genes took longer to begin transcription.

## What a snapshot can tell us about change

Transcription produces RNA from a DNA template. Newly made RNA often still contains segments that are removed as it matures. Single-cell RNA sequencing can detect both unspliced and spliced RNA. Consider two cells with similar amounts of mature RNA from one gene. If one cell also has a large pool of unspliced RNA, its mature RNA pool could be about to change at a different rate. RNA velocity models use assumptions about synthesis, splicing and degradation to estimate that change.

We studied 21,878 human blood stem and progenitor cells. For each cell, the dataset pairs RNA counts with an ATAC measurement of which parts of the DNA are accessible. This gives us a chance to ask whether accessible DNA and newly made RNA occur together. Each cell was measured once. Placing cells in an inferred order of progression, called *pseudotime*, does not tell us how many minutes elapsed between two states. [HSPC multiome dataset, GSE209878](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE209878)

## How to read a dot in the figure

We ran MultiVelo and MultiVeloVAE on the same cells and kept the 538 genes for which both methods returned estimates. Each dot on the left is one gene. Its horizontal position gives its rank by transcription rate (α) in MultiVelo. Its vertical position gives its rank in MultiVeloVAE. A gene ranked 400th by both lands on the diagonal. A gene ranked 400th by one and 150th by the other lands some distance away.

![Gene ranks for the same 538 genes in two models. Points cluster near the diagonal for transcription rate and spread out for the priming interval.](/assets/images/posts/giw-2026-rna-velocity/gene-ranks-en.png)

The Spearman rank correlation for transcription rate was **0.882**. A value of 1 would mean identical ordering. Both models could overestimate the number of RNA molecules made per minute by a factor of two and still agree perfectly on rank. Checking the scale calls for an independent measurement.

For the plot on the right, the two methods define timing differently. MultiVelo estimates a priming interval during which chromatin has begun to open and transcription has yet to start. MultiVeloVAE supplies a proxy derived from the rates of opening and transcription. Comparing the priming interval with the magnitude of that proxy gave a rank correlation of **0.364**. When we instead used the length of MultiVelo’s later phase in which chromatin is open and transcription is under way, the correlation with the same proxy was **0.163**. Both values appear in the slides. Which genes seem to have the longest delays depends in part on which interval you mean. [Public analysis code and result tables](https://github.com/biospin/velocity-reliability-map)

## What independent evidence adds

After the talk, the session chair asked whether we could compare the estimates with actual measurements. We had used an experiment that measured newly synthesized RNA in K562 cells. In one dataset, genes with high fitted transcription rates tended to have high measured synthesis rates. Ranking genes by how much RNA was already present gave at least as strong a correlation. A second synthesis dataset showed little association. K562 is a leukemia cell line, so even a good match would leave open how accurately we estimated rates in blood stem cells.

For timing, we tried changing the input. Within each lineage, we shuffled the ATAC profiles among cells and refit MultiVelo. Each RNA profile lost its original chromatin partner, while the overall chromatin patterns of that lineage remained. After one shuffle, the ordering of genes by the duration of the coupled phase still resembled the original ordering (ρ = 0.72). That left us with little basis for attributing a particular gene’s fitted interval to the chromatin measurement paired with its RNA.

We also compared methods within other datasets. In human bone marrow mononuclear cells and in embryonic mouse brain, gene ranks were again more consistent across methods for transcription rate than for timing. Each system contributed one sample, leaving differences between donors untested. If I were building a new predictor, I would start with RNA abundance and check whether adding the estimated rate improved predictions on held-out data. For a study that depends on elapsed time, I would look for measurements collected over time.

## GIW slides and project notes

In the PDF, page 5 defines the intervals, page 6 compares ranks and page 10 shows the comparison with measured synthesis. The PDF opens directly in a browser.

[Open the slides as a PDF](/assets/decks/giw-2026-rna-velocity/giw-2026-rna-velocity.pdf) · [Download the PowerPoint](/assets/decks/giw-2026-rna-velocity/giw-2026-rna-velocity.pptx)

Three earlier AutoBioX posts document the analysis in Korean.

- How a question about drug response led us to test chromatin timing first. [The original priming question](https://pseudo-lab.com/blog/27e9bb07-1fb5-495f-afbd-7545dce540ed)
- Why we compared methods on the same cells and shuffled chromatin profiles within lineages. [Designing the RNA velocity benchmark](https://pseudo-lab.com/blog/e603ff0b-85f9-4759-ab66-9afb24a6264e)
- How we tested whether relationships learned in some blood cell lineages predicted transcription rates in a held-out lineage. [Predicting transcription rate](https://pseudo-lab.com/blog/89af6475-d8bc-483a-8a52-ee8c3b05ebc2)
