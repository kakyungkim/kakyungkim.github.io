---
layout: single
published: true
event_review: true
title: "iCReaT seminar on electronic data capture, decentralized studies and wearable data"
date: 2026-12-23 09:00:00 +0900
lang: en
ref: icreat-clinical-data
categories: [Life Science, Research & Community]
tags: [iCReaT, EDC, Clinical Research, Wearables, CDISC, Healthcare AI]
permalink: /en/2026/12/23/icreat-clinical-data/
excerpt: "A hybrid study completed all 90 remote visits but received 88 of 90 expected diaries. The iCReaT seminar also covered form revisions, clinical terminology and tracing an analysis back to the original readings."
header:
  teaser: /assets/images/posts/icreat-clinical-data/lobby.jpg
  og_image: /assets/images/posts/icreat-clinical-data/lobby.jpg
---

{% include lang-switch.html %}

On December 1, I attended the iCReaT seminar at the Catholic University of Korea's Omnibus Park. We looked at electronic data capture (EDC) for investigator-led research, decentralized studies and a demonstration of data collection using a Galaxy Watch.

<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="/assets/images/posts/icreat-clinical-data/approach.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/icreat-clinical-data/approach.jpg" alt="On the way to the seminar at the Catholic University of Korea" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/icreat-clinical-data/campus-map.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/icreat-clinical-data/campus-map.jpg" alt="The Omnibus Park directory and scale model" style="width:100%;height:auto"></a>
</div>

*On the way to the seminar and the directory at Omnibus Park*

When I worked on multicenter genomic studies, reconciling different test codes and units took time. I was particularly interested in what researchers could resolve while designing the forms.

<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center">
<a href="/assets/images/posts/icreat-clinical-data/lobby.jpg" style="flex:16 1 300px"><img src="/assets/images/posts/icreat-clinical-data/lobby.jpg" alt="Christmas display in the Omnibus Park lobby" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/icreat-clinical-data/venue.jpg" style="flex:9 1 169px"><img src="/assets/images/posts/icreat-clinical-data/venue.jpg" alt="The iCReaT seminar at Omnibus Park" style="width:100%;height:auto"></a>
</div>

*Christmas display in the lobby and the iCReaT seminar entrance*

## Comparing EDC systems and reviewing form changes

Professor Seunghoon Han shared feedback from 21 users. Twelve mentioned data queries. One suggestion was to show the original entry, query, reply and correction together. Ten mentioned setting up forms and rules, and eight mentioned cleaning exported data. The questions had different response conditions, so I would hesitate to rank priorities by these counts.

