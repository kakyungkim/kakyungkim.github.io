---
layout: single
title: "GIW 2026 Session Notes | Spatial Genomics, Long-Read Sequencing and Patient-Derived Organoids"
date: 2026-12-07 00:00:00 +0900
lang: en
ref: giw-spatial-long-reads-organoids
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "Spatial Genomics", "Long Reads", "Organoids"]
permalink: /en/2026/12/07/giw-spatial-long-reads-organoids/
excerpt: "GIW lecture photos show colorectal cell neighborhoods, full-length RNA from 12 mouse organs and tissues, and drug response in patient-derived organoids."
header:
  teaser: /assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg
  og_image: /assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg
---

{% include lang-switch.html %}

Two cells can express a gene at similar levels yet occupy very different places in a tumor. They can also express different RNA molecules from the same gene. The spatial genomics and long-read talks at GIW 2026 showed what disappears when we reduce expression to a single count. In the organoid session, the researchers went a step further and measured how tissue grown from a patient’s tumor responded to a drug.

Our group had presented work on [transcription rates and timing in single cells](/en/2026/12/05/giw-2026-rna-velocity/) and on [treatment assignments from pathology images](/en/2026/12/06/giw-pathology-poster/). Both projects shaped how I read the slides I photographed on November 19 and 20.

## A cell, its neighbors and the surrounding tumor

In his November 19 plenary, Jian Ma began with choices that arise before a model ever sees a tissue coordinate. How should it represent a gene’s identity? Should expression enter as a continuous measurement or in bins? Does the order of input genes matter? Spatial transcriptomics adds another piece of information. Two cells with similar expression can be adjacent or far apart in the tissue.

