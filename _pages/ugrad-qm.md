---
title: "학부생을 위한 양자역학 1"
excerpt: "Griffiths 1 ~ 3장"
permalink: /u/q1tedws01c/qm/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
---

Griffiths, *Introduction to Quantum Mechanics* 3판의 1장부터 3장까지입니다.

[← 과목 선택으로]({{ '/u/q1tedws01c/' | relative_url }}) ｜ [공부 순서]({{ '/u/q1tedws01c/order/' | relative_url }})

---

{% assign docs = site.ugrad | where: "subject", "양자역학 1" | sort: "order" %}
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
