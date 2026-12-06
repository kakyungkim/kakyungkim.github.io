---
layout: single
title: "Would a pathology image put the same patient in the same treatment group?"
date: 2026-12-06 00:00:00 +0900
lang: en
ref: giw-pathology-poster
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Computational Pathology", "H&E"]
permalink: /en/2026/12/06/giw-pathology-poster/
excerpt: "Our GIW poster tested molecular prediction and treatment-group assignment. Revisiting 294 breast cancer slides from 95 patients revealed where image-based and reference assignments diverged."
header:
  teaser: /assets/images/posts/giw-pathology-poster/routing-en.png
  og_image: /assets/images/posts/giw-pathology-poster/routing-en.png
---

{% include lang-switch.html %}

If a model can predict a molecular test result from a pathology slide, would using its prediction put the same patient in the same treatment group? That was the question behind our PseudoLab AutoBioX poster P-082 at GIW 2026. Geongyu Lee and I shared first authorship, with Geongyu as corresponding author. He presented on November 18, and I took the poster on November 19.

## What a high score on a tissue image tells us

An H&E stain shows the shapes of cells and the tissue around them. Sometimes those features carry a signal for a molecular marker. In head and neck cancer, our model distinguished HPV-positive from HPV-negative samples at held-out institutions with an AUROC of 0.959. This statistic asks how often a positive sample scores above a negative one. A patient’s treatment assignment also depends on where we set a threshold and what decision follows.

Of seven prespecified candidates, head and neck HPV met the evaluation criteria. The six others had fewer than 25 positive cases in their held-out sets, too few for us to reach a conclusion under the study protocol. At the poster we discussed when looking at an image might prompt an additional molecular test. To answer that, I would want to see which patients change groups when the prediction is wrong. [Geongyu’s poster and research summary](https://kr.linkedin.com/posts/geongyu-lee_medicalai-drugdiscovery-computationalpathology-activity-7531739711875362817-kNEt)

## How many patients were behind 35 slides?

We studied the assignment question in a separate breast cancer cohort, CPTAC-BRCA. We applied a fixed rule first to reference receptor results and then to image-based predictions. In Figure 5 of the poster, 35 slides belonged to the anti-HER2 group by the receptor rule. All 35 went to a different group when we used the image scores.

A patient can contribute more than one slide. After GIW, I went back to the same 294 slides from 95 patients, averaged the image scores within each patient and applied the rule once per person. The 35 slides came from 13 patients. All 13 moved from the reference anti-HER2 group to the endocrine group under the image rule.

![Reference and image-based groups for 95 breast cancer patients. All 13 patients in the reference anti-HER2 group fell in the endocrine group under image-based assignment.](/assets/images/posts/giw-pathology-poster/routing-en.png)

In the reference endocrine group, 60 of 63 patients retained their assignment. In the chemotherapy group, 4 of 19 did. Using the median slide score instead of the mean raised that last count to 6. The finding for the 13 anti-HER2 patients was unchanged. This was an exploratory analysis of the same cohort after the conference. We compared assignments under a research rule. We had no observations of what treatment patients received or how they responded.

## Conversations at neighboring posters

At P-083, the carcinosarcoma team described how little separation they saw in gene expression when they grouped patients by response to immunotherapy. They then examined which genes varied together across tumors. I appreciated hearing how they chose the next comparison when the initial grouping told them little.

At the GINGER poster, P-280, the researchers used reference single-cell data to estimate expression for genes missing from a spatial assay. We discussed how the choice of reference cells might influence those estimates. Their study used other cells to fill a gap in a measurement. Ours used a tissue image to estimate a molecular result. In our own data, the patients I want to look at more closely are the ones for whom the two measurements point to different decisions.
