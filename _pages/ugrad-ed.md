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

[← 과목 선택으로]({{ '/u/q1tedws01c/' | relative_url }})

---

{% assign docs = site.ugrad | where: "subject", "전자기학 2" | sort: "order" %}
{% if docs.size > 0 %}
<ol class="ugrad-list">
{%- for d in docs %}
  <li>
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ol>
{% else %}
*아직 올라온 글이 없습니다.*
{% endif %}
