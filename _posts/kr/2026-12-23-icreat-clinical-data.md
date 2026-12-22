---
layout: single
published: true
event_review: true
title: "iCReaT 세미나 후기, 임상연구 자료 수집부터 웨어러블 데이터 분석까지"
date: 2026-12-23 09:00:00 +0900
lang: kr
ref: icreat-clinical-data
categories: [Life Science, Research & Community]
tags: [iCReaT, 임상연구, EDC, 전자자료수집, 분산형 임상시험, 웨어러블, CDISC, 의료 AI]
permalink: /kr/2026/12/23/icreat-clinical-data/
excerpt: "전자자료수집 시스템의 서식 변경, 분산형 임상연구의 원격 방문과 전자일지, 진료기록을 연구 변수로 바꾸는 과정을 살펴봅니다. 의료 용어 표준화와 AI 활용을 두고 오간 질의응답도 담았습니다."
header:
  teaser: /assets/images/posts/icreat-clinical-data/lobby.jpg
  og_image: /assets/images/posts/icreat-clinical-data/lobby.jpg
---

{% include lang-switch.html %}

12월 1일 가톨릭대학교 옴니버스파크에서 열린 'iCReaT를 사용한 새로운 임상연구 자료관리 전략' 세미나에 다녀왔습니다. 연구자 주도 임상연구에서 전자자료수집 시스템(EDC)을 어떻게 설계하고, 분산형 연구에서 병원 밖의 측정값을 어떻게 관리하는지 들었습니다. 마지막 순서에는 갤럭시 워치로 수집한 자료를 연구용 앱으로 전송하는 시연도 있었습니다.

<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="/assets/images/posts/icreat-clinical-data/approach.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/icreat-clinical-data/approach.jpg" alt="가톨릭대학교 세미나장으로 가는 길" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/icreat-clinical-data/campus-map.jpg" style="flex:1 1 230px"><img src="/assets/images/posts/icreat-clinical-data/campus-map.jpg" alt="옴니버스파크 안내도와 건물 모형" style="width:100%;height:auto"></a>
</div>

*세미나장으로 가는 길과 가톨릭대학교 옴니버스파크 안내도*

여러 병원의 유전체 데이터를 분석할 때는 기관별로 검사 코드나 단위가 달라 자료를 정리하는 데 시간이 꽤 걸렸습니다. 이번에는 연구자가 입력 서식을 만들 때부터 이런 차이를 얼마나 줄일 수 있을지 궁금했습니다.

<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center">
<a href="/assets/images/posts/icreat-clinical-data/lobby.jpg" style="flex:16 1 300px"><img src="/assets/images/posts/icreat-clinical-data/lobby.jpg" alt="옴니버스파크 로비의 성탄 장식" style="width:100%;height:auto"></a>
<a href="/assets/images/posts/icreat-clinical-data/venue.jpg" style="flex:9 1 169px"><img src="/assets/images/posts/icreat-clinical-data/venue.jpg" alt="옴니버스파크 세미나실 앞에 마련된 iCReaT 행사 안내" style="width:100%;height:auto"></a>
</div>

*옴니버스파크 로비의 성탄 장식과 세미나실 앞 iCReaT 안내*

## 한승훈 교수님의 전자자료수집 시스템 비교

한승훈 교수님은 먼저 연구자가 iCReaT를 쓰면서 어느 단계에서 시간을 많이 들이는지 소개하셨습니다. 사용자 조사에서는 21명 중 12명이 자료 질의를 언급했습니다. 입력값과 그 값에 대한 확인 요청, 회신과 수정 결과를 한꺼번에 보고 싶다는 의견이 있었습니다. 10명은 서식과 규칙 설정을, 8명은 자료를 내려받은 뒤 다시 정리하는 일을 언급했습니다. 문항별로 응답 조건이 달라 숫자만으로 개선 순위를 매기기는 어렵습니다.