In colorectal cancer, STEAMBOAT modeled gene programs intrinsic to a cell, effects associated with nearby cells, and relationships across a larger tissue region. On the slide, the left panel shows how different parts of the model weight information at different distances. On the right are programs associated with one of those features. The survival curves below compare groups of patients defined using spatial features. This takes us beyond counting cell types to asking which cells occur together and over what distance. Separation of the survival curves alone cannot establish that the arrangement caused a difference in outcome. [STEAMBOAT study](https://doi.org/10.1101/2025.04.06.647437)

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/spatial-scales.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/spatial-scales.jpg" alt="STEAMBOAT slide comparing spatial features in colorectal cancer with patient survival curves." loading="lazy"></a>
  <figcaption>Jian Ma, November 19. Different model components placed different weights on the distance to neighboring cells.</figcaption>
</figure>

SpiderNet, illustrated with ovarian cancer data, distinguished the cell type sending a putative signal from the one receiving it. The same ligand and receptor can suggest different candidate interactions depending on which cells express each. The heatmaps compare neighborhoods and ligand–receptor pathways. They identify combinations to investigate. Whether those cells actually exchange a functional signal needs a different experiment.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/sender-receiver.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/sender-receiver.jpg" alt="SpiderNet heatmaps of cell-type pairs and ligand–receptor pathways in ovarian cancer." loading="lazy"></a>
  <figcaption>Jian Ma, November 19. Cell-type pairs and signaling pathways are shown for different tissue neighborhoods.</figcaption>
</figure>

With Fast-Higashi, the meaning of “spatial” changed again. Single-cell Hi-C measures contacts between chromosome segments within a nucleus. Ma compared cell groupings based on contact structure with maps from RNA expression and chromatin accessibility. Our velocity study also combined RNA and accessibility. Two measurements yielding a similar cell map is one observation. Establishing which change occurred first would require evidence of timing.

## What long reads reveal about insertions and RNA isoforms

On November 20, Xiaowei Zhu discussed insertions of mobile genetic elements present in only a subset of cells. With few supporting reads, a true insertion can be missed and a single misaligned read can look convincing. Zhu showed insertions introduced into real long-read data at known fractions, followed by a comparison in a HepG2 cell line against the separate targeted assay TIP-seq. In the synthetic comparison, the inserted events are known and a missed call can be counted. In the cell line, disagreement with TIP-seq still leaves the status of an unmatched call open.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/mei-benchmark.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/mei-benchmark.jpg" alt="HepG2 insertion candidates from three long-read tools compared with TIP-seq." loading="lazy"></a>
  <figcaption>Xiaowei Zhu, November 20. The table separates calls supported by the targeted assay from those without a match.</figcaption>
</figure>

Se Song Jang started from families whose earlier exome or short-read genome tests had left findings unresolved. Long reads let the team place variants on the same chromosome copy and examine a repeat alongside nearby methylation. In an AFF3 example the repeat expansion and promoter hypermethylation appeared together, giving a more specific account of the locus than a candidate gene name alone. Hyeji Lee later described checking candidate de novo variants against both assemblies and aligned reads. In multigenerational data, the team could also look for transmission of a candidate to the next generation.

Jihwan Park turned to RNA. Different exon combinations can produce several transcripts, or isoforms, from the same gene. A single-cell assay reading near the 3′ end can count expression without identifying which upstream exons occurred on one molecule. Park’s team assembled full-length transcriptomes from 103,304 cells or nuclei across 12 adult mouse organs and tissues. On the Tpm1 slide, read coverage by cell type sits above the exon structures, showing differences that would disappear into a single Tpm1 count. [Ouro-Seq study](https://doi.org/10.1101/2025.01.17.633678)

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg" alt="Tpm1 read coverage by cell type aligned to transcript structures in mouse tissue." loading="lazy"></a>
  <figcaption>Jihwan Park, November 20. Coverage tracks and transcript structures share the same genomic coordinates.</figcaption>
</figure>

In a separate Alzheimer’s disease example, the share of FGF5-201 in excitatory neurons was higher in the disease group than in controls. Park compared FGF5-201 and FGF5-203 using domain diagrams and predicted protein structures. The observed difference concerned RNA isoform use. Demonstrating a change in binding or signaling would require a functional measurement. That distinction gives me another check for our gene-level velocity results: do genes whose ranks change also pool several transcript forms?

## What gets averaged in a metacell or an organoid assay

In the afternoon, Insuk Lee’s MetacellFormer talk raised a practical question about pooling similar cells. In sparse single-cell RNA data, a gene detected in one cell can be missed in another cell in a similar state. Pooling their expression into a metacell can stabilize the ranks of coexpressed genes. The team used metacells as training units. Questions from the audience concerned the number of cells per group and whether groups were formed within each sample or across the dataset. Before applying this to our own data, I would want to examine both stability for abundant cells and what happens to rare states during averaging.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/metacell.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/metacell.jpg" alt="Summary slide on training a foundation model with metacells." loading="lazy"></a>
  <figcaption>Insuk Lee, November 20. The motivation for pooling was to stabilize the expression signals used to train the model.</figcaption>
</figure>

Sang-Yun Lee showed drug responses in organoids grown from patient tumors. On the screening slide, green signal marks live organoids across wells. The experiment measures viability at a series of concentrations and summarizes relative viability with a dose–response curve. Comparing the area under those curves over the same concentration range avoids depending on a single dose. AUC here has concentration and viability on its axes. In our pathology poster, AUROC described the discrimination of HPV-positive and HPV-negative samples. The two areas answer different questions.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-readout.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-readout.jpg" alt="Organoid viability images across wells and the corresponding drug dose–response readout." loading="lazy"></a>
  <figcaption>Sang-Yun Lee, November 20. Images of the wells appear on the left and the concentration-dependent readout on the right.</figcaption>
</figure>

In a lung cancer example, control and candidate drugs were compared across several patient-derived models. One can read across that display to ask whether a drug ranking in one model carries to another. An ovarian cancer example compared recurrence-free survival after grouping patients by BRCA1/2 status or by organoid drug response. Establishing whether a combined test helps select treatment would require specifying the prediction and validating it in new patients. Lee’s closing slide placed multicenter prospective validation in that next stage.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-validation.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-validation.jpg" alt="Closing slide proposing prospective validation of combined genomic and organoid information." loading="lazy"></a>
  <figcaption>Sang-Yun Lee, November 20. A combined prediction and multicenter validation appear as proposed next steps.</figcaption>
</figure>

In our breast cancer poster we could identify patients whose image-based assignment differed from their receptor-based assignment. We had no drug-response measurements for them. A follow-up I would like to see is whether organoids from patients with discordant assignments also show different responses across the relevant drugs. Linking what grows in a well to a patient’s treatment outcome would be a further step.

## Selecting tissue regions with Meteor Biotech’s SLACS

On November 19, Yoonyoung Lee of Meteor Biotech introduced SLACS. Researchers select cells or regions on a tissue image and isolate them with a laser. They can sample a tumor and the surrounding tissue separately on the same section, keeping track of where each RNA or protein measurement came from. Lee showed a triple-negative breast cancer example comparing transcript and protein profiles across regions. [Meteor Biotech’s introduction to SLACS](https://meteorbiotech.com/about-us)

In his colorectal cancer talk, Jian Ma showed how expression patterns varied with a cell’s neighbors. The SLACS talk made me think of a comparison between a tumor’s center and its margin. Sampling the two regions separately in one patient’s section would let us ask whether a difference seen in RNA also shows up in protein.

[Companion post on the GIW agent talks and my Paper2Agent and Virtual Lab trials](/en/2026/12/07/giw-research-agents/) · [GIW plenary program](https://giw2026.ksbi.or.kr/plenary-lectures)
