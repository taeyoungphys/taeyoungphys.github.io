---
title: "대학원 고체물리"
excerpt: "Kittel 1장 ~ 9장"
permalink: /g/lphr6svo0euh/sp/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
# 목차. 아직 쓰지 않은 편은 링크 없이 "준비 중"으로 나오고, _grad/ 에 글이 생기면 저절로 링크가 된다.
# 이름, 번호, 제목은 _tools/grad-notes/publish_sp.py 의 PARTS 와 같아야 한다 (check_build_sp.py 가 본다)
chapters:
  - title: "Chapter 1. Crystal Structure"
    parts:
      - { name: sp-1-1, num: "1-1", title: "Symmetry와 2차원 lattice" }
      - { name: sp-1-2, num: "1-2", title: "Point group과 space group" }
      - { name: sp-1-3, num: "1-3", title: "Miller index와 대표적인 결정 구조" }
      - { name: sp-1-ex, num: "", title: "Chapter 1 과제" }
  - title: "Chapter 2. Reciprocal Lattice"
    parts:
      - { name: sp-2-1, num: "2-1", title: "Bragg law, reciprocal lattice, Brillouin zone" }
      - { name: sp-2-2, num: "2-2", title: "Laue condition과 structure factor" }
      - { name: sp-2-ex, num: "", title: "Chapter 2 과제" }
  - title: "Chapter 3. Crystal Binding"
    parts:
      - { name: sp-3-1, num: "3-1", title: "Inert gas와 van der Waals–London interaction" }
      - { name: sp-3-2, num: "3-2", title: "Ionic, covalent, metallic bonding" }
  - title: "Chapter 4. Phonons I"
    parts:
      - { name: sp-4-1, num: "4-1", title: "Harmonic approximation과 monatomic chain" }
      - { name: sp-4-2, num: "4-2", title: "Diatomic chain과 phonon의 양자화" }
      - { name: sp-4-3, num: "4-3", title: "Kohn anomaly와 Fermi surface" }
      - { name: sp-4-4, num: "4-4", title: "Γ점의 phonon과 IR, Raman" }
      - { name: sp-4-ex, num: "", title: "Chapter 4 과제" }
  - title: "Chapter 5. Phonons II"
    parts:
      - { name: sp-5-1, num: "5-1", title: "Heat capacity와 Planck distribution" }
      - { name: sp-5-2, num: "5-2", title: "Density of states와 van Hove singularity" }
      - { name: sp-5-3, num: "5-3", title: "Debye model과 Einstein model" }
      - { name: sp-5-4, num: "5-4", title: "Thermal conductivity와 anharmonic effect" }
  - title: "Chapter 6. Free Electron Fermi Gas"
    parts:
      - { name: sp-6-1, num: "6-1", title: "Fermi sphere와 density of states" }
      - { name: sp-6-2, num: "6-2", title: "Electron heat capacity" }
      - { name: sp-6-3, num: "6-3", title: "Drude conductivity와 Hall effect" }
      - { name: sp-6-ex, num: "", title: "Chapter 6 과제" }
  - title: "Chapter 7. Energy Bands"
    parts:
      - { name: sp-7-1, num: "7-1", title: "Bloch function과 zone scheme" }
      - { name: sp-7-2, num: "7-2", title: "Band gap의 기원, metal과 insulator" }
      - { name: sp-7-ex, num: "", title: "Chapter 7 과제" }
  - title: "Chapter 8. Fermi Surface, Tight Binding, Electron Dynamics"
    parts:
      - { name: sp-8-1, num: "8-1", title: "Zone folding과 Fermi surface" }
      - { name: sp-8-2, num: "8-2", title: "Wannier function과 tight binding" }
      - { name: sp-8-3, num: "8-3", title: "H₂의 bonding과 antibonding" }
      - { name: sp-8-4, num: "8-4", title: "Hole, effective mass, Bloch oscillation" }
  - title: "참고 문제"
    parts:
      - { name: sp-ref-1, num: "", title: "참고 문제 1" }
      - { name: sp-ref-2, num: "", title: "참고 문제 2" }
---

강의 필기의 순서를 따라 Kittel, *Introduction to Solid State Physics* 8판의 1장부터 9장까지를 한 학기 분량으로 정리한 공부용 노트이다. 필기만으로 뜻이 분명하지 않은 곳은 교재를 따르고, 생략된 계산은 모두 채워 적는다.

---

{% for c in page.chapters %}
## {{ c.title }}

<ul class="ugrad-list">
{%- for p in c.parts %}
  {%- assign url = "/g/lphr6svo0euh/" | append: p.name | append: "/" %}
  {%- assign d = site.grad | where: "url", url | first %}
  <li>
    {%- if d %}
    <a href="{{ url | relative_url }}">{% if p.num != "" %}{{ p.num }} {% endif %}{{ p.title }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
    {%- else %}
    {% if p.num != "" %}{{ p.num }} {% endif %}{{ p.title }} (준비 중)
    {%- endif %}
  </li>
{%- endfor %}
</ul>
{% endfor %}

## 범위

- 교재는 Kittel 8판이고, 본문에서는 필기의 쪽과 교재의 쪽으로 출처를 적는다.
- Chapter 8은 교재의 8장과 9장, 3장의 H₂ 내용을 필기의 순서대로 한 장으로 묶은 것이다.
- Chapter 3, 5, 8에는 과제 편이 없다.

## 읽는 법

- 모든 절은 출처 줄로 시작한다. 식의 번호는 각 편의 들어가며에 적은 교재(대부분 Kittel)의 번호이고, 번호가 없는 식은 교재에 없는 중간 계산이다.
- 절 제목의 ★은 중요도이다. ★★★은 반드시 알아야 할 내용이고, 별이 없는 (참고)는 접어 두었다.
- 과제와 참고 문제에는 영어 지문과 우리말 지문을 함께 싣는다. 풀이는 접혀 있고, "풀이"를 누르면 열린다.
- 물리 용어는 처음 나올 때 한국어를 함께 적고, 그 뒤로는 영어로 쓴다.

식에 두른 상자의 색은 다음을 뜻한다.

| 상자 | 뜻 |
|:---:|:---|
| <span style="color:#ff6b6b">빨강</span> | 꼭 기억할 식 |
| <span style="color:#4da3ff">파랑</span> | 기억해 두면 좋은 식 |
| 글씨색 | 유도의 최종 결과, 문제의 답 |
| 검정색 박스 | 참고 문제의 풀이 1에서 틀린 곳 |
