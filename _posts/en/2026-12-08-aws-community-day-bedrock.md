---
layout: single
title: "What happened when I asked Amazon Bedrock to review our research | AWS Community Day Seoul 2026"
date: 2026-12-08 09:00:00 +0900
lang: en
ref: aws-community-day-bedrock
categories: [AI & Tooling, Research & Community]
tags: [AWS Community Day, AWSKRUG, Amazon Bedrock, AI Agents, AutoBioX, Falsify, PseudoLab]
permalink: /en/2026/12/08/aws-community-day-bedrock/
excerpt: "I sent three pathology analyses to Amazon Bedrock for repeat review. Claude Haiku 4.5 returned six readable reports, but the two reviews agreed on only eight of 21 judgments."
header:
  teaser: /assets/images/posts/aws-community-day-bedrock/review-en.png
  og_image: /assets/images/posts/aws-community-day-bedrock/review-en.png
---

{% include lang-switch.html %}

I asked Claude Haiku 4.5 to review three results from our computational pathology research, twice each. All six reports came back in the format my code expected. When I compared what they actually said, the two reviews agreed on only eight of 21 judgments. I brought that experiment to AWS Community Day Seoul on November 22 where I spoke on behalf of PseudoLab. At GIW we had presented our single-cell and pathology findings. For the AWS audience, I wanted to explain how we decided which of those findings we could put in a paper.

