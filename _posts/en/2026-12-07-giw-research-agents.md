---
layout: single
title: "Trying Paper2Agent and Virtual Lab after GIW 2026"
date: 2026-12-07 00:00:00 +0900
lang: en
ref: giw-research-agents
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Paper2Agent", "Virtual Lab", "AI for Science"]
permalink: /en/2026/12/07/giw-research-agents/
excerpt: "After GIW 2026 I tried Paper2Agent and Virtual Lab on our single-cell study. Given six questions in Korean, GPT-4o-mini with independent review chose the expected action all six times, but only four answers also got the reasoning right."
header:
  teaser: /assets/images/posts/giw-research-agents/questions-en.png
  og_image: /assets/images/posts/giw-research-agents/questions-en.png
---

{% include lang-switch.html %}

In our single-cell study, two models ranked genes by transcription rate with a correlation of 0.882. After GIW 2026, I asked a research agent which model came closer to the actual start of transcription in minutes. In one configuration it returned 0.882. The calculation was right. Answering the question would take an independent measurement of time. I wanted to see where that distinction got lost between reading a paper, calling an analysis tool and explaining the result. The study itself is in my [post on the single-cell RNA velocity talk](/en/2026/12/05/giw-2026-rna-velocity/).

## What the GIW talks showed

Google DeepMind’s Pushmeet Kohli described Co-Scientist agents proposing, critiquing and ranking competing hypotheses. If I had the budget for one experiment, I would want to know which criticism changed a hypothesis, as well as where it ended up in the ranking. That change might suggest a measurement that would distinguish it from the next candidate. [Co-Scientist paper](https://www.nature.com/articles/s41586-026-10644-y)

Stanford’s James Zou showed a human and Paper2Agent running a Scanpy analysis on the same input. The audience could compare the highly variable genes they selected and the UMAP plots they produced. He also introduced Virtual Lab, where a researcher sets the question and constraints for a meeting of agents with different roles. Back home I used the Paper2Agent tools to examine our analysis files and a Virtual Lab meeting to ask how we might check an interpretation. [Paper2Agent paper](https://www.nature.com/articles/s41586-026-11044-y) / [Virtual Lab code](https://github.com/zou-group/virtual-lab)

## Reading a two-column paper and rerunning its calculation

I started with our two-page August GIW abstract and a gene-level results table from each model. The Paper2Agent conversion tools extracted the figures and tables, but the conclusion of the two-column PDF landed among the references. I restored the reading order against the PDF. The abstract also predated the final talk, so I went back to the final results tables for the calculations. [Paper2Agent version used](https://github.com/jmiao24/Paper2Agent/tree/8c2d059165ef8cdcb70dbea76655b9c2b55b38e6)

I wrote a small tool to calculate rank correlations from those tables and called it with the verifier in the Paper2Agent repository. On 538 shared genes it returned 0.882 for transcription rate. The timing comparison gave 0.364 for the interval from model time zero to the first switch and 0.163 for the interval between the first and second switches. An unspecified lag required clarification. At this point I was still the one choosing the metric. [Analysis code and result tables](https://github.com/biospin/velocity-reliability-map)

## Six questions for the model choosing the tool

I prepared six questions in Korean for GPT-4o-mini (`gpt-4o-mini-2024-07-18`). For each I recorded the expected action and what a correct explanation or calculation would require. The model could run a calculation, ask for clarification or withhold judgment. I compared a single answer using basic tool descriptions, a single answer with definitions, and two review setups. In one review setup the second reviewer saw the first proposal. In the other it formed its own answer before the two proposals were combined.

![Outcomes on six questions. Independent review selected the expected action on all six, but answered four correctly when the calculation or explanation was also assessed.](/assets/images/posts/giw-research-agents/questions-en.png)

Independent review chose the expected action six times. Four answers also gave the right calculation or explanation, the same count as a single answer with definitions. On the question about elapsed minutes, both review setups withheld judgment, then confused two definitions of lag with two different methods. The reason to withhold judgment was much simpler: we had no independently observed start times. I tried each condition once with one model. I would want new questions before making a broader comparison of review strategies.

## Turning a Virtual Lab suggestion into an analysis

I ran one Virtual Lab meeting with the same GPT-4o-mini model. I shared the general problem but withheld the abstract, the tables and the numerical results. Agents assigned statistical and reviewer roles suggested matching the conditions of the control data to the original study. The meeting did not say what to hold fixed or which result would reject the hypothesis, so I designed the comparison myself: hold the cells, genes and one model’s estimates fixed, then vary only the other model’s definition of lag. Writing down which choices I made after the meeting left a clear record of what another researcher would need to repeat the comparison.

## What the other sessions added

Jian Ma looked at colorectal tumors using a cell’s own expression, its neighbors and the surrounding tissue region. Jihwan Park used long reads to distinguish RNA isoforms across cell types. Sang-Yun Lee discussed drug responses in patient-derived organoids alongside genetic test results. Those talks gave me a useful first line for my next analysis request: say exactly what was measured, whether it was a cell’s location, an RNA isoform or a response after drug exposure.

## The GIW 2026 series

I wrote up GIW 2026 in four posts: [the Healthcare AI Challenge bronze](/en/2026/12/04/healthcare-ai-challenge-2026/), [the single-cell RNA velocity talk](/en/2026/12/05/giw-2026-rna-velocity/), [the pathology poster](/en/2026/12/06/giw-pathology-poster/) and this one.
