---
layout: single
published: true
title: "PyTorch Day Korea 2026 recap"
date: 2026-12-13 09:00:00 +0900
lang: en
ref: pytorch-day-korea
categories: [AI & Tooling, Research & Community]
tags: [PyTorch, PyTorchKR, NVIDIA, AWS, AI Agents, Medical AI, PseudoLab]
permalink: /en/2026/12/13/pytorch-day-korea/
excerpt: "How the PyTorch team tests distributed training, how oMLX users contribute and what I took from the agent workshops and surgical video study."
header:
  teaser: /assets/images/posts/pytorch-day-korea/venue.jpg
  og_image: /assets/images/posts/pytorch-day-korea/venue.jpg
---

{% include lang-switch.html %}

On November 21 I attended [PyTorch Day Korea 2026](https://pytorchday.kr/) at Centerfield in Seoul. The morning keynotes included members of the PyTorch team at Meta. In the afternoon, the Build, Serve and Run tracks covered training models, making inference faster and running services in production. There were also hands-on tutorials.

![Entrance to PyTorch Day Korea at Centerfield](/assets/images/posts/pytorch-day-korea/venue.jpg){: width="370" }
*I photographed the [schedule outside Session Room 2](/assets/images/posts/pytorch-day-korea/room2.jpg). The organizers also shared a [guide to the program](https://discuss.pytorch.kr/t/pytorch-day-korea-2026-torch-yaho-11-21/12469).*

## Inside PyTorch development at Meta

Driss Guessous and Sherlock Baihan Huang from Meta opened the day with “PyTorch State of the World.” One of the first charts tracked how many changes developers were submitting to PyTorch.

![Driss Guessous on changes in PyTorch development](/assets/images/posts/pytorch-day-korea/pytorch-speaker.jpg){: width="490" }
*Driss Guessous on changes in PyTorch development*

![Light bars show pull requests opened each month. Dark bars show those merged.](/assets/images/posts/pytorch-day-korea/contributions.jpg)
*Light bars show pull requests opened each month. Dark bars show those merged.*

From August through October, contributors opened 9,014 pull requests, 1.7 times the figure a year earlier. The darker bars for merged changes grew more slowly. AI helps contributors write code faster, but someone still has to work out what changed and check that it works.

A change that speeds up training on one GPU, for example, needs testing on other devices. Driss discussed shared interfaces for hardware developers and how to test device-specific implementations as PyTorch supports more hardware.

### Testing a distributed training job on one GPU

Sherlock described the cost of finding a memory problem late. If a single GPU runs out of memory, the whole job can stall. Reallocating the entire cluster after each code change adds more waiting time.

![Sherlock Baihan Huang on testing large training runs](/assets/images/posts/pytorch-day-korea/distributed-speaker.jpg){: width="490" }
*Sherlock Baihan Huang on testing large training runs*

![The slide covers simulated communication and checks on parallel computation.](/assets/images/posts/pytorch-day-korea/fake-process.jpg)
*The slide covers simulated communication and checks on parallel computation.*

With **Fake Process Group**, a developer runs the work assigned to one GPU at production sizes. Stand-ins for communication calls let the code proceed without the other GPUs. This can reveal where a run would exhaust memory. Measuring actual communication time still requires multiple devices.

The second tool, **spmd_types**, checks how values are distributed. Imagine each GPU calculates a partial sum. If the next operation uses one subtotal without combining the others, the code might run to completion with a wrong answer. Tracking how the values are split can expose the missing reduction.

I hesitate to ask a colleague to review my research code if they have to rerun an entire analysis to check a change. The next talk showed how users of a smaller project could help with that review.

## How oMLX users became contributors

Next, Jun Kim from Hugging Face described how oMLX grew from a project he worked on after hours into a community effort. People ran the same benchmarks on their own Macs and shared the results for this local language model server for Apple Silicon.

![Jun Kim presenting “From alone to together”](/assets/images/posts/pytorch-day-korea/omlx-speaker.jpg){: width="490" }
*Jun Kim presenting “From alone to together”*

One developer can only test so many Macs. When users run the same benchmark and share their hardware configurations, the team can tell where a change helped. Sending a reproducible bug report is a practical way for me to contribute to a research tool I use.

![One change per pull request, with its rationale, test setup and results.](/assets/images/posts/pytorch-day-korea/omlx-review.jpg)
*One change per pull request, with its rationale, test setup and results.*

Those two talks gave me an idea for sharing our pathology code. I could include three fictional slide records, two from one patient and one from another. The expected output is three slides and two patients. A bug that counts slides as patients would go undetected in an example with one slide per person. Anyone could run this check locally, even when we can’t share the patient data.

## Which files an AI reviewer can read

I was glad to see Chanran Kim, who leads PseudoLab, give the NVIDIA keynote. He introduced a workflow in NeMo Helix for tracing where an agent failed and evaluating changes in safety and cost per successful task.

![Chanran Kim delivering the NVIDIA keynote](/assets/images/posts/pytorch-day-korea/keynote.jpg){: width="490" }

![OpenShell controls access. NeMo Switchyard routes requests to models.](/assets/images/posts/pytorch-day-korea/controls.jpg)
*OpenShell controls access. NeMo Switchyard routes requests to models.*

One slide put OpenShell and NeMo Switchyard side by side. OpenShell governs which files an agent can read and where it can connect. NeMo Switchyard selects a model for each step based on the request, model capabilities, cost and latency.

When we built FlyGate at the NVIDIA hackathon, we used OpenShell to restrict which files our agent could read and which sites it could reach. This time I was thinking about a single file, the answer key for our Falsify project at PseudoLab. We deliberately introduce errors into papers to see which ones an AI reviewer catches. Scoring depends on a record of exactly what we changed. If the reviewer can open that file, it becomes hard to interpret the results.

In our next experiment, I’d like to use OpenShell to limit the reviewer’s access to the paper and supporting evidence. Only the scoring program would have access to the answer key.

## Adapting PyTorch training code for AWS Trainium

Channy Yun gave the last keynote of the morning. I had recently used Amazon Bedrock to review pathology results while preparing for [my AWS Community Day talk the following day](/en/2026/12/08/aws-community-day-biomedical-research-agents/), so I was curious about running PyTorch on AWS.

![Channy Yun opening the TorchNeuron keynote](/assets/images/posts/pytorch-day-korea/torchneuron-speaker.jpg){: width="490" }
*Channy Yun opening the TorchNeuron keynote*

Channy titled his talk “From .to('cuda') to .to('neuron')”. I was curious about the lines just below the one in the title. In his AWS Trainium example, he moved the model to the new device, set the default compiler backend to `neuron` and applied `torch.compile` separately to the encoder and decoder. The rest looked familiar, from setting up distributed training to updating weights with AdamW.

![PyTorch training code adapted for AWS Trainium](/assets/images/posts/pytorch-day-korea/trainium.jpg)
*The training example from Channy Yun’s TorchNeuron talk.*

I often run short experiments with small changes to the configuration. If I get a chance to try my code on Trainium, I’d time the first run separately to see how much compilation adds to the total across repeated runs.

## Connecting agents with Strands Agents

In the afternoon AWS workshop with Yoonseo Kim and Jaebin J., we used Strands Agents to register three specialist agents as tools available to a lead agent. The workshop called this pattern **Agents as Tools**.

![The Strands Agents and Amazon Bedrock AgentCore workshop](/assets/images/posts/pytorch-day-korea/workshop-speaker.jpg){: width="490" }
*The Strands Agents and Amazon Bedrock AgentCore workshop*

![Three specialist agents and a file writer available to the lead agent](/assets/images/posts/pytorch-day-korea/strands.jpg)
*In the Strands Agents workshop, the three tools on the left were agents. The one on the right was a function that saved a file.*

What interested me was the lead agent’s tool list. Delegating research to another agent used the same interface as calling the `file_write` function to save a result. The lead agent could choose tools to suit the request without a developer specifying a fixed sequence for every task.

In Falsify, I’d like to have one agent retrieve passages from the original paper and another judge whether those passages support the claim under review. If the reviewer misses an error, we could see whether the first agent retrieved an irrelevant passage or the second misread the right one.

That brought me back to OpenShell. The lead agent could choose which specialists to call, while we could set file permissions in advance to keep the answer key out of reach of both specialists.

### Tracing tool calls in AgentCore

The Amazon Bedrock AgentCore session covered how Gateway connects tools, Identity identifies the caller and Policy determines which actions are allowed. Execution traces showed which tool call held up a request involving several agents.

For a request that involves both search and review, I’d compare time spent waiting for the search tool with time spent generating the assessment. That would help me decide whether to narrow the search or try a different reviewer.

While preparing for the next day’s talk, I’d seen Amazon Bedrock Guardrails give a high grounding score to a false statement we had planted in a paper for Falsify. The excerpt we supplied as evidence contained the same error. An answer could faithfully reflect that excerpt and still contradict the original paper. I’d like our traces to capture exactly which version of the paper the reviewer consulted and which passage it used. That would make cases like this much easier to investigate.

## Two timelines and a three-minute difference

![Garam Lee presenting the robotic surgery video study](/assets/images/posts/pytorch-day-korea/surgery-speaker.jpg){: width="490" }
*Garam Lee presenting the robotic surgery video study*

After the workshop, I went to the Build track for Garam Lee’s talk on surgical video analysis. The screen showed timelines for four operations. For each video, the top row showed the phases marked by clinicians. The row beneath it showed the model’s predictions. The audience was invited to find the yellow interval in the third video.

![The yellow INF interval in the annotation for video C is missing from the prediction below it](/assets/images/posts/pytorch-day-korea/timeline.jpg)
*Compare the two rows for video C in Garam Lee’s presentation. The yellow interval marks preservation of the inferior parathyroid gland.*

The clinicians had marked three minutes for that phase. The model jumped from lateral dissection straight to dissection around Berry’s ligament. The video’s macro F1 was 0.79. F1 for the missing phase was zero. A surgeon searching by phase to review those three minutes would have missed the very footage they needed.

The team used 47 surgical videos annotated by clinicians. A vision-language model received a 24-second clip together with a question about the surgical phase and produced a feature vector for that interval. A classifier then scored six surgical phases plus a category for time outside the procedure.

The team divided the videos into five groups with similar distributions of surgery years. All frames from one operation stayed together. Otherwise, nearly identical consecutive frames could fall on opposite sides of the training and evaluation split.

Pooling frames across videos and averaging F1 across six phases gave **0.902**. Calculating scores for individual videos first and then averaging gave **0.855**. A longer operation contributes more frames to the first calculation. In the second, each operation has equal weight.

What I liked most was the decision to show two timelines for each operation. Neither average told me which scene a surgeon would have trouble finding. The gap in yellow on video C made it immediately clear.

After GIW, we grouped slides by patient and repeated the treatment assignment analysis in [our pathology study](/en/2026/12/06/giw-pathology-poster/). All 13 patients assigned to the anti-HER2 arm by receptor testing fell into the endocrine therapy arm when we fed image predictions into the same rule. We compared rule-based assignments, independent of the care patients actually received. Next time I present this work, I’d like to show both assignments side by side, one row per patient. Readers could see at a glance that an entire group moved in the same direction.

### Encrypted inference with the original video kept at the hospital

The talk also covered how an external server could help classify surgical phases. The hospital trains the model and extracts features from new videos locally. It encrypts those features before sending them to the server, which performs the classification calculation on encrypted inputs. The hospital decrypts the returned scores. Separating feature extraction from classification makes it possible to keep the original video at the hospital.

For video B, a 121-minute operation, the team compared encrypted and plaintext computations across 725 intervals. The highest-scoring phase matched in all 725. The same video had a macro F1 of 0.89 against the clinical annotations. The agreement across 725 intervals tells us that encryption preserved the model’s decisions. F1 measures how closely those decisions matched the clinicians’ labels.

![PyLadies Seoul notice on the community board](/assets/images/posts/pytorch-day-korea/community.jpg){: width="320" }
*I spotted this notice between sessions and came back the following Sunday for PyLadies Asia Conference.*

## Seungwon Lee’s LLM routing tutorial

![The LLM routing tutorial](/assets/images/posts/pytorch-day-korea/router-speaker.jpg){: width="490" }
*The LLM routing tutorial*

In Seungwon Lee’s LLM router tutorial, we compared ways to choose between a smaller and a larger model. One example scored keywords in a request, then called a separate model to classify cases the rules left ambiguous. The chat interface showed which model received the request.

Consider a system design request that starts with a greeting. A first-match rule could stop at “hello” and route it to the smaller model. We scored multiple keywords and the length of the request, then asked a model to assess difficulty only for scores near the cutoff. That saves an extra model call for clear cases.

![A router selects a smaller or larger model for each question](/assets/images/posts/pytorch-day-korea/router.jpg)
*The routing decision in Seungwon Lee’s tutorial.*

I went back to my three slides. “How many patients took part in this study?” might take a quick lookup in the abstract. It might also require checking table footnotes against the methods to see whether multiple slides from one patient were counted twice. The wording alone gives the router very little to go on.

In Falsify, I’d like to give both models the same papers and compare how often they catch a transcription error and how often they catch a slide count reported as a patient count. That could help us decide which checks to delegate to the smaller model. Borrowing an idea from Chanran’s keynote, I’d divide the cost of reviewing a paper by the number of planted errors the model actually caught.

## Why GPUs wait during vision-language training

![The second half of Wonsuk Yang’s talk on vision-language training](/assets/images/posts/pytorch-day-korea/vlm-speaker.jpg){: width="490" }
*The second half of Wonsuk Yang’s talk on vision-language training*

My last stop was the second half of Wonsuk Yang’s talk. One slide showed four GPUs assigned one, four, zero and two images respectively. Even with similar amounts of text, the other GPUs had to wait for the one processing four images.

![Four GPUs finish their share of the same training step at different times.](/assets/images/posts/pytorch-day-korea/gpu-wait.jpg)
*Four GPUs finish their share of the same training step at different times.*

The GPUs have to wait for the last worker before combining gradients. In the setup Wonsuk showed, throughput reached 22,200 tokens per second with FlashAttention and compilation. Separating text-only batches from those with images brought it to 26,100.

The single-GPU test in the morning could expose a memory problem. Seeing this wait required several GPUs working together. When processing papers with figures and tables, I’d like to compare grouping papers by text length alone with grouping them by image count as well.

## A first test for our research code

The first thing I’d try is still that three-slide example. My colleagues could use it to check that our code counts patients correctly. Then we could deliberately report the wrong count in Falsify and see whether the AI reviewer catches it.

Thanks to the PyTorch Korea organizers and speakers for bringing researchers and developers together, and to the AWS team for the workshop.

## Sessions in parallel rooms

I went back to the [conference program](https://talk.pytorchday.kr/pytorch-day-korea-2026/schedule/) to catch up on sessions that overlapped with the ones I attended. These notes draw on the speakers’ published abstracts.

### Physical constraints and robot motion

양민규’s PhysicsNeMo tutorial covered two ways to learn from physics. A physics-informed neural network can penalize both disagreement with observations and violations of an equation. A neural operator learns how the solution changes as the input conditions vary.

조윤민 described mapping hand movements to a robot in a virtual workspace reconstructed from smartphone footage. 장주철 profiled the steps in training GR00T, from feeding the GPU to synchronizing workers. 양유석 measured a robot policy on Jetson Thor. The model took 107 ms in TensorRT, while serving a request took about 150 ms. The robot has to wait for the full response.

### Running small models locally

석주영 started with a simple MacBook inference loop that repeats work on previous tokens. To see what a key-value cache saves, I’d measure the time to the first token separately from the rate of generating subsequent tokens.

최신국 covered splitting operations between CPU and NPU with ExecuTorch. In a tutorial by 김솔, 김종욱 and 김도윤, participants could implement Qwen3 operations on RNGD and compare them with compiler-generated code. 전현상 compared converting a trained model to four bits with accounting for quantization during training, then examined throughput and latency in vLLM. Taken together, these talks make a good case for measuring data transfers and response time after shrinking a model.

### Serving concurrent requests

Kenny Lee covered GPU training and on-demand inference on Runpod. Richard Bian discussed adding models to vLLM and deploying across servers. 백원기 described using measured traffic to set token, request and spending limits.

I read 나동준’s Ray Serve abstract alongside Jihyun Kang’s account of coding agents. A server that already has a document in its cache can save work on the next request. If it’s busy generating several long responses, the user may still face a long wait. Cache hit rate alone won’t tell us how soon the first token arrives.

### Checking whether a tool ran

The study closest to Falsify was by Xynil Jhed Lacap and Alpha Romer Coma. Of 75 questions requiring search, the same mobile model called the search tool for 33 in the GGUF setup and one to three per device in the compiled setup. Both the format and runtime changed, so the figures don’t isolate a single cause. I’d like to check whether our reviewer actually retrieved the original paper before judging the passage it cited.

BuddyBird, by 김다은, 이강혁 and 정희진, detects a parrot vocalizing before assessing whether it imitated a target word. Missing a sound and misclassifying a recorded sound call for different fixes. That distinction reminded me of the value of separating retrieval from interpretation in paper review.
