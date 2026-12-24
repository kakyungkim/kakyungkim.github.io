---
layout: single
published: true
title: "AWS Step Functions와 Nextflow의 역할 분담, Genomics England의 유전체 분석 사례"
date: 2026-12-25 00:35:00 +0900
lang: kr
ref: step-functions-nextflow
categories: [Life Science, Research & Community]
tags: [Nextflow, AWS, Seqera, 재현성]
permalink: /kr/2026/12/25/step-functions-nextflow/
excerpt: "Genomics England가 AWS Step Functions와 Seqera Platform으로 Nextflow를 실행하고 결과를 연구 환경에 전달한 과정을 그림과 파일 추적 예제로 설명합니다."
header:
  teaser: /assets/images/posts/step-functions-nextflow/kr/architecture.png
  og_image: /assets/images/posts/step-functions-nextflow/kr/architecture.png
---

{% include lang-switch.html %}

[Nextflow KR 송년 밋업](/kr/2026/12/25/nextflow-kr-year-end/)에서 Genomics England의 Simon Murray 님이 발표한 영상을 보던 중, AWS Step Functions가 작업 순서를 관리하는데 Nextflow까지 쓰는 이유를 묻는 질문이 나왔습니다.

이 사례에서 **AWS Step Functions는 시료 목록 접수부터 연구 환경으로 결과를 전달하는 과정까지 관리했습니다. Nextflow는 유전체 재정렬을 위한 분석 단계와 데이터 흐름을 조율했습니다.** 그 사이에서 Seqera Platform이 실행 요청을 받아 등록된 파이프라인을 시작했습니다.

연구자가 시료 하나의 정렬 결과를 찾는 과정을 따라가면 이 구분이 실무에서 왜 중요한지 알 수 있습니다.

![S3의 시료 목록에서 Step Functions와 Seqera Platform을 거쳐 Nextflow를 실행하고 CRAM과 나머지 파일을 각각 전달하는 구조](/assets/images/posts/step-functions-nextflow/kr/architecture.png)

## 시료 목록 접수부터 결과 전달까지

Genomics England는 서로 다른 시기에 분석한 유전체를 한데 모아 연구에 활용하려고 했습니다. 그동안 진료에 쓰는 분석 도구가 여러 차례 바뀌었습니다. 연구팀은 시료를 같은 조건에서 비교할 수 있도록 기존 데이터를 공통 기준에 맞춰 다시 정렬했습니다.

[Murray의 발표 2분 52초부터](https://www.youtube.com/watch?v=2cwYmjShKBg&t=172s) 시료 목록이 들어온 뒤 어떤 일이 일어나는지 설명합니다.

| 시점 | 담당 도구와 작업 |
|---|---|
| 시료 목록이 S3에 도착하면 | AWS Step Functions가 실행됩니다. |
| 분석을 시작할 때 | Step Functions가 Seqera Platform의 Actions를 통해 Nextflow 워크플로를 시작합니다. |
| 재정렬하는 동안 | Nextflow가 입력 데이터와 작업 사이의 의존 관계에 따라 실행을 조율합니다. 실제 정렬 계산은 DRAGEN이 수행합니다. |
| 분석이 끝나면 | Step Functions가 관리하는 절차에 따라 출력 버킷의 파일을 연구자가 접근할 수 있는 환경으로 옮깁니다. |

마지막 단계에서 파일의 목적지가 갈립니다. 정렬 결과를 담은 CRAM 파일은 AWS의 시퀀스 저장소로, 나머지 파일은 S3 버킷으로 갑니다. 연구자가 CRAM 파일을 찾는다면 S3 버킷만 둘러봐서는 놓칠 수 있습니다.

## 시료 ID로 실행 기록 연결하기

[Seqera Platform의 pipeline actions](https://docs.seqera.io/platform-cloud/pipeline-actions/overview)는 외부 요청으로 미리 설정한 파이프라인을 실행할 수 있게 합니다. 발표에서는 시료 목록이 들어오면 이 기능으로 재정렬을 시작한다고 설명했습니다. 그림은 논리적인 실행 순서만 보여 줍니다. S3 이벤트를 연결한 세부 구성이나 완료를 감지하는 방식은 생략했습니다.

Nextflow 안에서는 앞 단계가 만든 파일을 다음 단계의 입력으로 연결합니다. 예를 들어 정렬 파일로 품질 지표를 계산한다면 해당 파일이 준비돼야 그 계산을 시작할 수 있습니다. DRAGEN은 정렬을 수행하는 프로그램이고, Nextflow는 그 프로그램을 언제 어떤 입력으로 실행할지 관리합니다.

운영 기록을 설계할 때는 시료 ID, Step Functions 실행 ID, Seqera 실행 ID와 최종 파일 위치를 연결해 두면 좋습니다. 아래는 설명을 위해 만든 가상 예시입니다. Genomics England의 실제 시료 번호나 운영 로그는 사용하지 않았습니다.

| 확인할 기록 | 가상 시료 S017의 예 |
|---|---|
| 접수 | 시료 목록에 S017 포함, 요청 번호 batch-42 |
| 실행 | batch-42에 연결한 분석 run-103 완료 |
| 출력 | 출력 버킷에 S017.cram 생성 |
| 전달 | 연구 환경의 시퀀스 저장소에서 가져오기 상태를 확인할 차례 |

## 분석은 성공했는데 파일이 보이지 않는 경우

가상 시료 S017의 분석은 완료됐지만 연구자가 정렬 파일을 찾지 못한다고 가정해 보겠습니다.

먼저 해당 실행의 출력 버킷에 기대한 파일이 있는지 봅니다. **출력 버킷에 파일이 있으면 분석이 끝난 뒤의 전달 과정부터 확인할 수 있습니다.** Step Functions 실행 이력에서 전달 단계가 끝났는지, 파일 형식에 맞는 저장소로 갔는지, 연구자에게 읽기 권한이 있는지 차례로 확인합니다.

반대로 출력 버킷에 파일이 없다면 시료 목록과 실행 기록을 대조합니다. 해당 시료가 입력에 포함됐는지, 어떤 작업이 파일을 만들었는지, 결과를 어느 경로에 저장하도록 설정했는지 확인합니다. 이때 단서가 되는 것이 [Nextflow 워크플로에 정의한 입력과 출력](https://docs.seqera.io/nextflow/workflow)입니다.

분석을 다시 실행할 때도 이 구분이 유용합니다. Nextflow의 [`-resume` 옵션](https://docs.seqera.io/nextflow/cache-and-resume)은 작업 캐시와 작업 디렉터리의 산출물을 확인해 이전 계산을 재사용합니다. 분석이 끝난 뒤 별도 서비스에서 실패한 파일 전송까지 이 옵션이 복구해 주지는 않습니다.

## 다른 프로젝트에 적용할 때의 기준

[AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)는 여러 서비스의 작업을 연결하고 실행 상태를 추적할 수 있습니다. 위 사례에서 두 도구의 역할을 나눈 방식은 Genomics England의 설계 선택입니다. 작은 분석을 로컬에서 실행할 때는 Nextflow만으로도 시작할 수 있습니다.

새 프로젝트에서는 분석 프로그램이 파일을 쓰는 위치와 연구자가 그 파일을 읽는 위치를 설계도에 함께 표시하려고 합니다. 두 위치가 다르면 그 사이에서 누가 파일을 옮기고 어떤 기록으로 전달을 확인할지까지 정해야 합니다.
