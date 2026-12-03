---
layout: single
title: "Synthetic brain MRI and hypertension: same-visit detection and 8-year risk at the Healthcare AI Challenge 2026"
date: 2026-12-04 00:00:00 +0900
lang: en
ref: healthcare-ai-challenge-2026
categories: [Bioinformatics, Research & Community]
tags: ["Healthcare AI Challenge 2026", "Healthcare AI", "Synthetic Data", "Brain MRI", "Hypertension Risk Prediction", "GIW 2026"]
permalink: /en/2026/12/04/healthcare-ai-challenge-2026/
excerpt: "Adding synthetic brain MRI raised AUC for existing hypertension from 0.761 to 0.803. In 616 people initially free of hypertension, the gain in 8-year prediction fell short of the prespecified threshold."
faq:
  - q: "Did you test brain regions associated with hypertension?"
    a: "After the final, I tested the hippocampus, amygdala, thalamus, frontal lobe and parietal lobe. The refitted 95% interval for the AUC difference ran from -0.026 to +0.016, leaving a gain of +0.01 unresolved."
header:
  og_image: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
  teaser: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
---

{% include lang-switch.html %}

In 10,000 synthetic records, adding regional brain volumes to clinical data raised the AUC for identifying existing hypertension from 0.761 to 0.803. In a separate cohort of 616 people initially free of hypertension, adding MRI fell short of the gain I had set as meaningful for predicting new cases within eight years.

A glance out the window tells you whether it is raining. Deciding whether to pack an umbrella for tomorrow means making a forecast from what you know today. The challenge organizers had used disease status at the visit when generating the MRI volumes. That made me wonder what a model was picking up. Could it also find clues to future hypertension in a scan taken before the condition developed?

At the KNIH-KSBi Joint Healthcare AI Challenge final on November 17, a judge asked how I had chosen the brain regions in my model. My project, MoDelta, audits synthetic data before researchers use them for a particular task. For this analysis, I had used volumes from across the brain. Would regions associated with hypertension tell a different story? I entered the competition on my own as Team Modarit and received a bronze award on November 20. That question gave me an analysis to do after the event.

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

AUC measures how often a model ranks a randomly chosen case above a randomly chosen non-case. A value of 0.8 corresponds to the correct order in about eight of ten pairs. Counting correct individual diagnoses would also require a decision threshold.

I removed blood pressure and other variables used to define the outcome from the clinical inputs. Across five repeats of five-fold cross-validation, clinical variables alone gave an AUC of 0.761. Adding regional MRI volumes raised it to 0.803. In an exploratory extension after I had fixed the main analysis plan, adding genetic data brought it to 0.819. A second question from the judges concerned that last increment. It measured how much genetics contributed to identifying **current** hypertension.

## Eight-year risk of developing hypertension

In participants without hypertension at baseline, I evaluated whether baseline measurements could rank the risk of developing the condition within eight years, accounting for differences in follow-up. The clinical model had an eight-year AUC of 0.744. With MRI it was 0.725.

Before the analysis, I had set an AUC increase of 0.01 as the smallest gain that would matter for this comparison. The 95% interval for the incremental value of MRI, accounting for model refitting, ran from -0.039 to +0.003. Its upper end fell short of my threshold. The interval also included zero, so the lower point estimate does not establish that adding MRI hurt prediction.

![Current hypertension AUC with clinical data, MRI and genetics was 0.761, 0.803 and 0.819 as inputs were added. For eight-year incidence, the refitted 95% interval for adding MRI was -0.039 to +0.003, below the prespecified gain of +0.01.](/assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png)

In panel A, points farther to the right indicate better discrimination at the visit. In panel B, the orange dashed line marks the gain I had set as meaningful. The first two rows give two intervals for the same comparison. The first resamples the evaluation observations while keeping the fitted predictions fixed. The second also refits the model. I used the second interval for the conclusion because it captures variation that matters if another sample is used to train the model.

## The judge’s question about hypertension-related brain regions

### Did you test brain regions associated with hypertension?

For the cross-sectional model, I combined left and right measurements into 45 regional volumes. In the primary eight-year comparison, I adjusted the volumes and grouped them into seven anatomical regions. The judge had raised a plausible concern about averaging across regions with different relationships to hypertension.

Schaare and colleagues reported an association between blood pressure and regional gray matter volume in young adults. [Study of blood pressure and gray matter volume](https://doi.org/10.1212/WNL.0000000000006947)

After the final, I tested the hippocampus, amygdala, thalamus, frontal lobe and parietal lobe. The refitted 95% interval for the AUC difference ran from -0.026 to +0.016, leaving a gain of +0.01 unresolved. The clinical model with these volumes had an AUC of 0.739 in the same 616 participants. When I used the hippocampus alone, the upper end was +0.007. I had seen the main results before selecting the regions, so both checks are exploratory.

If I were handing these data to another researcher, I would tell them which question produced the score. Synthetic MRI volumes added information about hypertension at the visit. For future onset, the timing of the scan, who was disease-free at that point, and how long outcomes were observed all mattered. Assessing the value of MRI in actual patients would require a suitable longitudinal patient cohort.

## Questions from two other award-winning teams

YBS, the grand prize team, combined clinical data, MRI and genetics to identify hypertension at the visit. For 10-year incidence, they evaluated a clinical risk score separately. The gold award team, Cell to Brain (CTB), asked who might benefit from an additional test. They simulated whether changing a management decision on the strength of the result could yield enough benefit to cover the cost of testing.

<figure>
  <img src="/assets/images/posts/healthcare-ai-challenge-2026/modarit-bronze.jpg" alt="Bronze award certificate beside the MODARIT team nameplate." loading="lazy">
  <figcaption>The bronze award and my team nameplate at the November 20 ceremony.</figcaption>
</figure>

## Testing the same question in a real cohort

I would like to follow people who were free of hypertension when they had their first MRI. My first question for the organizers is whether researchers can access a cohort that links those scans to subsequent hypertension diagnoses. If the data and follow-up are available, I plan to specify the brain regions and minimum gain in advance, then compare eight-year predictions from clinical data alone with predictions that also use MRI.

My thanks to the judges, the Korea National Institute of Health and the Korean Society for Bioinformatics. In my next post I’ll return to GIW, where I gave our PseudoLab AutoBioX talk on single-cell modeling and contributed to our joint poster on pathology images.
