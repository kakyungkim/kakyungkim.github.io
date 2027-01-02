---
layout: single
published: true
event_review: true
title: "Nextflow KR year-end meetup, how Genomics England built AggV3"
date: 2026-12-25 00:30:00 +0900
lang: en
ref: nextflow-kr-year-end
categories: [Life Science, Research & Community]
tags: [Nextflow, Seqera, Genomics, AWS]
permalink: /en/2026/12/25/nextflow-kr-year-end/
excerpt: "Notes from Seoul on realigning genomes across programs, counting participants and samples, and the questions behind workflow automation."
header:
  og_image: /assets/images/posts/nextflow-kr-year-end/og.jpg
---
{% include lang-switch.html %}

At the December 17 Nextflow KR meetup in Seoul, we reviewed the year, voted on future activities and watched Simon Murray’s Virtual Nextflow Summit presentation. The hosts paused the video to take questions. Having run genomics pipelines on AWS, I appreciated the chance to revisit some operational decisions with other practitioners.

## From bioinformatics to cloud computing and AI agents

In a [recap of the meetup](https://www.linkedin.com/posts/jehee-lee_nextflow-seqera-nfcore-ugcPost-7539558506102784001-NwOb/), Jehee Lee counted 32 topics across 18 meetings since joining the organizing team in early 2025. The group’s interests have expanded from bioinformatics to cloud computing and AI agents. In my own work, provisioning compute and sharing results with collaborators can take as much attention as selecting an analysis tool.

The organizers demonstrated a community website in development. It would bring together database changes, Nextflow and Snakemake updates and event announcements. We voted on topics and formats, including workshops, project demonstrations and roundtables.

## Comparing a rare variant across research programs

Simon Murray’s [talk](https://www.youtube.com/watch?v=2cwYmjShKBg) covered AggV3, the third release of the Genomics England research aggregate. The comments on Lee’s recap also credited Murray’s co-authors Catherine Snow, Roel Bevers, PhD, and Adrianto Wirawan.

When I find a rare variant, I want to know whether anyone else carries it. Changes in alignment software over time can make technical differences look biological. The team realigned existing data against GRCh38 with DRAGEN 3.7.8 to make the samples comparable.

| AggV3 program | Participants |
|---|---:|
| 100,000 Genomes Project | 86,770 |
| NHS Genomic Medicine Service | 30,425 |
| COVID-19 research | 21,204 |
| Total | 138,399 |

![AggV3 comprises 138,399 participants and seven reference samples](/assets/images/posts/nextflow-kr-year-end/aggv3.svg)

The [official totals](https://re-docs.genomicsengland.co.uk/aggv3/) include 138,406 samples. The additional seven are Genome in a Bottle reference samples.

The release added over 60,000 participants and roughly 61 million variants compared with the previous aggregate. Those variants were new to the aggregate. As more participants carry variants already observed, the number of distinct variants grows at a different rate from the participant count.

## The Seoul discussion on orchestration and cost

When the sample sheet arrived in S3, someone asked why the team used Nextflow if AWS Step Functions was already coordinating the work. The hosts separated intake and delivery from the analysis tasks in between. A second question prompted an explanation of how teams register and launch pipelines in Seqera Platform.

The hosts compared time-sensitive clinical reporting with a large research realignment. A batch that can wait for available capacity has more options for using Spot Instances.

[At 4:03](https://www.youtube.com/watch?v=2cwYmjShKBg&t=243s), Murray reported throughput exceeding 500 samples per day at $1.76 per sample for realignment. Using that figure for the entire aggregate would overlook the subsequent cost of quality control and annotation across genomic regions.

## Quality control after aggregation

The team built eight workflows using nf-core templates. One calculated quality metrics per realigned sample. Seven processed genomic intervals across multiple samples. When a variant is absent from a dataset, the quality of the data at that position matters to the interpretation.

For me, the useful distinction was between the cost of processing a sample and the work needed to answer a query about one position. Precomputing shared quality metrics saves research groups from repeating the same aggregation and lets them examine frequency and site quality together.

Thank you to the organizers who selected, subtitled and explained the talk, and to everyone who shared their experience.

I followed up on the question from the room in [a technical guide to AWS Step Functions and Nextflow](/en/2026/12/25/step-functions-nextflow/). A diagram traces the sample sheet through Seqera Platform to the researcher’s files.
