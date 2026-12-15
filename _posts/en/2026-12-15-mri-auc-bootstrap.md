---
layout: single
title: "How refitting changes the interpretation of an AUC difference in synthetic brain MRI data"
date: 2026-12-15 14:00:00 +0900
lang: en
ref: mri-auc-bootstrap
categories: [Research & Community]
tags: [Healthcare AI Challenge, MRI, Synthetic Data, Bootstrap, AUC]
permalink: /en/2026/12/15/mri-auc-bootstrap/
excerpt: "A follow-up to Healthcare AI Challenge 2026 comparing fixed-prediction and refit bootstrap intervals in a synthetic cohort of 616 people."
header:
  teaser: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
  og_image: /assets/images/posts/healthcare-ai-challenge-2026/hypertension-mri-en.png
---

{% include lang-switch.html %}

In my [Healthcare AI Challenge 2026 bronze award recap](/en/2026/12/04/healthcare-ai-challenge-2026/), I mentioned a question from the judges. Would the results change if I focused on brain regions previously associated with hypertension?

After the finals, I added hippocampal, amygdalar, thalamic, frontal and parietal volumes to the clinical model for eight-year hypertension prediction in 616 synthetic records. Selecting five brain regions raised the AUC by 0.0141 compared with our original MRI model. Compared with clinical information alone, the AUC was 0.0048 lower. The reference model explains the difference, and refitting helps quantify the uncertainty.

## Which comparison favors the five regions?

The original MRI model used seven anatomical group averages. Averaging could dilute a signal confined to part of a group. I selected five regions based on [Schaare and colleagues’ study of blood pressure and gray matter volume](https://pubmed.ncbi.nlm.nih.gov/30674602/). The association they reported raised a separate question for this analysis. Would regional volumes also help predict new hypertension over eight years?

I kept the same nine clinical predictors, including age, sex, body mass index and baseline systolic and diastolic blood pressure. The two comparisons below separate the judges’ question about feature selection from the original question about the added value of MRI.

| MRI inputs added to clinical predictors | 8-year AUC | AUC difference |
|---|---:|---:|
| None | 0.7441 | Reference |
| Seven group averages | 0.7252 | -0.0189 |
| Five regions | 0.7393 | -0.0048 |
| Hippocampus | 0.7406 | -0.0035 |

**Replacing the seven averages with five individual volumes** raised the AUC from 0.7252 to 0.7393, a gain of 0.0141. The 95% refit interval for this contrast ran from -0.0085 to +0.0306 and included zero. The observed ranking of the two MRI models may therefore change across samples.

**Adding the five volumes to clinical information** lowered the AUC from 0.7441 to 0.7393, a difference of -0.0048. The prespecified +0.01 margin applies to comparisons against clinical information alone. Applying it to the +0.0141 difference between the two MRI models would overstate the value of adding imaging.

The seven-group comparison was the original primary analysis. I selected the five regions and the hippocampus-only comparison after the finals but before running those analyses. I treated both as exploratory and made no adjustment for multiple comparisons.

## Holding predictions fixed and refitting models

The synthetic follow-up cohort included 616 people without hypertension at baseline. Within eight years, 128 developed hypertension and 441 remained event-free through year eight. Follow-up ended earlier for 47 people. I used a time-dependent AUC to account for censoring. [Heagerty and colleagues](https://doi.org/10.1111/j.0006-341X.2000.00337.x) discuss ROC curves for censored survival data.

The eight-year AUC measures how often a person who developed hypertension by year eight ranks above someone who remained event-free. I used inverse probability of censoring weights to account for differences in the probability of remaining under observation.

I used paired bootstrap resampling with replacement to assess how much the AUC difference varied across samples. In both procedures, I resampled people separately within groups defined by whether an event was observed during follow-up. Both models were evaluated on the same individuals in each replicate. I also re-estimated the weights for censoring in every replicate, **even when the predictions were fixed**.

- **Fixed predictions**. I resampled each person’s out-of-fold predictions and observed follow-up together. Each resample used the same fitted predictions.
- **Refitting**. For every resample I repeated preprocessing, volume adjustment, penalty selection, model fitting and estimation of censoring weights. This captured variation due to changes in the training sample.

Suppose one person appears three times in a bootstrap sample. With fixed predictions, their stored score enters the evaluation three times. When refitting, I assigned all three copies to the same cross-validation fold so that the same person could not appear in both training and evaluation within a split.

For the five-region analysis, I used 2,000 fixed-prediction replicates and 200 refit replicates. Each refit used five repetitions of five-fold cross-validation. The replicate counts differ, and the endpoints estimated from 200 refits in particular are subject to simulation error.

## Reading both intervals against +0.01

All intervals below describe AUC differences relative to the clinical model. Zero denotes equal discrimination. A gain of +0.01 was the project’s prespecified minimum.

| MRI inputs added to the clinical model | Fixed predictions | Refit |
|---|---:|---:|
| Seven anatomical group averages | −0.0338 to −0.0058 | −0.0394 to +0.0032 |
| Five regions selected from the literature | −0.0194 to +0.0091 | −0.0257 to +0.0155 |
| Hippocampus alone | −0.0096 to +0.0024 | −0.0099 to +0.0067 |

For the original seven-group model, the fixed-prediction interval lay below zero. A subsequent sensitivity analysis with 1,000 refits extended the upper bound to +0.0032. The interval fell short of the specified gain of +0.01 and included zero. I could not conclude that adding MRI worsened discrimination.

In the **exploratory five-region analysis** after the finals, the upper bound rose from +0.0091 to +0.0155 with refitting. I used the refit interval as planned for this analysis. It crossed +0.01, so the result was inconclusive for that margin. The hippocampus-only comparison was secondary.

## Why the five-region result remained inconclusive despite 150 negative differences

I grouped the 200 refit differences between the five-region model and the clinical model by their position relative to zero and +0.01.

**150 differences were negative**, 37 were at least zero but below +0.01, and **13 reached or exceeded +0.01**. Most resamples showed no gain, but the upper tail extended past the margin. The 95% interval uses the 2.5th and 97.5th percentiles of the refit differences.

Those 13 replicates describe resampling from one synthetic cohort. They do not imply a 6.5% probability of improved performance in real patients. In a MoDelta release note for eight-year prediction, I would report the two findings separately. The primary interval fell below the prespecified margin. The exploratory five-region interval was too wide to settle whether the gain reached that margin.

## Explore the gain threshold

<iframe src="/assets/mri-auc/intervals-en.html" title="How refitting changes the interpretation of an AUC difference in synthetic brain MRI data" width="100%" height="790" style="border:0"></iframe>

[Open the chart](/assets/mri-auc/intervals-en.html)

At +0.005 both five-region intervals cross the margin. At +0.02 both upper bounds fall below it. The slider changes only the comparison rule. The original +0.01 margin was specific to this project.

## What I would report alongside the AUC

I now record the resampling unit, which steps were repeated and which interval determined the conclusion. I also distinguish analyses added after the finals from the primary analysis. The [TRIPOD+AI reporting guideline](https://www.bmj.com/content/385/bmj-2023-078378) is a useful reference for reporting prediction model development and evaluation.

These comparisons describe a synthetic cohort. They do not establish clinical utility or indicate who should undergo MRI.
