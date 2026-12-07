---
title: "Papers"
permalink: /papers/
layout: single
author_profile: true
---

연구 논문을 모아 둡니다.

{%- comment -%}
  목록은 _data/papers.yml 에서 읽는다. 논문을 추가할 때는 그 파일만 고치면 된다.
{%- endcomment -%}

{% assign me = "Tae-Young Lee" %}
{% assign papers = site.data.papers | sort: "date" | reverse %}
{% assign cur = "" %}

{%- for p in papers -%}
{%- assign y = p.date | slice: 0, 4 -%}
{%- if y != cur -%}
{%- unless cur == "" %}</ul>{% endunless %}
<h2 class="paper-year">{{ y }}</h2>
<ul class="paper-list">
{%- assign cur = y -%}
{%- endif %}
<li class="paper">
<span class="paper__title">{{ p.title }}</span>
<span class="paper__authors">{% for a in p.authors %}{% if a == me %}<strong>{{ a }}</strong>{% else %}{{ a }}{% endif %}{% unless forloop.last %}, {% endunless %}{% endfor %}</span>
<span class="paper__venue"><em>{{ p.venue }}</em>{% if p.arxiv %} · arXiv:{{ p.arxiv }}{% if p.category %} [{{ p.category }}]{% endif %}{% endif %}</span>
{%- if p.note %}<span class="paper__note">{{ p.note }}</span>{% endif %}
<span class="paper__links">
{%- if p.arxiv %}<a href="https://arxiv.org/abs/{{ p.arxiv }}">arXiv</a><a href="https://arxiv.org/pdf/{{ p.arxiv }}">PDF</a>{% endif -%}
{%- if p.doi %}<a href="https://doi.org/{{ p.doi }}">DOI</a>{% endif -%}
</span>
</li>
{%- endfor %}
{% if cur != "" %}</ul>{% else %}*아직 올라온 논문이 없습니다.*{% endif %}
