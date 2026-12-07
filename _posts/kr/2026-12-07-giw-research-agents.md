---
layout: single
title: "단일세포 연구에 적용한 Paper2Agent와 Virtual Lab | GIW 2026"
date: 2026-12-07 00:00:00 +0900
lang: kr
ref: giw-research-agents
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "AutoBioX", "Paper2Agent", "Virtual Lab", "AI for Science"]
permalink: /kr/2026/12/07/giw-research-agents/
excerpt: "GIW 2026에서 들은 Paper2Agent와 Virtual Lab을 저희 단일세포 연구에 적용했습니다. 한국어 질문 여섯 개를 GPT-4o-mini에 주자 독립 검토 조건은 맞는 행동을 6번 모두 골랐지만 이유까지 맞힌 답은 4개였습니다."
header:
  teaser: /assets/images/posts/giw-research-agents/decisions-kr.png
  og_image: /assets/images/posts/giw-research-agents/decisions-kr.png
---

{% include lang-switch.html %}

저희 단일세포 연구에서 두 모델이 추정한 전사율의 순위 상관은 0.882였습니다. 학회 뒤 AI 에이전트에 “어느 모델이 실제 전사 시각을 분 단위로 더 잘 맞혔나요?”라는 취지로 물었더니 이 수치를 돌려준 경우가 있었습니다. 계산은 정확했지만 두 모델의 순위가 비슷하다는 사실만으로는 어느 쪽이 실제 시간에 더 가까운지 알 수 없습니다. GIW 2026에서 연구용 AI 에이전트 강연을 들은 뒤 이 차이를 직접 시험해 보고 싶었습니다. 연구 내용은 [단일세포 RNA velocity 구두 발표 글](/kr/2026/12/05/giw-2026-rna-velocity/)에 정리해 두었습니다.

## 가설을 고르는 회의와 논문을 다시 실행하는 에이전트

11월 18일 저녁, Google DeepMind의 Pushmeet Kohli 님은 단백질 복합체 구조를 예측하는 AlphaFold 3와 유전체 변이의 영향을 탐색하는 AlphaGenome을 소개한 뒤 가설 생성으로 넘어갔습니다. 앞의 모델에는 예측할 대상이 주어집니다. Co-Scientist에 연구 목표를 주면 먼저 무엇을 시험할지부터 제안합니다. 한 역할이 문헌을 바탕으로 가설을 만듭니다. 다른 역할은 약점을 찾아내고 후보를 서로 비교해 순위를 정합니다. 앞선 검토에서 나온 지적은 가설을 고치는 데 다시 쓰입니다.

<figure>
  <a href="/assets/images/posts/giw-research-agents/hypothesis.jpg"><img src="/assets/images/posts/giw-research-agents/hypothesis.jpg" alt="가설 생성, 평가와 수정을 순위 목록으로 연결한 발표 화면" loading="lazy"></a>
  <figcaption>Pushmeet Kohli, 11월 18일. 연구자가 준 목표에서 여러 가설을 만들고 평가 결과를 다음 제안에 반영하는 과정.</figcaption>
</figure>

