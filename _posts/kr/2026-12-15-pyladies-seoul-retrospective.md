---
layout: single
title: "PyLadies Seoul 연말 회고에서 발표한 연구 재현성과 AI 검증"
date: 2026-12-15 10:00:00 +0900
lang: kr
ref: pyladies-seoul-retrospective
categories: [AI & Tooling, Research & Community]
tags: [PyLadies, Python, PyCon Korea, IPython, AI Agents, Reproducibility]
permalink: /kr/2026/12/15/pyladies-seoul-retrospective/
excerpt: "2014년 첫 파이콘 한국에서는 IPython으로 분석을 재현하는 방법을 발표했습니다. 12년 뒤 PyLadies Seoul에서 올해 동료들과 AI의 판단을 검증한 과정을 소개했습니다."
header:
  teaser: /assets/images/posts/pyladies-seoul-retrospective/turing.jpg
  og_image: /assets/images/posts/pyladies-seoul-retrospective/turing.jpg
---

{% include lang-switch.html %}

12월 5일 성수동 튜링의 사과에서 열린 [PyLadies Seoul 연말 회고 모임](https://www.meetup.com/ko-kr/seoul-pyladies-meetup/events/317550305/)에서 올해 동료들과 개발한 연구용 AI 에이전트와 검증 결과를 발표했습니다.

[연말 회고 발표자료 전체 보기 (PDF, 18쪽)](/assets/decks/pyladies-seoul-2026.pdf){: .btn .btn--primary }

![연말 모임 장소인 튜링의 사과 입구입니다.](/assets/images/posts/pyladies-seoul-retrospective/turing.jpg){: width="520" }
*연말 모임 장소인 튜링의 사과 입구입니다.*

## 첫 파이콘 한국에서 소개한 IPython

[2014년 첫 파이콘 한국](https://speakerdeck.com/irobii/ka-kyung-kim)에서 저는 IPython 노트북에 생물정보학 분석 코드와 실행 결과를 함께 기록하는 방법을 소개했습니다. 다른 연구자가 같은 데이터와 코드로 분석을 재현할 수 있도록 하기 위해서였습니다. [당시 발표 영상](https://www.youtube.com/watch?v=TuibN8apHRs&t=360s)도 남아 있습니다.

이번 [PyLadies Asia에서 박조은 님이 시연한 marimo](/kr/2026/12/14/pyladies-asia/)를 보면서 공동연구자에게 분석 결과를 공유하는 방법을 다시 생각해 봤습니다. 2014년에는 동료가 제 코드를 실행해 같은 결과를 얻을 수 있도록 분석 과정을 기록했습니다. 지금은 동료가 직접 분석 조건을 바꿔 보면서 어느 조건에서 결과가 달라지는지 함께 확인하고 싶습니다.

![2014년 파이콘 한국 발표를 소개한 회고 자료입니다.](/assets/images/posts/pyladies-seoul-retrospective/retro2.jpg)
*2014년 파이콘 한국 발표를 소개한 회고 자료입니다.*

이후 몇 년은 파이콘 일정이 휴가와 자주 겹쳐 참석하지 못했습니다. 지난해 동국대에서 열린 파이콘 한국에 다시 갔습니다. 올해는 PyTorch Day Korea에서 예전에 Python Korea 활동을 함께했던 분들도 오랜만에 뵈었습니다.

## 논문 한 문장을 확인하는 데 필요한 자료

올해 초에는 암 유전자 검사에서 발견한 변이와 관련 논문을 한 보고서에 담는 작업을 소개했습니다. 이후 VeriVar를 만들며 보고서의 문장마다 인용한 논문이 실제로 그 변이에 관한 설명을 뒷받침하는지 확인했습니다. 같은 유전자에 관한 논문이라도 다른 위치의 변이를 다룬다면 그 문장의 근거로 쓰기 어렵습니다.

NVIDIA 해커톤에서 동료들과 개발한 FlyGate에서는 약물 안전성 메모를 검토했습니다. 원문에는 약을 복용한 뒤 증상이 나타났다고만 적혀 있는데 요약문에 약이 증상의 원인이라고 쓰면 원문보다 강한 결론을 내리게 됩니다. 숫자를 대조할 때와는 또 다른 검토가 필요했습니다.

## 단일세포와 병리 영상 연구에서 비교한 결과

올해 가짜연구소 동료들과 연구용 AI 에이전트를 개발하면서 확인할 일이 하나 더 생겼습니다. 코드를 다시 실행해 같은 수치를 얻더라도 그 수치를 검토한 AI가 매번 같은 결론을 내릴지는 알 수 없었습니다.

![7월 PseudoCon에서 소개한 가짜연구소 AutoBioX의 두 연구입니다.](/assets/images/posts/pyladies-seoul-retrospective/retro6.jpg)
*7월 PseudoCon에서 소개한 가짜연구소 AutoBioX의 두 연구입니다.*

11월 GIW에서는 가짜연구소 AutoBioX 동료들과 진행한 연구 두 건을 발표했습니다. 단일세포 연구에서는 같은 시점에 관측한 세포를 두 방법으로 분석해 유전자별 변화 속도의 순위를 비교했습니다. 두 방법에서 유전자 순위는 비슷했습니다.

[병리 영상 연구](/kr/2026/12/06/giw-pathology-poster/)를 학회 뒤에 다시 살펴볼 때는 한 환자의 슬라이드가 여러 장일 수 있어 환자별로 결과를 묶었습니다. 수용체 검사에 따라 항HER2 치료군으로 분류된 13명이 영상 예측을 적용하면 모두 내분비치료군으로 분류됐습니다. 같은 규칙에 두 종류의 값을 넣어 비교한 결과로, 실제 환자들이 받은 치료를 조사한 것은 아닙니다.

![GIW에서 동료들과 발표한 병리 영상 연구를 소개했습니다.](/assets/images/posts/pyladies-seoul-retrospective/retro13.jpg)
*GIW에서 동료들과 발표한 병리 영상 연구를 소개했습니다.*

## 같은 분석을 열 번 검토한 AI의 판단

11월 AWS Community Day에서 소개한 실험에서는 병리 영상 분석 결과 하나를 Amazon Bedrock의 두 모델에 각각 열 번씩 검토하도록 했습니다. Nova Lite는 열 번 모두 요청한 형식에 맞춰 답했지만, 일곱 항목 중 두 항목은 판정이 바뀌었습니다. Claude Haiku 4.5가 형식을 지킨 여덟 번의 답변만 비교해도 일곱 항목 모두 한 번 이상 판정이 달라졌습니다.

학습 자료와 평가 자료가 섞였는지 묻는 항목에서 Haiku 4.5는 통과 2회, 주의 3회, 해당 없음 3회로 답했습니다. 같은 답을 열 번 받아도 그 판단이 맞는지는 따로 확인해야 합니다. 학습용과 평가용 데이터에 같은 환자가 포함됐다는 지적이 나오면 두 목록에서 환자 ID를 대조해야 합니다.

엿새 전 PyLadies Asia에서 김윤서 님은 검토를 맡은 에이전트가 원자료를 직접 읽어 앞서 보고된 수치를 다시 계산하는 과정을 보여 주셨습니다. 저희도 환자 수를 검토할 때 분석에 사용한 환자 목록을 읽어 중복 여부를 직접 확인하는 단계까지 추가해 보고 싶습니다.

![AWS Community Day에서 발표한 실험을 연말 모임에서 다시 소개했습니다.](/assets/images/posts/pyladies-seoul-retrospective/retro14.jpg)
*AWS Community Day에서 발표한 실험을 연말 모임에서 다시 소개했습니다.*

## PyLadies Seoul 참가자들의 커뮤니티 활동

11월 29일 [PyLadies Asia Conference](/kr/2026/12/14/pyladies-asia/)에서 참여한 세션과 핸즈온도 간단히 소개했습니다.

![11월 29일에 찍은 등록 데스크와 Apache Airflow 부스 사진을 넣은 장표입니다.](/assets/images/posts/pyladies-seoul-retrospective/retro15.jpg)
*11월 29일에 찍은 등록 데스크와 Apache Airflow 부스 사진을 넣은 장표입니다.*

다른 분들의 회고에서는 파이콘 부스에서 처음 만난 사람들과 대화를 이어 간 이야기부터 차를 즐기게 된 이야기까지 들을 수 있었습니다. 윤수진 님은 PyLadies Seoul과 Django Korea를 운영하면서 해 온 일과 AWSKRUG Women in Cloud에서 맡은 역할을 소개하셨습니다.

![연말 모임에서 만난 눈사람 간식입니다.](/assets/images/posts/pyladies-seoul-retrospective/dessert.jpg){: width="320" }
*연말 모임에서 만난 눈사람 간식입니다.*

모임 후에는 [단일세포 분석 결과를 marimo로 다시 집계했습니다](/kr/2026/12/15/marimo-single-cell-qc/). 내년에는 공동연구자들과 이 노트북을 함께 사용해 보고, 분석 조건별로 그래프를 따로 만들어 보내던 때와 비교해 결과를 검토하기가 얼마나 편해졌는지 공유하고 싶습니다.

회고 모임을 준비해 주신 PyLadies Seoul 운영진과 각자의 경험을 공유해 주신 참가자분들께 감사드립니다.
