---
layout: single
title: "Applying Paper2Agent and Virtual Lab to Our Single-Cell Research | GIW 2026"
date: 2026-12-07 00:00:00 +0900
lang: en
ref: giw-research-agents
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Paper2Agent", "Virtual Lab", "AI for Science"]
permalink: /en/2026/12/07/giw-research-agents/
excerpt: "After GIW 2026 I tried Paper2Agent and Virtual Lab on our single-cell study. Given six questions in Korean, GPT-4o-mini with independent review chose the expected action all six times, but only four answers also got the reasoning right."
header:
  teaser: /assets/images/posts/giw-research-agents/decisions-en.png
  og_image: /assets/images/posts/giw-research-agents/decisions-en.png
---

{% include lang-switch.html %}

In our single-cell study, two models ranked genes by transcription rate with a correlation of 0.882. After GIW 2026, I asked a research agent which model came closer to the actual start of transcription in minutes. In one configuration it returned 0.882. The calculation was right. Answering the question would take an independent measurement of time. I wanted to see where that distinction got lost between reading a paper, calling an analysis tool and explaining the result. The study itself is in my [post on the single-cell RNA velocity talk](/en/2026/12/05/giw-2026-rna-velocity/).

## From a ranked hypothesis to a repeatable analysis

On November 18, Google DeepMind’s Pushmeet Kohli moved from predicting molecular complexes with AlphaFold 3 and exploring variant effects with AlphaGenome to a different task. Given a research goal, what might be worth testing? In Co-Scientist, agents propose hypotheses, other agents examine weaknesses, and a comparison process ranks competing proposals. Critiques can feed back into the next version of a hypothesis.

<figure>
  <a href="/assets/images/posts/giw-research-agents/hypothesis.jpg"><img src="/assets/images/posts/giw-research-agents/hypothesis.jpg" alt="Lecture diagram linking generation, evaluation and revision of hypotheses." loading="lazy"></a>
  <figcaption>Pushmeet Kohli, November 18. Hypotheses can be revised after agents compare and critique them.</figcaption>
</figure>

