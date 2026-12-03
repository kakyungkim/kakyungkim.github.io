---
layout: single
title: "Synthetic brain MRI and hypertension: same-visit detection and 8-year risk at the Healthcare AI Challenge 2026"
date: 2026-12-04 00:00:00 +0900
lang: en
ref: healthcare-ai-challenge-2026
categories: [Bioinformatics, Research & Community]
tags: ["Healthcare AI Challenge 2026", "Healthcare AI", "Synthetic Data", "Brain MRI", "Hypertension Risk Prediction", "GIW 2026"]
permalink: /en/2026/12/04/healthcare-ai-challenge-2026/
excerpt: "Synthetic brain MRI improved same-visit hypertension detection but fell short of the prespecified gain for eight-year risk. MoDelta turns that distinction into a use-by-use audit for organizations releasing synthetic data."
faq:
  - q: "Did you test brain regions associated with hypertension?"
    a: "After the final, I tested the hippocampus, amygdala, thalamus, frontal lobe and parietal lobe. The refitted 95% interval for the AUC difference ran from -0.026 to +0.016, leaving a gain of +0.01 unresolved."
header:
  og_image: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
  teaser: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
---

{% include lang-switch.html %}

You have two brain scans from the same person. At the first visit, they were free of hypertension. A second scan was taken years later, at visit five. If your task were to identify who had hypertension at visit five, which scan would you choose?

In an exploratory analysis for the final, I compared the two scans in 455 people in the challenge’s synthetic data. I used AUC to measure how often the model ranked someone with hypertension above someone without it. The first scan gave an AUC of 0.5455 and the fifth-visit scan an AUC of 0.6336. The later scan ranked people better in this sample, although the difference was uncertain once I accounted for refitting the model. Think of checking the rain through a window. Deciding whether to pack an umbrella for tomorrow takes a forecast based on what you know today.

I built MoDelta with the organization releasing the synthetic data in mind. If you were handing these scans to a research team, which uses in hypertension research could you actually support?

At the final, I asked those two questions separately. In 10,000 synthetic records, adding regional brain volumes to clinical data raised the AUC for identifying existing hypertension from 0.761 to 0.803. In a separate cohort of 616 people initially free of hypertension, adding MRI fell short of my prespecified gain for predicting new cases within eight years.

At the KNIH-KSBi Joint Healthcare AI Challenge final on November 17, a judge asked how I had chosen the brain regions in my model. For this analysis, I had used volumes from across the brain. Would regions associated with hypertension tell a different story? I entered the competition on my own as Team Modarit and received a bronze award on November 20. That question gave me an analysis to do after the event.

<figure>
  <img src="/assets/images/posts/healthcare-ai-challenge-2026/giw-venue.jpg" alt="GIW 2026 program board at Yonsei University showing the November 17 Healthcare AI Challenge session." loading="lazy">
  <figcaption>The GIW program at Yonsei University on November 17, the day of the challenge final.</figcaption>
</figure>

## How current disease status enters synthetic brain MRI

