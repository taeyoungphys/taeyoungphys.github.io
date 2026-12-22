---
title: "Notes"
permalink: /notes/
layout: single
author_profile: true
---

연구하면서 공부한 내용을 정리합니다.

- [개인 노트](https://private-physics.typhys.workers.dev/)

---

{% assign notes_posts = site.posts | where_exp: "post", "post.categories contains 'notes'" %}

{%- comment -%}
  시리즈로 묶인 노트는 order 순으로, 묶이지 않은 단독 노트는 최신순으로.
{%- endcomment -%}

{% assign series_notes = notes_posts | where_exp: "post", "post.series" %}
{% assign series_names = series_notes | map: "series" | uniq %}

{% for name in series_names %}
{% assign chapters = series_notes | where: "series", name | sort: "order" %}
<div class="series-index">
  <h2>{% if name == "linear-algebra-notes" %}1학년을 위한 선형대수 노트{% else %}{{ name }}{% endif %}</h2>
  <p class="series-index__lead">
  {%- if name == "linear-algebra-notes" -%}
  선형대수를 아직 수강하지 않은 상태로 양자정보 여름학교에 가는 1학년을 위해 쓴 노트입니다.
  Part I 은 $\mathbb{R}^2$ 에서 그림으로 감각을 잡고, Part II 는 $\mathbb{C}^n$ 으로 무대를 옮겨 손으로 계산합니다.
  전부 {{ chapters.size }}편.
  {%- endif -%}
  </p>
  <ol>
  {%- for post in chapters %}
    <li>
      <a href="{{ post.url | relative_url }}">{{ post.title | split: "— " | last }}</a>
      <span class="series-index__excerpt">{{ post.excerpt | strip_html | strip }}</span>
    </li>
  {%- endfor %}
  </ol>
</div>
{% endfor %}

{% assign standalone = notes_posts | where_exp: "post", "post.series == nil" %}
{% if standalone.size > 0 %}
## 단독 노트

{% for post in standalone %}
- [{{ post.title }}]({{ post.url }}) — {{ post.date | date: "%Y-%m-%d" }}
{% endfor %}
{% endif %}

{% if notes_posts.size == 0 %}
*아직 작성된 노트가 없습니다. 곧 올라옵니다!*
{% endif %}
