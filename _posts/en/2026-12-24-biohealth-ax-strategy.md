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

At the time, I was studying circulating tumor cells at Cytogen. My group, Group 2, included participants from KMI, DKSH and Samjung, among others. Before the first talk, we discussed how quickly blood samples need to be processed to isolate living tumor cells and how the information needed for diagnosis differs from what helps assess prognosis.

Someone asked a participant how they came to be CTO of a startup developing drugs from natural products. Their co-founder had an idea while producing raw materials and invited them to join the company to turn it into a research project.

![Opening session and group discussions](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-01.jpg)

## Finding genomic data and calculating response rates

Minsung Cho of AWS described how Children’s Hospital of Philadelphia used AWS HealthOmics to cut the time it took to locate and deliver genomic data from days to minutes. I’ve worked with samples and data from multiple hospitals. Matching files to participants and requesting missing records can take considerable time before an analysis even starts.

![Minsung Cho on healthcare at AWS](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-02.jpg)

Another example asked an agent to compare response rates in a phase 2 lung cancer study and a competitor’s trial. Patients whose tumors shrink on imaging may differ from those whose circulating tumor DNA levels fall. The endpoint and assessment date determine whom the agent counts.

I wondered whether showing the response definition, assessment time and number of patients alongside each rate would make it easier to judge whether the trials are comparable.

![Information an agent needs to interpret a trial endpoint](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-03.jpg)

## Assessing the effect of drug reimbursement changes

The speaker from Visionary Data described how pharmaceutical teams assess the impact of a change in reimbursement. Matching a new notice to a company’s product list by hand and calculating the effect on sales in Excel could take days.

He proposed linking individual provisions in each notice to internal product records using product codes. He said this would let staff see which products were affected and estimate the impact on sales the morning a notice was published.

![Retrieving company documents](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-04.jpg)

## Research records and knowledge sharing at Tomocube

Tomocube’s fundraising session covered new uses for its label-free cell imaging technology. What struck me most was the emphasis the CEO placed on keeping lab records. The speaker explained that researchers create a separate page for even the smallest experiment, documenting the sample and what they did with it.

In a demonstration using a fictional diagnostics company, AI turned a 47-minute transcript into meeting minutes and updated the relevant project pages. It then drew on earlier emails and meeting notes to draft a follow-up message.

For me, this is where AI transformation starts. A record of one person’s work becomes a resource the rest of the company can use when they pick up a related task.

Tomocube’s speaker explained that using an external AI service to review contracts could prompt questions during future due diligence about what had been shared. He distinguished public documents, clauses that could be reviewed after redaction, and unfiled inventions and raw research data kept out of external tools.

![Tomocube on fundraising](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-05.jpg)

## Using screening results at the next visit

The Syntekabio session ranged from searching lab notes and papers to looking up clinical trials. One screening service linked results to a consultation and brought activity records from the intervening months into the next checkup.

![AI applications across the industry](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-06.jpg)

At the roundtable, a participant whose company already used AI asked who could authorize staff to enter company data and where to draw the line. A vendor can describe its safeguards, but a small team still has to find time to verify them.

The organizers said internal guidance struggled to keep pace with staff adoption. I thought of this discussion again in December when KMI described how it limits access to data and analysis environments by research project.

## Evaluating models across institutions

The second day opened with a policy session on how much an AI prediction influences a decision and the consequences of an error. The evidence needed to evaluate a model depends in part on whether a reviewer can independently check its output.

The course recommended documenting the intended use and naming the reviewer up front. After deployment, teams also need to monitor how incoming data differ from the data used for validation.

![Policy and AI evaluation](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-07.jpg)

The K-MELLODDY session covered regulation in drug discovery and precision medicine, then introduced federated learning. Organizations train a shared model while keeping their records locally.

Another attendee whose main work was image analysis asked about privacy and computing costs. The speaker drew on drug discovery, where researchers can compare compact molecular fingerprints to find similar compounds without comparing every structure in full.

When combining genomic test results from several hospitals, I had to reconcile different ways of recording the same measurement. That experience made me appreciate why shared definitions and units still matter when the data stay at each site.

![K-MELLODDY and federated learning](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-08.jpg)

## Drug candidate selection and experimental feedback

In a session on companies including Recursion, we saw how experimental findings inform predictions and how those predictions guide the next experiment. Keeping only successful experiments leaves a team with little information about conditions under which a prediction failed.

![Drug discovery and experimental validation](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-09.jpg)

I asked how to integrate lab experiments into AI-based drug candidate selection and feed the results back into the model. The speaker explained that researchers can test only a fraction of the candidates, so their experiments yield far less data than public datasets provide. Continual learning lets even a small batch of experimental results inform the next round of predictions.

![Selecting a research project](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-10.jpg)

## User feedback in research app development

INSILICOX used Claude 3 Haiku on Amazon Bedrock to interpret requests and summarize results. Its server controlled the order of analysis steps. Fixed templates made it hard to combine several analyses. Planning and executing those steps with an agent was a proposed next step.

I asked the INSILICOX speaker how user feedback shaped the apps and whether researchers could transfer data between them. The speaker described passing on requests from outside labs and drawing on personal experience with gene and protein analysis to suggest improvements to the developers.

I also asked how the team checks for AI hallucinations. The speaker said they were considering using papers and databases to reduce errors and would need to keep testing how well that works.

![Connecting a request to an analysis tool](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-11.jpg)

## Monitoring duration and arrhythmia detection

Seers introduced mobiCARE for outpatient and screening visits and thync for inpatient monitoring. The course materials showed daily and cumulative arrhythmia detections over time. Longer monitoring gives more opportunities to observe intermittent events. Comparing algorithm accuracy would require the same observation window.

![Wearable ECG monitoring at Seers](/assets/images/posts/biohealth-ax-strategy/biohealth-ax-strategy-12.jpg)

## The AWS healthcare talk and a conversation over coffee

The speakers drew on years of experience to explain the decisions they faced when introducing AI and why they made the choices they did. I also appreciated sitting down with people responsible for those decisions at their companies. One issue they were working through was how to set limits on the information employees could share with AI tools they were already using.

The AWS healthcare session stood out for me. I had run genomic analysis pipelines on AWS. Hearing how service providers tackled problems I knew firsthand made me curious about working with hospitals and research teams from the provider’s side. During a break, I asked Minsung Cho where that experience might be useful. He told me about two AWS partners working in healthcare.

A week later, I met Professor Kim, the director of K-MELLODDY, for coffee. My first question was how a career in IT had led him to head an AI drug discovery program. He started in data communications and moved into data analysis, big data and AI. When university classes went online during the pandemic, he began studying drug discovery a little each day. He now leads K-MELLODDY, a federated learning initiative for drug discovery at the Korea Pharmaceutical and Bio-Pharma Manufacturers Association.

I switched from computer science to life sciences myself. Hearing how he pursued a new interest until he was leading research in the field, I felt I’d found a role model.

I had been looking mostly at AI roles in pharmaceutical and biotech companies. Professor Kim suggested I also consider IT companies that serve biotech clients. They might need someone who understood the problems their customers faced. I thought back to the two companies Minsung had mentioned just days earlier.

I took two days off work to learn how people in healthcare and biotech were using AI. Those two days turned out to be a turning point in my career. My thanks to Minsung and Professor Kim for their advice, to the speakers and fellow participants for sharing their experience, and to the organizers at KOHI.

[The December forum on AI training in biohealth](/en/2026/12/24/biohealth-ai-training/)
