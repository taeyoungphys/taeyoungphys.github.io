---
title: "학부생을 위한 물리 노트"
permalink: /u/q1tedws01c/
layout: single
author_profile: true
sitemap: false
search: false
noindex: true
---

주소를 아는 사람만 들어올 수 있는 페이지입니다. 검색엔진에는 올라가지 않습니다.

읽을 과목을 고르세요.

---

{% assign docs = site.ugrad %}
{% assign ed = docs | where: "subject", "전자기학 2" %}
{% assign qm = docs | where: "subject", "양자역학 1" %}

<div class="ugrad-pick">
  <a class="ugrad-pick__item" href="{{ '/u/q1tedws01c/ed/' | relative_url }}">
    <span class="ugrad-pick__title">전자기학 2</span>
    <span class="ugrad-pick__sub">Griffiths 5 ~ 9장 (8장은 8.1절)</span>
    <span class="ugrad-pick__count">{% if ed.size > 0 %}{{ ed.size }}편{% else %}준비 중{% endif %}</span>
  </a>
  <a class="ugrad-pick__item" href="{{ '/u/q1tedws01c/qm/' | relative_url }}">
    <span class="ugrad-pick__title">양자역학 1</span>
    <span class="ugrad-pick__sub">Griffiths 1 ~ 3장</span>
    <span class="ugrad-pick__count">{% if qm.size > 0 %}{{ qm.size }}편{% else %}준비 중{% endif %}</span>
  </a>
  <a class="ugrad-pick__item ugrad-pick__item--guide" href="{{ '/u/q1tedws01c/order/' | relative_url }}">
    <span class="ugrad-pick__title">공부 순서</span>
    <span class="ugrad-pick__sub">어떤 순서로 읽으면 좋은지</span>
    <span class="ugrad-pick__count">두 과목을 같이 본다면 먼저 읽기</span>
  </a>
</div>
