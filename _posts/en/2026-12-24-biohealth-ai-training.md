---
layout: single
published: true
event_review: true
title: "How healthcare teams applied AI training to screening data, trial protocols and clinical research"
date: 2026-12-24 00:07:00 +0900
lang: en
ref: biohealth-ai-training
categories: [Life Science, Research & Community]
tags: [Healthcare AI, Biohealth, Clinical Trials, Training]
permalink: /en/2026/12/24/biohealth-ai-training/
excerpt: "A Seoul forum on clinical documentation, screening records, protocol changes and teaching from a chest CT study."
header:
  teaser: /assets/images/posts/biohealth-ai-training/photo-000.jpg
  og_image: /assets/images/posts/biohealth-ai-training/photo-000.jpg
---

{% include lang-switch.html %}

On December 3, I attended a forum at EL Tower in Seoul on AI training for biotech and healthcare professionals. After an opening talk on clinical documentation, training providers explained how they worked with employers. Participants then discussed health screening records, trial amendments and research using chest CT.

I took the [Biohealth AX Executive Strategy Program](/en/2026/12/24/biohealth-ax-strategy/) on August 31 and September 1 as part of the same initiative. Participants had discussed who could authorize the use of company data with AI tools. At the December forum, KMI showed how a researcher could request screening data and evaluate a model within the approved scope.

