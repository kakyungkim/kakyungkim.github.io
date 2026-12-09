---
layout: single
title: "What happened when I asked Amazon Bedrock to review our research | AWS Community Day Seoul 2026"
date: 2026-12-08 09:00:00 +0900
lang: en
ref: aws-community-day-biomedical-research-agents
categories: [AI & Tooling, Research & Community]
tags: [AWS Community Day, AWSKRUG, Amazon Bedrock, AI Agents, AutoBioX, Falsify, PseudoLab]
permalink: /en/2026/12/08/aws-community-day-biomedical-research-agents/
excerpt: "I sent three pathology analyses to Amazon Bedrock for repeat review. Claude Haiku 4.5 returned six readable reports, but the two reviews agreed on only eight of 21 judgments."
header:
  teaser: /assets/images/posts/aws-community-day-bedrock/review-en.png
  og_image: /assets/images/posts/aws-community-day-bedrock/review-en.png
---

{% include lang-switch.html %}

<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/venue-entrance.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/venue-entrance.jpg" alt="Entrance to Space Share Samsung Station Center" style="width:100%;height:auto;object-fit:contain"></a>
<figcaption>Entrance to Space Share Samsung Station Center</figcaption>
</figure>

On November 22, I spoke for PseudoLab at AWS Community Day Seoul 2026. We extended the biomedical agent work we had presented at GIW to build a review system on AWS. We tested how consistently a model reviewed the same analysis and which errors an AI reviewer could find when we deliberately introduced them into a paper. At our booth, visitors tried a version of the experiment themselves by planting errors in papers and looking for ones we had hidden.

## Event schedule
{: #event-schedule}

Darko Mesaroš opened the afternoon with his keynote. I gave the first talk in Delpino Hall immediately afterward. Talks ran across three tracks, with hands-on workshops in a separate room.

<a class="btn btn--primary" href="/assets/decks/aws-community-day-biomedical-research-agents.pdf">View the slides (PDF, Korean, 45 pages)</a>

<div style="overflow-x:auto" role="region" aria-labelledby="event-schedule" tabindex="0">
<table style="min-width:42em"><thead><tr><th scope="col">Time (KST)</th><th scope="col">Regency Hall</th><th scope="col">Galaxy Hall</th><th scope="col">Delpino Hall</th><th scope="col">Conference Room B</th></tr></thead>
<tbody>
<tr><th scope="row">13:00–13:30</th><td>Registration</td><td>Registration</td><td>Registration</td><td>Registration</td></tr>
<tr><th scope="row">13:30–14:00</th><td>Be an Engineer</td><td>Keynote simulcast</td><td>Keynote simulcast</td><td>—</td></tr>
<tr><th scope="row">14:00–14:30</th><td>Manufacturing AI with Codex</td><td>Optimum Neuron inference costs</td><td style="background-color:#eaf3fa;color:#000;border-left:4px solid #477492"><strong>Biomedical research agents · Ka-Kyung Kim</strong></td><td>Strands Agents workshop</td></tr>
<tr><th scope="row">14:30–14:50</th><td>Break and booth visits</td><td>Break and booth visits</td><td>Break and booth visits</td><td>Strands Agents (cont.)</td></tr>
<tr><th scope="row">14:50–15:00</th><td>AWS Golden Jacket</td><td>New Relic monitoring</td><td>AUSG and ASBG</td><td>Strands Agents (cont.)</td></tr>
<tr><th scope="row">15:00–15:30</th><td>Samsung Account operations</td><td>EKS Auto Mode</td><td>Genomics with HealthOmics</td><td>Strands Agents (cont.)</td></tr>
<tr><th scope="row">15:30–16:00</th><td>Isolating agent tools</td><td>Incident response in Slack</td><td>Testing AWS DevOps Agent</td><td>Strands Agents (cont.)</td></tr>
<tr><th scope="row">16:00–16:20</th><td>Break and booth visits</td><td>Break and booth visits</td><td>Break and booth visits</td><td>Break and booth visits</td></tr>
<tr><th scope="row">16:20–16:30</th><td>Athena and Snowflake</td><td>GitLab code review</td><td>AWS community</td><td>Lightsail workshop</td></tr>
<tr><th scope="row">16:30–17:00</th><td>Lambda MicroVMs</td><td>AI family trees</td><td>OWASP agent security</td><td>Lightsail (cont.)</td></tr>
<tr><th scope="row">17:00–17:30</th><td>Aurora failover</td><td>Bedrock gateway</td><td>Detecting changes with EventBridge</td><td>Lightsail (cont.)</td></tr>
<tr><th scope="row">17:30–18:00</th><td>Closing and prize draw</td><td>—</td><td>—</td><td>—</td></tr>
</tbody></table>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,9rem),1fr));gap:0.8rem;align-items:start">
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/onsite-agenda.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/onsite-agenda.jpg" alt="Printed timetable for all three tracks and the hands-on workshops" style="width:100%;height:auto;max-height:17rem;object-fit:contain"></a>
<figcaption>Printed schedule (enlarge)</figcaption>
</figure>
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/speaker-card.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/speaker-card.jpg" alt="AWSKRUG speaker card for Ka-Kyung Kim’s talk on biomedical research agents" style="width:100%;height:auto;max-height:17rem;object-fit:contain"></a>
<figcaption>Ka-Kyung Kim, speaker · <a href="https://x.com/awskrug/status/2120306083382133163/photo/2">AWSKRUG</a></figcaption>
</figure>
</div>