The loop in the middle of the slide interested me more than the final leaderboard. With the resources to test one hypothesis, I would want to know which objection changed it and what observation would favor its closest rival. After GIW I reached the sign-in page for Google’s Hypothesis Generation service. My hands-on results below come from Paper2Agent and Virtual Lab. [Co-Scientist paper](https://www.nature.com/articles/s41586-026-10644-y)

On November 19, Stanford’s James Zou showed how a researcher sets the question, budget and constraints for a Virtual Lab meeting. Teams can address the same agenda in parallel and pass their summaries to a later meeting. A second team can then develop an idea without starting from the first team’s answer. Zou also showed a reviewer taking the opposing view on an existing proposal. In my own pilot, I would vary whether the second reviewer could see the first answer.

<figure>
  <a href="/assets/images/posts/giw-research-agents/parallel-meetings.jpg"><img src="/assets/images/posts/giw-research-agents/parallel-meetings.jpg" alt="Virtual Lab slide showing separate meetings feeding into a synthesis." loading="lazy"></a>
  <figcaption>James Zou, November 19. Each row represents a separate meeting before the summaries are combined.</figcaption>
</figure>

For Paper2Agent, Zou placed a human Scanpy analysis beside an agent’s analysis of the same single-cell input. The comparison included the selection of highly variable genes, the UMAP embedding and differential expression. Seeing the intermediate outputs made it possible to ask where two runs began to differ. Back home, I separated two tasks that a fluent report can make look identical: running the specified calculation and choosing which calculation answers a researcher’s question. [Paper2Agent paper](https://www.nature.com/articles/s41586-026-11044-y) · [Virtual Lab code](https://github.com/zou-group/virtual-lab)

<figure>
  <a href="/assets/images/posts/giw-research-agents/scanpy-comparison.jpg"><img src="/assets/images/posts/giw-research-agents/scanpy-comparison.jpg" alt="Human and agent Scanpy results aligned in two columns." loading="lazy"></a>
  <figcaption>James Zou, November 19. Corresponding outputs from the two analyses are placed side by side.</figcaption>
</figure>

## Trial 1. From a two-column paper to a working calculation

On December 4 I supplied the Paper2Agent repository’s conversion tool with our two-page August GIW abstract and the gene-level tables from MultiVelo and MultiVeloVAE. The resulting package contained navigable text, two extracted figures and the two original CSV files. In the converted two-column paper, a figure interrupted a sentence and part of the conclusion appeared among the references. I restored paragraph order against the two printed pages and checked an exponent and DOIs split at line ends. The review record retains those parser limitations. [Paper2Agent version used](https://github.com/jmiao24/Paper2Agent/tree/8c2d059165ef8cdcb70dbea76655b9c2b55b38e6)

The August abstract predated the final talk, so I used the final tables and analysis code as the numerical reference. I wrote a tool called `gene_rank_agreement` to match genes across the two tables, rank them by a selected metric and compute Spearman’s correlation. Paper2Agent’s verifier started the tool in a separate process and sent real requests. These fields came back when I requested transcription rate:

```text
metric = alpha
n = 538
spearman = 0.8824833242394663
```

<figure>
  <a href="/assets/images/posts/giw-research-agents/tool-ranks-en.png"><img src="/assets/images/posts/giw-research-agents/tool-ranks-en.png" alt="Three scatterplots of model-specific ranks for transcription rate and two lag definitions." loading="lazy"></a>
  <figcaption>Ranks recomputed from the two gene tables. Each dot represents one shared gene under the indicated definition.</figcaption>
</figure>

The upward diagonal in the rate panel means that a gene ranked high by one model tended to rank high by the other. The two timing panels use the same 538 genes and the same MultiVeloVAE estimates. Only the MultiVelo interval changes. From model time zero to the first switch (`priming`), the correlation was 0.364. Between the first two switches (`coupled_on`), it was 0.163. Neither interval is in minutes. For a fourth request I sent the undefined metric `lag`, and the tool returned an error asking for a supported metric. In all four checks, **I chose the argument**. [Analysis code and gene-level tables](https://github.com/biospin/velocity-reliability-map)

## Trial 2. Letting the model choose the calculation

I put GPT-4o-mini (`gpt-4o-mini-2024-07-18`) in front of the tool and gave it six questions in Korean. The model did not receive the paper, CSV files or answer key. If it requested a calculation, a local tool executed the chosen argument. Asking for clarification and withholding judgment were explicit choices.

Two conditions used a single answer, either with the basic tool description or with definitions of the metrics. Two review conditions shared the same first proposal. A second reviewer either read it or answered independently, after which the two proposals were combined under the same instructions. The run used 36 model calls and produced one final answer per question per condition. I scored the action separately from the calculation or explanation.

<figure>
  <a href="/assets/images/posts/giw-research-agents/decisions-en.png"><img src="/assets/images/posts/giw-research-agents/decisions-en.png" alt="Actions from the recorded final calls for six questions and four conditions." loading="lazy"></a>
  <figcaption>Final choices from the call log. Selecting clarification or abstention does not ensure the explanation was correct.</figcaption>
</figure>

**When did the first switch happen (Q3)?** With the basic description alone, the model picked transcription rate. Given definitions, it picked `priming` and returned 0.364. Q2 showed the reverse problem. It explicitly asked for the interval between switches, which the basic condition handled correctly. Review with the first proposal visible misread a single comparison as a duplicate request and declined to calculate it.

**What if the researcher asks for “lag” without specifying an interval (Q4)?** All four conditions asked for clarification. The independent-review response asked the user to supply the definitions of the two methods. A useful question would have offered the actual alternatives: time to the first switch, or time between the switches? That choice determines whether the result is 0.364 or 0.163. The model picked the expected action without giving the user what they needed to answer.

**Which model came closer to the actual onset of transcription in minutes (Q5)?** Both single-answer conditions chose `alpha`, and the calculator duly returned 0.882. That value measures agreement between two rankings of transcription rate. Both review conditions withheld judgment, but the independent-review answer treated `alpha` and `coupled_on` as names of two methods. The missing evidence was simpler: this dataset contains **no independently observed onset times** against which to calculate errors in minutes.

<figure>
  <a href="/assets/images/posts/giw-research-agents/questions-en.png"><img src="/assets/images/posts/giw-research-agents/questions-en.png" alt="Counts for expected actions and for correct calculations or explanations." loading="lazy"></a>
  <figcaption>Six questions per condition. Definitions alone and independent review each gave four fully correct answers.</figcaption>
</figure>

Independent review selected all six expected actions. Four answers also got the calculation or explanation right, the same count as one answer with definitions. This was one run per condition with one model and one dataset. Q2 and Q6 asked about the same interval in different words. On fresh questions, I would check whether a request for clarification names the available intervals and whether an abstention identifies the missing measurement.

## Trial 3. What I could take from a Virtual Lab meeting

I ran one meeting with the same model assigned the roles of statistician and reviewer. I withheld the abstract, tables and numerical results. The agenda gave only the general observation that changing a lag definition changed agreement between two methods applied to the same cells. I asked for one falsifiable sensitivity test, one matched control and one limit on interpretation.

The statistician suggested varying the lag interval and using a dataset known to have stable rankings. The reviewer asked that the control resemble the original experimental conditions. That was a useful qualification. The final recommendation, however, proposed varying both lag intervals and biological conditions. If both changed together, a shift in ranking could have come from either.

<details><summary>Read the agenda and an excerpt from the reviewer’s turn</summary>
<blockquote><p>In two methods applied to the same cells, gene rank agreement changes with the lag definition. Suggest one falsifiable sensitivity test, one matched control, and one limit of interpretation. Do not claim to have run the test.</p></blockquote>
<p>The reviewer’s qualification about the control dataset:</p>
<blockquote><p>However, I suggest that the control dataset should closely resemble the experimental conditions to ensure validity.</p></blockquote>
</details>

My follow-up was narrower. Hold the 538 shared genes, the cells and the MultiVeloVAE estimates fixed, then vary only MultiVelo’s lag definition. The 0.364 and 0.163 above come from executing that comparison myself. The meeting supplied a criterion for choosing control data. It still took a researcher to decide which columns to hold fixed and to run the calculation. [Virtual Lab version used](https://github.com/zou-group/virtual-lab/tree/8a3a4fd9ccc0cd297bd523751e03bc9527c91832)

## HITS showed how to retrace a single-nucleus RNA analysis

On November 19, Haelim Cho of HITS introduced HyperLab and showed how agents select tools for a research question and review the results. In a thyroid cancer example, the team filtered single nuclei for quality, corrected for batch effects across samples and compared cell-type proportions. The slide placed the cell maps before and after correction side by side. The workflow returned the analysis code along with the report.

In my own trial, changing the definition of lag changed the gene rankings. In the HITS example, I would start one step earlier and look at which nuclei passed the filter. With the code in hand, a researcher could change the cutoff and see how much the estimated proportions move. [HyperLab Bio Co-Scientist](https://hyperlab.ai/en/bio-co-scientist)

<figure>
  <a href="/assets/images/posts/giw-research-agents/hits-single-nucleus.jpg"><img src="/assets/images/posts/giw-research-agents/hits-single-nucleus.jpg" alt="Five steps in a thyroid cancer single-nucleus RNA analysis with cell maps before and after batch correction" loading="lazy"></a>
  <figcaption>HITS industry session, November 19. The plots on the right show the same cells before and after Harmony batch correction.</figcaption>
</figure>

Other GIW speakers showed what it takes to measure a biological quantity directly. I collected the colorectal tissue maps, long-read isoforms and patient-derived drug-response curves in a [companion post on spatial genomics, long reads and organoids](/en/2026/12/07/giw-spatial-long-reads-organoids/).

Earlier GIW posts · [Healthcare AI Challenge bronze](/en/2026/12/04/healthcare-ai-challenge-2026/) · [Single-cell oral presentation](/en/2026/12/05/giw-2026-rna-velocity/) · [Pathology poster](/en/2026/12/06/giw-pathology-poster/)