[![At the venue](/assets/images/posts/biohealth-ai-training/photo-000.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-000.jpg)
*At the venue*

## Individual preferences in clinical notes

The opening speaker described how clinicians wanted different details and ordering in their notes, even for the same consultation. Dr. Pencil allowed clinicians to adapt the output to their usual format. When they started recording also mattered. The speaker’s estimates of how many users might find the tool suitable did not measure adoption or time saved.

[![Why clinicians wanted different note formats](/assets/images/posts/biohealth-ai-training/photo-002.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-002.jpg)
*Why clinicians wanted different note formats*

This reminded me of automating genomic test reports. When an entry is missing, the first step is to distinguish a result that was never available from one that was lost while generating the report.

Professor Kim’s DoctorPencil example made me think about two reasons a clinician might edit a note. If recording starts after the patient has described the main symptom, changing the template won’t recover that information. If the audio is complete but the clinician always rearranges the sections, the template may need adjusting.

The speaker proposed a three-week window for reviewing an AI adoption decision.

[![Professor Kim’s proposed timeline for reviewing an AI tool](/assets/images/posts/biohealth-ai-training/scene-103909.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-103909.jpg)

## A 90-day pilot for companies

The Korea Human Resource Development Institute for Health and Welfare reported a target of 210 trainees and 22 responses to a needs assessment. It proposed a 90-day pilot in which companies would choose a task to try at work. The target and the survey responses describe different stages of the program. Neither tells us how many employers subsequently changed a process.

[![What a company could test in 90 days](/assets/images/posts/biohealth-ai-training/photo-003.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-003.jpg)
*What a company could test in 90 days*

The proposed sequence was to identify a problem at work, test a change and decide whether to extend it. For example, a clinician may learn to generate a draft during training. A follow-up 90 days later could establish how often the clinician still needs to make the same edits.

[![Proposed follow-up from training through a 90-day trial](/assets/images/posts/biohealth-ai-training/scene-110018.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-110018.jpg)

## From coursework to company projects

The Korean Standards Association ran practical sessions on medical device software and pharmaceutical process data. Of the 23 people in the two cohorts that had finished by late November, 22 completed the course. Company consultations identified 16 potential improvements. The other 36 of the 59 participants were still in training.

[![From coursework to company projects](/assets/images/posts/biohealth-ai-training/photo-004.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-004.jpg)
*From coursework to company projects*

Five of the 16 projects concerned infrastructure and data, five involved digitizing work, four addressed AI use and two concerned strategy and governance. For some companies the first practical step was to get records into a usable digital form.

[![The 16 projects identified through company consultations](/assets/images/posts/biohealth-ai-training/scene-112414.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-112414.jpg)

## Designing regional courses around attendance barriers

The regional training provider asked employers which skills they needed and what prevented staff from attending. The answers informed course content and location. Across five cohorts, 124 of 129 selected trainees completed courses covering topics such as drug discovery and device regulation. Of the graduates, 117 answered the satisfaction survey. Unlike the earlier figures, these counts cover all five cohorts.

[![Designing regional courses around attendance barriers](/assets/images/posts/biohealth-ai-training/photo-005.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-005.jpg)
*Designing regional courses around attendance barriers*

The 117 respondents rated the courses 4.66 out of 5 on average. The initial survey explored access barriers, while the later survey measured satisfaction among graduates.

## Following one person across screening centers

At KMI, the team linked annual health screening records across centers. A change in a person’s result can reflect a change in test names or units. Comparing the original entries helps separate a documentation difference from a change in health.

I faced a similar problem when pooling genomic test results across hospitals. Keeping each original code alongside its mapping makes an unexpected result easier to trace.

[![Following one person across screening centers](/assets/images/posts/biohealth-ai-training/photo-006.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-006.jpg)
*Following one person across screening centers*

### From a screening appointment to an approved study

KMI’s KICS platform connects booking, questionnaires, registration, testing, interpretation, reporting and follow-up. A sample may be collected on one date and reviewed on another. A comparison across years depends on which date the study uses.

[![How KICS connects records from booking to follow-up](/assets/images/posts/biohealth-ai-training/scene-115216.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-115216.jpg)

KMI separates operational records from the research database. Once a project is approved, the team extracts the permitted data. Researchers can then use GPUs in an internal environment to train and evaluate models. A study requiring repeat measurements of the same test will have a different denominator from the center’s annual screening volume.

[![From approved data to GPU training and evaluation](/assets/images/posts/biohealth-ai-training/scene-115512.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-115512.jpg)

### Checking the written assessment against test results

KMI described a pilot that compared test results with written assessments to flag possible inconsistencies. Training projects also included retinal images, chest radiographs and an agent that retrieved evidence from internal documents.

[![KMI AI Challenge projects in imaging and document retrieval](/assets/images/posts/biohealth-ai-training/scene-115748.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-115748.jpg)

A flag calls for review. It does not tell us whether the reviewer ultimately needed to correct the report.

At the [NAVER Healthcare keynote on December 17](/en/2026/12/24/biohealth-future-talent/#naver-healthcare), I saw a related use of longitudinal records. KMI made them available for research, while NAVER’s in-house clinic used a patient’s past reports to prepare for the next consultation.

## Site-specific MRI schedules after a protocol amendment

A proposal from Trial Informatics used a hypothetical change to the window for a follow-up MRI. Before rescheduling a visit, a coordinator needs the effective date and the sites covered by the amendment. The proposed screen placed both versions beside page references and flagged details the source could not establish.

[![Site-specific MRI schedules after a protocol amendment](/assets/images/posts/biohealth-ai-training/photo-001.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-001.jpg)
*Site-specific MRI schedules after a protocol amendment*

Previously acquired images raised another question. If a team reviews a scan again, which protocol version applied when it was acquired? The proposed workflow had a reviewer check the source, update the checklist and record the version and reviewer together.

[![A hypothetical amendment and the questions it raises for prior scans](/assets/images/posts/biohealth-ai-training/scene-120924.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-120924.jpg)

The proposed evaluation compared the AI table with a human reference. It checked for missed changes, citations to the right passage and flags on unresolved questions. Even a correct quotation can lead to a scheduling error if the tool invents the effective date.

[![Three checks against a human reference table](/assets/images/posts/biohealth-ai-training/scene-121127.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-121127.jpg)

## Teaching from a multicenter chest CT study

One trainee applied the course to a study predicting lung function from chest CT scans collected at multiple hospitals. He presented the research at a scientific meeting, taught clinicians and mentored other trainees. This made a project from one cohort available as a teaching case for the next.

[![Teaching from a multicenter chest CT study](/assets/images/posts/biohealth-ai-training/photo-008.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/photo-008.jpg)
*Teaching from a multicenter chest CT study*

At Jeonbuk National University Hospital, the speaker taught residents and clinicians how to use generative AI at work. He also mentored seven cohorts across four professional courses in 13 sessions.

[![Mentoring across four professional training programs](/assets/images/posts/biohealth-ai-training/scene-122239.jpg){: width="740" }](/assets/images/posts/biohealth-ai-training/scene-122239.jpg)

## Conversations after the keynote and over lunch

After the keynote, I spoke with Professor Kim of Konyang University Hospital about my work in data analysis and what I wanted to do next. He pointed out that AI can help one person take on tasks that once required a team. He also offered advice on potential commercial applications of AI.

It was a pleasure to catch up with people I’d met over the summer and enjoy a good meal together. I appreciated the warm welcome from the training staff.

I was particularly struck by the progression from trainee to mentor. Someone who has worked with chest CT scans from several hospitals can tell the next researcher where difficulties arose and how the team handled them. That exchange gives colleagues who never attended the original course a chance to benefit from it.

This summer the organizers gave us “AX 전략 마스터클래스.” At the forum I received “최재붕의 AI 트렌드 2027” and “AI는 어떻게 기업의 무기가 되는가.” Thank you for choosing books so relevant to my work. I look forward to reading them.

[![The two books I received at the December forum](/assets/images/posts/biohealth-ai-training/books-20261203_131948.jpg){: width="430" }](/assets/images/posts/biohealth-ai-training/books-20261203_131948.jpg)

Later that day at [Oracle Clinical Forum Seoul](/en/2026/12/23/oracle-clinical-forum-seoul/), a medical writer showed how to separate actual tests from calculated outcomes in an AI draft. The earlier proposal dealt with deciding which sites should act when a schedule changes.

Thank you to the speakers and the teams who designed these programs.

Related post [Biohealth Future Talent Forum and Academy](/en/2026/12/24/biohealth-future-talent/)
