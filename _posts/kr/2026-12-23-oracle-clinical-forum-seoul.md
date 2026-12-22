---
layout: single
published: true
event_review: true
title: "Oracle Clinical Forum Seoul 2026 후기, 임상시험 설계와 데이터 관리, AI를 활용한 계획서 작성"
date: 2026-12-23 09:00:00 +0900
lang: kr
ref: oracle-clinical-forum-seoul
categories: [Life Science, Research & Community]
tags: [Oracle Clinical Forum, 임상시험, 임상 데이터 관리, RWD, 메디컬 라이팅, 바이오마커, 의료 AI]
permalink: /kr/2026/12/23/oracle-clinical-forum-seoul/
excerpt: "건강보험 청구 자료 연구와 다기관 평가, 임상 데이터 변경 이력, 시험 물류와 예산, AI를 활용한 메디컬 라이팅, 바이오마커 기반 시험 설계를 여섯 발표의 사례로 정리했습니다."
header:
  teaser: /assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg
  og_image: /assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg
---

{% include lang-switch.html %}

12월 3일 아셈타워 한국오라클 본사에서 열린 Oracle Health and Life Sciences Clinical Forum Seoul에 다녀왔습니다. 건강보험 청구 자료를 활용한 연구로 시작해 임상시험 프로젝트 관리와 데이터 검토, 물류와 예산, AI를 활용한 임상시험계획서 작성, 바이오마커 기반 시험 설계까지 여섯 발표가 이어졌습니다.

다기관 임상시험에서 유전체 분석을 맡으면서 기관별 자료를 취합하고 결과를 검토할 일이 많았습니다. 이번에는 분석에 필요한 값이 모두 들어온 뒤에도 시험기관에서 평가 방법을 자주 문의했다는 사례가 특히 와닿았습니다. 자료를 받는 입장에서는 결측 여부에 비해 이런 문의가 반복되는 이유까지 알기가 쉽지 않습니다.

<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="/assets/images/posts/oracle-clinical-forum-seoul/hall.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/oracle-clinical-forum-seoul/hall.jpg" alt="Oracle Clinical Forum 행사장 로비" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/oracle-clinical-forum-seoul/badge.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/oracle-clinical-forum-seoul/badge.jpg" alt="Oracle Clinical Forum 참가 명찰과 기념품" style="width:100%;height:auto"></a>
</div>

*Oracle Clinical Forum Seoul 행사장과 참가 명찰*

## 건강보험 청구 자료로 살펴본 처방 양상

LSK Global PS의 Sang Won Park 전무님은 건강보험 청구 자료로 궤양성 대장염 환자의 5-ASA 처방 양상이 10년 동안 어떻게 달라졌는지 분석한 연구를 소개하셨습니다. 새로 진단받은 환자를 첫 3개월의 평균 일일 처방 용량과 투여 형태에 따라 나누고 연도별로 비교했습니다.

