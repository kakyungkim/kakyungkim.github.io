---
layout: single
title: "marimo로 확인한 단일세포 분석의 선별 기준과 세포 구성비"
date: 2026-12-15 11:00:00 +0900
lang: kr
ref: marimo-single-cell-qc
categories: [AI & Tooling, Research & Community]
tags: [Python, IPython, Jupyter, marimo, PyLadies, scRNA-seq]
permalink: /kr/2026/12/15/marimo-single-cell-qc/
excerpt: "세포 21,878개에서 검출 유전자 수 기준을 바꿔 계통별 구성비를 비교했습니다. Jupyter Notebook과 marimo에서 계산을 갱신하는 방법과 실행 예제를 소개합니다."
header:
  teaser: /assets/images/posts/pyladies-asia/marimo.jpg
  og_image: /assets/images/posts/pyladies-asia/marimo.jpg
---

{% include lang-switch.html %}

[PyLadies Asia에서 박조은 님의 marimo 발표](/kr/2026/12/14/pyladies-asia/)를 듣고 가짜연구소에서 단일세포 분석에 사용한 자료를 다시 열어 봤습니다. 세포마다 검출된 유전자 수가 다른데, 일정 수 이상의 유전자가 검출된 세포만 골랐을 때 세포 구성이 얼마나 달라지는지 확인했습니다.

## IPython Notebook에서 Jupyter Notebook으로

[2014년 첫 파이콘 한국](https://2014.pycon.kr/2014/program/22)에서 제가 발표한 주제는 ‘IPython으로 상호적, 재현 가능한 생물정보학 연구하기’였습니다. 당시의 IPython Notebook이 지금의 Jupyter Notebook으로 이어졌습니다. 여러 언어에서 쓸 수 있는 노트북 기능은 Jupyter로 분리됐고 IPython은 지금도 Python 코드를 실행하는 데 쓰입니다. [IPython 프로젝트 연혁](https://ipython.org/about/)에 이 과정이 설명돼 있습니다.

분석 노트북에서는 코드와 결과를 함께 볼 수 있지만, 화면에 남아 있는 그래프가 지금 적혀 있는 조건으로 계산됐는지 확인할 때는 실행 순서도 봐야 합니다. [Pimentel 등은 공개 노트북을 다시 실행해 본 연구](https://doi.org/10.1109/MSR.2019.00077)에서 실행 순서와 재현성 문제를 조사했습니다.

## 기준값을 바꿨을 때 다시 계산할 범위

[Jupyter Notebook](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html)에서 기준값을 정한 셀과 그래프를 그리는 셀만 실행하면 그 사이에 계산한 비율은 이전 값으로 남을 수 있습니다. 저는 최종 결과를 확인할 때 커널을 다시 시작하고 전체 셀을 실행합니다.

[marimo](https://docs.marimo.io/guides/reactivity/)는 어느 셀에서 변수를 정의하고 어디서 사용하는지 추적합니다. 기본 설정에서는 기준값이 바뀌면 그 값에 의존하는 셀이 차례로 실행됩니다. 이번 노트북에서는 집계 파일을 읽는 셀을 따로 두고, 슬라이더를 바꾸면 해당 기준의 세포 수를 불러와 비율과 표를 갱신하도록 했습니다.

![박조은 님이 소개한 marimo의 입력과 계산, 출력 관계](/assets/images/posts/pyladies-asia/marimo.jpg)

## 세포 21,878개의 계통별 구성비 비교

[공개 데이터 GSE209878](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE209878)를 바탕으로 기존 프로젝트에서 전처리를 마친 세포를 사용했습니다. 기존에 클러스터별 표지 유전자 점수로 붙인 7개 계통 분류는 그대로 두었습니다. 아래 예시는 marimo와 같은 집계표를 브라우저에서 읽습니다. 0은 추가 선별을 하지 않은 상태입니다. 2,000과 3,000을 차례로 눌러 보세요.

<iframe src="/assets/marimo-cells/cells-kr.html" title="marimo로 확인한 단일세포 분석의 선별 기준과 세포 구성비" width="100%" height="675" style="border:0"></iframe>

[전체 화면으로 보기](/assets/marimo-cells/cells-kr.html)

| 세포당 검출 유전자 수 | 남은 세포 | 림프계 세포 | 림프계 비율 |
|---|---:|---:|---:|
| 추가 선별 전 | 21,878 | 320 | 1.46% |
| 2,000개 이상 | 20,668 | 101 | 0.49% |
| 3,000개 이상 | 11,590 | 34 | 0.29% |

2,000개를 기준으로 삼으면 전체 세포는 약 94%가 남지만 림프계로 분류된 세포는 320개 중 101개만 남습니다. 전체 세포 수만 확인했다면 특정 계통이 이만큼 줄었다는 사실을 놓쳤을 겁니다.

세 가지 기준을 비교한 목적은 선별에 따라 결과가 얼마나 달라지는지 확인하는 데 있습니다. 이 결과만으로 적절한 기준을 정하거나 조직 내 세포 구성이 달라졌다고 해석할 수는 없습니다. 다시 군집을 나누거나 분류를 변경하지도 않았습니다. [SampleQC 논문](https://pubmed.ncbi.nlm.nih.gov/36765378/)은 세포 유형과 표본에 따라 품질 지표 분포가 다른 상황을 다룹니다.

## 같은 결과를 확인하는 방법

[노트북 코드](/assets/marimo-cells/cells.py)와 [집계표](/assets/marimo-cells/counts.json)를 같은 폴더에 저장하고 그 폴더에서 아래 명령을 실행하면 됩니다. Python 3.11 이상과 uv가 필요합니다.

```sh
uv run --with marimo==0.26.1 marimo run cells.py
```

원본에서 검출 유전자 수와 계통 정보만 읽고 0부터 5,000까지 250씩 바꿔 가며 집계했습니다. 21개 조건에서 각 계통의 세포 수를 별도 반복문으로 검산한 뒤 marimo에서도 모든 조건의 합계와 비율을 확인했습니다. 공유한 파일로는 집계 이후의 계산을 재현할 수 있습니다. 원자료의 전처리와 세포 분류 과정은 포함하지 않았습니다.
