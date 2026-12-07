---
title: "학부생을 위한 전자기학 2"
excerpt: "Griffiths 5 ~ 9장 (8장은 8.1절)"
permalink: /u/q1tedws01c/ed/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
---

Griffiths, *Introduction to Electrodynamics* 4판의 5장부터 9장까지입니다. 8장은 8.1절(연속방정식과 Poynting 정리)만 다룹니다.

[← 과목 선택으로]({{ '/u/q1tedws01c/' | relative_url }}) ｜ [공부 순서]({{ '/u/q1tedws01c/order/' | relative_url }})

---

{% assign all = site.ugrad | where: "subject", "전자기학 2" | sort: "order" %}
{% assign main = all | where_exp: "d", "d.kind != 'reference'" %}
{% assign refs = all | where: "kind", "reference" %}

## 본문

{% if main.size > 0 %}
<ol class="ugrad-list">
{%- for d in main %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ol>
{% else %}
*아직 올라온 글이 없습니다.*
{% endif %}

## 참조 문서

처음부터 읽어야 하는 글이 아닙니다. 본문을 읽다가 막히는 수학이 나오면 그때 찾아보면 됩니다. 본문에서도 필요한 자리마다 링크를 걸어 둡니다.

{% if refs.size > 0 %}
<ul class="ugrad-list">
{%- for d in refs %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ul>
{% else %}
*아직 올라온 글이 없습니다.*
{% endif %}
