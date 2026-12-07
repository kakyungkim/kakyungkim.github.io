---
layout: single
title: "GIW 2026 세션 후기 | 공간유전체, 롱리드 시퀀싱, 환자 유래 오가노이드"
date: 2026-12-07 00:00:00 +0900
lang: kr
ref: giw-spatial-long-reads-organoids
categories: [Bioinformatics, Research & Community]
tags: ["GIW 2026", "Spatial Genomics", "Long Reads", "Organoids"]
permalink: /kr/2026/12/07/giw-spatial-long-reads-organoids/
excerpt: "GIW 현장 장표로 대장암의 세포 이웃, 생쥐 조직 12곳의 전장 RNA 지도, 환자 유래 오가노이드의 약물 반응을 살펴봤습니다. 각 분석이 실제로 측정한 것과 다음 검증에 필요한 자료를 정리했습니다."
header:
  teaser: /assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg
  og_image: /assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg
---

{% include lang-switch.html %}

같은 유전자가 두 세포에서 비슷한 양으로 발현돼도, 한 세포가 종양 안에 있고 다른 세포가 면역세포 옆에 있다면 해석은 달라질 수 있습니다. 같은 유전자에서 어느 엑손이 이어졌는지에 따라서도 만들어지는 RNA가 달라집니다. GIW 2026에서 들은 공간유전체와 롱리드 발표는 발현량 표 한 칸에 무엇이 빠져 있는지를 다른 방법으로 보여줬습니다. 마지막 날 오가노이드 세션에서는 아예 환자 종양에서 키운 조직에 약물을 처리해 반응을 측정했습니다.

저희는 앞서 [단일세포에서 전사 속도와 시간차를 추정하는 연구](/kr/2026/12/05/giw-2026-rna-velocity/)와 [병리 영상으로 예측한 분자검사값을 치료군 배정에 넣은 연구](/kr/2026/12/06/giw-pathology-poster/)를 발표했습니다. 그 두 연구를 염두에 두고 11월 19일과 20일에 본 장표를 다시 살펴봤습니다.

## 공간유전체에서 세포 하나와 그 이웃을 함께 보는 방법

11월 19일 Jian Ma 교수님의 전체 강연은 세포를 모델에 어떻게 입력할지부터 시작했습니다. 같은 발현 행렬이라도 유전자 이름을 어떤 수치로 표현할지, 발현량을 연속값으로 줄지 구간으로 나눌지, 유전자를 어떤 순서로 놓을지 선택해야 합니다. 공간 전사체에서는 여기에 조직 안의 좌표가 더해집니다. 두 세포의 발현이 비슷할 때, 두 세포가 나란히 있는지 서로 멀리 떨어져 있는지까지 구별할 수 있습니다.

