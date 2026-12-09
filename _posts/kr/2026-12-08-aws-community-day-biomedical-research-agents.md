---
layout: single
title: "Amazon Bedrock에 연구 결과 검토를 맡겨 보니 | AWS Community Day Seoul 2026"
date: 2026-12-08 09:00:00 +0900
lang: kr
ref: aws-community-day-biomedical-research-agents
categories: [AI & Tooling, Research & Community]
tags: [AWS Community Day, AWSKRUG, Amazon Bedrock, AI Agents, AutoBioX, Falsify, PseudoLab]
permalink: /kr/2026/12/08/aws-community-day-biomedical-research-agents/
excerpt: "분석 결과 세 건을 Amazon Bedrock에서 두 번씩 검토했습니다. 같은 모델의 판단이 달라진 항목과, 논문에 일부러 넣은 오류가 높은 근거 점수를 받은 사례를 소개합니다."
header:
  teaser: /assets/images/posts/aws-community-day-bedrock/review-kr.png
  og_image: /assets/images/posts/aws-community-day-bedrock/review-kr.png
---

{% include lang-switch.html %}

11월 22일, 가짜연구소 발표자로 AWS Community Day Seoul 2026에 참여했습니다. GIW에서 단일세포와 병리 영상 연구 결과를 발표하고 돌아온 지 며칠 만이었습니다. 이번에는 발표에서 결론 하나를 내리기까지 저희 팀이 어떤 검토를 거쳤는지 소개했습니다. 오후에는 가짜연구소 부스에서 참가자분들과 논문에 오류를 심고 찾아보기도 했습니다.

<a class="btn btn--primary" href="/assets/decks/aws-community-day-biomedical-research-agents.pdf">발표자료 보기 (PDF, 45쪽)</a>
<a class="btn" href="#event-schedule">행사 시간표</a>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,9rem),1fr));gap:0.8rem;align-items:start">
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/speaker-card.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/speaker-card.jpg" alt="김가경 연사 카드와 의생명 연구 멀티에이전트 발표 안내" style="width:100%;height:auto;max-height:17rem;object-fit:contain"></a>
<figcaption>김가경 연사 소개 · <a href="https://x.com/awskrug/status/2120306083382133163/photo/2">AWSKRUG</a></figcaption>
</figure>
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/onsite-agenda.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/onsite-agenda.jpg" alt="트랙별 세션과 핸즈온이 인쇄된 행사 시간표" style="width:100%;height:auto;max-height:17rem;object-fit:contain"></a>
<figcaption>현장 배포 시간표 (확대)</figcaption>
</figure>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,8rem),1fr));gap:0.8rem;align-items:start">
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/venue-entrance.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/venue-entrance.jpg" alt="스페이스쉐어 삼성역센터 입구" style="width:100%;height:auto;max-height:12rem;object-fit:contain"></a>
<figcaption>행사장 입구</figcaption>
</figure>
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/booth-overview.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/booth-overview.jpg" alt="초록색 가짜연구소 현수막 앞에서 부스를 찾은 참가자와 이야기하는 모습" style="width:100%;height:auto;max-height:12rem;object-fit:contain"></a>
<figcaption>가짜연구소 부스 전경</figcaption>
</figure>
<figure style="display:block;margin:0;text-align:center">
<a href="/assets/images/posts/aws-community-day-bedrock/closing-audience.jpg"><img src="/assets/images/posts/aws-community-day-bedrock/closing-audience.jpg" alt="폐회 순서에 객석 뒤에서 바라본 참가자들과 무대" style="width:100%;height:auto;max-height:12rem;object-fit:contain"></a>
<figcaption>폐회 때 무대와 객석 · <a href="https://photos.app.goo.gl/6DwgB88nGgGQRyaG7">행사 공개 앨범</a></figcaption>
</figure>
</div>