[![세미나 시작에 앞서 환영 인사를 전하는 한승훈 교수님](/assets/images/posts/icreat-clinical-data/han.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/han.jpg)
*세미나 시작에 앞서 환영 인사를 전하는 한승훈 교수님*

운영 자료를 분석할 때도 집계 대상이 달랐습니다. 연초에 등록된 과제 중 시험용과 예시용을 제외하면 524개였습니다. 이 가운데 자료에 대한 질의 상태를 확인할 수 있었던 과제는 256개, 처리 기간을 분석한 과제는 199개였습니다. 질의에 답하기까지 걸린 시간을 비교한다면 나머지 과제에 왜 시간 기록이 없는지도 알아야 전체 연구에 적용할 수 있겠습니다.

상용 EDC를 비교하는 대목에서는 Castor의 Form Sync 화면이 특히 유용했습니다. 채혈일 항목이나 날짜 점검 규칙을 바꾸기 전에 시험 환경과 운영 환경의 차이, 영향을 받는 참여자와 자료 수를 확인할 수 있었습니다. Oracle의 Study Design Delta 보고서는 설계 버전 간 차이를, Veeva Studio는 참여자별 서식 묶음의 버전을 비교하는 예로 소개됐습니다.

[![한승훈 교수님의 발표 자료. Castor에서 서식 변경 내용과 기존 자료에 미칠 영향을 확인하는 과정](/assets/images/posts/icreat-clinical-data/form-sync.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/form-sync.jpg)
*한승훈 교수님의 발표 자료. Castor에서 서식 변경 내용과 기존 자료에 미칠 영향을 확인하는 과정*

예를 들어 채혈일을 기준으로 계산하던 기간의 시작일을 바꾸면 이미 입력한 날짜가 그대로여도 분석표에 나오는 값은 달라집니다. 제가 분석을 맡았다면 변경 전후에 같은 사례를 내려받아 예상한 행만 달라졌는지 다시 확인할 것 같습니다.

질의응답에서는 AI로 증례기록서(CRF)를 만들어 본 실무자의 경험도 들었습니다. 문서 형태의 초안을 얻은 뒤에도 방문별 입력 항목을 만들고 어떤 조건에서 필수인지, 예외는 어떻게 처리할지 정해야 했습니다. 저도 AI를 활용한 연구 자동화를 진행하고 있어 초안 작성부터 수정과 재시험이 끝날 때까지 걸린 시간을 비교하자는 제안에 공감했습니다.

## 분산형 임상연구에서 원격 방문과 일지를 따로 집계한 이유

한승훈 교수님은 이어 연구계획서의 방문 일정을 서식으로 옮기고 원자료에서 연구 변수를 만드는 작업을 iCReaT에서 어떻게 지원할지 설명하셨습니다. AI가 서식과 분석 계획의 초안을 제안하는 기능은 중장기 개발 방향으로 소개됐습니다.

병원 방문과 원격 방문을 병행한 2025년 파일럿 연구에는 남성 30명이 42일간 참여했습니다. 전원이 연구를 마쳤고 예정된 원격 방문도 90회 모두 진행됐습니다. 같은 기간 피로도 전자일지는 90건 중 88건이 제출됐습니다. 방문 완료율만 보면 일지 두 건이 빠졌다는 사실을 알 수 없습니다. 대면 방문만 한 대조군이 없어 원격 방문 덕분에 중도 이탈이 줄었는지도 이 결과만으로는 알기 어렵습니다.

[![원격 방문 90회, 피로도 일지 88건, 연구를 마친 참여자 30명을 각각 집계한 파일럿 결과](/assets/images/posts/icreat-clinical-data/visits.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/visits.jpg)
*원격 방문 90회, 피로도 일지 88건, 연구를 마친 참여자 30명을 각각 집계한 파일럿 결과*

체온계 연동 예시에서는 앱에 측정값이 들어온 뒤에도 참여자가 본인과 측정 회차를 확인해 제출했습니다. 연구자가 재측정을 요청하면 첫 측정값과 새 값, 둘 중 어느 값을 채택했는지와 그 이유가 필요합니다. 마지막에 전송된 값만 보관하면 나중에 연구팀이 어떤 값으로 분석했는지 설명하기 어렵습니다.

### 시계를 차지 않은 날과 한 걸음도 걷지 않은 날

걸음 수는 파일럿과 별도로 제시된 가상 예시입니다. 첫날 3,000보, 셋째 날 6,000보를 기록했고 둘째 날에는 시계를 차지 않았습니다.

[![미착용일을 제외한 계산과 0보로 입력한 계산의 차이](/assets/images/posts/icreat-clinical-data/steps.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/steps.jpg)
*미착용일을 제외한 계산과 0보로 입력한 계산의 차이*

| 계산 기준 | 계산식 | 해석 |
|---|---|---|
| 관측한 이틀 | (3,000 + 6,000) / 2 | 관측일 평균 4,500보 |
| 미착용일을 0보로 가정한 사흘 | (3,000 + 0 + 6,000) / 3 | 이 가정에서만 평균 3,000보 |
| 실제 사흘 | 둘째 날의 활동량을 모름 | 평균을 확정할 수 없음 |

기기를 착용했는데 자료 전송만 늦었다면 기기 안에 기록이 남아 있을 수 있습니다. 미착용일과 전송 지연을 구분해 두면 뒤늦게 도착한 값으로 어느 날짜의 집계를 갱신해야 할지도 알 수 있습니다.

## 이수연 연구관님의 진료기록 표준화와 웨어러블 시연

국립보건연구원 이수연 연구관님은 수축기 혈압을 예로 들어 방문 때 입력한 값이 분석 자료에서 어떻게 달라지는지 보여 주셨습니다. 첫 방문에 120 mmHg, 4주 방문에 110 mmHg를 기록했다면 4주째 변화량은 -10 mmHg입니다.

[![이수연 연구관님의 임상연구관리시스템 iCReaT 소개](/assets/images/posts/icreat-clinical-data/lee.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/lee.jpg)
*이수연 연구관님의 임상연구관리시스템 iCReaT 소개*

| 단계 | 혈압 예시에서 남기는 정보 |
|---|---|
| 수집 항목 설계(CDASH) | 방문별 수축기 혈압과 단위, 숫자 입력 범위 |
| 표준화한 관측 자료(SDTM) | SYSBP 코드와 각 방문에서 측정한 120, 110 |
| 분석 자료(ADaM) | 기저치 BASE 120, 분석값 AVAL 110, 변화량 CHG -10 |

변화량이 예상과 반대로 나왔다면 기저치로 선택한 방문과 뺄셈 순서를 따라가며 확인할 수 있습니다. 저도 여러 시점에 채취한 검체를 비교할 때 검체 채취일과 결과 보고일 중 무엇을 기준으로 순서를 정했는지 분석표에서 바로 확인할 수 있게 남기고 싶습니다.

[![참여자가 쓰던 기기를 연구에 활용할 때 비교해야 할 측정 항목과 기기별 지원 범위](/assets/images/posts/icreat-clinical-data/watch.jpg){: width="740" }](/assets/images/posts/icreat-clinical-data/watch.jpg)
*참여자가 쓰던 기기를 연구에 활용할 때 비교해야 할 측정 항목과 기기별 지원 범위*

갤럭시 워치 시연에서는 참여자가 동의한 뒤 워치의 심박수, 수면, 활동량 자료를 앱으로 전송하는 과정을 보여 주셨습니다. 참여자가 원래 쓰던 시계를 그대로 쓸 수 있는지 자주 문의받는다고 합니다. 같은 심박수라도 기기에서 계산한 요약값만 받을 수 있는지, 계산에 사용한 원신호까지 받을 수 있는지에 따라 연구팀이 다시 분석할 수 있는 범위가 달라집니다.

## 질의응답에서 다룬 새 용어와 AI의 역할

기존 표준에 없는 항목이 계속 추가되면 어떻게 처리하는지 묻는 질문이 있었습니다. 의료 용어는 AI가 유사한 표준 용어 후보 다섯 개를 제안하고 간호사 등 전문가가 실제 의미를 확인한다고 합니다. 라이프로그는 센서에서 얻은 정보를 어떤 용어로 표현하고 교환할지 별도로 연구 중이라고 설명하셨습니다.

분석 결과에 오류가 있을 때의 책임에 관한 질문도 나왔습니다. 당시 iCReaT는 자료 수집과 관리, 기본적인 기술통계를 지원하고 개별 연구의 최종 통계분석은 연구팀이 자료를 내려받아 진행한다고 답하셨습니다. 오류별 책임 소재까지 논의가 이어지지는 않았습니다.

제가 개발하는 연구용 에이전트에도 용어 후보를 제안할 때 원래 서식의 항목 설명과 단위, 방문 시점을 함께 보여 주는 방식을 적용해 보고 싶습니다. 그래야 검토자가 비슷한 이름의 두 항목을 같은 변수로 써도 될지 판단할 수 있습니다.

세미나를 준비해 주신 분들과 현장 경험을 나눠 주신 연사와 참석자분들께 감사드립니다.

[세미나 안내와 프로그램](https://crbio.or.kr/kr/offline_edu/offline_edu_view.html?offline_edu_uid=64)

[![청람바이오아카데미 iCReaT 교육 이수증](/assets/images/posts/icreat-clinical-data/certificate.jpg){: width="370" }](/assets/images/posts/icreat-clinical-data/certificate.jpg)