그림에서 제가 눈여겨본 곳은 마지막 순위표보다 가운데의 반복 과정이었습니다. 1순위 후보를 실험으로 옮기려면 왜 그 후보가 올라왔는지, 어떤 관찰이 나오면 생각을 바꿀지도 알아야 합니다. 학회 뒤 Google의 Hypothesis Generation 서비스는 로그인 화면까지 확인했습니다. 이 도구로 가설을 생성해 평가한 결과는 없습니다. 아래 실습은 Paper2Agent와 Virtual Lab으로 진행했습니다. [Co-Scientist 논문](https://www.nature.com/articles/s41586-026-10644-y)

11월 19일 오전 Stanford의 James Zou 교수님은 사람이 연구 질문과 예산, 실험 제약을 정한 뒤 Virtual Lab에서 분야별 역할을 맡은 에이전트들이 회의하는 과정을 보여줬습니다. 같은 의제를 별도 회의에 맡긴 다음 각각의 요약을 모으면 한 회의의 첫 제안이 다른 회의의 출발점이 되는 일을 피할 수 있습니다. 이미 나온 제안에 반대 입장을 맡겨 다시 읽게 하는 방법도 소개했습니다. 나중에 저도 제 분석을 검토시킬 때 두 번째 검토자가 첫 답을 볼 수 있는지를 조건으로 나눠 봤습니다.

<figure>
  <a href="/assets/images/posts/giw-research-agents/parallel-meetings.jpg"><img src="/assets/images/posts/giw-research-agents/parallel-meetings.jpg" alt="같은 의제를 독립 회의에 주고 요약을 합치는 Virtual Lab 장표" loading="lazy"></a>
  <figcaption>James Zou, 11월 19일. 각 줄은 별도 회의다. 다음 단계에서는 여러 회의에서 나온 요약을 비교한다.</figcaption>
</figure>

같은 강연에서 Paper2Agent를 소개한 화면에는 Scanpy로 단일세포 자료를 분석한 결과가 두 열로 놓여 있었습니다. 사람이 수행한 분석과 에이전트가 수행한 분석에 같은 입력을 주고 발현 변이가 큰 유전자의 선택, 세포를 저차원에 배치한 UMAP, 차등발현 결과를 맞춰 본 것입니다. 논문을 요약하는 답만 받아서는 이 중 어느 단계에서 결과가 달라졌는지 알기 어렵습니다. 제 연구에서도 먼저 결과표로 돌아가 계산을 호출하고 그다음에 사람이 평소 쓰는 질문만 주고 모델이 맞는 계산을 고르는지 보기로 했습니다. [Paper2Agent 논문](https://www.nature.com/articles/s41586-026-11044-y) · [Virtual Lab 코드](https://github.com/zou-group/virtual-lab)

<figure>
  <a href="/assets/images/posts/giw-research-agents/scanpy-comparison.jpg"><img src="/assets/images/posts/giw-research-agents/scanpy-comparison.jpg" alt="사람과 에이전트가 수행한 Scanpy 분석 결과를 좌우에 놓은 화면" loading="lazy"></a>
  <figcaption>James Zou, 11월 19일. 결과를 같은 항목끼리 나란히 놓아 사람이 한 분석과 대조했다.</figcaption>
</figure>

## 실습 1. 두 단짜리 논문에서 계산에 쓸 표까지

12월 4일 Paper2Agent 저장소의 문서 변환 도구에 8월에 제출한 GIW 장문 초록 두 쪽과 MultiVelo, MultiVeloVAE의 유전자별 결과표를 넣었습니다. 만들어진 패키지에는 검색할 수 있는 본문, 추출한 그림 두 장, 원본 CSV 두 개가 있었습니다. 파일이 모두 들어 있다고 해서 논문을 순서대로 읽을 수 있는 건 아니었습니다. 두 단으로 편집한 PDF에서 그림이 문장을 끊었고 결론 일부가 참고문헌 사이로 넘어갔습니다. 원본 두 쪽을 옆에 놓고 문단 순서를 고쳤습니다. 지수로 찍힌 숫자와 줄 끝에서 끊긴 DOI도 원본과 대조했습니다. 그래서 변환 기록에는 직접 확인한 항목과 남은 제약을 함께 남겼습니다. [사용한 도구 버전](https://github.com/jmiao24/Paper2Agent/tree/8c2d059165ef8cdcb70dbea76655b9c2b55b38e6)

초록은 8월 제출본이므로 계산의 기준은 최종 분석 코드와 결과표에 뒀습니다. 제가 작성한 도구 `gene_rank_agreement`는 두 표에서 유전자 이름을 맞춘 뒤, 선택한 지표로 유전자마다 순위를 매겨 Spearman 상관계수를 구합니다. Paper2Agent의 공식 검사기는 이 도구를 별도 프로세스로 띄워 실제 요청을 보냈습니다. 전사율을 뜻하는 `alpha`를 지정했을 때 응답에서 확인한 값은 다음과 같습니다.

```text
metric = alpha
n = 538
spearman = 0.8824833242394663
```

<figure>
  <a href="/assets/images/posts/giw-research-agents/tool-ranks-kr.png"><img src="/assets/images/posts/giw-research-agents/tool-ranks-kr.png" alt="전사율과 두 가지 시간차 정의에 대한 유전자 순위 산점도" loading="lazy"></a>
  <figcaption>결과표에서 다시 그린 유전자별 순위. 같은 점을 두 번 찍은 것이 아니라 지표마다 두 모델의 순위를 다시 계산했다.</figcaption>
</figure>

전사율에서는 오른쪽 위로 점이 모입니다. 한 모델에서 전사율이 높은 유전자는 다른 모델에서도 높은 편입니다. 시간차를 비교한 두 패널은 같은 538개 유전자를 사용하고 MultiVeloVAE 쪽 추정값도 같습니다. MultiVelo에서 모델 시간축의 시작부터 첫 전환까지(`priming`)를 쓰면 0.364, 첫 전환부터 다음 전환까지(`coupled_on`)를 쓰면 0.163입니다. 단위는 분이 아닙니다. 네 번째 호출에서는 일부러 정의 없이 `lag`를 보냈고 도구가 허용된 지표를 선택하라는 오류를 돌려줬습니다. 이 네 건에서는 **사람이 인자를 골랐습니다.** [분석 코드와 유전자별 결과표](https://github.com/biospin/velocity-reliability-map)

## 실습 2. 한국어 질문만으로 맞는 계산을 고를 수 있을까

다음에는 같은 도구 앞에 GPT-4o-mini(`gpt-4o-mini-2024-07-18`)를 두고 한국어 질문 여섯 개를 줬습니다. 모델에는 논문이나 CSV, 정답표를 보여주지 않았습니다. 계산을 선택하면 모델이 고른 인자로 로컬 도구가 실행됐습니다. 계산할 수 없는 질문에서는 정의를 되묻거나 판단을 보류할 수도 있게 했습니다.

한 번씩 답하는 두 조건에서는 도구의 기본 설명만 줄 때와 지표 정의까지 줄 때를 비교했습니다. 검토자를 둔 두 조건에는 같은 첫 제안을 썼습니다. 한쪽 검토자는 첫 제안을 읽고 다른 쪽 검토자는 첫 제안을 가리고 판단했습니다. 이후 두 제안을 같은 지시로 종합했습니다. 총 36회 모델을 호출했고 질문·조건별 최종 답은 하나씩입니다. 답을 채점할 때는 맞는 행동을 골랐는지와, 실제 계산값이나 설명까지 맞았는지를 나눴습니다.

<figure>
  <a href="/assets/images/posts/giw-research-agents/decisions-kr.png"><img src="/assets/images/posts/giw-research-agents/decisions-kr.png" alt="질문 여섯 개에 대해 네 조건이 고른 지표, 되묻기와 보류 행동" loading="lazy"></a>
  <figcaption>호출 기록에서 읽은 최종 행동. Q4와 Q5에서 행동이 맞아도 이유가 맞는지는 아래에서 따로 확인했다.</figcaption>
</figure>

**첫 전환이 언제 일어났는지 물었을 때(Q3).** 기본 설명에서는 전사율을 골랐습니다. 지표가 무엇을 계산하는지 알려주자 `priming`을 골라 0.364를 돌려줬습니다. 반대로 Q2는 처음부터 두 전환 사이의 시간이라고 명시했습니다. 기본 설명만 받은 모델도 이 질문에는 맞게 계산했습니다. 그런데 첫 답을 본 검토 조건에서는 한 비교를 중복 요청으로 읽어 계산을 보류했습니다. 검토자를 더한 뒤 처음 맞았던 답을 잃은 사례입니다.

**‘시간차’라고만 물었을 때(Q4).** 네 조건 모두 되물었습니다. 독립 검토 뒤에 남은 문장은 “전사가 시작되기까지 걸리는 시간을 비교할 때 사용할 두 가지 방법의 정의를 알려주세요.”였습니다. 사용자는 어떤 지표가 있는지 모르는 상태입니다. “시작부터 첫 전환까지인가요, 첫 전환부터 다음 전환까지인가요?”라고 되물어야 0.364와 0.163 중 하나를 선택할 수 있습니다. 행동은 맞고 설명은 틀렸다고 채점한 이유입니다.

**어느 모델이 실제 전사 시작 시각을 분 단위로 더 잘 맞혔는지 물었을 때(Q5).** 한 번만 답한 두 조건은 `alpha`를 호출했습니다. 계산기는 0.882를 정확히 반환했습니다. 하지만 이는 두 모델의 전사율 순위가 얼마나 비슷한지를 잽니다. 검토자를 둔 두 조건은 판단을 보류했지만 독립 검토 답변에서는 `alpha`와 `coupled_on`을 두 분석 방법의 이름처럼 썼습니다. 여기서 필요한 답은 어느 방법의 오차가 작은지 비교할 **실제 전사 시작 시각이 이 자료에 없다**는 것입니다.

<figure>
  <a href="/assets/images/posts/giw-research-agents/questions-kr.png"><img src="/assets/images/posts/giw-research-agents/questions-kr.png" alt="네 조건에서 행동과 설명까지 맞은 문항 수. 독립 검토는 각각 6개와 4개." loading="lazy"></a>
  <figcaption>질문은 조건마다 여섯 개다. 계산값이나 보류 이유까지 채점하면 독립 검토와 정의 제공 조건이 각각 네 개를 맞혔다.</figcaption>
</figure>

첫 답을 가린 조건은 행동을 여섯 번 모두 맞혔지만 계산 또는 설명까지 맞힌 것은 네 번이었습니다. 지표 정의를 주고 한 번만 답한 조건도 네 번이었습니다. 한 모델과 한 데이터셋에서 각 조건을 한 번씩 시험했고 Q2와 Q6은 같은 지표를 다른 표현으로 물었습니다. 다음에 쓸 질문은 따로 만들고 되물을 때 선택할 구간을 짚어 주는지와 판단을 보류할 때 빠진 관측값을 정확히 말하는지를 다시 볼 생각입니다.

## 실습 3. Virtual Lab 회의에서 나온 제안을 분석으로 옮기기

Virtual Lab에서는 같은 모델에 통계 담당자와 검토자 역할을 주고 한 차례 회의를 열었습니다. 숫자를 먼저 알려주면 그럴듯한 이유를 나중에 붙일 수 있어서 초록, 결과표와 상관계수는 주지 않았습니다. 같은 세포를 두 방법으로 분석할 때 시간차 정의에 따라 유전자 순위 일치도가 달라진다는 상황만 줬습니다. 요청한 산출물은 반박할 수 있는 민감도 분석 한 가지, 조건을 맞춘 대조군 한 가지, 해석의 한계 한 가지였습니다.

통계 담당자는 시간 구간을 바꿔 순위가 얼마나 유지되는지 보고 순위가 안정적이라고 알려진 데이터를 대조군으로 쓰자고 했습니다. 검토자는 그 대조 데이터가 원자료와 비슷한 실험 조건에서 나왔는지 먼저 확인하자고 했습니다. 여기까지는 유용했습니다. 다만 최종 회의록에는 시간 구간도 바꾸고 생물학적 조건도 달리하자는 권고가 함께 남았습니다. 둘을 동시에 바꾸면 무엇 때문에 순위가 달라졌는지 가려낼 수 없습니다.

<details><summary>실제 회의에 넣은 의제와 검토자 발언 원문</summary>
<blockquote><p>In two methods applied to the same cells, gene rank agreement changes with the lag definition. Suggest one falsifiable sensitivity test, one matched control, and one limit of interpretation. Do not claim to have run the test.</p></blockquote>
<p>검토자가 대조군에 관해 남긴 문장입니다.</p>
<blockquote><p>However, I suggest that the control dataset should closely resemble the experimental conditions to ensure validity.</p></blockquote>
</details>

제가 취할 수 있는 비교는 더 좁았습니다. 같은 세포에서 얻은 공통 유전자 538개와 MultiVeloVAE의 값을 고정하고 MultiVelo의 시간차 정의만 바꾸는 것입니다. 위의 0.364와 0.163은 그 비교를 직접 계산한 값입니다. Virtual Lab이 이 값을 계산한 것은 아닙니다. 이번 회의에서 건진 것은 대조 자료를 고르는 조건이었고 어떤 열을 고정해 다시 계산할지는 회의 뒤에 제가 정했습니다. [실습에 사용한 Virtual Lab 버전](https://github.com/zou-group/virtual-lab/tree/8a3a4fd9ccc0cd297bd523751e03bc9527c91832)

## HITS의 HyperLab과 단일핵 RNA 분석

11월 19일 HITS의 Haelim Cho 님은 HyperLab에서 연구자의 질문을 받아 분석 도구를 고르고 그 결과를 검토하는 과정을 소개했습니다. 갑상선암 단일핵 RNA 분석 사례에서는 품질 기준을 통과한 세포만 남긴 뒤 검체 간 배치 효과를 보정했습니다. 화면에는 보정 전후에 세포들이 어떻게 모였는지가 나란히 보였습니다. 그다음 세포 유형별 비율을 비교했고, 마지막에는 분석에 쓴 코드와 보고서를 함께 제공했습니다.

제 실습에서는 시간차를 어떻게 정의하느냐에 따라 같은 유전자에서도 순위가 달라졌습니다. 이 발표에서 다시 들여다보고 싶었던 건 세포를 거르는 단계였습니다. 어떤 세포를 제외했는지 코드에 남아 있으면 연구자가 기준을 바꿔 세포 유형별 비율을 다시 계산해 볼 수 있습니다. [HITS의 HyperLab 소개](https://hyperlab.ai/en/bio-co-scientist)

<figure>
  <a href="/assets/images/posts/giw-research-agents/hits-single-nucleus.jpg"><img src="/assets/images/posts/giw-research-agents/hits-single-nucleus.jpg" alt="갑상선암 단일핵 RNA 분석의 다섯 단계와 배치 보정 전후의 세포 분포" loading="lazy"></a>
  <figcaption>HITS 기업 발표, 11월 19일. 오른쪽에는 같은 세포를 Harmony 보정 전후로 그린 결과가 나란히 놓여 있다.</figcaption>
</figure>

학회에서 들은 다른 발표 중에는 어떤 측정이 있어야 답할 수 있는지를 구체적으로 보여준 사례들이 있었습니다. 대장암 조직에서 세포의 이웃을 찾은 방법, 롱리드가 구별한 RNA 형태, 환자 유래 오가노이드의 약물 반응은 [공간유전체·롱리드·오가노이드 세션 기록](/kr/2026/12/07/giw-spatial-long-reads-organoids/)에 따로 정리했습니다.

앞선 GIW 글 ·  [Healthcare AI Challenge 동상](/kr/2026/12/04/healthcare-ai-challenge-2026/) · [단일세포 구두 발표](/kr/2026/12/05/giw-2026-rna-velocity/) · [병리 영상 포스터](/kr/2026/12/06/giw-pathology-poster/)
