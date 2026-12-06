---
layout: single
title: "Molecular prediction from pathology images and treatment-group assignment"
date: 2026-12-06 00:00:00 +0900
lang: en
ref: giw-pathology-poster
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Computational Pathology", "H&E"]
permalink: /en/2026/12/06/giw-pathology-poster/
excerpt: "In our GIW 2026 poster P-082, HPV status in head and neck cancer reached an AUROC of 0.959 at held-out institutions. In a patient-level reanalysis of 95 breast cancer patients after the conference, all 13 patients in the reference anti-HER2 group were assigned to endocrine therapy by the image model."
header:
  teaser: /assets/images/posts/giw-pathology-poster/slide-model-en.png
  og_image: /assets/images/posts/giw-pathology-poster/slide-model-en.png
---

{% include lang-switch.html %}

For GIW 2026 poster P-082, we analyzed tissue slides from five cancers. In head and neck cancer, image scores separated HPV-positive from HPV-negative patients. In breast cancer, we traced where slides went when an image prediction disagreed with receptor testing. Of the 35 slides assigned to the anti-HER2 group by the receptor assay in an external cohort, none retained that assignment with the image model.

This was a second PseudoLab AutoBioX project after our [single-cell RNA velocity talk](/en/2026/12/05/giw-2026-rna-velocity/). Geongyu Lee and I shared first authorship, with Geongyu as corresponding author. He presented on November 18, and I took the poster on November 19.

## From tissue tiles to a molecular score

The H&E image on the left in Figure 1 is the breast tissue slide shown on our poster. We removed the background and cut the tissue into 256 × 256-pixel tiles at 20× magnification. UNI v1 encoded each tile as 1,024 features. The CLAM model then learned how much weight to give each tile when combining evidence across the slide. We used a single-branch model for binary markers such as estrogen receptor (ER) and HER2, and a multi-branch model for the PAM50 breast cancer subtypes.

![A whole breast tissue section and four magnified regions from the poster. UNI v1 encodes tissue tiles and CLAM pools their features to predict molecular markers.](/assets/images/posts/giw-pathology-poster/slide-model-en.png)

**Figure 1. Tissue used as model input.** The four magnified regions come from the same breast slide. Their appearance illustrates the input at this scale. The images carry no attention weights.

The five cohorts played different roles. We developed the cost analysis in breast cancer and reviewed colorectal results retrospectively. In lung, gastric and head and neck cancer, we locked predictions in version control before examining the evaluation results. Each institution contributed to training or evaluation exclusively. These three cohorts supplied seven candidate markers and three controls with known histological features.

## HPV at held-out sites and the effect of institution

Head and neck HPV reached an AUROC of 0.959 (95% CI 0.921–0.986). AUROC measures how often a positive patient ranks above a negative one. We required at least 25 positive patients in the evaluation set. We also trained controls on shuffled labels and required the observed AUROC to exceed their mean by more than two standard deviations. HPV cleared both criteria with 26 positives. Gastric MSI-high reached an AUROC of 0.860 but had only 24 positives. It and the other five candidates remained undecided.

![Head and neck HPV had 26 positive patients at held-out sites. Gastric MSI-high had 24 and the five remaining candidates had 7 to 17, below the minimum of 25.](/assets/images/posts/giw-pathology-poster/held-out-candidates-en.png)

**Figure 2. Positive patients by candidate marker.** The dashed line marks the study’s eligibility threshold. Gastric MSI-high fell one patient short. We kept the original threshold.

Holding institutions apart did not remove every source of confounding. Lung histology, a control, reached an AUROC of 0.939. Each contributing institution supplied either adenocarcinoma or squamous cell carcinoma exclusively. Site and label coincided (Cramér’s V = 1), so the audit could not separate a histology signal from a site signature. We formalized the exclusion rule after that audit. HPV also showed some association with site (V = 0.397). A baseline using only average slide color reached an AUROC of 0.922. The HPV scores separated the groups. The analysis leaves open how much of that separation came from tissue morphology and how much came from differences between sites.

## Substitution cost in the external breast cohort

In CPTAC-BRCA we assigned reference groups in two ways. Under **receptor routing**, HER2 positivity took precedence and placed a slide in the anti-HER2 group. Among the remainder, ER positivity placed it in the endocrine group and ER negativity in chemotherapy. We applied the same order to the image scores, calling each marker positive above 0.5. Under **PAM50 routing**, the expression-defined HER2-enriched subtype mapped to anti-HER2, luminal A/B to endocrine, and basal to chemotherapy. For image-based routing we used the subtype with the highest predicted probability.

