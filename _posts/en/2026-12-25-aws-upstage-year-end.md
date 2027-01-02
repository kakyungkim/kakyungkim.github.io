---
layout: single
published: true
event_review: true
title: "Document AI and agent operations at the AWS and Upstage year-end event"
date: 2026-12-25 00:30:00 +0900
lang: en
ref: aws-upstage-year-end
categories: [Life Science, Research & Community]
tags: [AWS, Upstage, AI Agents, Document AI]
permalink: /en/2026/12/25/aws-upstage-year-end/
excerpt: "Four talks on document recognition, search feedback, usage accounting and access controls, with an example from research review."
header:
  og_image: /assets/images/posts/aws-upstage-year-end/og.jpg
---
{% include lang-switch.html %}

On December 21, I attended The Future of AI AWS & Upstage Year-End Celebration. The four talks covered Solar Mini, Daum search, KT’s model billing and AWS agent operations. Having made several model calls just to verify a single statement in a paper, I wanted to know how these teams measured quality and cost for a complete task.

![Entrance to the AWS and Upstage event](/assets/images/posts/aws-upstage-year-end/01.jpg)

## Document recognition and editing at Upstage

Upstage CEO Sung Kim reported 98.9% recognition accuracy on a particularly challenging insurance form and 97% on pharmacy receipts. The figures describe different documents.

![Recognition results for insurance documents and pharmacy receipts](/assets/images/posts/aws-upstage-year-end/05.jpg)

When I check a drug safety report, a single transcription error in a name or a number can send me back to the original. For receipts, I would want to know whether reviewers most often correct drug names, doses or amounts before deciding which fields to highlight.

In a document editing demonstration, the request was to reduce numbered headings to 11 points and center the contents of tables in an after-school program plan. The assistant distinguished headings from tables, showed the changes and offered undo. That makes it easier to notice unintended edits to a complicated form.

![Editing a document with headings and tables](/assets/images/posts/aws-upstage-year-end/182843.jpg)

## How Daum uses feedback on search answers

Daum’s presentation showed how a name read from a medication envelope could lead to searches of Daum’s encyclopedia and the Korea Pharmaceutical Information Center. A photo gave the search a starting point even when the user did not type the exact name.

![Feedback options for an unsatisfactory Daum search answer](/assets/images/posts/aws-upstage-year-end/184825.jpg)

Users could explain a negative rating. A factual error and an incomplete answer point to different checks. The team can expand the index if source coverage is thin or investigate conversation context and tool selection when a request was missed.

## Tracking model costs at KT

KT’s Token Factory uses a Token Detail Record modeled on telecommunications call records. Each request has a user, organization, model, usage and charge. Applying the contract’s pricing rules lets departments sharing a model account for their own consumption.

![Selecting and managing models in KT Token Factory](/assets/images/posts/aws-upstage-year-end/08.jpg)

The speaker described prepaid credits for budget planning and postpaid or committed arrangements for other customers. With multiple providers, the records also help trace which kinds of work account for spending.

![How KT tracks usage and bills customers](/assets/images/posts/aws-upstage-year-end/185351.jpg)

## Controlling agent calls on AWS

The AWS speaker described checking permissions and budgets before a call, blocking requests beyond the limit, choosing an allowed model and handling retries.

![Managing agent workloads on AWS](/assets/images/posts/aws-upstage-year-end/11.jpg)

An internal Amazon software task comparison measured elapsed time and cost per completed task. Faster models could be more expensive. After KT’s talk on individual requests, I could see why the AWS comparison grouped several calls under one task.

![Comparing task completion time and cost](/assets/images/posts/aws-upstage-year-end/190350.jpg)

## A worked example from paper review

In [the research review work I presented at AWS Community Day](/en/2026/12/08/aws-community-day-biomedical-research-agents/), an agent might retrieve more evidence or revisit a conclusion. Suppose we check ten claims in a paper and revisit three of them once. That is thirteen calls for ten claims.

At a constant average cost per call, the extra checks would increase the total by 30%. In practice, the model and context length can also change. I would keep the original request, reason for each retry and final verdict together under each paper and claim so that a comparison across models captures both quality and cost.

We ended with a quiz on the talks. Thank you to the speakers and the AWS and Upstage teams for sharing their experience.