[![Sang Won Park 전무님의 실사용데이터 연구 발표](/assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/rwd.jpg)
*Sang Won Park 전무님의 실사용데이터 연구 발표*

같은 결과를 두 그래프로 보여 주셨습니다. 왼쪽은 각 처방군에 속한 환자 수이고 오른쪽은 그해 환자 중 각 군이 차지하는 비율입니다. 특정 처방을 받은 환자가 늘어도 그해 전체 환자가 더 많이 늘었다면 그 처방의 구성비는 오히려 낮아질 수 있습니다.

[![5-ASA 처방군별 환자 수와 연도별 구성비 비교](/assets/images/posts/oracle-clinical-forum-seoul/prescriptions.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/prescriptions.jpg)
*5-ASA 처방군별 환자 수와 연도별 구성비 비교*

야간뇨 환자의 데스모프레신 처방을 조사한 사례도 있었습니다. 두 연구에서 청구 기록을 통해 확인할 수 있는 범위는 처방까지입니다. 약을 실제로 복용한 기간이나 증상의 변화를 보려면 어떤 자료를 더 연결할 수 있는지 확인해야 합니다.

## 시력 측정값이 모두 입력된 뒤에도 이어진 문의

GC Biopharma의 Areum Kang 팀장님은 임상 프로젝트 관리자가 설계 단계와 시험 진행 중에 각각 어떤 위험을 발견할 수 있는지 설명하셨습니다. 여러 나라에서 병리 반응을 주요 평가변수로 쓰는 시험에서는 병리 전문의와 논의해 판정 지침과 내부 품질 점검 기준을 미리 정리했습니다.

[![Areum Kang 팀장님의 임상 프로젝트 관리 사례 발표](/assets/images/posts/oracle-clinical-forum-seoul/pm.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/pm.jpg)
*Areum Kang 팀장님의 임상 프로젝트 관리 사례 발표*

시력을 주요 평가변수로 쓴 시험에서는 방문 일정도 잘 지켜졌고 시력 측정값에 결측도 없었습니다. 자료에 대한 질의도 제때 처리됐습니다. 그런데 모니터링 과정에서 평가 절차를 묻는 질문이 반복됐습니다. 담당자는 기록지 작성 지침을 마련하고 시험기관을 대상으로 교육을 진행했습니다.

[![방문과 입력, 질의 처리 지표가 모두 양호한 상황에서 발견한 반복 문의](/assets/images/posts/oracle-clinical-forum-seoul/vision.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/vision.jpg)
*방문과 입력, 질의 처리 지표가 모두 양호한 상황에서 발견한 반복 문의*

반복 문의만으로 기관마다 시력을 다르게 측정했다고 단정할 수는 없습니다. 다만 질의가 얼마나 빨리 종결됐는지 집계하는 것과 여러 기관에서 같은 항목을 두고 무엇을 물었는지 살펴보는 일은 구분할 필요가 있었습니다. 저는 지침을 개정하기 전과 후에 같은 유형의 문의가 얼마나 들어왔는지도 비교해 보고 싶었습니다.

## 임상 데이터의 변경 이력과 검토 근거

LSK Global PS의 장태웅 상무님은 환자가 직접 보고한 증상과 중앙검사실 결과, 영상 자료, 웨어러블 기록을 함께 다룰 때 임상 데이터 관리자가 어디까지 확인하는지 소개하셨습니다.

[![장태웅 상무님의 AI 시대의 임상 데이터 관리 발표](/assets/images/posts/oracle-clinical-forum-seoul/cdm.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/cdm.jpg)
*장태웅 상무님의 AI 시대의 임상 데이터 관리 발표*

시스템에는 누가 언제 어느 값을 바꿨는지 남습니다. 그 변경을 검토한 사람이 어떤 자료를 확인했고 왜 정정된 값을 받아들였는지는 별도로 기록해야 알 수 있습니다. 업무를 위탁한 경우에도 외부 업체가 처리한 자료를 누가 어떤 주기로 검토했는지 확인하는 과정이 필요했습니다.

[![자료 검토 절차와 판단 근거, 위탁 업무 관리에 관한 발표 화면](/assets/images/posts/oracle-clinical-forum-seoul/review.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/review.jpg)
*자료 검토 절차와 판단 근거, 위탁 업무 관리에 관한 발표 화면*

Oracle의 SungHoon KO 님은 행사 후기에서 임상 데이터 매니저 시절 여러 시스템을 오가며 데이터를 대조했던 경험을 소개하셨습니다. 참석자들과도 어떤 업무를 줄이고 어디에 시간을 더 쓰고 싶은지 이야기를 나누셨다고 합니다.

유전체 분석에서도 같은 검체를 재분석하면 결과 파일이 여러 개 생깁니다. 자동화한다면 먼저 파일 간에 달라진 항목을 찾아 원자료와 함께 보여 주는 기능부터 적용해 보고 싶습니다. 검토자는 그 차이가 생긴 이유를 확인하고 최종 보고서에 어떤 결과를 반영할지 판단하는 데 시간을 더 쓸 수 있습니다.

## 다음 방문에 필요한 키트와 검사비

Oracle에서 Solution Director를 맡고 계신 Brendan Cox 님은 Fusion을 활용해 임상시험 물류와 비용을 관리하는 과정을 소개하셨습니다. 월요일에 시험기관에서 목요일까지 키트 12개가 필요하다고 요청한 상황을 가정했습니다. 재고가 충분해도 출고와 배송에 걸리는 시간에 따라 다음 방문에 맞추지 못할 수 있습니다.

[![키트 요청부터 재고 확인과 출고, 도착 예정일 변경에 따른 알림까지](/assets/images/posts/oracle-clinical-forum-seoul/kits.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/kits.jpg)
*키트 요청부터 재고 확인과 출고, 도착 예정일 변경에 따른 알림까지*

시연에서는 창고에서 출고를 기록하면 도착 예정일을 갱신하고 목요일을 넘길 것으로 예상되면 담당자에게 알렸습니다. 기관 담당자가 대안을 알아볼 시간을 얼마나 확보할 수 있을지 가늠할 수 있었습니다.

계획서 변경이 예산에 미치는 영향도 예시로 보여 주셨습니다. 참여자 200명에게 한 번씩 150달러짜리 검사를 추가하면 검사비만 3만 달러가 늘어납니다. 같은 검사를 추가하더라도 변경 시점에 해당 방문을 이미 마친 사람이 있다면 비용을 산정할 대상부터 다시 확인해야겠다는 생각이 들었습니다.

## AI가 만든 임상시험 방문 일정표에 들어간 네 가지 검사

메디라이코(Mediwrico) 홍유나 대표님은 ‘AI를 활용한 임상시험계획서 작성’ 세션에서 메디컬 라이터가 AI 초안을 검토하는 과정을 소개해 주셨습니다. 특히 임상시험의 평가 지표를 실제 방문 일정표에 옮길 때 어떤 오류가 생길 수 있는지 구체적인 예를 들어 설명해 주셨습니다.

[![홍유나 대표님의 AI를 활용한 임상시험계획서 작성 실무 발표](/assets/images/posts/oracle-clinical-forum-seoul/protocol.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/protocol.jpg)
*홍유나 대표님의 AI를 활용한 임상시험계획서 작성 실무 발표*

체중 변화량과 변화율, BMI 변화량, 체중이 5% 이상 감소했는지를 평가하는 시험의 방문 일정표를 AI에 요청했더니 네 항목이 각각 검사로 들어갔습니다. 실제로는 정해진 방문에서 체중을 측정하고 BMI 계산에 필요한 신장 정보를 확보합니다. 나머지는 어떤 값을 기준으로 어느 시점과 비교할지 계획서에 정한 뒤 계산할 수 있습니다.

[![AI가 별도 검사로 작성한 네 항목과 전문가가 구분한 실제 측정 항목](/assets/images/posts/oracle-clinical-forum-seoul/weight.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/weight.jpg)
*AI가 별도 검사로 작성한 네 항목과 전문가가 구분한 실제 측정 항목*

발표 사례를 따라 제가 임의로 정한 숫자를 넣어 보았습니다. 첫 방문 체중이 80 kg이고 다음 방문이 76 kg이라면 두 체중값으로 아래 세 항목을 구할 수 있습니다.

| 평가 항목 | 계산 | 결과 |
|---|---|---|
| 체중 변화량 | 76 - 80 | -4 kg |
| 기저치 대비 변화율 | (76 - 80) / 80 x 100 | -5% |
| 5% 이상 감소 여부 | 감소율 5%와 기준값 비교 | 해당 |

여기서 5%를 초과한 경우로 조건을 바꾸면 같은 측정값으로도 마지막 판정이 달라집니다. 제가 AI로 만든 초안을 검토한다면 검사 항목 수와 함께 이런 경계값도 확인할 것 같습니다.

[![확정한 용어와 방문 일정표 작성 규칙을 다음 작업에서 다시 불러오는 예시](/assets/images/posts/oracle-clinical-forum-seoul/rules.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/rules.jpg)
*확정한 용어와 방문 일정표 작성 규칙을 다음 작업에서 다시 불러오는 예시*

홍유나 대표님은 이번에 바로잡은 내용을 작성 규칙으로 저장해 다음 문서 초안을 만들 때 함께 전달했습니다. 제가 연구용 AI 에이전트를 개발할 때도 같은 예시를 다음 버전에서 다시 실행해 이전에 고친 오류가 재발하는지 확인해 보고 싶습니다.

## 바이오마커를 이용한 환자 배정과 임상시험 설계

GlobalData Healthcare Korea의 박효진 박사님은 임상시험 단계별로 겪는 어려움과 바이오마커를 연구 설계에 활용하는 사례를 소개하셨습니다. 초기 시험에서 용량을 정하는 문제, 2상에서 대상자를 모집하는 문제, 3상에서 평가 항목이 늘어나는 문제에 따라 검토할 설계도 달랐습니다.

[![박효진 박사님의 글로벌 임상시험 동향 발표](/assets/images/posts/oracle-clinical-forum-seoul/trials.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/trials.jpg)
*박효진 박사님의 글로벌 임상시험 동향 발표*

I-SPY 2에서는 바이오마커로 환자군을 구분하고 그동안 축적된 결과를 이후 참여자의 배정 확률에 반영했습니다. RECOVERY는 일상 진료 안에서 연구 대상자를 등록하고 결과를 수집하는 방법을 설명하는 예로 소개됐습니다. 같은 플랫폼 임상시험이라도 두 사례에서 참고할 부분이 달랐습니다.

[![임상시험 단계별로 자주 겪는 문제와 검토할 수 있는 설계](/assets/images/posts/oracle-clinical-forum-seoul/phases.jpg){: width="740" }](/assets/images/posts/oracle-clinical-forum-seoul/phases.jpg)
*임상시험 단계별로 자주 겪는 문제와 검토할 수 있는 설계*

제가 맡았던 바이오마커 분석 업무와 연결해서 보면 환자 배정에 검사 결과를 쓰는 연구에서는 결과가 언제 확정되는지도 중요합니다. 분석 결과가 나올 때까지 걸리는 시간을 검체가 도착한 날부터 계산할지, 병원에서 채취한 날부터 계산할지에 따라 연구팀이 예상하는 대기 시간도 달라집니다.

프로그램을 기획하고 연사분들을 모셔 주신 Seonggyu Kim 님을 비롯한 Oracle 팀과 구체적인 사례를 들려주신 연사분들께 감사드립니다.