대장암 사례에서 소개한 STEAMBOAT는 한 세포 자체의 유전자 발현 프로그램, 가까운 이웃의 영향, 더 먼 조직 영역과의 관계를 나눠 모델링했습니다. 발표 화면 왼쪽에는 모델의 각 부분이 어느 거리의 정보에 무게를 두는지 표시돼 있습니다. 오른쪽에는 그중 한 부분이 포착한 특징과 관련된 유전자 프로그램이 있고 아래에는 해당 공간 특징으로 환자를 나눈 생존 곡선이 있습니다. 같은 세포 유형이 몇 개 있느냐를 세는 분석에서, 어떤 세포들이 어느 범위에서 함께 나타나는지를 보는 분석으로 확장한 사례였습니다. 생존 곡선이 갈라졌다는 관찰만으로 세포 배치가 예후 차이를 일으켰다고 단정할 수는 없습니다. [STEAMBOAT 연구](https://doi.org/10.1101/2025.04.06.647437)

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/spatial-scales.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/spatial-scales.jpg" alt="대장암의 거리별 세포 특징과 환자 생존 곡선을 비교한 STEAMBOAT 장표" loading="lazy"></a>
  <figcaption>Jian Ma, 11월 19일. 한 모델 안에서도 특징에 따라 가까운 이웃과 더 먼 영역에 주는 가중치가 달랐다.</figcaption>
</figure>

난소암 자료에 적용한 SpiderNet은 세포 사이에서 신호를 보내는 쪽과 받는 쪽을 구분했습니다. 예컨대 같은 리간드와 수용체가 조직에 있어도, 어떤 세포 유형이 각각을 발현하는지에 따라 후보가 되는 조합은 달라집니다. 아래 열지도에서는 세포가 속한 공간적 이웃과 리간드·수용체 경로를 대조해 어느 환경에서 어떤 조합이 두드러지는지 읽을 수 있습니다. 발현과 위치로 좁힌 조합이 실제로 신호를 주고받는지는 그다음 실험에서 확인할 일입니다.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/sender-receiver.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/sender-receiver.jpg" alt="난소암의 공간적 이웃과 리간드·수용체 경로를 대조한 SpiderNet 열지도" loading="lazy"></a>
  <figcaption>Jian Ma, 11월 19일. 왼쪽은 세포 유형 조합, 오른쪽은 공간적 이웃별 신호 경로 패턴이다.</figcaption>
</figure>

강연 후반의 Fast-Higashi에서는 ‘공간’의 뜻도 바뀌었습니다. 앞에서는 조직 안의 세포 좌표를 봤다면 여기서는 같은 세포핵 안에서 어떤 염색체 구간들이 가까이 접촉하는지 단일세포 Hi-C로 측정했습니다. 연구팀은 접촉 구조로 나눈 세포 집단을 RNA 발현과 염색질 접근성(ATAC) 지도로 나눈 집단과 나란히 보여줬습니다. 저희 단일세포 연구에서도 접근성과 RNA를 함께 썼기 때문에, 두 지도가 비슷해 보인다는 것과 한쪽의 변화가 다른 쪽보다 먼저 일어났다는 주장을 구분해야 한다는 점이 특히 와닿았습니다.

## 롱리드가 드러낸 삽입과 RNA의 엑손 조합

11월 20일 오전 세션에서는 긴 DNA나 RNA 분자를 이어 읽는다는 한 기술이 서로 다른 문제에 쓰였습니다. Xiaowei Zhu 님은 일부 세포에만 있는 이동성 유전요소 삽입을 찾았습니다. 삽입을 지지하는 판독값이 적으면 후보 하나를 놓치기도 쉽고 정렬이 잘못된 한 가닥을 진짜 변이로 읽기도 쉽습니다. 발표에서는 실제 롱리드에 비율을 달리한 삽입을 섞어 정답을 아는 조건에서 검출력을 살폈습니다. HepG2 세포주에서는 여러 도구의 후보를 별도 표적 검사인 TIP-seq와 대조했습니다. 합성 자료에서는 놓친 삽입을 셀 수 있습니다. 실제 세포주에서는 표적 검사에서 검출되지 않은 후보도 남으므로 두 검사의 불일치만으로 오탐 수를 정할 수 없습니다.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/mei-benchmark.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/mei-benchmark.jpg" alt="HepG2에서 롱리드 도구가 검출한 삽입과 TIP-seq로 찾은 후보의 중첩" loading="lazy"></a>
  <figcaption>Xiaowei Zhu, 11월 20일. 아래 표는 세 도구가 찾은 후보를 TIP-seq 검출 여부로 나눠 보여준다.</figcaption>
</figure>

Se Song Jang 님이 다룬 대상은 기존 엑솜이나 숏리드 검사 뒤에도 해석이 남은 가족들이었습니다. 긴 판독값으로 같은 염색체에 놓인 변이를 연결하고 반복서열과 주변 메틸화를 함께 읽는 과정을 보여줬습니다. AFF3 사례에서는 반복서열이 늘어난 위치와 프로모터의 메틸화가 함께 제시됐습니다. 유전자 이름 하나를 후보로 남기는 것과, 그 자리에서 관찰된 구조 변화와 조절 상태를 함께 기술하는 것에는 차이가 있습니다. 뒤이어 Hyeji Lee 님은 자녀에게 새로 생긴 변이 후보를 조립 결과와 개별 판독값 양쪽에서 살피고 여러 세대의 자료에서는 그 후보가 다음 세대로 전달됐는지도 확인하는 방법을 소개했습니다.

박지환 교수님은 DNA에서 RNA로 초점을 옮겼습니다. 한 유전자에서 만들어져도 이어 붙인 엑손 구성이 다르면 서로 다른 전사체, 즉 아이소폼이 됩니다. RNA의 3′ 말단 근처만 읽는 단일세포 실험으로는 한 세포에서 그 유전자가 얼마나 발현됐는지 셀 수 있어도 앞쪽의 어떤 엑손들이 같은 분자에 함께 들어 있는지는 놓칠 수 있습니다. 연구팀은 생쥐 기관과 조직 12곳에서 얻은 세포 또는 세포핵 103,304개의 전장 전사체로 지도를 만들었습니다. Tpm1 장표에서는 위쪽의 세포 유형별 읽힘을 아래쪽의 엑손 구조에 맞춰 볼 수 있습니다. 모두 Tpm1이라고 합산한 뒤에는 보이지 않던 차이입니다. [Ouro-Seq 연구](https://doi.org/10.1101/2025.01.17.633678)

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/tpm1.jpg" alt="세포 유형별 Tpm1 읽힘을 엑손 구조에 맞춰 놓은 생쥐 롱리드 지도" loading="lazy"></a>
  <figcaption>박지환 교수님, 11월 20일. 위쪽의 세포 유형별 신호와 아래쪽의 전사체 구조를 같은 유전자 위치에서 읽을 수 있다.</figcaption>
</figure>

알츠하이머병 사례에서는 흥분성 뉴런이 FGF5의 어떤 아이소폼을 더 많이 사용하는지 비교했습니다. 발표에서는 대조군보다 질환군에서 FGF5-201의 비중이 높았습니다. 두 아이소폼인 FGF5-201과 FGF5-203을 비교해 단백질 도메인이 어떻게 달라질 수 있는지 구조 모형을 함께 보여줬습니다. 여기서 측정한 것은 RNA 형태의 사용 비율입니다. 단백질의 결합이나 신호 기능이 실제로 달라지는지는 별도로 측정해야 합니다. 제가 RNA velocity 결과를 유전자 단위로 볼 때도, 순위가 바뀐 유전자가 여러 전사체를 한데 묶고 있는지부터 확인해 볼 만합니다.

## 메타셀과 오가노이드에서 평균을 읽는 법

20일 오후 Insuk Lee 교수님의 MetacellFormer 발표에서는 유사한 세포를 어디까지 한데 묶을지가 쟁점이었습니다. 단일세포 RNA 자료에서는 가까운 상태의 세포라도 어떤 유전자는 한쪽에서만 검출됩니다. 비슷한 세포의 발현을 모아 메타셀을 만들면 우연히 빠진 값의 영향이 줄고 함께 발현하는 유전자들의 순위가 더 안정적일 수 있습니다. 연구팀은 메타셀을 기본 학습 단위로 삼은 모델의 결과를 소개했습니다. 질의 때는 세포를 몇 개씩 묶는지, 표본 안에서만 묶는지 아니면 전체 데이터에서 묶는지를 물었습니다. 저희 자료에 적용한다면 흔한 세포의 순위가 안정되는 정도와 드문 세포 상태가 평균 속에 섞이는 정도를 함께 보고 싶습니다.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/metacell.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/metacell.jpg" alt="단일세포와 메타셀을 학습 단위로 삼을 때의 차이를 설명한 요약 장표" loading="lazy"></a>
  <figcaption>Insuk Lee, 11월 20일. 유사한 세포를 모아 발현의 잡음을 줄이는 것이 메타셀 학습의 출발점이었다.</figcaption>
</figure>

Sang-Yun Lee 님의 발표 화면에서는 환자의 종양에서 키운 오가노이드를 여러 웰에 나눠 약물 농도별로 비교했습니다. 왼쪽의 녹색 신호는 살아 있는 오가노이드를 보여 줍니다. 농도마다 얻은 생존 신호를 상대 생존율로 나타내고 오른쪽처럼 용량 반응 곡선을 그립니다. 같은 농도 범위에서 곡선 아래 면적을 비교하면 특정 농도 한 점에 의존하지 않고 어느 모델에서 약물을 처리한 뒤 생존율이 더 많이 떨어졌는지 볼 수 있습니다. 같은 AUC라는 약어를 쓰더라도 이 면적의 축은 약물 농도와 생존율입니다. 병리 영상 글에서 HPV 양성과 음성을 얼마나 잘 구별했는지 나타낸 AUROC와는 뜻이 다릅니다.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-readout.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-readout.jpg" alt="약물 농도별 오가노이드 생존 신호를 용량 반응 곡선으로 옮긴 화면" loading="lazy"></a>
  <figcaption>Sang-Yun Lee, 11월 20일. 왼쪽은 여러 웰의 영상이고 오른쪽은 그 신호를 농도별로 읽은 결과다.</figcaption>
</figure>

폐암 사례에서는 여러 환자 유래 모델에 대해 대조 약물과 후보 약물의 반응을 나란히 놓았습니다. 한 모델에서 잘 듣는 약물이 다른 모델에서도 같은 순위에 오는지 읽을 수 있는 구성입니다. 난소암 사례에서는 유전체 검사에서 얻은 BRCA1/2 상태로 환자를 나눈 경우와 오가노이드 약물 반응으로 나눈 경우의 무재발 생존을 대조했습니다. 환자에게 어떤 약을 선택하면 더 도움이 되는지까지 말하려면, 검사 두 가지를 결합한 예측을 미리 정하고 새 환자에서 검증해야 합니다. 발표의 마지막 장표에서도 다기관 전향 연구를 다음 단계로 제시했습니다.

<figure>
  <a href="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-validation.jpg"><img src="/assets/images/posts/giw-spatial-long-reads-organoids/organoid-validation.jpg" alt="유전체 검사와 오가노이드 약물 반응을 결합한 전향 검증 계획" loading="lazy"></a>
  <figcaption>Sang-Yun Lee, 11월 20일. 발표를 마무리하며 두 검사를 결합한 예측과 다기관 검증을 다음 단계로 제시했다.</figcaption>
</figure>

저희 유방암 포스터에서는 영상 예측값을 썼을 때 수용체 검사와 다른 치료군에 배정된 환자를 찾았습니다. 실제 약물 반응은 그 자료에 없었습니다. 오가노이드 강연을 보고 나니 후속 연구에서 무엇을 비교하고 싶은지 더 분명해졌습니다. 같은 환자에서 수용체 검사와 영상 예측이 엇갈릴 때 그 환자의 오가노이드에서도 약물별 반응이 갈리는지 먼저 보고 싶습니다. 배양한 조직에서 본 반응을 환자의 치료 결과와 연결하는 검증은 그다음입니다.

## Meteor Biotech의 SLACS로 조직에서 관심 부위 고르기

11월 19일 Meteor Biotech의 Yoonyoung Lee 님은 조직 영상을 보고 원하는 세포나 부위를 고른 뒤 레이저로 분리하는 SLACS를 소개했습니다. 같은 절편에서 종양과 그 주변을 따로 채취하면 RNA나 단백질을 분석한 뒤에도 어느 부위에서 나온 신호인지 알 수 있습니다. 발표에서는 삼중음성 유방암 조직의 위치별 전사체와 단백질체를 비교한 사례를 보여주셨습니다. [Meteor Biotech의 SLACS 소개](https://meteorbiotech.com/about-us)

앞서 Jian Ma 교수님은 대장암 조직에서 이웃 세포에 따라 발현 패턴이 어떻게 달라지는지 보여주셨습니다. SLACS 발표를 들으며 떠올린 비교는 종양 중심과 경계였습니다. 같은 환자의 절편에서 두 부위를 따로 골라 분석하면 RNA에서 보인 차이가 단백질에서도 나타나는지 살펴볼 수 있겠습니다.

[함께 읽기 · GIW 연구용 에이전트 강연과 Paper2Agent·Virtual Lab 실습](/kr/2026/12/07/giw-research-agents/) · [GIW 공식 프로그램](https://giw2026.ksbi.or.kr/plenary-lectures)
