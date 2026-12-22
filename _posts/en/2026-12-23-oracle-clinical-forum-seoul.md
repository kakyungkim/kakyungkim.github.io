---
layout: single
published: true
event_review: true
title: "Oracle Clinical Forum Seoul 2026 on trial design, data management and AI in medical writing"
date: 2026-12-23 09:00:00 +0900
lang: en
ref: oracle-clinical-forum-seoul
categories: [Life Science, Research & Community]
tags: [Oracle Clinical Forum, Clinical Trials, Clinical Data Management, RWD, Medical Writing, Biomarkers, Healthcare AI]
permalink: /en/2026/12/23/oracle-clinical-forum-seoul/
excerpt: "Six talks covered claims research, site assessments, review records, supply planning, AI-assisted protocol writing and biomarker-guided trials. A worked example separates measurements from endpoints."
header:
  teaser: /assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg
  og_image: /assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg
---

{% include lang-switch.html %}

I attended Oracle Health and Life Sciences Clinical Forum Seoul at Oracle Korea’s offices in ASEM Tower on December 3. The six afternoon talks covered research using health insurance claims, clinical trial management, data review, supplies and budgets, AI in medical writing and biomarker-guided trial design.

Having led genomic analyses for multicenter trials, I was particularly interested in a case where all the expected data were present, yet sites kept asking how to perform the assessment. Those questions rarely reach the analyst who receives the final table.

<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="/assets/images/posts/oracle-clinical-forum-seoul/hall.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/oracle-clinical-forum-seoul/hall.jpg" alt="The forum lobby" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/oracle-clinical-forum-seoul/badge.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/oracle-clinical-forum-seoul/badge.jpg" alt="My badge and stationery at Oracle Clinical Forum Seoul" style="width:100%;height:auto"></a>
</div>

*The forum lobby and my conference badge*

## Prescription patterns in health insurance claims

Sang Won Park of LSK Global PS presented a ten-year study of 5-ASA prescribing in patients newly diagnosed with ulcerative colitis. The team grouped patients by average daily prescribed dose during the first three months and by formulation, then compared the groups by year.

