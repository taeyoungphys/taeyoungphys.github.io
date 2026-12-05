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

---

{% assign docs = site.ugrad | sort: "order" %}

{%- comment -%}
  subject 를 적어 두면 과목별로 묶어서 보여 주고, 없으면 order 순으로 한 줄씩.
{%- endcomment -%}

{% assign subjects = docs | map: "subject" | compact | uniq %}

{% for subject in subjects %}
{% assign chapters = docs | where: "subject", subject %}
<div class="series-index">
  <h2>{{ subject }}</h2>
  <ol>
  {%- for doc in chapters %}
    <li>
      <a href="{{ doc.url | relative_url }}">{{ doc.title | split: "— " | last }}</a>
      <span class="series-index__excerpt">{{ doc.excerpt | strip_html | strip }}</span>
    </li>
  {%- endfor %}
  </ol>
</div>
{% endfor %}

{% assign loose = docs | where_exp: "doc", "doc.subject == nil" %}
{% if loose.size > 0 %}
{% for doc in loose %}
- [{{ doc.title }}]({{ doc.url | relative_url }})
{% endfor %}
{% endif %}

{% if docs.size == 0 %}
*아직 올라온 글이 없습니다.*
{% endif %}
