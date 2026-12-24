---
layout: single
published: true
title: "How AWS Step Functions and Nextflow share the work at Genomics England"
date: 2026-12-25 00:35:00 +0900
lang: en
ref: step-functions-nextflow
categories: [Life Science, Research & Community]
tags: [Nextflow, AWS, Seqera, Reproducibility]
permalink: /en/2026/12/25/step-functions-nextflow/
excerpt: "How AWS Step Functions launches a Nextflow pipeline through Seqera Platform and coordinates delivery. Includes an architecture diagram and a missing-file example."
header:
  teaser: /assets/images/posts/step-functions-nextflow/en/architecture.png
  og_image: /assets/images/posts/step-functions-nextflow/en/architecture.png
---

{% include lang-switch.html %}

At the [Nextflow KR year-end meetup](/en/2026/12/25/nextflow-kr-year-end/), we paused Simon Murray’s presentation to discuss a question from the room. If AWS Step Functions already coordinates the work, why use Nextflow too?

**At Genomics England, AWS Step Functions coordinated intake through delivery. Nextflow managed the analysis tasks and their data dependencies.** Seqera Platform connected them by accepting a launch request and starting the configured pipeline.

The distinction matters when a researcher tries to locate the alignment file for a particular sample.

![Step Functions launches Nextflow through Seqera Platform and routes CRAM and other outputs to separate stores](/assets/images/posts/step-functions-nextflow/en/architecture.png)

## Following a sample sheet

Genomics England wanted to combine genomes analyzed at different times. The tools used in clinical analysis had changed over the years, so the team realigned existing data under consistent conditions to make the samples comparable.

[Murray walks through the handoffs at 2:52](https://www.youtube.com/watch?v=2cwYmjShKBg&t=172s).

| Stage | What happens |
|---|---|
| Arrival | A sample sheet arrives in S3 and triggers an AWS Step Functions execution. |
| Launch | Step Functions uses Seqera Platform Actions to launch a Nextflow workflow. |
| Realignment | Nextflow coordinates tasks according to their data dependencies. DRAGEN performs the alignment. |
| Delivery | The process coordinated by Step Functions transfers files from the output bucket into the trusted research environment. |

The files go to different destinations. CRAM files containing aligned reads go to an AWS sequence store. Other files go to an S3 bucket. A researcher looking only in that bucket could easily miss the CRAM files.

## Connecting the launch request to the analysis

[Seqera Platform pipeline actions](https://docs.seqera.io/platform-cloud/pipeline-actions/overview) let an external request launch a configured pipeline. Murray described using Actions when a sample sheet arrived. The diagram shows the logical sequence and leaves out the event wiring and mechanism for detecting completion.

Within Nextflow, one task’s output becomes another task’s input. For example, a quality check that reads an alignment file must wait for that file. DRAGEN performs the alignment. Nextflow manages when to run it and which inputs to supply.

For troubleshooting, I would link sample IDs to the Step Functions execution, the Seqera run and the final location. These illustrative identifiers are fictional and contain no Genomics England records.

| Record | Example for sample S017 |
|---|---|
| Intake | S017 included in batch-42 |
| Execution | run-103 associated with batch-42 completed |
| Output | S017.cram written to the output bucket |
| Delivery | Import status in the research sequence store still needs checking |

## A successful run with missing results

Suppose run-103 succeeded, but the researcher cannot find the alignment for S017.

I would check the output bucket for that run. **If the expected file is there, I can start with delivery.** Did the transfer step finish in the Step Functions execution history? Did the file reach the right store for its format? Can the researcher read it?

If the file is missing from the output bucket, I would compare the sample sheet with the run record. Was the sample included? Which task was supposed to produce the file? Where was the workflow configured to publish it? The [inputs and outputs in the Nextflow workflow](https://docs.seqera.io/nextflow/workflow) help trace that path.

The distinction also matters during recovery. Nextflow’s [`-resume` option](https://docs.seqera.io/nextflow/cache-and-resume) checks the task cache and files in the work directory to reuse previous computations. It cannot repair a downstream transfer that failed in a separate service after the analysis finished.

## Drawing the boundary in another project

[AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html) can coordinate work across services and track execution state. Genomics England chose where to draw the boundary between the two tools. A small local analysis can start with Nextflow alone.

On a new project, I would mark two locations on the diagram first. Where does the analysis write the file? Where does the researcher read it? If those locations differ, the design also needs to specify who moves the file and what record confirms delivery.