![The AWS Community Day Seoul 2026 audience and stage, seen from the back of the room](/assets/images/posts/aws-community-day-bedrock/hall.jpg)
*I took this photo before my talk. My session was at 2 p.m. in the Delpino Hall, on Track 3.* [My title slide (Korean)](/assets/images/posts/aws-community-day-bedrock/talk-title.png) · [Event program](https://event-us.kr/awskrug/event/137627)

The theme in Seoul was cloud operations in the age of AI agents. In his recap, Yongho Choi wrote that the AWSKRUG organizers had spent three months preparing for a gathering of over 400 developers. He also described a point Darko Mesaroš made in his opening keynote, “Be an Engineer.” When an agent does the work, the engineer still answers for the design and operation of the system. That rang true in our lab. A model could flag a problem, but a researcher had to check the data and decide what we could publish. [Yongho Choi’s Seoul recap (Korean)](https://kr.linkedin.com/posts/yongho1037_awscommunityday-awskrug-aws-activity-7530329993709584384-J50z)

The day before, November 21, PyTorchKR hosted PyTorch Day Korea 2026. Yongho Choi’s account highlighted Channy Yun’s keynote on TorchNeuron and a hands-on workshop on building an AI agent with Python and AWS. Eunji Lee was among the volunteers at the AWS booth. The following day, PyTorchKR had a booth at AWS Community Day in turn. I liked seeing the two user groups take part in each other’s events. [PyTorch Day Korea program](https://pytorchday.kr/)

## What we ask a research agent to review

In PseudoLab's AutoBioX project, we assigned separate roles to agents preparing data, fitting models, reviewing results and looking up evidence. Researchers made the final call on what we could report. In our single-cell study, for instance, two methods largely agreed on which genes had higher transcription rates. Gene rankings were much less consistent when we estimated the delay between chromatin opening and transcription. We could report agreement on the first finding. We had far less support for a claim about timing. [Our single-cell study at GIW](/en/2026/12/05/giw-2026-rna-velocity/)

Our pathology work posed a different problem. We could distinguish HPV-positive from HPV-negative head and neck cancers on tissue slides. In breast cancer we asked what would happen if we entered image predictions and measured receptor values into the same treatment-assignment rule. Patients assigned to the anti-HER2 arm by receptor testing moved to the endocrine arm under image-based assignment. A reviewer looking only at a discrimination score would miss that consequence. I wanted to see how consistently a model could examine the evidence behind a research claim. [Pathology poster and patient-level analysis](/en/2026/12/06/giw-pathology-poster/)

## What went to Amazon Bedrock

The pathology slides, analysis code and computation stayed on our server. I specified which result files could be sent for review and checked them for patterns such as identifiers and email addresses before invoking a model through the Bedrock Converse API. The reviewer received selected outputs and instructions to assess matters such as the choice of baseline and whether the results justified the claim. Our code read its response locally. The rules we had already defined for evaluating results also ran on our server. [Architecture diagram from the talk (Korean)](/assets/images/posts/aws-community-day-bedrock/workflow.png)

I enabled Bedrock model invocation logging to Amazon S3. On November 20, an administrator could see a compressed log file in S3 about a minute after a test call. The next day I ran a separate Nova Lite test with credentials scoped to model invocation. I received a response and a request ID. Those credentials did not allow me to list files in the bucket, so I could not match that particular request to a stored record. The next check needs a separate log reader. Invocation logs can contain what the model received, another reason to decide which files may leave the local system before sending the request. [Bedrock model invocation logging](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html)

## Two reviews of the same result

For each of the three pathology outputs, I kept the review instructions the same and asked each model twice. I first checked whether our program could read the response. Where both responses were readable, I compared seven judgments, including data leakage, the baseline comparison and the scope of the claim. Nova Lite produced five readable reports in six calls. Two outputs had a complete pair of reviews, with agreement on nine of 14 judgments. Haiku 4.5 returned all six reports in the requested format. Its reviews agreed on eight of 21 judgments.

![Nova Lite returned five of six readable reports and agreed on nine of 14 paired judgments. Haiku returned six of six and agreed on eight of 21.](/assets/images/posts/aws-community-day-bedrock/review-en.png)
*The left panel counts readable reports. The right counts matching judgments among complete pairs. One incomplete Nova Lite pair accounts for the different denominators.*

I then reviewed one output ten times. Five of Nova Lite's seven judgments held across all ten runs. Among Haiku's eight readable reports, every judgment changed at least once. On data leakage alone it returned three passes, three cautions and two rejections. To resolve that disagreement, I would go back to the training and evaluation splits. Repeating a review gave me a practical way to decide what to inspect first. Establishing which verdict was right still required the underlying analysis.

## Why a planted error scored 0.99

In another PseudoLab project, Falsify, one team plants errors in a paper and a second team tries to find them without seeing the original or the answer key. I had presented an earlier version at Villain Night. For the AWS talk I used the contextual grounding check in Amazon Bedrock Guardrails to compare a statement with an excerpt supplied as its source. [Falsify at Villain Night](/en/2026/10/30/villain-night-2026/)

A true statement supported by the excerpt scored 0.97. Another true statement from the paper scored 0.07 when the relevant passage was missing from the excerpt. A false statement we had planted scored 0.99 when the excerpt contained the same error. All three scores make sense as measures of textual support. Finding an error in the source itself takes independent evidence, much as assessing an image-based treatment assignment took a separate receptor-test result in our pathology study.

In our first four weeks of Falsify, we scored the reviewers against an answer key we had written ourselves. One finding outside the key initially counted as a false positive. When we went back to the paper, it was the key that needed correcting. It helped to record the editor’s change, the reviewer’s finding and the researcher’s check against the paper separately. [Our account of Falsify’s first four weeks at PseudoLab (Korean)](https://pseudo-lab.com/blog/e0592b65-a798-42bf-bd56-bcb3ce192bec)

## Paper Workbench at the PseudoLab booth

Yongho Choi filmed an interview at our booth with Soohyun Kim, one of PseudoLab’s builders. At PseudoLab, builders organize a study or research project, and runners join the team to work on it. Soohyun explained how people can get involved. [Soohyun Kim’s booth interview (Korean)](https://kr.linkedin.com/posts/yongho1037_aws-pseudolab-%EA%B0%80%EC%A7%9C%EC%97%B0%EA%B5%AC%EC%86%8C-activity-7535179152501604352-c78-)

Shinick Han, a runner on the Falsify team, built Paper Workbench so an editor could select a passage, produce a modified PDF and see what the AI reviewer flagged. At the PseudoLab booth, visitors took the editor’s role. They submitted a change to a paper and could see whether the reviewer picked up on it. [Paper Workbench](https://shinick-han.github.io/falsify-workbench/)

Shinick’s event tally counted each valid edit once. Of 51 edits, the reviewer caught 38, partially caught four and missed nine. Numerical changes accounted for many of the misses. A similar problem came up at our team meeting the following day. Several people independently reviewed the same paper and everyone missed a change to a constant in an equation. Recalculating it from the means in a table would have exposed the error. For the next comparison, we agreed to record both the passage a reviewer flagged and the evidence or calculation behind the finding.

![The green Pseudo Lab banner and laptops at our community booth](/assets/images/posts/aws-community-day-bedrock/booth.jpg)
*Our booth on November 22. We set out laptops so visitors could explore the projects.*

The booth gave us a set of edits that our own team hadn't chosen. In AutoBioX, conflicting reviews told us which part of an analysis to reopen. In Falsify, the numerical changes that slipped past reviewers gave us specific calculations to revisit. Thanks especially to Shinick Han for building Paper Workbench, preparing the hands-on activity and working through the results after the event.

Other speakers and attendees have already shared their accounts of the day on LinkedIn. I’m grateful to the AWS Korea User Group (AWSKRUG) organizers and volunteers for giving PseudoLab a place in the program, and to everyone in the AWS community who came to our talk or stopped at the booth. Thank you to AWS for the credits we used for the experiments and to my AutoBioX and Falsify teammates for preparing the session with me.

As I was writing this, Yongho Choi shared news from AWS re:Invent 2026 in Las Vegas. Eunji Lee took second place in the Agentic Football Cup and was named AWS Student Builder Group Leader of the Year. Congratulations, Eunji, on both counts! AUSG leader TaeKyung Lee spoke about Kirothon at the User Group Mixer, and Chris Park and TaeSeong Park joined Matt Garman on the keynote stage as representatives of the AWS Heroes community. After speaking with this community in Seoul, I was glad to hear what its members had gone on to do in Las Vegas. [Watch the re:Invent CEO keynote](https://www.youtube.com/watch?v=Q4zmoZfJdEs)

The organizers told us the talk would be released on YouTube. More photos from Seoul are in the public event album. [Event photo album](https://photos.google.com/share/AF1QipNIhdXLiGZBkCfPIrgVnpFhogq7wbdBZGvPtRvj15cUsXBU6r6mXe5ZkJEJJoJG0g?key=YkItMUtVUUlSSUxUaU9zLUdXdkdqTU8tZHltOXhB)