The organizers provided synthetic clinical records, regional brain volumes and genetic variants. The MRI inputs I analyzed were tables of volumes. The generation procedure took account of age, sex and disease status at the time of measurement. A model that recognizes existing hypertension in those volumes might therefore be picking up information used to generate them. To ask who would *develop* hypertension, I needed a scan taken while the person was still free of the condition. [Challenge overview](https://giw2026.github.io/challenge/) · [Organizers’ data FAQ](https://giw2026.github.io/challenge/faq/)

| Question | People in the analysis | What I compared |
|---|---|---|
| Who had hypertension at the visit? | 10,000 synthetic participants with one visit, including 3,183 with hypertension | Clinical variables alone, then the addition of MRI, then genetic data |
| Who developed hypertension within eight years? | 616 participants without hypertension at baseline. By year eight, 128 had developed hypertension, 441 were hypertension-free and 47 had left follow-up before their status at that point could be established. | Baseline clinical variables alone and with baseline MRI |

The cohorts had no participants in common. The follow-up cohort had no genetic data, so the longitudinal analysis could estimate the added value of MRI but could not answer the corresponding question about genetics.

## MRI and genetics in same-visit hypertension detection

AUC measures how often a model ranks a randomly chosen case above a randomly chosen non-case. Random rankings average 0.5. A value of 0.8 corresponds to the correct order in about eight of ten pairs. Counting correct individual diagnoses would also require a decision threshold.

I removed blood pressure and other variables used to define the outcome from the clinical inputs. Across five repeats of five-fold cross-validation, clinical variables alone gave an AUC of 0.761. Adding regional MRI volumes raised it to 0.803. In an exploratory extension after I had fixed the main analysis plan, adding genetic data brought it to 0.819. A second question from the judges concerned that last increment. It measured how much genetics contributed to identifying **current** hypertension.

## Eight-year risk of developing hypertension

In participants without hypertension at baseline, I evaluated whether baseline measurements could rank the risk of developing the condition within eight years, accounting for differences in follow-up. The clinical model had an eight-year AUC of 0.744. With MRI it was 0.725.

On October 3, I froze the analysis plan after checking event counts and the pattern of follow-up, before examining any predictor–outcome associations. The primary question was eight-year incidence among people without hypertension at baseline. I specified a comparison of clinical data alone against clinical data plus MRI in the same people, with an AUC gain of 0.01 as the minimum that would matter for this study. That commitment kept me from choosing the best-looking comparison after the fact to justify a broader use of the data.

The 95% interval for the added value of MRI, accounting for refitting the model, ran from -0.039 to +0.003. Even its upper end fell short of the prespecified gain. The interval included zero, so the lower point estimate does not establish that MRI hurt prediction.

![Current hypertension AUC with clinical data, MRI and genetics was 0.761, 0.803 and 0.819 as inputs were added. For eight-year incidence, the refitted 95% interval for adding MRI was -0.039 to +0.003, below the prespecified gain of +0.01.](/assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png)

In panel A, points farther to the right indicate better discrimination at the visit. In panel B, the orange dashed line marks the gain I had set as meaningful. The first two rows give two intervals for the same comparison. The first resamples the evaluation observations while keeping the fitted predictions fixed. The second also refits the model. I used the second interval for the conclusion because it captures variation that matters if another sample is used to train the model.

## Could the sample have missed a weak signal?

I put a signal of known strength into the imaging data and counted how often the same analysis found it. After 25 repeats at each signal strength, I estimated that the imaging-only AUC needed to detect the signal about eight times out of ten was 0.666. The study could still have missed a weaker signal.

## Comparing the results in the MoDelta app

Open the Results dashboard. On the left are the models for identifying hypertension at the visit. On the right are the models for predicting new cases within eight years. Compare the clinical-only row with the clinical-plus-MRI row in each panel. Farther down, the detection-limit graph shows how often the analysis picked up signals of different strengths. On the Risk calculator tab, you can change hypothetical measurements to see how the model fitted to the synthetic cohort responds. It has not been validated for clinical use.

![MoDelta results dashboard comparing model AUCs and their intervals for hypertension at the visit (left) and incident hypertension over eight years (right).](/assets/images/posts/healthcare-ai-challenge-2026/modelta-dashboard-en.png)

[Open the MoDelta results dashboard](/modelta/?lang=en#dashboard)

## The judge’s question about hypertension-related brain regions

### Did you test brain regions associated with hypertension?

For the cross-sectional model, I combined left and right measurements into 45 regional volumes. In the primary eight-year comparison, I adjusted the volumes and grouped them into seven anatomical regions. The judge had raised a plausible concern about averaging across regions with different relationships to hypertension.

Schaare and colleagues reported an association between blood pressure and regional gray matter volume in young adults. [Study of blood pressure and gray matter volume](https://doi.org/10.1212/WNL.0000000000006947)

After the final, I tested the hippocampus, amygdala, thalamus, frontal lobe and parietal lobe. The refitted 95% interval for the AUC difference ran from -0.026 to +0.016, leaving a gain of +0.01 unresolved. When I used the hippocampus alone, the upper end was +0.007. I had seen the main results before selecting the regions, so both checks are exploratory. In the same 616 people, narrowing the MRI inputs from seven anatomical groups to five regions moved AUC from 0.725 to 0.739. Clinical data alone reached 0.744. Broader grouping may have diluted a signal, but this comparison does not establish that it explains the primary result.

## A release note for organizations sharing synthetic health data

For the next release, I would propose piloting a one-page table of intended research uses and the evidence for each. MoDelta asks three questions in order. Can the input and outcome be observed in the same people at the times the study requires? Was the outcome already used to generate the synthetic inputs? Given the sample and the number of events, how large a signal could the analysis reasonably detect?

For **same-visit hypertension detection**, the MRI entry can report how well the volumes retained disease information used in generation. For **eight-year incidence**, it can report that the gain over clinical data fell short of the prespecified minimum in this sample, while weaker signals may have gone undetected. Genetics calls for a different entry. The follow-up participants had no genetic measurements, so this release cannot tell us what genetics adds to eight-year prediction.

![MoDelta release audit with evidence for six proposed uses of clinical, imaging and genetic data, including the minimum gain not demonstrated for imaging in prognostic research.](/assets/images/posts/healthcare-ai-challenge-2026/release-audit-en.png)

A data provider could include these entries in its release notes. A researcher could look up the row that matches a proposed study before requesting the data. In the MoDelta results dashboard, open “Audit before data release” and select the prognostic use of imaging to see the evidence behind that entry. The sequence of checks can travel to another release. The minimum useful gain and required event count should be set for its intended use.

## Questions from two other award-winning teams

YBS, the grand prize team, combined clinical data, MRI and genetics to identify hypertension at the visit. They separately used a clinical risk score to study who developed hypertension during follow-up. The gold award team, Cell to Brain (CTB), asked who might benefit from an additional test. They simulated whether changing a management decision on the strength of the result could yield enough benefit to cover the cost of testing.

What I took from YBS was the importance of telling the audience exactly which data went into each forecast, especially when the time horizon changes. CTB started with the decision a test might change. Looking back, I would open my own talk by asking what I would tell a researcher choosing data for an eight-year hypertension study.

One part of MoDelta I would keep is deciding in advance how much of a gain would justify adding MRI. With that threshold and the signal-injection experiment, I could explain both the size of gain our results placed out of reach and the weaker signals a sample like ours could miss.

<figure>
  <img src="/assets/images/posts/healthcare-ai-challenge-2026/modarit-bronze.jpg" alt="Bronze award certificate beside the MODARIT team nameplate." loading="lazy">
  <figcaption>The bronze award and my team nameplate at the November 20 ceremony.</figcaption>
</figure>

## Testing the same question in a real cohort

I would like to follow people who were free of hypertension when they had their first MRI. My first question for the organizers is whether researchers can access a cohort that links those scans to subsequent hypertension diagnoses. If the data and follow-up are available, I plan to specify the brain regions and minimum gain in advance, then compare eight-year predictions from clinical data alone with predictions that also use MRI. In the paper, I plan to document when the primary analysis was fixed, which questions came later and how each release recommendation follows from the evidence. Matched analyses in synthetic and real cohorts could show which relationships carry over and where the release notes need revision.

My thanks to the judges, the Korea National Institute of Health and the Korean Society for Bioinformatics. In my next post I’ll return to GIW, where I gave our PseudoLab AutoBioX talk on single-cell modeling and contributed to our joint poster on pathology images.