![The AWS Community Day Seoul 2026 audience and stage, seen from the back of the room](/assets/images/posts/aws-community-day-bedrock/hall.jpg)
*The view from the back of the room before my talk.* [My title slide (Korean)](/assets/images/posts/aws-community-day-bedrock/talk-title.png) · [Event program](https://event-us.kr/awskrug/event/137627)

In “Be an Engineer,” Darko Mesaroš put 서울 (Seoul) and 다르코 (Darko) on screen and read them aloud. He had started learning to read Korean on the way from the airport to his hotel. Standing in front of an audience was a good test of what he could do on his own after getting an explanation from AI. He made a similar point about code review. Before approving a change, read the diff yourself. I was about to present our own version of that advice. When an agent says it has found an error in a paper, we reopen the passage and check the table. [Keynote slides](https://docs.google.com/presentation/d/1KavNe8haFHsrKVN3PZxuvSPgTqBmfJec/edit)

## What we ask a research agent to review

In PseudoLab's AutoBioX project, we assigned separate roles to agents preparing data, fitting models, reviewing results and looking up evidence. Researchers made the final call on what we could report. In our single-cell study, for instance, two methods largely agreed on which genes had higher transcription rates. Gene rankings were much less consistent when we estimated the delay between chromatin opening and transcription. We could report agreement on the first finding. We had far less support for a claim about timing. [Our single-cell study at GIW](/en/2026/12/05/giw-2026-rna-velocity/)

Our pathology work posed a different problem. We could distinguish HPV-positive from HPV-negative head and neck cancers on tissue slides. In breast cancer we asked what would happen if we entered image predictions and measured receptor values into the same treatment-assignment rule. In our post-conference patient-level comparison, patients assigned to the anti-HER2 arm by receptor testing moved to the endocrine arm under image-based assignment. A reviewer looking only at a discrimination score would miss that consequence. I wanted to see how consistently a model could examine the evidence behind a research claim. [Pathology poster and patient-level analysis](/en/2026/12/06/giw-pathology-poster/)

## What went to Amazon Bedrock

In FlyGate, our NVIDIA hackathon project, we checked numbers in Nemotron’s drug safety reports against the source documents. For the AWS talk, I extended that approach to judgments that take more than a numerical cross-check. Would the reviewer reach the same conclusion twice about the choice of a baseline? The pathology slides and code stayed on our server. I chose which result files the model could read and checked for identifiers and email addresses before sending them through the Bedrock Converse API. The model assessed the baseline comparison and the evidence for our claims. We read its responses and ran our preset rules locally. After the move, all 27 decisions we rechecked with those rules matched the earlier results.

<figure>
<a href="/assets/images/posts/aws-community-day-bedrock/workflow.png"><img src="/assets/images/posts/aws-community-day-bedrock/workflow.png" alt="Slide showing pathology data and code on our local server, with selected results sent to Amazon Bedrock" loading="lazy"></a>
<figcaption>Slide 17. We kept the slides, code and rule-based checks on our server. Bedrock received only the result files selected for review.</figcaption>
</figure>

I enabled model invocation logging to S3 and verified that a test call produced a log file through an administrator account. With credentials scoped to model invocation, I received a response and a request ID but lacked the permission to read the log. Matching that request to the stored record still requires a separate reader. [My full slide deck (PDF, Korean)](/assets/decks/aws-community-day-biomedical-research-agents.pdf)

## Two reviews of the same result

For each of the three pathology outputs, I kept the review instructions the same and asked each model twice. I first checked whether our program could read the response. Where both responses were readable, I compared seven judgments, including data leakage, the baseline comparison and the scope of the claim. Nova Lite produced five readable reports in six calls. Two outputs had a complete pair of reviews, with agreement on nine of 14 judgments. Haiku 4.5 returned all six reports in the requested format. Its reviews agreed on eight of 21 judgments.

![Nova Lite returned five of six readable reports and agreed on nine of 14 paired judgments. Haiku returned six of six and agreed on eight of 21.](/assets/images/posts/aws-community-day-bedrock/review-en.png)
*The left panel counts readable reports. The right counts matching judgments among complete pairs. One incomplete Nova Lite pair accounts for the different denominators.*

I then reviewed one output ten times. Five of Nova Lite's seven judgments held across all ten runs. Among Haiku's eight readable reports, every judgment changed at least once. On data leakage alone it returned three passes, three cautions and two rejections. To resolve that disagreement, I would go back to the training and evaluation splits. Repeating a review gave me a practical way to decide what to inspect first. Establishing which verdict was right still required the underlying analysis.

## Why a planted error scored 0.99

In PseudoLab’s Falsify project, one team plants errors in a paper. A second team reads the edited paper with no access to the original or the answer key. Once the review is in, we open the key and check which edits the reviewer caught. [Falsify at Villain Night](/en/2026/10/30/villain-night-2026/)

<figure>
<a href="/assets/images/posts/aws-community-day-bedrock/falsify-blind-review.png"><img src="/assets/images/posts/aws-community-day-bedrock/falsify-blind-review.png" alt="Diagram of one team planting errors, a second team reviewing the edited paper blind, and findings being checked against the key" loading="lazy"></a>
<figcaption>Slide 25 (Korean). The reviewer receives only the edited paper. Character design by Geongyu Lee.</figcaption>
</figure>

For the AWS talk, I tested what the contextual grounding check in Amazon Bedrock Guardrails could detect. For each of 14 cases, I supplied a passage from the paper as the source. Keeping that passage fixed, I scored three statements against it: a sentence from the passage, a sentence from elsewhere in the same paper, and a statement in which we had planted an error.

<figure>
<a href="/assets/images/posts/aws-community-day-bedrock/grounding-scores-en.png"><img src="/assets/images/posts/aws-community-day-bedrock/grounding-scores-en.png" alt="Grounding score distributions across 14 cases. Median scores were 0.97 for source sentences in the excerpt and 0.07 for those outside it. Planted errors scored from 0.04 to 1.00." loading="lazy"></a>
<figcaption>Each dot is one score. Each row covers the same 14 cases. <a href="/assets/images/posts/aws-community-day-bedrock/guardrails-grounding.png">Original comparison on slide 30 (Korean)</a></figcaption>
</figure>

The two unedited statements both came from the paper. The median score was 0.97 for sentences in the supplied passage and 0.07 for sentences drawn from elsewhere. One planted error cited a nonexistent figure panel and still scored 0.99. A grounding score tells us how well the passage supports a statement. Checking whether the cited panel actually exists requires opening the figure itself.

In the first round I showed at the talk, the reviewer flagged 38 issues in one paper. It found all eight errors we planted. Our team traced another 19 findings to errors already in the paper and classified the remaining 11 as concerns about overstated conclusions. The answer key could tell us whether the reviewer found our edits. To assess its other findings, we had to go back to the paper. [Our account of Falsify’s first four weeks at PseudoLab (Korean)](https://pseudo-lab.com/blog/e0592b65-a798-42bf-bd56-bcb3ce192bec)

## Paper Workbench at the PseudoLab booth

Yongho Choi filmed an interview at our booth with Soohyun Kim, one of PseudoLab’s builders. At PseudoLab, builders organize a study or research project, and runners join the team to work on it. Soohyun explained how people can get involved. [Soohyun Kim’s booth interview (Korean)](https://kr.linkedin.com/posts/yongho1037_aws-pseudolab-%EA%B0%80%EC%A7%9C%EC%97%B0%EA%B5%AC%EC%86%8C-activity-7535179152501604352-c78-)

<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/booth-overview.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/booth-overview.jpg" alt="A visitor talking with the booth team behind the green PseudoLab banner" style="width:100%;height:auto;object-fit:contain"></a>
<figcaption>PseudoLab booth</figcaption>
</figure>

[Closer view of the booth table](/assets/images/posts/aws-community-day-bedrock/booth.jpg)

Shinick Han from the Falsify team built Paper Workbench so visitors could select a sentence or number in a paper, change it and see whether the AI reviewer caught the edit. We also gave visitors papers with errors we had planted and let them try their hand at finding them. Some people waited for a turn or came back after the break. It was gratifying to see how readily they spotted changes we had worked hard to hide. [Paper Workbench](https://shinick-han.github.io/falsify-workbench/)

Shinick’s event tally counted each valid edit once. Of 51 edits, the reviewer caught 38, partially caught four and missed nine. Numerical changes accounted for many of the misses. A similar problem came up at our team meeting the following day. Several people independently reviewed the same paper and everyone missed a change to a constant in an equation. Recalculating it from the means in a table would have exposed the error. For the next comparison, we agreed to record both the passage a reviewer flagged and the evidence or calculation behind the finding.

Letting visitors choose what to change gave us examples we would never have picked within the team. Thanks especially to Shinick for building Paper Workbench, preparing the activity and going through the results afterward.

## Genomics and cloud operations talks I attended after mine

At 3 p.m. in Delpino Hall, Sung Chul Yea (예성철) from Yonsei University described running a tumor–normal pair from the public Genome in a Bottle project on AWS HealthOmics. The two files alone came to about 329 GB. Trying a small interval in the region where the data already lived could save a long transfer and a long wait. Kiro Crew helped draft the workflow and inputs and monitored approved runs.

One example felt familiar from my own genomics work. A wrong file path stops a run. Swap the tumor and normal labels, though, and both paths can still be valid. The run can finish and produce a misleading list of tumor-specific variants. This was why the speaker went back to the sample labels and reference genome even after the service reported success. [HealthOmics slides (Korean)](https://docs.google.com/presentation/d/1e7X0H0VuORUZdB7UMmiMQRkTQ1WG24O_/edit)

At 3:30 in Regency Hall, YoungJin Jung from LinqAlpha used a request to summarize a travel policy to explain what permissions a document tool needs. In the demo, an isolated tool received and returned a short sample passage. It could reach an approved web address, while its request to list S3 buckets was denied. A separate application had permission to save the finished report. In Falsify, access matters for an experimental reason as well. If a reviewer can open the original paper or the answer key, we lose the ability to tell what it found independently. [Agent Sandbox slides (Korean)](https://docs.google.com/presentation/d/1D0ushQ9PlXbvWmQBPe7aMOpbENXl1e8kDcaZwg48RIE/edit)

At 4:30 in Delpino Hall, Juhun Yu from KINTO Technologies followed a customer support inquiry that one agent handed to another for analysis. If both retry after a failure, one inquiry can generate a string of calls. The example put a limit on retries per session and paused new requests after repeated failures. The speaker closed by explaining where those settings had been tested, in a single customer support service. [Session slides (Korean)](https://docs.google.com/presentation/d/19jmo10Ih2mdswYkqd-C3gnC-vnyEXw43/edit)

At 5 in the same room, Byeonghun Kim from Toss Income described deciding which AWS account changes warranted paging a colleague. The first rules missed changes. Broadening them filled Slack with routine deployments. An after-hours login could tag an engineer with the time and identity already in the message. An action in staging could go into the channel for later review. I’d like to try a similar distinction in AutoBioX. Some reviewer findings can wait, while others warrant reopening the underlying data before we use a result. [Speaker’s session introduction (Korean)](https://kr.linkedin.com/posts/byeonghunkim_awscommunityday-awskrug-activity-7528799257143840768-wkM2)

## The communities behind the event

The previous day at PyTorch Day Korea, I attended Channy Yun’s TorchNeuron keynote and joined Yoonseo Kim and Jaebin J.’s hands-on Python and AWS agent workshop. Over one weekend, the two communities gave me a chance to learn as a participant and share our work as a speaker. [PyTorch Day program](https://pytorchday.kr/)

<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/closing-audience.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/closing-audience.jpg" alt="The audience and stage seen from the back of the hall during closing" style="width:100%;height:auto;object-fit:contain"></a>
<figcaption>Stage and audience at closing · <a href="https://photos.app.goo.gl/6DwgB88nGgGQRyaG7">Event album</a></figcaption>
</figure>

The closing quiz brought back something from Byeonghun Kim’s talk. Which AWS service records API calls in an account? We’d just seen the answer in his presentation. It was CloudTrail.

At the networking party afterward I got to talk with Channy Yun, Yongho Choi and several others. Someone who had helped run a meetup described the experience, and I learned that the AWS Korea User Group (AWSKRUG) has groups organized by topic and by region. Over good food and a few icebreaker games, I got to know people I’d met for the first time that day. [AWSKRUG meetup groups (Korean)](https://www.awskr.org/groups/)

I’ve enjoyed reading other speakers’ and attendees’ accounts on LinkedIn while putting mine together. Thank you to the AWS Korea User Group (AWSKRUG) organizers and volunteers for inviting PseudoLab, to AWS for the credits we used, to my AutoBioX and Falsify teammates and to everyone who joined us at the talk or the booth.

As I was writing this, Yongho Choi shared news from AWS re:Invent 2026 in Las Vegas. Eunji Lee took second place in the Agentic Football Cup and was named AWS Student Builder Group Leader of the Year. Congratulations, Eunji, on both counts! AUSG leader TaeKyung Lee spoke about Kirothon at the User Group Mixer, and Chris Park and TaeSeong Park joined Matt Garman on the keynote stage as representatives of the AWS Heroes community. After speaking with this community in Seoul, I was glad to hear what its members had gone on to do in Las Vegas. [Watch the re:Invent CEO keynote](https://www.youtube.com/watch?v=Q4zmoZfJdEs)

The organizers told us the talk would be released on YouTube. More photos from Seoul are in the public event album. [Event photo album](https://photos.google.com/share/AF1QipNIhdXLiGZBkCfPIrgVnpFhogq7wbdBZGvPtRvj15cUsXBU6r6mXe5ZkJEJJoJG0g?key=YkItMUtVUUlSSUxUaU9zLUdXdkdqTU8tZHltOXhB)
