---
title: "물리 노트 전체 목차"
permalink: /n/ukc20n06az2u/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
---

카드를 누르면 그 과목의 목차로, 아래 목록에서 제목을 누르면 바로 그 글로 갑니다.

{% assign docs = site.ugrad | concat: site.grad | sort: "order" %}
{% assign subjects = "전자기학 2|양자역학 1|대학원 양자역학|대학원 고체물리" | split: "|" %}
{% assign scopes = "Griffiths 5 ~ 9장 (8장은 8.1절)|Griffiths 1 ~ 3장|Sakurai 1.1절 ~ 3.6절|Kittel 1장 ~ 9장" | split: "|" %}
{% assign links = "/u/q1tedws01c/ed/|/u/q1tedws01c/qm/|/g/lphr6svo0euh/|/g/lphr6svo0euh/sp/" | split: "|" %}

<div class="ugrad-pick">
{%- for s in subjects %}
  {%- assign all = docs | where: "subject", s %}
  {%- assign main = all | where_exp: "d", "d.kind != 'reference'" | where_exp: "d", "d.kind != 'exercise'" %}
  {%- assign refs = all | where: "kind", "reference" %}
  <a class="ugrad-pick__item" href="{{ links[forloop.index0] | relative_url }}">
    <span class="ugrad-pick__title">{{ s }}</span>
    <span class="ugrad-pick__sub">{{ scopes[forloop.index0] }}</span>
    <span class="ugrad-pick__count">{% if main.size > 0 %}본문 {{ main.size }}편{% else %}본문 준비 중{% endif %}{% if refs.size > 0 %} · 참조 문서 {{ refs.size }}편{% endif %}</span>
  </a>
{%- endfor %}
</div>

{% for s in subjects %}
{% assign all = docs | where: "subject", s %}
{% assign main = all | where_exp: "d", "d.kind != 'reference'" | where_exp: "d", "d.kind != 'exercise'" %}
{% assign exercises = all | where: "kind", "exercise" %}
{% assign refs = all | where: "kind", "reference" %}
{% assign link = links[forloop.index0] %}

## {{ s }}

[과목 목차]({{ link | relative_url }}){% if link contains "/u/" %} ｜ [공부 순서]({{ '/u/q1tedws01c/order/' | relative_url }}){% endif %}

### 본문

{% if main.size > 0 %}
<ul class="ugrad-list">
{%- for d in main %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ul>
{% else %}
*준비 중입니다.*
{% endif %}

{% if exercises.size > 0 %}
### 연습문제

<ul class="ugrad-list">
{%- for d in exercises %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ul>
{% endif %}

{% if refs.size > 0 %}
### 참조 문서

본문을 읽다가 막힐 때 찾아보는 글입니다.

<ul class="ugrad-list">
{%- for d in refs %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ul>
{% endif %}
{% endfor %}
