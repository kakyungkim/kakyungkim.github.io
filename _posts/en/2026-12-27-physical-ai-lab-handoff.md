---
layout: single
published: true
event_review: true
title: "Physical AI Hackathon Korea 2026, building Lab Handoff with smart glasses"
date: 2026-12-27 01:00:00 +0900
lang: en
ref: physical-ai-lab-handoff
categories: [Life Science, Research & Community]
tags: [Physical AI, Rokid, Agora, Lab Handoff, Hackathon, Research Automation]
permalink: /en/2026/12/27/physical-ai-lab-handoff/
excerpt: "At Physical AI Hackathon Korea, I built Lab Handoff to help researchers pick up interrupted work. This recap covers the Rokid and Agora workshops, my trials with pens and a cup, other teams’ demos and the awards."
header:
  teaser: /assets/images/posts/physical-ai-lab-handoff/02-rokid.jpg
  og_image: /assets/images/posts/physical-ai-lab-handoff/02-rokid.jpg
---

{% include lang-switch.html %}

I’d been wondering what recent advances in multimodal AI could mean for researchers working at the bench. On December 6, I joined Physical AI Hackathon Korea in Seoul, and built a tool for lab handoffs. Agora and Rokid hosted the event in partnership with GenAI Fund and BeyondPilot.