## 행사 시간표
{: #event-schedule}

<div style="overflow-x:auto" role="region" aria-labelledby="event-schedule" tabindex="0">
<table style="min-width:42em"><thead><tr><th scope="col">시간 (KST)</th><th scope="col">리젠시홀</th><th scope="col">갤럭시홀</th><th scope="col">델피노홀</th><th scope="col">컨퍼런스 B룸</th></tr></thead>
<tbody>
<tr><th scope="row">13:00–13:30</th><td>등록·입장</td><td>등록·입장</td><td>등록·입장</td><td>등록·입장</td></tr>
<tr><th scope="row">13:30–14:00</th><td>Be an Engineer</td><td>키노트 중계</td><td>키노트 중계</td><td>—</td></tr>
<tr><th scope="row">14:00–14:30</th><td>Codex 제조 AI · 공준호</td><td>Optimum Neuron · 김준재</td><td>의생명 연구 에이전트 · 김가경</td><td>Strands Agents 시작</td></tr>
<tr><th scope="row">14:30–14:50</th><td>휴식·부스 투어</td><td>휴식·부스 투어</td><td>휴식·부스 투어</td><td>Strands Agents 계속</td></tr>
<tr><th scope="row">14:50–15:00</th><td>골든 자켓 · 최영훈</td><td>New Relic 모니터링 · 나요안나</td><td>AUSG와 ASBG · 이태경, 이은지</td><td>Strands Agents 계속</td></tr>
<tr><th scope="row">15:00–15:30</th><td>삼성계정 · 김제민</td><td>EKS Auto Mode · 신홍석</td><td>유전체 분석 · 예성철</td><td>Strands Agents 계속</td></tr>
<tr><th scope="row">15:30–16:00</th><td>도구 실행 격리 · 정영진</td><td>Slack 장애 대응 · 이승연</td><td>DevOps Agent 검증 · 김동현</td><td>Strands Agents 계속</td></tr>
<tr><th scope="row">16:00–16:20</th><td>휴식·부스 투어</td><td>휴식·부스 투어</td><td>휴식·부스 투어</td><td>휴식·부스 투어</td></tr>
<tr><th scope="row">16:20–16:30</th><td>Athena와 Snowflake · 엄상렬</td><td>GitLab 코드 리뷰 · 안병욱</td><td>AWS 커뮤니티 · 박태성</td><td>Lightsail 시작</td></tr>
<tr><th scope="row">16:30–17:00</th><td>Lambda MicroVM · 박상운</td><td>AI 가계도 · 임채성</td><td>OWASP 에이전트 보안 · 유주훈</td><td>Lightsail 계속</td></tr>
<tr><th scope="row">17:00–17:30</th><td>Aurora 장애 전환 · 김수빈</td><td>Bedrock 게이트웨이 · 문재승</td><td>EventBridge 변경 탐지 · 김병훈</td><td>Lightsail 계속</td></tr>
<tr><th scope="row">17:30–18:00</th><td>클로징·럭키 드로우</td><td>—</td><td>—</td><td>—</td></tr>
</tbody></table>
</div>

![객석 뒤에서 찍은 AWS Community Day Seoul 2026 행사장](/assets/images/posts/aws-community-day-bedrock/hall.jpg)
*발표를 앞두고 객석 뒤에서 찍은 행사장. 제 발표는 오후 2시 트랙 3 델피노홀에서 진행했습니다.* [발표 표지](/assets/images/posts/aws-community-day-bedrock/talk-title.png) · [행사 프로그램](https://event-us.kr/awskrug/event/137627)

이날 키노트 ‘Be an Engineer’에서 Darko Mesaroš는 무대에 ‘서울’과 자신의 이름 ‘다르코’를 띄우고 한글을 읽었습니다. 한국에 도착한 뒤 공항에서 호텔로 가는 길에 배웠다고 합니다. AI에게 설명을 듣고 나면 이해한 것 같지만 혼자서도 읽을 수 있는지는 직접 해 봐야 안다는 이야기였습니다. 코드 리뷰에 대해서도 AI가 작성한 요약을 읽고 승인하기 전에 어느 줄이 어떻게 바뀌었는지 직접 보라고 했습니다. 바로 다음 시간에 제가 발표할 내용과도 통했습니다. 저희도 에이전트가 논문에서 오류를 찾았다고 하면 해당 문장과 표를 다시 열어 봅니다. [키노트 발표자료](https://docs.google.com/presentation/d/1KavNe8haFHsrKVN3PZxuvSPgTqBmfJec/edit)

## 가짜연구소에서 연구 결과를 검토하는 방법

가짜연구소 AutoBioX에서는 데이터를 다루는 일, 모델을 돌리는 일, 분석 결과를 비평하는 일, 문헌에서 근거를 찾는 일을 에이전트에 나눠 맡겼습니다. 어떤 결론을 발표할지는 연구자가 결정했습니다. GIW에서 발표한 단일세포 연구가 한 예입니다. 같은 세포에서 두 방법으로 전사 속도를 추정하자 어느 유전자가 더 빠른지 순위는 비슷했습니다. 반면 염색질이 열린 뒤 전사가 시작되기까지 얼마나 걸리는지는 계산 방법에 따라 순위가 크게 달라졌습니다. 그래서 두 방법에서 공통으로 확인한 결과는 전사 속도의 순위까지로 한정했습니다. [단일세포 연구 발표 후기](/kr/2026/12/05/giw-2026-rna-velocity/)

병리 영상 연구에서도 비슷한 판단이 필요했습니다. 두경부암 조직 영상에서는 HPV 양성과 음성이 잘 구분됐습니다. 유방암에서는 영상 예측값과 실제 수용체 검사값을 같은 치료군 배정 규칙에 각각 넣었습니다. 그러자 실제 검사로는 항HER2 치료군에 해당한 환자들이 영상 예측으로는 내분비치료군으로 분류됐습니다. 모델이 얼마나 잘 맞혔는지와 그 예측으로 검사 결과를 대신할 수 있는지는 각각 확인해야 했습니다. 이런 차이를 놓치지 않도록 분석을 마친 뒤 별도의 에이전트에 결과를 보여 주고, 어디까지 결론을 내려도 될지 검토를 맡겼습니다. [병리 영상 포스터와 환자별 재분석](/kr/2026/12/06/giw-pathology-poster/)

## Amazon Bedrock으로 보낸 자료

NVIDIA 해커톤에서 만든 FlyGate에서는 Nemotron이 작성한 약물 안전성 평가 메모의 숫자를 원문과 대조했습니다. 이번에는 이미 끝난 분석을 모델이 어떻게 검토하는지 궁금했습니다. 환자의 병리 영상과 분석 코드는 저희 서버에 두고, 결과 파일에 식별자나 이메일 주소가 섞였는지 확인한 뒤 필요한 파일만 Amazon Bedrock으로 보냈습니다. 모델은 비교 기준이 적절한지, 확보한 근거로 그만큼 결론을 내려도 되는지 등을 검토했습니다. 응답을 읽고 미리 정한 규칙에 따라 판정하는 코드는 저희 서버에서 실행했습니다.

![병리 영상과 계산은 로컬에 두고 허용한 결과 파일만 Amazon Bedrock에 보내 비평을 받는 흐름](/assets/images/posts/aws-community-day-bedrock/workflow.png)
*발표자료 17쪽. 왼쪽은 저희 서버에 남긴 자료와 코드, 오른쪽은 이번에 사용한 AWS 서비스입니다.*

호출 기록은 S3에 저장했습니다. 관리자 계정으로는 시험 호출 뒤 로그 파일이 생긴 것을 확인했습니다. 모델 호출 권한만 준 계정으로도 응답과 요청 ID를 받았지만, 이 계정으로는 저장된 로그를 읽을 수 없었습니다. 해당 요청을 로그에서 찾는 일은 별도 권한으로 확인할 과제로 남았습니다. [제 발표자료 전체(PDF)](/assets/decks/aws-community-day-biomedical-research-agents.pdf)

## 같은 분석을 두 번 검토한 결과

병리 영상 분석 결과 세 건마다 같은 지시문으로 두 번씩 검토를 요청했습니다. 먼저 프로그램이 응답을 읽을 수 있는지 확인했습니다. 두 응답을 모두 읽을 수 있는 경우에만 비교 기준, 데이터 누출 가능성, 결론의 범위 등 일곱 항목의 판정을 짝지어 비교했습니다. Nova Lite에서는 여섯 응답 중 다섯 개를 읽을 수 있었고, 짝이 갖춰진 두 건에서는 열네 항목 중 아홉 항목의 판단이 같았습니다. Haiku 4.5는 세 건 모두 두 응답을 비교할 수 있었지만 판정이 일치한 항목은 21개 중 8개였습니다.

![Nova Lite와 Claude Haiku 4.5의 응답 형식 준수 횟수와 두 번의 항목별 판정이 일치한 수를 비교한 그림](/assets/images/posts/aws-community-day-bedrock/review-kr.png)
*왼쪽은 프로그램이 읽을 수 있었던 응답 수, 오른쪽은 두 번의 판정이 일치한 항목 수입니다. 비교 가능한 분석 건수가 달라 오른쪽 분모도 다릅니다.*

한 건을 골라 열 번 반복했을 때 차이는 더 잘 보였습니다. Nova Lite에서는 일곱 항목 중 다섯 항목의 판정이 열 번 내내 같았습니다. Haiku 4.5에서는 형식을 지킨 여덟 번의 응답만 비교해도 모든 항목에서 한 번 이상 판정이 바뀌었습니다. 예를 들어 같은 분석의 데이터 누출 가능성을 두고 ‘통과’와 ‘주의’가 각각 세 번, ‘반려’가 두 번 나왔습니다. 실제 누출 여부를 확인하려면 연구자가 학습 자료와 평가 자료를 어떻게 나눴는지 살펴야 합니다. 제게 이 반복 검토의 용도는 어느 모델이 더 정확한지 순위를 매기는 것보다, 원자료에서 먼저 확인할 항목을 고르는 데 있었습니다.

## Falsify에서 거짓 문장이 높은 근거 점수를 받은 이유

가짜연구소의 또 다른 프로젝트 Falsify에서는 한 팀이 논문에 오류를 심고 다른 팀이 원본과 정답지를 보지 않은 채 오류를 찾습니다. 앞서 빌런나이트에서 소개했던 이 실험을 AWS 발표에서도 이어갔습니다. 이번에는 Amazon Bedrock Guardrails의 근거 확인 기능에 논문 발췌문과 검사할 문장을 함께 넣었습니다. 이 기능이 매기는 점수는 주어진 글이 해당 문장을 얼마나 뒷받침하는지를 나타냅니다. [빌런나이트에서 소개한 Falsify 실험](/kr/2026/10/30/villain-night-2026/)

내용이 맞고 발췌문에서도 확인할 수 있는 문장은 0.97점을 받았습니다. 논문에는 있지만 발췌문에서 빠진 참인 문장은 0.07점이었습니다. 저희가 일부러 넣은 거짓 문장은 발췌문에도 같은 오류가 들어 있자 0.99점을 받았습니다. 원문을 충실히 따랐는지 확인하는 용도로 보면 이해할 수 있는 결과입니다. 다만 논문 자체의 오류를 찾으려면 검토자가 그 논문과 별개로 확인할 근거가 필요합니다. 병리 영상 연구에서 실제 수용체 검사 결과를 따로 보관하고 영상 모델의 판단과 대조했던 이유도 같습니다.

가짜연구소에서 Falsify를 시작했을 때는 저희가 미리 적어 둔 정답지를 기준으로 검토 결과를 채점했습니다. 그런데 검토자가 정답지에 없는 오류를 짚은 적이 있습니다. 처음에는 오탐으로 셌다가 원문을 다시 보니 정답지 쪽을 고쳐야 했습니다. 그 뒤로는 누가 무엇을 고쳤는지, 검토자가 어디를 의심했는지, 연구자가 원문에서 무엇을 확인했는지 따로 기록하는 일이 중요해졌습니다. [가짜연구소에 정리한 Falsify 첫 4주](https://pseudo-lab.com/blog/e0592b65-a798-42bf-bd56-bcb3ce192bec)

## 가짜연구소 부스의 Paper Workbench

최용호 님이 행사장에서 촬영한 인터뷰에는 가짜연구소 빌더 김수현 님이 나옵니다. 가짜연구소에서는 스터디나 연구를 기획해 이끄는 사람을 빌더, 프로젝트에 참여하는 팀원을 러너라고 부릅니다. 김수현 님은 이 활동에 어떻게 참여할 수 있는지 소개해 주셨습니다. [김수현 님의 가짜연구소 부스 인터뷰](https://kr.linkedin.com/posts/yongho1037_aws-pseudolab-%EA%B0%80%EC%A7%9C%EC%97%B0%EA%B5%AC%EC%86%8C-activity-7535179152501604352-c78-)

[부스 테이블 사진](/assets/images/posts/aws-community-day-bedrock/booth.jpg)

Falsify 팀의 한신익 님은 논문 PDF에서 문장이나 수치를 골라 직접 고칠 수 있는 Paper Workbench를 만들어 오셨습니다. 부스에서는 두 가지를 해 봤습니다. 참가자분들은 논문에 직접 오류를 심고 AI가 어디를 지적하는지 확인했습니다. 저희가 미리 고쳐 둔 논문에서는 참가자분들이 직접 오류를 찾았습니다. 체험에 시간이 좀 걸렸는데도 차례를 기다려 주셨고, 쉬는 시간이 끝난 뒤 다시 오신 분도 있었습니다. 공들여 준비한 오류를 곧잘 찾아내시는 모습을 보니 뿌듯했습니다. [Paper Workbench](https://shinick-han.github.io/falsify-workbench/)

행사 뒤 한신익 님이 정리한 기록을 보면 참가자가 제출한 유효한 수정 51건 중 AI가 찾아낸 것은 38건이었습니다. 4건은 일부만 찾아냈고 9건은 놓쳤습니다. 놓친 사례에는 수치를 바꾼 경우가 많았습니다. 다음 날 팀 모임에서도 비슷한 일이 있었습니다. 여러 사람이 같은 논문을 독립적으로 검토했는데, 수식의 상수를 바꾼 오류 하나는 아무도 찾지 못했습니다. 표에 실린 평균으로 다시 계산하면 확인할 수 있는 오류였습니다. 다음 실험에서 같은 지적을 비교할 수 있도록, 어느 문장을 의심했는지와 어떤 근거나 계산으로 확인했는지를 함께 기록하기로 했습니다.

팀 안에서 시험할 때는 오류를 준비하는 사람도 몇 명으로 정해져 있었습니다. 부스에 오신 분들이 저마다 다른 문장과 수치를 고쳐 주신 덕분에 다음 실험에서 어떤 사례를 더 살펴볼지 알 수 있었습니다. 체험을 준비하고 결과까지 정리해 주신 한신익 님께 감사드립니다.

## 오후 세션에서 들은 유전체 분석과 클라우드 운영 사례

오후 3시, 델피노홀에서 예성철 님은 공개 유전체 자료로 AWS HealthOmics에서 종양과 정상 시료를 분석한 경험을 소개하셨습니다. 두 파일만 약 329GB라 어디로 내려받을지부터 고민이었다고 합니다. 데이터가 있는 리전에서 작은 구간을 먼저 돌리면 파일을 옮기고 결과를 기다리는 수고를 줄일 수 있습니다. Kiro Crew에는 분석 절차와 입력 설정의 초안을 작성하고 승인된 작업의 진행 상황을 확인하는 일을 맡기셨습니다.

유전체를 분석하는 제게 특히 와닿은 건 종양과 정상 시료를 뒤바꾼 예였습니다. 파일 경로를 틀리면 분석이 멈춰서 바로 알아차립니다. 두 파일의 경로가 모두 유효하고 시료 이름만 바뀌면 작업은 끝까지 진행될 수 있습니다. 그 상태에서 종양에만 있는 변이를 찾으면 해석이 틀어집니다. 예성철 님이 완료 표시를 본 뒤에도 어떤 시료와 참조 유전체로 만든 결과인지 확인하라고 하신 이유입니다. [예성철 님의 HealthOmics 발표자료](https://docs.google.com/presentation/d/1e7X0H0VuORUZdB7UMmiMQRkTQ1WG24O_/edit)

3시 30분 리젠시홀에서는 정영진 님이 출장 규정 PDF 한 건을 예로 들어, 문서를 처리할 때마다 도구에 별도의 실행 공간을 내주는 방식을 설명하셨습니다. 시연에서는 도구가 짧은 예문을 받아 돌려주는 것부터 확인했습니다. 같은 환경에서 허용한 주소에는 연결됐고 S3의 버킷 목록을 읽으려 하자 권한이 없다는 응답이 나왔습니다. 완성한 보고서를 저장하는 일은 그 권한을 가진 앱이 맡았습니다. Falsify에서도 검토 도구가 열어 볼 수 있는 파일이 중요합니다. 원본이나 정답지가 검토자에게 보이면 무엇을 스스로 찾아냈는지 알 수 없기 때문입니다. [정영진 님의 Agent Sandbox 발표자료](https://docs.google.com/presentation/d/1D0ushQ9PlXbvWmQBPe7aMOpbENXl1e8kDcaZwg48RIE/edit)

4시 30분 델피노홀에서 유주훈 님은 고객지원 에이전트가 다른 에이전트에 분석을 맡기는 상황을 다루셨습니다. 호출이 실패할 때마다 양쪽에서 재시도하면 처음에는 문의 한 건이었던 일이 여러 번의 호출로 불어납니다. 발표에서는 문의 한 건에서 허용할 재시도 횟수를 정하고, 실패가 이어지면 새 요청을 잠시 멈췄습니다. 마지막에 이 설정을 시험한 대상이 고객지원 서비스 한 종류였다고 짚어 주셨습니다. [유주훈 님의 발표자료](https://docs.google.com/presentation/d/19jmo10Ih2mdswYkqd-C3gnC-vnyEXw43/edit)

5시에는 같은 홀에서 토스인컴 김병훈 님이 AWS 계정의 변경을 담당자에게 알리는 과정을 소개하셨습니다. 처음에는 일부 변경의 알림이 빠졌고, 범위를 넓히니 이번에는 평소 배포 작업까지 Slack에 쌓였습니다. 업무 시간 밖에 로그인이 발생하면 누가 언제 접속했는지 적어 담당자를 호출하고, 스테이징 환경에서 한 작업은 채널에 기록해 두는 예를 보여 주셨습니다. 저희도 비평 에이전트가 ‘주의’로 표시한 항목을 연구자가 하나씩 읽습니다. 어떤 지적은 기록해 두고 어떤 지적은 바로 원자료를 열어 봐야 할지, 저희 검토 방식에도 적용해 보고 싶습니다. [김병훈 님의 발표 소개](https://kr.linkedin.com/posts/byeonghunkim_awscommunityday-awskrug-activity-7528799257143840768-wkM2)

## 가짜연구소와 AWS 커뮤니티에서 함께한 분들

전날 PyTorch Day Korea에서는 윤석찬 님의 TorchNeuron 키노트를 듣고 김윤서 님과 Jaebin J. 님의 Python·AWS 에이전트 핸즈온에도 참여했습니다. 이틀 동안 두 사용자 모임 덕분에 직접 실습도 하고 저희 연구도 소개할 수 있었습니다. [PyTorch Day 프로그램](https://pytorchday.kr/)

마지막 퀴즈에는 그날 들은 내용이 다시 나왔습니다. AWS 계정에서 어떤 API를 호출했는지 기록하는 서비스의 이름을 묻는 문제였는데, 바로 앞서 김병훈 님 발표에 나왔던 CloudTrail이 답이었습니다.

이어서 열린 네트워킹 파티에서는 윤석찬 님, 최용호 님을 비롯해 여러 분과 이야기를 나눴습니다. AWS 소모임을 운영해 본 분의 이야기를 들으며 AWS 한국사용자모임(AWSKRUG)에서 관심 분야나 지역별로도 모인다는 걸 알게 됐습니다. 맛있는 음식을 나눠 먹고 게임도 함께하니 그날 처음 뵌 분들과도 편하게 이야기할 수 있어 좋았습니다. [AWSKRUG 소모임 안내](https://www.awskr.org/groups/)

행사 뒤 LinkedIn에 올라온 다른 분들의 후기를 먼저 읽고 조금 늦게 제 발표 이야기도 남깁니다. 가짜연구소를 초대해 주신 AWSKRUG 운영진과 서포터분들, 실험용 크레딧을 지원해 주신 AWS, 발표를 함께 준비한 AutoBioX와 Falsify 동료들, 발표와 부스를 찾아 주신 여러분께 감사드립니다.

발표 후기를 쓰는 사이 최용호 님이 라스베이거스에서 열린 AWS re:Invent 2026 소식을 전해 주셨습니다. 학생 커뮤니티를 이끄는 이은지 님은 Agentic Football Cup에서 2위에 올랐고 AWS Student Builder Group Leader of the Year로도 선정됐습니다. 두 성과 모두 축하드립니다! AUSG 리더 이태경 님은 세계 각국의 사용자 모임 리더가 모인 User Group Mixer에서 Kirothon을 소개했습니다. 박상운 님과 박태성 님은 AWS Heroes를 대표해 맷 가먼 CEO의 키노트 무대에 올랐습니다. 서울에서 발표할 자리를 마련해 주신 커뮤니티의 활동을 이렇게 라스베이거스 소식으로도 접하니 반가웠습니다. [AWS re:Invent CEO 키노트 영상](https://www.youtube.com/watch?v=Q4zmoZfJdEs)

서울 발표 영상은 유튜브에 공개될 예정이라고 안내받았습니다. 행사장에서 찍은 다른 사진들은 공개 앨범에서 보실 수 있습니다. [행사 사진 앨범](https://photos.google.com/share/AF1QipNIhdXLiGZBkCfPIrgVnpFhogq7wbdBZGvPtRvj15cUsXBU6r6mXe5ZkJEJJoJG0g?key=YkItMUtVUUlSSUxUaU9zLUdXdkdqTU8tZHltOXhB)