Of 35 reference anti-HER2 slides under receptor routing, the image model assigned 33 to endocrine and two to chemotherapy. The misassignment rate was 35/35, or 100%. To measure how far those slides moved, we used GDSC2 drug-response data from 51 breast cancer cell lines. We ranked 170 drugs by sensitivity for each treatment group and compared the rankings using 1 − Kendall’s τ. Similar rankings gave a short distance. From anti-HER2, the distance to endocrine was 0.395 and the distance to chemotherapy was 0.765. A slide that retained its group contributed zero.

![Among 35 reference anti-HER2 slides, 33 went to endocrine at distance 0.395 and two to chemotherapy at distance 0.765, giving a mean cost of 0.416.](/assets/images/posts/giw-pathology-poster/cost-example-en.png)

**Figure 3. A worked example of substitution cost.** We multiplied each distance by the number of slides sent there, summed the products and divided by the size of the reference group. Cost here measures disagreement weighted by cell-line drug sensitivity. We did not measure patient harm or treatment benefit.

![Mean anti-HER2 substitution costs are 0.416 under receptor routing and 0.718 under PAM50. The order of the endocrine and chemotherapy costs reverses between rules.](/assets/images/posts/giw-pathology-poster/routing-cost-en.png)

**Figure 4. Cost by reference group in CPTAC-BRCA.** Receptor routing used 294 slides from 95 patients and PAM50 used 382 slides from 115 patients. Points show means across slides and lines give 95% intervals from resampling patients. For PAM50, we excluded reference Normal-like slides. A Normal-like prediction had no assigned arm and incurred the largest distance, 0.765.

Every reference anti-HER2 slide changed groups under both rules (35/35 for receptors and 39/39 for PAM50). Mean cost was higher for anti-HER2 than for endocrine under both. The other comparison reversed. Chemotherapy cost more than endocrine under receptor routing (0.510 versus 0.035), whereas endocrine cost more under PAM50 (0.378 versus 0.105). The rules define the groups differently and cover different sets of slides. Good agreement for one group under one rule gives little basis for omitting a molecular assay.

## After the poster: one assignment per patient

The poster counted slides. After GIW we grouped the same 294 receptor-evaluable slides by patient, averaged ER and HER2 scores separately, and applied the rule once to each of the 95 patients. The 35 reference anti-HER2 slides came from 13 patients. All 13 went to endocrine on their mean scores, even though two individual slides had gone to chemotherapy.

Among the reference endocrine patients, 60 of 63 retained their assignment. In chemotherapy, 4 of 19 did. Switching from mean to median scores raised the latter count to six, while all 13 reference anti-HER2 patients still went to endocrine. This exploratory reanalysis reused the same cohort. We had no observations of prescriptions or treatment response.

<details><summary>View all assignments for the 95 patients</summary><img src="/assets/images/posts/giw-pathology-poster/routing-en.png" alt="Image scores retained the reference assignment for 60 of 63 endocrine patients, none of 13 anti-HER2 patients, and 4 of 19 chemotherapy patients."></details>

## Poster, long abstract and code

The long abstract we submitted and the analysis code are public. Click the poster below or open the PDF to read it at full size.

[![The original GIW 2026 poster P-082: background and the cost-of-substitution definition at the top, a schematic of how a prediction error becomes a treatment-routing error in the middle, and the results table and breast routing-cost figure below.](/assets/images/posts/giw-pathology-poster/poster-p082.jpg)](/assets/decks/giw-pathology-poster/giw2026-p082-poster.pdf)

[Open the poster PDF](/assets/decks/giw-pathology-poster/giw2026-p082-poster.pdf) · [Long abstract (Zenodo)](https://doi.org/10.5281/zenodo.24068874) · [Analysis code (GitHub)](https://github.com/Geongyu/predictability-substitutability)

## Conversations at neighboring posters

At P-083, the carcinosarcoma team described how little separation they saw in gene expression when they grouped patients by response to immunotherapy. They then examined which genes varied together across tumors. I appreciated hearing how they chose the next comparison when the initial grouping told them little.

At the GINGER poster, P-280, the researchers used reference single-cell data to estimate expression for genes missing from a spatial assay. We discussed how the choice of reference cells might influence those estimates. Their study used other cells to fill a gap in a measurement. Ours used a tissue image to estimate a molecular result. After those two conversations, I want to look first at the patients in our own data for whom the two measurements point to different decisions.

## Thanks and next post

Thanks to Geongyu Lee and to my co-authors Sejin Park, Jaemyun Lyu, Jeong-Han Seo and Yong Gi Ji. This research was supported by the Open Source AI·SW Developer and Community Support Program funded by the Ministry of Science and ICT, Republic of Korea, and conducted as an independent Pseudo Lab project. Thanks also to everyone who stopped by the poster with questions and stories.

In the next post, I write about the [research-agent talks at GIW and what happened when I tried the tools](/en/2026/12/07/giw-research-agents/).
