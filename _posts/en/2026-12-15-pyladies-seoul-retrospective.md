---
layout: single
title: "Research reproducibility and AI review at the PyLadies Seoul retrospective"
date: 2026-12-15 10:00:00 +0900
lang: en
ref: pyladies-seoul-retrospective
categories: [AI & Tooling, Research & Community]
tags: [PyLadies, Python, PyCon Korea, IPython, AI Agents, Reproducibility]
permalink: /en/2026/12/15/pyladies-seoul-retrospective/
excerpt: "At the PyLadies Seoul year-end gathering, I revisited my 2014 PyCon Korea talk on reproducible research and shared how my team now checks AI reviews."
header:
  teaser: /assets/images/posts/pyladies-seoul-retrospective/turing.jpg
  og_image: /assets/images/posts/pyladies-seoul-retrospective/turing.jpg
---

{% include lang-switch.html %}

On December 5, I presented the research agents my colleagues and I built this year and the results of our evaluations at the [PyLadies Seoul year-end gathering](https://www.meetup.com/ko-kr/seoul-pyladies-meetup/events/317550305/) in Seongsu.

[View the full presentation (PDF, 18 slides in Korean)](/assets/decks/pyladies-seoul-2026.pdf){: .btn .btn--primary }

![The entrance to Turing’s Apple in Seongsu.](/assets/images/posts/pyladies-seoul-retrospective/turing.jpg){: width="520" }
*The entrance to Turing’s Apple in Seongsu.*

## Replaying an analysis in IPython

At the [first PyCon Korea in 2014](https://speakerdeck.com/irobii/ka-kyung-kim), I showed how I kept bioinformatics code and output together in IPython notebooks so that colleagues could reproduce my analyses. The [recording](https://www.youtube.com/watch?v=TuibN8apHRs&t=360s) is still available.

[Joeun Park’s marimo demo at PyLadies Asia](/en/2026/12/14/pyladies-asia/) gave me another use for a shared notebook. In 2014, I wanted colleagues to be able to reproduce my results. Today I’d also like them to change an analysis setting themselves so we can see together which choices affect the outcome.

![A slide from my retrospective showing my 2014 PyCon Korea talk.](/assets/images/posts/pyladies-seoul-retrospective/retro2.jpg)
*A slide from my retrospective showing my 2014 PyCon Korea talk.*

For several years PyCon coincided with my holidays. I returned last year at Dongguk University. At PyTorch Day Korea this year, I also caught up with people I knew from Python Korea.

## Checking a sentence against the paper it cites

In January I presented a reporting tool that paired variants from cancer genetic tests with relevant papers. As I developed VeriVar, I started checking the citation for each sentence. A paper about the same gene may describe a different variant and offer little support for the claim at hand.

At the NVIDIA hackathon, my teammates and I built FlyGate to review drug safety memos. A source might say that a symptom occurred after someone took a drug. A summary that attributes the symptom to the drug goes further than the evidence allows. Checking the numbers alone would miss that change.

## Revisiting the unit of analysis

This year, my colleagues at PseudoLab and I built AI agents for research. That added another step to our checks. Even when the code reproduced a number, an AI reviewer could interpret it differently on the next run.

![Two AutoBioX studies we presented at PseudoCon in July.](/assets/images/posts/pyladies-seoul-retrospective/retro6.jpg)
*Two AutoBioX studies we presented at PseudoCon in July.*

Our AutoBioX team presented two studies at GIW in November. In the single-cell study, we compared how two methods ranked genes by estimated rates of change from a single snapshot. The gene rankings were similar. In pathology, the unit we counted mattered. When we revisited [our GIW pathology study](/en/2026/12/06/giw-pathology-poster/), we grouped slides by patient. All 13 patients assigned to the anti-HER2 arm by receptor testing were assigned to the endocrine arm under image predictions. We compared two inputs to the same decision rule. We did not study which treatment patients received.

![Our pathology poster at GIW.](/assets/images/posts/pyladies-seoul-retrospective/retro13.jpg)
*Our pathology poster at GIW.*

## How consistent were the AI reviews?

In an experiment I presented at AWS Community Day, we asked two models on Amazon Bedrock to review one pathology analysis ten times each. Nova Lite followed the requested format on all ten runs, yet its judgments varied on two of seven criteria. Claude Haiku 4.5 followed the format eight times. Even across those eight responses, its judgment changed at least once on every criterion.

On possible data leakage alone, Haiku 4.5 returned two passes, three cautions and three “not applicable” responses. Ten identical answers could still be wrong. If a reviewer flags a possible overlap between training and evaluation patients, I need to compare the patient IDs in both sets. That’s why I appreciated Yoonseo Kim’s example of a second agent going back to the source data to repeat a calculation.

![Revisiting my AWS Community Day experiment at the year-end gathering.](/assets/images/posts/pyladies-seoul-retrospective/retro14.jpg)
*Revisiting my AWS Community Day experiment at the year-end gathering.*

## Community projects at PyLadies Seoul

I also shared a few highlights from the talks and workshop I attended at [PyLadies Asia Conference on November 29](/en/2026/12/14/pyladies-asia/).

![The November 29 registration desk and Apache Airflow booth on my December 5 slide.](/assets/images/posts/pyladies-seoul-retrospective/retro15.jpg)
*The November 29 registration desk and Apache Airflow booth on my December 5 slide.*

Others told us about conversations that began at PyCon booths and even how they got into tea. Soojin Yoon shared what she did for PyLadies Seoul and Django Korea and described her role in AWSKRUG Women in Cloud.

![A snowman pastry at the year-end gathering.](/assets/images/posts/pyladies-seoul-retrospective/dessert.jpg){: width="320" }
*A snowman pastry at the year-end gathering.*

After the gathering, I [used marimo to recalculate lineage proportions](/en/2026/12/15/marimo-single-cell-qc/). Next year I’d like to compare how my collaborators review these results in a shared notebook with how we review separate plots for each setting.

Thank you to the PyLadies Seoul team for organizing the retrospective and to everyone who shared their work.