[![Professor Seunghoon Han welcoming participants](/assets/images/posts/icreat-clinical-data/han.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/han.jpg)
*Professor Seunghoon Han welcoming participants*

The operational review also had several denominators. Excluding test and demonstration projects left 524 studies at the start of the year. Query status was available for 256 and turnaround time for 199. Before extending a finding about turnaround time to all studies, I would want to know why timing information was missing for the others.

Professor Han showed how Castor Form Sync compares a test environment with production and identifies records affected by a change to a blood collection date field or a validation rule. Oracle's Study Design Delta report compared versions of a design. Veeva Studio illustrated version control for participant casebooks.

[![Professor Han's example of reviewing form changes and affected records in Castor](/assets/images/posts/icreat-clinical-data/form-sync.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/form-sync.jpg)
*Professor Han's example of reviewing form changes and affected records in Castor*

The original dates may stay the same while a revised calculation changes the interval in the export. I would retest the same cases before and after the change and check which rows actually changed.

During the discussion, a practitioner described drafting a case report form with AI. Turning the draft into a working form still required setting visit-specific fields, required entries and exceptions. For my own work on research agents, I liked the suggestion to time the whole process through review, corrections and retesting.

## Remote visits and diary entries in a hybrid study

Professor Han outlined plans for iCReaT to help researchers translate visit schedules into forms and turn source data into research variables. AI-assisted drafting of forms and analysis plans was part of the roadmap.

All 30 men in a 42-day pilot in 2025 completed the study. All 90 scheduled remote visits took place. The team received 88 of 90 expected fatigue diaries. Counting visits alone would have missed the two missing diaries. Without an in-person-only comparison group, the pilot could not establish whether remote visits reduced attrition.

[![The pilot tracked remote visits, fatigue diaries and participants completing the study separately](/assets/images/posts/icreat-clinical-data/visits.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/visits.jpg)
*The pilot tracked remote visits, fatigue diaries and participants completing the study separately*

In a thermometer example, participants confirmed the person and measurement occasion before submitting a reading from the app. If a researcher requested another reading, retaining both values and the reason for choosing one would let an analyst reconstruct the decision.

### A day without a watch

A separate hypothetical example used 3,000 steps on day one and 6,000 on day three. The participant did not wear the watch on day two.

[![Two ways to handle a day without a recorded step count](/assets/images/posts/icreat-clinical-data/steps.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/steps.jpg)
*Two ways to handle a day without a recorded step count*

| Days included | Calculation | Interpretation |
|---|---|---|
| Two observed days | (3,000 + 6,000) / 2 | 4,500 steps per observed day |
| Three days assuming zero on day two | (3,000 + 0 + 6,000) / 3 | 3,000 steps under that assumption |
| Three actual days | Activity on day two is unknown | The mean cannot be determined |

A delayed upload is a different situation. The device may still hold that day's record. Recording the reason for a gap tells the team whether a later upload could change its daily summary.

## From clinical records to analysis variables

Researcher Lee from the Korea National Institute of Health traced systolic blood pressure from collection to analysis. A reading of 120 mmHg at baseline and 110 mmHg at week four gives a change of -10 mmHg.

[![Researcher Lee introducing iCReaT](/assets/images/posts/icreat-clinical-data/lee.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/lee.jpg)
*Researcher Lee introducing iCReaT*

| Stage | Information in the example |
|---|---|
| Collection design (CDASH) | Systolic blood pressure, units and a numeric range at each visit |
| Standardized observations (SDTM) | SYSBP and the two visit readings of 120 and 110 |
| Analysis data (ADaM) | BASE 120, AVAL 110 and CHG -10 |

An unexpected sign would prompt me to check the baseline visit and the order of subtraction. In longitudinal genomics, I would also want to see whether a table orders specimens by collection date or by report date.

[![What each device can capture and make available to a study](/assets/images/posts/icreat-clinical-data/watch.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/watch.jpg)
*What each device can capture and make available to a study*

Lee demonstrated how participants could consent and transfer heart rate, sleep and activity data from a Galaxy Watch to a study app. A common question was whether people could use their own watches. A device may provide a heart rate summary without exposing the underlying signal. That distinction determines what a research team can recalculate.

## Questions about terminology and AI

One attendee asked how to handle new terms that keep appearing after a mapping is complete. Lee described using AI to suggest five candidate terms for review by nurses and other experts. The team was also studying how to represent and exchange sensor data.

A question about responsibility for errors clarified the scope of the platform. At the time of the seminar, iCReaT supported data collection, management and descriptive statistics. Individual teams exported the data for final analysis. The discussion did not settle liability for particular errors.

In my own research agents, I would like reviewers to see the original field definition, unit and visit alongside suggested matches. These details help a reviewer decide whether two similarly named variables can be combined.

Thank you to the organizers, speakers and participants who shared their experience.

[Seminar program in Korean](https://crbio.or.kr/kr/offline_edu/offline_edu_view.html?offline_edu_uid=64)

[![Certificate of completion from CheongRam Bio Academy](/assets/images/posts/icreat-clinical-data/certificate.jpg){: width="370" }](/assets/images/posts/icreat-clinical-data/certificate.jpg)
