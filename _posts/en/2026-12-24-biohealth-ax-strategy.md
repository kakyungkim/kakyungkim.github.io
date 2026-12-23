---
layout: single
published: true
event_review: true
title: "Biohealth AX Executive Strategy Program, from genomic data to drug discovery and health screening"
date: 2026-12-24 00:05:00 +0900
lang: en
ref: biohealth-ax-strategy
categories: [Life Science, Research & Community]
tags: [Healthcare AI, Biohealth, Drug Discovery, Health Screening]
permalink: /en/2026/12/24/biohealth-ax-strategy/
excerpt: "How a hospital shortened the wait for genomic data, how research teams tested AI predictions, and what screening data can tell us over time."
header:
  teaser: /assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-01.jpg
  og_image: /assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-01.jpg
---

{% include lang-switch.html %}

I attended the Biohealth AX Executive Strategy Program at Hotel PJ in Seoul on August 31 and September 1. The Korea Human Resource Development Institute for Health and Welfare brought together people working in hospitals, pharmaceuticals and medical technology. We spent the first day on the practicalities of introducing AI and the second on evaluating its use in research and patient care.

After the opening remarks, we introduced our work in small groups. Companies could also seek advice on adopting AI after the course. The kinds of data we worked with shaped the questions we brought to the discussion.

![Opening session and group discussions](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-01.jpg)

## Finding genomic data and calculating response rates

Minsung Cho of AWS described how Children’s Hospital of Philadelphia used AWS HealthOmics to cut the time it took to locate and deliver genomic data from days to minutes. I’ve worked with samples and data from multiple hospitals. Matching files to participants and requesting missing records can take considerable time before an analysis even starts.

![Minsung Cho on healthcare at AWS](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-02.jpg)

Another example asked an agent to compare response rates in a phase 2 lung cancer study and a competitor’s trial. Patients whose tumors shrink on imaging may differ from those whose circulating tumor DNA levels fall. The endpoint and assessment date determine whom the agent counts.

I would put the protocol definition, assessment date and denominator beside each estimate. That would give a reviewer a starting point for deciding whether the trials are comparable.

![Information an agent needs to interpret a trial endpoint](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-03.jpg)

## Company documents and investor due diligence

The speaker from Visionary Data walked through the sources a pharmaceutical team consults for a single product. Papers describe its mechanism, approval documents define its indications and dated notices establish reimbursement. Supplying the retrieved documents with their sources lets the team update a notice when coverage changes.

To check an older report, I would still need the version in effect at the time. The speaker suggested testing retrieval on public documents while preparing internal data codes and permissions. A clinical study report review eventually needs both the external criteria and the trial results.

I’d test the search system by changing only the reference date and checking which notice it cites.

![Retrieving company documents](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-04.jpg)

Tomocube’s fundraising session covered new uses for its label-free cell imaging technology. Passing a technology evaluation still left questions for the listing review.

During due diligence, a company may also need to account for information entered into external AI services. The speaker distinguished public material, contract clauses requiring redaction, and unpublished inventions or raw research data kept out of those services.

![Tomocube on fundraising](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-05.jpg)

## Using screening results at the next visit

The Syntekabio session ranged from searching lab notes and papers to looking up clinical trials. One screening service linked results to a consultation and brought activity records from the intervening months into the next checkup.

I would first measure how many people who received a report booked and completed a consultation. To interpret any change in a later test, I’d also want to know about treatment between visits.

![AI applications across the industry](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-06.jpg)

At the roundtable, a participant whose company already used AI asked who could authorize staff to enter company data and where to draw the line. A vendor can describe its safeguards, but a small team still has to find time to verify them.

The organizers said internal guidance struggled to keep pace with staff adoption. I thought of this discussion again in December when KMI described how it limits access to data and analysis environments by research project.

## Evaluating models across institutions

The second day opened with a policy session on how much an AI prediction influences a decision and the consequences of an error. The evidence needed to evaluate a model depends in part on whether a reviewer can independently check its output.

The course recommended documenting the intended use and naming the reviewer up front. After deployment, teams also need to monitor how incoming data differ from the data used for validation.

![Policy and AI evaluation](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-07.jpg)

The K-MELLODDY session covered regulation in drug discovery and precision medicine, then introduced federated learning. Organizations train a shared model while keeping their records locally.

Having combined genomic results from several hospitals, I’d still want to compare how each site defines a field and which values are missing. I’d also hold out one site at a time and evaluate the model on that site’s data.

![K-MELLODDY and federated learning](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-08.jpg)

## Choosing which predictions to test

In a session on companies including Recursion, we saw how experimental findings inform predictions and how those predictions guide the next experiment. Keeping only successful experiments leaves a team with little information about conditions under which a prediction failed.

![Drug discovery and experimental validation](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-09.jpg)

The discussion turned to where researchers exercise judgment. They can test only a subset of the suggested candidates, so they select some and feed the results into the next round. Even rapid predictions can leave teams waiting on experimental validation.

For research agents, I’d record why a reviewer changed the shortlist and what happened afterward. That would distinguish a candidate the agent missed from one a reviewer set aside for lack of evidence.

![Selecting a research project](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-10.jpg)

INSILICOX used Claude 3 Haiku on Amazon Bedrock to interpret requests and summarize results. Its server controlled the order of analysis steps. Fixed templates made it hard to combine several analyses. Planning and executing those steps with an agent was a proposed next step.

![Connecting a request to an analysis tool](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-11.jpg)

Seers introduced mobiCARE for outpatient and screening visits and thync for inpatient monitoring. The course materials showed daily and cumulative arrhythmia detections over time. Longer monitoring gives more opportunities to observe intermittent events. Comparing algorithm accuracy would require the same observation window.

![Wearable ECG monitoring at Seers](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-12.jpg)

At the course, Minsung Cho and I talked about healthcare work at IT companies. A later conversation over coffee with the director of K-MELLODDY helped me consider where my biotech experience might be useful. My thanks to both of them and to the organizers.

[The December forum on AI training in biohealth](/en/2026/12/23/biohealth-ai-training/)
