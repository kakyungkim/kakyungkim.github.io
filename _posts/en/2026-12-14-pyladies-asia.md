---
layout: single
title: "Exploring marimo and AI review at PyLadies Asia 2026"
date: 2026-12-14 10:00:00 +0900
lang: en
ref: pyladies-asia
categories: [AI & Tooling, Research & Community]
tags: [PyLadies, Python, marimo, AI Agents, Computer Vision]
permalink: /en/2026/12/14/pyladies-asia/
excerpt: "Field notes from Seoul on sharing analyses in marimo, reading handwritten work logs and checking an AI agent’s calculations."
header:
  teaser: /assets/images/posts/pyladies-asia/venue.jpg
  og_image: /assets/images/posts/pyladies-asia/venue.jpg
---

{% include lang-switch.html %}

On November 29, I joined [PyLadies Asia Conference 2026](https://pyladies.kr/ko/) at Centerfield in Seoul. My colleagues and I build AI agents for research, so I was especially interested in tools for exploring results together and checking the numbers an agent reports.

![Registration desk at PyLadies Asia in Seoul](/assets/images/posts/pyladies-asia/venue.jpg){: width="380" }
*The PyLadies Asia registration desk and the [schedule for both tracks](/assets/images/posts/pyladies-asia/program.jpg).*

## Twelve years with PyLadies Tokyo

Maaya Ishida opened the conference by describing how she joined PyLadies Tokyo. She wanted to get to know people who were so enthusiastic about discussing technology. She started attending monthly meetups and eventually joined the organizing team.

As the workload grew, the team identified what it actually took to run a meetup. They scaled back programs that required extensive preparation, chose events they enjoyed organizing and made it easy to take a break when work or personal commitments got busy.

![Maaya Ishida on PyLadies Tokyo](/assets/images/posts/pyladies-asia/community-time-talk.jpg){: width="460" }

![How Maaya balances community activities and work](/assets/images/posts/pyladies-asia/community-time.jpg)
*How Maaya balances community activities and work.*

The slide mentions deciding how often to attend events and give talks. Maaya explained that she adjusts her plans based on what she’s done lately. If she’s just given two talks, for example, she’ll spend that time on something else.

During the Q&A, someone asked how the team helps newcomers get involved. Maaya explained that a long list of rules and tasks can feel daunting. When a new member suggests something they want to try, experienced organizers help them put it together.

## Changing an analysis in Jupyter Notebook and marimo

Joeun Park used Korean National Pension Service workplace data to demonstrate marimo. In [her recap](https://kr.linkedin.com/posts/todaycode_2026%EB%85%84-11%EC%9B%94-20%EC%9D%BC%EC%97%90-%EC%97%B4%EB%A6%B0-pyladies-con-asia%EC%97%90%EC%84%9C-marimo%EB%A5%BC-activity-7533105489342255104-dHrr), she shared a [dashboard](https://corazzon.github.io/nps-marimo-dashboard/) and [slides](https://speakerdeck.com/corazzon/tracka-1125-marimo). Anyone with a browser can change the settings without installing Python.

At [PyCon Korea in 2014](https://2014.pycon.kr/2014/program/22), I demonstrated how I recorded bioinformatics code and results together in IPython notebooks. What interested me in Joeun’s demo was how marimo keeps results in sync with the code as the analysis changes.

Suppose I change a cell quality threshold in a single-cell analysis. In [Jupyter Notebook](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html), if I run just the cell that sets the threshold and the one that plots the result, the plot may still show the old proportions. I need to rerun the selection and recalculate the proportions too.

![Joeun Park presenting marimo](/assets/images/posts/pyladies-asia/marimo-talk.jpg){: width="460" }

![How variables connect inputs, intermediate calculations and plots](/assets/images/posts/pyladies-asia/marimo.jpg)
*How variables connect inputs, intermediate calculations and plots.*

[marimo](https://docs.marimo.io/guides/reactivity/) tracks which cells define each variable and which cells use it. By default, running the cell with the new threshold triggers the selection, the proportions and the plot in order. The independent step that loads the dataset stays untouched.

After the conference, I built a marimo notebook using the blood stem and progenitor cell data we analyzed at PseudoLab. Changing the minimum number of genes detected per cell updates both the cell count and lineage proportions. I wrote up [the analysis and an interactive example](/en/2026/12/15/marimo-single-cell-qc/).

### Keeping track of agents across projects

I caught the end of Suyeon Son’s talk about managing several agents. Even finding which tasks finished in which project folders takes time. A supervisor collected progress updates and priorities and returned a short summary with the output files. In a research project, I’d want to open the original analysis directly from the list of results awaiting review.

![Suyeon Son on coordinating work across projects.](/assets/images/posts/pyladies-asia/agent-talk.jpg){: width="520" }
*Suyeon Son on coordinating work across projects.*

## Organizing PyLadies Kaohsiung and volunteering in Taiwan

After lunch, Mars Weng explained how PyLadies Kaohsiung connected registration and check-in through a Discord bot. The organizers had been updating the same participant’s status across several tools from registration to arrival.

![Mars Weng on PyLadies Kaohsiung](/assets/images/posts/pyladies-asia/discord-talk.jpg){: width="460" }

![The organizers’ tasks before registration opens and after an event](/assets/images/posts/pyladies-asia/discord.jpg)
*The organizers’ tasks before registration opens and after an event.*

Participants can follow the process within Discord. Organizers still prepare a Google Sheet, create a registration channel and link its ID for each event. That division of work keeps the bot’s permissions limited. For a new organizer taking over the next event, documenting those setup steps would be as useful as sharing the bot itself.

In the parallel track, Angel Chiu described moving from digital marketing into technical support. When she went from attending events to volunteering for PyCon Taiwan, her marketing experience came in handy in public relations and community outreach. Her story gave me a concrete example of how someone can draw on skills from an earlier career in a new technical community.

### Why users edit AI output

JiHeon Song described a product team that grouped system and AI errors into six categories and retested real examples. The share of outputs edited by users kept climbing. Some edits reflected a preference for a different writing style.

![JiHeon Song on AI products](/assets/images/posts/pyladies-asia/editing-talk.jpg){: width="460" }

![Comparing error tests with the edits people made after launch](/assets/images/posts/pyladies-asia/editing.jpg)
*Comparing error tests with the edits people made after launch.*

When I revise an abstract, I might correct a number or shorten a sentence. Both count as edits. I liked the suggestion to pair an example input with an expected output. In evaluating a paper reviewer, I’d want to distinguish factual corrections from stylistic changes.

## The clues a vision model uses

Silvia Larasatul Masyitoh used the example of keeping a dog in a picture while changing the background or watermark. A model can classify photos correctly by background alone if a particular setting is common enough in one class.

![Silvia Larasatul Masyitoh on computer vision](/assets/images/posts/pyladies-asia/vision-talk.jpg){: width="460" }

![Hospital markings and rulers next to skin lesions can become cues in medical images](/assets/images/posts/pyladies-asia/vision.jpg)
*Hospital markings and rulers next to skin lesions can become cues in medical images.*

The first step is to decide which output to explain. An image classification score, a detected object and a similarity score for two images pose different problems. Saliency measures how sensitive an output is to small changes in the input. Grad-CAM highlights regions associated with a prediction at a chosen layer. Repeated inference for methods such as SHAP and LIME can make real-time use expensive.

In [our GIW pathology study](/en/2026/12/06/giw-pathology-poster/), we evaluated performance at sites held out of training. I’d like to compare the original slide with two versions, one masking a marking outside the tissue and one masking an unrelated area of the same size. Masking alone may change the score. I’d start with cases where covering a site marking has an unusually large effect.

During the Q&A, someone asked how to explain a prediction to a customer unfamiliar with the model. The suggestion was to use images from the customer’s own use case. For our pathology work, I’d show the region highlighted on the slide alongside the change in the prediction when that region is masked.

## Collaborative research and community tools

I also listened to part of the recording from the parallel track. In the Kuest session, Minjoo Choi discussed the experience of an eight-person team preparing a public dataset, a paper and a poster. I appreciated the emphasis on revisiting approaches that didn’t work. After a poster deadline, I can usually find the final figure far more easily than the reasons we ruled out the alternatives.

I caught the last slide of Winnie Ke’s talk about packaging postloop, a tool for automating recurring tasks at PyCon Taiwan. She suggested asking another group to try installing a tool you built.

![Winnie Ke’s steps for turning a recurring task into a shareable package.](/assets/images/posts/pyladies-asia/postloop.jpg)
*Winnie Ke’s steps for turning a recurring task into a shareable package.*

For these notes I grouped photos by time and matched slides to recordings. I know where my files are and which device clock to follow. To share the script, I’d let someone else supply the folder and the time offset between devices.

## Reading handwritten production logs with a vision-language model

I’d recently caught up with Jieun Kim at AWS Community Day after a long time apart. A week later I was in her PyLadies workshop.

Jieun used handwritten production logs to show how to transfer a photo into a monthly Excel timesheet. The fictional sample had a ditto mark in the second row and a handwritten correction to the hours in the third.

A simple transcription prompt can leave the ditto mark in place or fill in the value above it. Someone reviewing the output later needs to know which values appeared on the page and which ones the code filled in.

The lab used Pydantic to define the fields for each worker. The vision-language model returned what it saw, including correction flags and hours as strings. Python resolved ditto marks, converted hours to numbers and checked the total against the one on the form.

We matched each worker to a row and the date to a column in Excel. The script skipped unknown names and left conflicting entries untouched. The example output had five entries for the 16th, with the handwritten correction in the third row highlighted in yellow.

Here is my example with invented hours to illustrate three entries from the exercise.

| Original entry | Hours on the 16th | Check |
|---|---|---|
| 8 | 8 | Direct entry |
| 〃 | 8 | Copied from the row above |
| 8 crossed out and replaced with 6 | <mark>6</mark> | Verify against the photo |

For research papers, getting two patient counts right won’t help if the columns for the treatment arms are reversed. I’d keep original values with their row and column labels and footnotes, and store conversions and totals separately.

## Finding a document and understanding a decision

I also reviewed my photos and recordings from the parallel sessions in Track A. Sunyoung Park described moving from research metrics to evaluating an internal search service. Google Drive held the final decision. The Slack discussion explained which alternatives the team had considered and why they chose one. Even a first-place result for the right document left someone looking for the rationale with more searching to do.

![Sunyoung Park on internal search](/assets/images/posts/pyladies-asia/search-talk.jpg){: width="460" }

![Locating a document and understanding a decision require different sources](/assets/images/posts/pyladies-asia/search.jpg)
*Locating a document and understanding a decision require different sources.*

When collaborators and I change an analysis, Git records the code. The reason for the change may only come up in a meeting. Next time I revise a figure, I’d like to link the discussion or meeting notes to the code change.

## Blockchains and Bitcoin

Yeonwoo Choi explained why someone would contribute computing resources to maintain a shared record. She discussed rewards in Bitcoin and showed how developers can define a token in code on Ethereum. A new token can use an existing blockchain.

## Yoonseo Kim on AI agent engineering on AWS

At [PyTorch Day Korea](/en/2026/12/13/pytorch-day-korea/), I joined Yoonseo Kim’s workshop on connecting agents. Her PyLadies talk took the next step into reviewing their plans and checking their results.

If code and tool outputs accumulate in a conversation, the model reads that history again on later requests. In one example, agents saved large outputs to files and passed on the locations and summaries. A reviewer could reopen the relevant part of the original result.

![Checking the order status again just before issuing a refund](/assets/images/posts/pyladies-asia/hook.jpg)
*Checking the order status again just before issuing a refund.*

A planning agent listed tasks for review. After human approval, a supervisor could delegate coding, validation and reporting.

A refund request may be valid when an agent first checks an order. If a staff member issues the refund while the agent is still processing the request, acting on that initial check could pay the customer twice.

Yoonseo showed how a Strands Agents hook queries the database by order ID just before the refund tool runs. If the order has already been refunded, the hook cancels the call and tells the agent why. The check runs on every call, even if the model forgets to ask for an update.

In a separate analysis example, a validator independently recalculates figures from the original data and compares them with the results from the coding agent.

In PseudoLab’s Falsify project, we plant errors in papers to evaluate AI reviewers. A table and the text might agree on a patient count even if the original analysis counted several slides from one patient as separate people. In experiments where we have access to source data, I’d like to add a check that counts distinct patient IDs.

## Contributing to open source and tracking a team’s work

Minjin Park’s session covered translating GitHub Education materials and contributing to the Falco libraries. I caught the closing Q&A, where she described considering several solutions and discussing them with maintainers before writing code. For a tool I use in research, I’d start with a small reproducible example and explain the options I had considered.

Sooyoung Moon, who leads the AI Pack team at Upstage, described bringing requests from Slack, meeting notes and Notion into Jira after two teams merged. Reports submitted through Slack became tickets directly. A person reviewed candidates from meeting notes first, since a suggestion in a meeting doesn’t always become a commitment.

![Sooyoung Moon on team workflows](/assets/images/posts/pyladies-asia/tasks-talk.jpg){: width="460" }

The team built a Task Manager to compare the impact and estimated effort of tasks with time available on each person’s calendar. They used Ask AI to flag scheduling risks before deciding what to postpone.

An agent checks Jira regularly for new tickets. For small, clearly defined fixes with results the team can verify right away, it edits the code and opens a pull request.

One audience member asked about sensitive customer information. Sooyoung explained that sensitive data and logs often cannot leave the customer’s environment, so tickets typically describe the issue without including those records.

I asked how the team agrees on shared rules when everyone works with agents differently. Sooyoung explained that teammates propose changes to agent instructions in pull requests, discuss revisions and merge what they agree on. I found it especially useful that the team reviews the instructions it gives its agents as carefully as the code they produce.

![The view of Seoul from Centerfield](/assets/images/posts/pyladies-asia/seoul.jpg){: width="380" }
*The view of Seoul from Centerfield.*

## Lightning talks and the Python community

The lightning talks covered giving a first talk and helping someone else speak, as well as organizing and mentoring through Women Techmakers, Django Girls and PyTorch Korea. A final example showed how a browser’s dark mode affected the appearance of a check-in QR code. It was a good reason to try the page on a phone at the venue.

![Closing the conference at Centerfield.](/assets/images/posts/pyladies-asia/closing.jpg){: width="500" }
*Closing the conference at Centerfield.*

Thank you to the speakers and the PyLadies Seoul organizers for putting together both tracks and the workshops.

I also wrote about the AI review experiments I presented at the [PyLadies Seoul year-end gathering on December 5](/en/2026/12/15/pyladies-seoul-retrospective/).
