---
title: "대학원 양자역학"
excerpt: "Sakurai 2.3절 ~ 3.6절"
permalink: /g/lphr6svo0euh/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
---

강의 자료의 순서를 따라 Sakurai & Napolitano, *Modern Quantum Mechanics* 3판의 2.3절부터 3.6절까지를 정리한 공부용 노트이다. 강의만으로 뜻이 분명하지 않은 곳은 교재를 따르고, 생략된 계산은 모두 채워 적는다.

---

{% assign notes = site.grad | where: "subject", "대학원 양자역학" | sort: "order" %}

## 본문

{% if notes.size > 0 %}
<ol class="ugrad-list">
{%- for d in notes %}
  <li value="{{ d.order }}">
    <a href="{{ d.url | relative_url }}">{{ d.title | split: "— " | last | slice: 3, 100 }}</a>
    {%- if d.excerpt %}<span class="ugrad-list__excerpt">{{ d.excerpt | strip_html | strip }}</span>{% endif %}
  </li>
{%- endfor %}
</ol>
{% else %}
*아직 올라온 글이 없다.*
{% endif %}

## 범위와 자료

강의는 모두 Jinki Hong, *Quantum Physics I*이다. 본문에서는 강의 번호와 쪽으로 출처를 적는다.

| <span style="white-space:nowrap">강의</span> | 편 | 교재 | 파일 이름 |
|:---:|:---|:---|:---|
| 09 | 01,&nbsp;02,&nbsp;03 | §2.3, 2.4 | 09_chap02_simple Harmonic oscillator |
| 10 | 04,&nbsp;05 | §2.5.1, 2.7 | 10_chap02_Density of State - Gauge Transformation |
| 11 | 06 | §3.1 | 11_chap03_Rotations and Angular Momentum Commutation Relations |
| 12 | 07 | §3.2 | 12_chap03_spin system - finite rotation |
| 13 | 07,&nbsp;08 | §3.2.5, 3.3.1, 3.3.2 | 13_chap03_SO3-SU2-Euler Rotation |
| 14 | 09,&nbsp;10 | §3.5, 3.6.1 | 14_chap03_Eigenvalues and Eigenstates - Orbital Angular Momentum |

Neutron interferometry(§3.2.3), Euler rotation(§3.3.3), spherical harmonics(§3.6.2 이후)는 범위에 넣지 않았다. 연습문제는 두 문제 파일(연습문제_chapter2, 연습문제_chapter3)의 15문제를 모두 풀고, 그 문제가 쓰는 식이 나오는 편의 끝에 둔다.

## 읽는 법

- 모든 절은 출처 줄로 시작한다. 식의 번호는 교재의 번호이고, 번호가 없는 식은 교재에 없는 중간 계산이다.
- 절 제목의 ★은 중요도이다. ★★★은 반드시 알아야 할 내용이고, 별이 없는 (참고)는 접어 두었다.
- 연습문제의 풀이는 접혀 있다. "풀이"를 누르면 열린다.
- 물리 용어는 처음 나올 때 한국어를 함께 적고, 그 뒤로는 영어로 쓴다.

식에 두른 상자의 색은 다음을 뜻한다.

| 상자 | 뜻 |
|:---:|:---|
| <span style="color:#ff6b6b">빨강</span> | 꼭 기억할 식 |
| <span style="color:#4da3ff">파랑</span> | 기억해 두면 좋은 식 |
| 글씨색 | 유도의 최종 결과, 문제의 답 |

## 기호

기호는 교재를 따른다.

| 기호 | 뜻 |
|:---:|:---|
| $x'$, $\mathbf x'$ | 위치 operator의 eigenvalue. 프라임이 없는 $x$는 operator이다 |
| $\mathscr D(R)$ | Rotation $R$에 대응하는 rotation operator. 회전은 모두 active rotation이다 |
| $e$ | 전자의 전하. $e\lt 0$이고 단위계는 Gaussian이다 |
| $m_e$ | 전자의 질량. 질량과 양자수 $m$이 한 식에 함께 나올 때 구별해서 쓴다 |