[![Sang Won Park on using real-world data for research](/assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg)
*Sang Won Park on using real-world data for research*

Two charts presented the same data. One showed patient counts and the other showed the proportion in each prescription group by year. A group can grow in absolute numbers and still account for a smaller share if the total population grows faster.

[![Annual counts and proportions by 5-ASA prescription group](/assets/images/posts/oracle-clinical-forum-seoul/prescriptions.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/prescriptions.jpg)
*Annual counts and proportions by 5-ASA prescription group*

Park also discussed desmopressin prescribing for nocturia. In both examples, the claims captured prescribing. Studying actual use or symptom changes would require identifying another source of information.

## A complete dataset and repeated questions about visual acuity

Areum Kang of GC Biopharma compared risks a project manager can anticipate at design time with those that emerge during monitoring. In a multinational trial with a pathology endpoint, the team consulted pathologists and prepared assessment guidance and internal quality criteria in advance.

[![Areum Kang on the role of a clinical project manager](/assets/images/posts/oracle-clinical-forum-seoul/pm.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/pm.jpg)
*Areum Kang on the role of a clinical project manager*

In another study, visits were on schedule, no visual acuity measurements were missing and queries were being resolved on time. During monitoring, however, questions about the assessment procedure kept coming up. The project team developed worksheet guidance and provided training for the sites.

[![A recurring question that the routine operational metrics missed](/assets/images/posts/oracle-clinical-forum-seoul/vision.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/vision.jpg)
*A recurring question that the routine operational metrics missed*

The questions alone cannot establish that sites measured vision differently. They do show why I would group queries by topic as well as measuring time to resolution. I would also compare how often the same question came up before and after the new guidance.

## Documenting why a change was accepted

Tae-woong Jang of LSK Global PS discussed clinical data management across patient reports, central laboratories, imaging and wearable devices.

[![Tae-woong Jang on clinical data management in the age of AI](/assets/images/posts/oracle-clinical-forum-seoul/cdm.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/cdm.jpg)
*Tae-woong Jang on clinical data management in the age of AI*

A system can log who changed a value, when and what the previous value was. To understand the review, I also need the evidence the reviewer consulted and the reason for accepting the change. The discussion extended to outsourced work, including who checks a vendor's decisions and how frequently.

[![The process, evidence and oversight involved in a data review](/assets/images/posts/oracle-clinical-forum-seoul/review.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/review.jpg)
*The process, evidence and oversight involved in a data review*

In his recap, Oracle’s SungHoon KO recalled switching between systems to reconcile records as a clinical data manager. He asked attendees which tasks they wanted to spend less time on and where they would put that time instead.

Reanalyzing a specimen can leave a genomics team with several versions of the results. I’d start by automating the comparison and displaying the differences alongside the source records. Reviewers could then spend more time investigating why a result changed and deciding which version to use in the final report.

## Will the kits arrive by the next visit?

Brendan Cox of Oracle illustrated trial supply planning in Fusion. On Monday, a site requests 12 kits for Thursday. Having enough stock is only part of the answer. The dispatch date and estimated delivery date determine whether the visit can proceed as planned.

[![A kit request, stock check, dispatch and delay notification](/assets/images/posts/oracle-clinical-forum-seoul/kits.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/kits.jpg)
*A kit request, stock check, dispatch and delay notification*

The example showed how recording dispatch updates the expected arrival date. If delivery slips past Thursday, the supply lead gets an alert and can look for alternatives before the visit.

A separate budget example added a $150 test for each of 200 participants, increasing testing costs by $30,000. For a real amendment, I would first check how many participants had already completed the affected visit.

## Four tests in an AI-generated schedule of activities

Dr. Yoona Hong, CEO of Mediwrico, spoke about using AI to draft clinical trial protocols. She showed how a medical writer checks whether the visit schedule calls for the right measurements to assess the trial’s endpoints.

[![Yoona Hong on using AI to draft clinical trial protocols](/assets/images/posts/oracle-clinical-forum-seoul/protocol.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/protocol.jpg)
*Yoona Hong on using AI to draft clinical trial protocols*

The AI listed four tests for change in weight, percentage change in weight, change in BMI and whether weight fell by at least 5%. Sites need to measure weight at specified visits and obtain height for BMI. The protocol defines the reference and follow-up points used to calculate the endpoints.

[![The four proposed tests and the measurements the writer identified](/assets/images/posts/oracle-clinical-forum-seoul/weight.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/weight.jpg)
*The four proposed tests and the measurements the writer identified*

I tried the example with two hypothetical weights of 80 kg at baseline and 76 kg at follow-up.

| Endpoint | Calculation | Result |
|---|---|---|
| Weight change | 76 - 80 | -4 kg |
| Percentage change | (76 - 80) / 80 x 100 | -5% |
| Loss of at least 5% | Compare the 5% loss with the threshold | Yes |

Changing the criterion to more than 5% reverses the last answer. I would include this boundary case when reviewing the logic of an AI-generated draft.

[![Reusing terminology and scheduling rules in the next drafting task](/assets/images/posts/oracle-clinical-forum-seoul/rules.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/rules.jpg)
*Reusing terminology and scheduling rules in the next drafting task*

Hong saved the correction as a writing rule to supply with the next task. In my own research agents, I would also rerun the example after an update to see whether the error returns.

## Biomarkers and treatment assignment

Hyojin Park of GlobalData Healthcare Korea discussed challenges at different stages of development, from dose selection in early studies to recruitment in phase two and increasingly complex assessments in phase three.

[![Hyojin Park on global trends in clinical trials](/assets/images/posts/oracle-clinical-forum-seoul/trials.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/trials.jpg)
*Hyojin Park on global trends in clinical trials*

In I-SPY 2, biomarkers define patient groups and accumulating outcomes inform future treatment assignment probabilities. RECOVERY illustrated how enrollment and data collection can fit into routine care. The two platform trials illustrated different design decisions.

[![Trial design options for challenges at each phase](/assets/images/posts/oracle-clinical-forum-seoul/phases.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/phases.jpg)
*Trial design options for challenges at each phase*

For a biomarker that informs assignment, I would also ask when the result becomes available. Measuring turnaround from receipt in the lab leaves out the time between specimen collection and delivery. The clinical team needs to account for that interval when scheduling the next visit.

Thank you to Seonggyu Kim and the Oracle team for putting the program together, and to all six speakers for sharing examples from their work.
