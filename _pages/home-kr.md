---
permalink: /kr/
title: ""
layout: archive
author_profile: true
---

<p class="page__lead">임상 유전체와 의료 AI 연구에 쓴 분석법, 결과를 검증하며 발견한 점, 학회에서 나눈 질문을 기록합니다.</p>

{% assign featured = site.posts | where: "lang", "kr" | where: "featured", true %}
{% if featured.size > 0 %}
<h3 class="archive__subtitle">⭐ 추천 글</h3>
{% for post in featured %}
  {% include archive-single.html %}
{% endfor %}
{% endif %}

<h3 class="archive__subtitle">최근 글</h3>

{% assign posts = site.posts | where: "lang", "kr" %}
{% for post in posts %}
  {% unless post.featured %}{% include archive-single.html %}{% endunless %}
{% endfor %}