The [challenge](https://luma.com/wjdcuwk4) was to build and demonstrate a working application with smart glasses and voice AI in a single day. We spent the morning exploring applications and working through developer examples. In the afternoon we built our projects and took turns presenting them.

![Opening session at Physical AI Hackathon Korea in Seoul](/assets/images/posts/physical-ai-lab-handoff/21-opening.jpg)

## Connecting what the wearer sees with what they ask

The organizers covered museum tours, live translation and captions, speaker notes and navigation. I especially liked the museum example. Visitors could keep looking at an exhibit while listening to commentary about it.

One speaker pointed out that local developers often know where visitors get lost and what kind of help they need. When choosing my project, I thought about a place I know well, the lab, and the moments when I have to put something down to reach for a notebook.

### Rokid’s display and app development tools

Rokid introduced AIUI Studio and showed how glasses can display translations or speaker notes. A listener could read captions while looking at the person speaking. A presenter could check the next line while facing the audience. Suggested applications for Korea included identifying constellations and helping someone at a grill.

![Rokid introducing AIUI Studio](/assets/images/posts/physical-ai-lab-handoff/05-studio.jpg)

### Agora’s voice agent workshop

Agora traced a request from the glasses’ microphone and camera through a real-time channel to a voice agent and back to the wearer. The workshop compared a pipeline combining speech recognition, a language model and speech synthesis with a real-time voice model.

In one demo, the presenter took a photo of a directory and asked which way to go. The agent said to turn left. Asked for the floor, it answered “Level 2” from the same image. In the exercise we edited a prompt on a laptop so the wearer would hear two options.

![Asking for directions and a floor number from the same image](/assets/images/posts/physical-ai-lab-handoff/06-vision.jpg)

### Developer programs at GenAI Fund and BeyondPilot

Kai Yong Kang from GenAI Fund and BeyondPilot discussed early-stage investment and enterprise AI adoption. He showed how developers could explore problems that companies want to solve and share their work with developer communities across Asia.

The organizers assigned 30% to the idea and innovation, 20% each to AI and hardware integration and potential impact, and 15% each to technical execution and demo quality. Entries were due at 4:30 p.m. with a GitHub link and a one-minute demo video. Presentation order followed submission order.

![The organizers’ scoring criteria](/assets/images/posts/physical-ai-lab-handoff/111914.jpg)

![Submission requirements and presentation order on the day](/assets/images/posts/physical-ai-lab-handoff/111949.jpg)

During Q&A, someone asked what to do if another participant had the same idea. The advice was to specify who would use the feature, where and under what circumstances.

## Building Lab Handoff for the next researcher

With both hands occupied, I often end up writing my notes later. Even when the final result is the same, the timing and order of changes can affect what I check next. I wanted to capture those details as they happened.

My teammates and I shared one pair of glasses and worked on individual projects. My initial plan was so ambitious that I had no idea where to start. As we discussed how little equipment we had at the venue, the organizers’ recycling example made sense. We could test it with objects right there in the room. I decided to narrow my own project to a handoff I could simulate with materials on hand.

I wanted the next researcher to know what I had observed and what still needed checking if I had to step away.

![The Rokid glasses we shared](/assets/images/posts/physical-ai-lab-handoff/02-rokid.jpg)

I could take photos and dictate observations through the glasses, then review them in Hi Rokid on my phone. I particularly enjoyed being able to describe a change without putting down what I was holding.

### A simulated experiment with ink and paper

There was no lab equipment at the venue. The way litmus paper changes color gave me an idea for a visible change I could track over time. I couldn’t find a water-based pen, so I used two pens I had with me. I made one dot with each on a paper towel and watched the ink spread as the towel absorbed water.

![One mark from each pen on a paper towel](/assets/images/posts/physical-ai-lab-handoff/22-ink-test.jpg)

After 30 seconds, ink from only one of the pens had spread upward. If that pattern held, a colleague reading my notes might be able to identify which pen had made an unknown mark.

![The ink marks photographed 30 seconds apart](/assets/images/posts/physical-ai-lab-handoff/08-ink.jpg)

I made reference dots A and B, then added a third dot, X, with one of the pens and kept its identity hidden for the test. To my surprise, all three looked alike through the glasses. The note in Hi Rokid also recorded that the spread was hard to distinguish.

![A frame from the later study video describing the three-dot trial](/assets/images/posts/physical-ai-lab-handoff/23-wear.jpg)

The answer key later showed that X and B came from the same pen. An entry saying only “X matched B” would suggest that I had identified it from the ink pattern. I saved the inconclusive observation separately from the answer I learned later.

![The phone note and the notebook view for a colleague, compared in the study slides](/assets/images/posts/physical-ai-lab-handoff/24-observation.jpg)

### A return checklist and the contents of a cup

Since the ink patterns varied, I switched to a red and a black marker that I could distinguish at a glance. I imagined checking a kit before returning it to the lab.

I photographed the clear cup with just the black marker and took another photo two minutes later after adding the red one. I told the assistant that the kit required one of each color. It said I could return the kit if both were present. That conditional answer left me unsure whether it had counted the markers in the image.

![The two photos and the conditional reply, paired for the post-event study session](/assets/images/posts/physical-ai-lab-handoff/25-markers.jpg)

In the morning demo, one directory photo was enough for both directions and floor information. The contents of a cup can change during a conversation. I decided to check separately whether the assistant remembered the latest instruction and what it could see.

At 16:10 I changed the instruction to **leave only the red marker in the cup**. The assistant remembered the change. Asked where the black marker was, it described it as inside the cup in one image and held in someone’s hand beside the cup in another.

![Different answers about the black marker after the request changed](/assets/images/posts/physical-ai-lab-handoff/13-request.jpg)

I couldn’t confirm from the replies that only the red marker remained, so I left the task open. My 16:21 handoff note captured the final instruction and asked the next person to look inside the cup.

![The handoff asks the next person to check inside the cup](/assets/images/posts/physical-ai-lab-handoff/14-reply.jpg)

### From a voice memo to a notebook for colleagues

I also tested resuming an interrupted task. I dictated that I had checked the label and still needed to attach the result photo. When I asked later in the same conversation, the assistant correctly distinguished the two steps. It could answer from what I had already said. Checking the cup required interpreting a fresh image.

![R-19 distinguishes the completed label check from the pending photo](/assets/images/posts/physical-ai-lab-handoff/11-resume.jpg)

My first notebook screen was a mock-up for the video. For a colleague to use it, I needed a way to save and retrieve real notes. I built a local notebook in Python and SQLite and checked that an entry saved in one browser tab appeared in the colleague’s view in another.

I reviewed the conversations and photos in Hi Rokid and manually entered the notes. The [public notebook](https://kakyungkim.github.io/physical-ai-lab-notebook/study/notebook.html) contains seven entries from three on-site runs. I added the side-by-side comparison of the one-marker and two-marker photos later for a study session.

![A later diagram of the on-site workflow, including manual entry](/assets/images/posts/physical-ai-lab-handoff/15-workflow.jpg)

I represented my team and presented Lab Handoff in English to the international organizers. My pitch included the ink trial that didn’t work as expected and the handoff note I was able to leave after switching to markers.

## Other teams’ presentations and demos

### FAMILIAR and a virtual pet

The FAMILIAR team proposed choosing a pet’s appearance and voice on a phone and seeing its expressions and reactions through the glasses. Their slides also imagined two pets greeting each other when their owners met. The phone handled setup, leaving the glasses for interactions with the pet.

![FAMILIAR’s proposed setup and interactions](/assets/images/posts/physical-ai-lab-handoff/165752.jpg)

### Round, a gauge inspection tool from Rounds

Rounds demonstrated reading a gauge and checking the value against its limits. To manage heat, the glasses took a still photo only when a reading was needed. The inspection results could be exported as a CSV file.

I especially liked the prompt to move closer when a digit was hard to read. In my marker trial, a prompt to take a photo from directly above the cup might have helped resolve the uncertainty on the spot.

![Team Rounds presenting hands-free gauge inspection](/assets/images/posts/physical-ai-lab-handoff/16-round.jpg)

### Smartphone assembly on a desk

Another presenter moved physical cards to manipulate a 3D model. Markers on the desk anchored virtual parts, and the slides broke smartphone assembly into five steps. I liked being able to explore where a component belonged by moving a physical object on the work surface.

![Physical markers anchoring a 3D model](/assets/images/posts/physical-ai-lab-handoff/170838.jpg)

The examples also included a robotic arm and a gallery. The app used models converted and packaged in advance. The presenter proposed letting designers load their own STL or GLB files directly while working on a design.

![The smartphone example and plans for direct file import](/assets/images/posts/physical-ai-lab-handoff/17-3d.jpg)

### ROAD AGENT and road inspection

Team 14, ROAD AGENT, showed a workflow for analyzing a single road photo with GPT-4o and marking a suspected defect. Rounds needed a reliable number. Here the useful output was a location an inspector could revisit.

![ROAD AGENT’s steps for analyzing a road image](/assets/images/posts/physical-ai-lab-handoff/172108.jpg)

### Calling for help in an emergency

A team working on emergency assistance described feeling unsafe while walking at night. Their point resonated with me. Even when you know the number to call, it can be difficult to get your phone out and explain where you are. They introduced a demo filmed outdoors that day.

## Awards and the next experiment

I had to leave for an evening commitment and missed the last talks. Reading the recaps from [GenAI Fund](https://genaifund.ai/2026/12/14/physical-ai-hackathon-korea-2026-recap/) and [BeyondPilot](https://beyondpilot.ai/blog/physical-ai-hackathon-korea-2026-recap-beyondpilot), I was pleased to see that Rounds had won a Cool Hack Award.

The organizers named SIGHT SOS for emergency assistance, Factory HUD for voice control of a robotic factory, and Harmonia for virtual smartphone assembly and disassembly as the winning projects. The other Cool Hack Awards went to megamind for live captions of group conversations and Bread Town, an AR game that uses head movements to collect bread characters.

It was fun to finally try smart glasses and dictate observations while both hands were busy. With the same hardware, one team helped people check small digits and another showed them how to assemble parts. I’m curious how useful my notes will be to the people who read them.

I’d like to develop Lab Handoff further and test whether a colleague can resume an experiment from the handoff note alone. For the marker task, I’d compare what readers of the full conversation and readers of the note check first, and how often each needs to ask the original researcher for clarification.

### Study materials and code updated after the event

I made the [study deck and 1:56 video](https://kakyungkim.github.io/physical-ai-lab-notebook/study/) after the hackathon using photos and notes from the day. The ink trial starts at 0:11, the return check at 1:01 and the conflicting answers about the black marker at 1:36.

![Illustration made for the later study session](/assets/images/posts/physical-ai-lab-handoff/03-handoff.jpg)

The [GitHub repository](https://github.com/kakyungkim/physical-ai-lab-notebook) includes the revised code and instructions for running it locally. The [60-second video with Korean narration and English subtitles](https://kakyungkim.github.io/physical-ai-lab-notebook/assets/lab-handoff-60s.mp4) is a shorter edit of the study video.

Thank you to the Agora and Rokid organizers, GenAI Fund, BeyondPilot, One Degree Labs and Team. HUMAN for making it possible to try the glasses and build with them.

![The walk past COEX on the way to the hackathon](/assets/images/posts/physical-ai-lab-handoff/26-morning.jpg)

![Lights at dusk near COEX](/assets/images/posts/physical-ai-lab-handoff/27-dusk.jpg)
