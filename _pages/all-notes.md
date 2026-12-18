---
title: "물리 노트 전체 목차"
permalink: /n/ukc20n06az2u/
layout: single
author_profile: true
sitemap: false
search: false
noindex: true
---

카드를 누르면 그 과목의 목차로 갑니다.

{% assign docs = site.ugrad | concat: site.grad | sort: "order" %}
{% assign subjects = "전자기학 2|양자역학 1|대학원 양자역학|대학원 고체물리" | split: "|" %}
{% assign scopes = "Griffiths 5 ~ 9장 (8장은 8.1절)|Griffiths 1 ~ 3장|Sakurai 1.1절 ~ 3.6절|Kittel 1장 ~ 9장" | split: "|" %}
{% assign links = "/u/q1tedws01c/ed/|/u/q1tedws01c/qm/|/g/lphr6svo0euh/|/g/lphr6svo0euh/sp/" | split: "|" %}
{% assign groups = "학부|대학원" | split: "|" %}

{% for g in groups %}
{% assign start = forloop.index0 | times: 2 %}

## {{ g }}

<div class="ugrad-pick">
{%- for s in subjects offset: start limit: 2 %}
  {%- assign i = forloop.index0 | plus: start %}
  {%- assign all = docs | where: "subject", s %}
  {%- assign main = all | where_exp: "d", "d.kind != 'reference'" | where_exp: "d", "d.kind != 'exercise'" %}
  {%- assign refs = all | where: "kind", "reference" %}
  <a class="ugrad-pick__item" href="{{ links[i] | relative_url }}">
    <span class="ugrad-pick__title">{{ s }}</span>
    <span class="ugrad-pick__sub">{{ scopes[i] }}</span>
    <span class="ugrad-pick__count">{% if main.size > 0 %}본문 {{ main.size }}편{% else %}본문 준비 중{% endif %}{% if refs.size > 0 %} · 참조 문서 {{ refs.size }}편{% endif %}</span>
  </a>
{%- endfor %}
</div>
{% endfor %}
