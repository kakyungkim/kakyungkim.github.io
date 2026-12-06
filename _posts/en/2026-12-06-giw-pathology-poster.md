---
layout: single
title: "Molecular prediction from pathology images and treatment-group assignment"
date: 2026-12-06 00:00:00 +0900
lang: en
ref: giw-pathology-poster
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Computational Pathology", "H&E"]
permalink: /en/2026/12/06/giw-pathology-poster/
excerpt: "In our GIW 2026 poster P-082, HPV status in head and neck cancer reached an AUROC of 0.959 at held-out institutions. Because one patient can contribute several slides, I reassigned the 95 breast cancer patients once each after the conference: all 13 patients in the reference anti-HER2 group were assigned to endocrine therapy by the image model."
header:
  teaser: /assets/images/posts/giw-pathology-poster/routing-en.png
  og_image: /assets/images/posts/giw-pathology-poster/routing-en.png
---

{% include lang-switch.html %}

If a model can predict a molecular test result from a pathology slide, would using its prediction put the same patient in the same treatment group? Following my [single-cell RNA velocity talk](/en/2026/12/05/giw-2026-rna-velocity/), this post covers the question behind our PseudoLab AutoBioX poster P-082 at GIW 2026. Geongyu Lee and I shared first authorship, with Geongyu as corresponding author. He presented on November 18, and I took the poster on November 19.

HPV status in head and neck cancer was clearly separable from tissue images. Yet when we fed image predictions into the same routing rule for breast cancer, all 13 patients that receptor testing placed in the anti-HER2 group moved to the endocrine group. That gap is why we titled the poster “Predictability Is Not Substitutability.”

## Poster, long abstract and code

The long abstract we submitted and the analysis code are public. Click the poster below or open the PDF to read it at full size.

[![The original GIW 2026 poster P-082: background and the cost-of-substitution definition at the top, a schematic of how a prediction error becomes a treatment-routing error in the middle, and the results table and breast routing-cost figure below.](/assets/images/posts/giw-pathology-poster/poster-p082.jpg)](/assets/decks/giw-pathology-poster/giw2026-p082-poster.pdf)

[Open the poster PDF](/assets/decks/giw-pathology-poster/giw2026-p082-poster.pdf) · [Long abstract (Zenodo)](https://doi.org/10.5281/zenodo.24068874) · [Analysis code (GitHub)](https://github.com/Geongyu/predictability-substitutability)

## What a high score on a tissue image tells us

An H&E stain shows the shapes of cells and the tissue around them. Sometimes those features carry a signal for a molecular marker. In head and neck cancer, our model distinguished HPV-positive from HPV-negative samples at held-out institutions with an AUROC of 0.959. This statistic asks how often a positive sample scores above a negative one. A patient’s treatment assignment also depends on where we set a threshold and what decision follows.

The setup: slides were tiled at 20× into 256×256 patches, embedded with the UNI v1 pathology foundation model and scored with CLAM-SB attention pooling. We evaluated only on institutions held out from training.

Of seven prespecified candidates, only head and neck HPV met the evaluation criteria: at least 25 held-out positives and an AUROC more than two standard deviations above the mean of label-shuffled control models. The six others had fewer than 25 positive cases in their held-out sets, too few for us to reach a conclusion under the study protocol. At the poster we discussed when looking at an image might prompt an additional molecular test. To answer that, I would want to see which patients change groups when the prediction is wrong.

## From 35 slides to 13 patients

We studied the assignment question in a separate breast cancer cohort, CPTAC-BRCA. We applied a fixed rule first to reference receptor results and then to image-based predictions. In Figure 5 of the poster, 35 slides belonged to the anti-HER2 group by the receptor rule. All 35 went to a different group when we used the image scores.

A patient can contribute more than one slide. After GIW, I went back to the same 294 slides from 95 patients, averaged the image scores within each patient and applied the rule once per person. The 35 slides came from 13 patients. All 13 moved from the reference anti-HER2 group to the endocrine group under the image rule.

![Reference and image-based groups for 95 breast cancer patients. All 13 patients in the reference anti-HER2 group fell in the endocrine group under image-based assignment.](/assets/images/posts/giw-pathology-poster/routing-en.png)

In the reference endocrine group, 60 of 63 patients retained their assignment. In the chemotherapy group, 4 of 19 did. Using the median slide score instead of the mean raised that last count to 6. The finding for the 13 anti-HER2 patients was unchanged. This was an exploratory analysis of the same cohort after the conference. We compared assignments under a research rule. We had no observations of what treatment patients received or how they responded.

## Conversations at neighboring posters

At P-083, the carcinosarcoma team described how little separation they saw in gene expression when they grouped patients by response to immunotherapy. They then examined which genes varied together across tumors. I appreciated hearing how they chose the next comparison when the initial grouping told them little.

At the GINGER poster, P-280, the researchers used reference single-cell data to estimate expression for genes missing from a spatial assay. We discussed how the choice of reference cells might influence those estimates. Their study used other cells to fill a gap in a measurement. Ours used a tissue image to estimate a molecular result. After those two conversations, I want to look first at the patients in our own data for whom the two measurements point to different decisions.

## Thanks and next post

Thanks to Geongyu Lee and to my co-authors Sejin Park, Jaemyun Lyu, Jeong-Han Seo and Yong Gi Ji. This research was supported by the Open Source AI·SW Developer and Community Support Program funded by the Ministry of Science and ICT, Republic of Korea, and conducted as an independent Pseudo Lab project. Thanks also to everyone who stopped by the poster with questions and stories.

In the next post, I write about the [research-agent talks at GIW and what happened when I tried the tools](/en/2026/12/07/giw-research-agents/).
