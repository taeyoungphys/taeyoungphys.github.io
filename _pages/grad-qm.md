---
title: "대학원 양자역학"
excerpt: "Sakurai 1.1절 ~ 3.6절"
permalink: /g/lphr6svo0euh/
layout: single
author_profile: true
toc: true
toc_sticky: true
sitemap: false
search: false
noindex: true
# 목차. 아직 쓰지 않은 편은 링크 없이 "준비 중"으로 나오고, _grad/ 에 글이 생기면 저절로 링크가 된다.
# 이름, 번호, 제목은 _tools/grad-notes/publish.py 의 PARTS 와 같아야 한다 (check_build.py 가 본다)
chapters:
  - title: "Chapter 1. Fundamental Concepts"
    parts:
      - { name: ch1-1, num: "1-1", title: "Stern–Gerlach experiment와 spin state" }
      - { name: ch1-2, num: "1-2", title: "Ket, bra, operator" }
      - { name: ch1-3, num: "1-3", title: "Base ket과 matrix representation" }
      - { name: ch1-4, num: "1-4", title: "Measurement와 spin 1/2" }
      - { name: ch1-5, num: "1-5", title: "Compatible observable과 uncertainty relation" }
      - { name: ch1-6, num: "1-6", title: "Change of basis와 diagonalization" }
      - { name: ch1-7, num: "1-7", title: "Position, momentum, translation" }
      - { name: ch1-8, num: "1-8", title: "Position space와 momentum space의 wave function" }
      - { name: ch1-ex, num: "", title: "Chapter 1 연습문제" }
  - title: "Chapter 2. Quantum Dynamics"
    parts:
      - { name: ch2-1, num: "2-1", title: "Time evolution과 Schrödinger equation" }
      - { name: ch2-2, num: "2-2", title: "Schrödinger picture와 Heisenberg picture" }
      - { name: qm-01, num: "2-3", title: "Harmonic oscillator와 ladder operator" }
      - { name: qm-02, num: "2-4", title: "Harmonic oscillator의 time development" }
      - { name: qm-03, num: "2-5", title: "Schrödinger equation과 probability flux" }
      - { name: qm-04, num: "2-6", title: "Free particle과 density of states" }
      - { name: qm-05, num: "2-7", title: "Gauge transformation과 Aharonov–Bohm effect" }
      - { name: ch2-ex, num: "", title: "Chapter 2 연습문제" }
  - title: "Chapter 3. Theory of Angular Momentum"
    parts:
      - { name: qm-06, num: "3-1", title: "Rotation과 angular momentum의 commutation relation" }
      - { name: qm-07, num: "3-2", title: "Spin 1/2와 finite rotation" }
      - { name: qm-08, num: "3-3", title: "SO(3)와 SU(2)" }
      - { name: qm-09, num: "3-4", title: "Angular momentum의 eigenvalue와 matrix element" }
      - { name: qm-10, num: "3-5", title: "Orbital angular momentum과 spherical coordinate" }
      - { name: ch3-ex, num: "", title: "Chapter 3 연습문제" }
  - title: "참고 문제"
    parts:
      - { name: ref-1, num: "", title: "참고 문제 1" }
      - { name: ref-2, num: "", title: "참고 문제 2" }
---

강의 자료의 순서를 따라 Sakurai & Napolitano, *Modern Quantum Mechanics* 3판의 1.1절부터 3.6절까지를 한 학기 분량으로 정리한 공부용 노트이다. 강의만으로 뜻이 분명하지 않은 곳은 교재를 따르고, 생략된 계산은 모두 채워 적는다.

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

## 범위와 자료

강의는 모두 Jinki Hong, *Quantum Physics I*이다. 본문에서는 강의 번호와 쪽으로 출처를 적는다.

| <span style="white-space:nowrap">강의</span> | 편 | 교재 | 파일 이름 |
|:---:|:---|:---|:---|
| 01 | 1‑1 | §1.1 | chap01\_<wbr>01\_<wbr>Stern-Gerlach Experiment |
| 02 | 1‑2, 1‑3 | §1.2, 1.3 | chap01\_<wbr>02\_<wbr>Ket\_<wbr>Bra\_<wbr>Operation\_<wbr>Marix |
| 03 | 1‑4 | §1.4.1 | chap01\_<wbr>03\_<wbr>Measurement |
| 04 | 1‑4, 1‑5 | §1.4.2–<wbr>1.4.5 | chap01\_<wbr>04\_<wbr>Observable & Uncertainty Relation |
| 05 | 1‑6, 1‑7 | §1.5, 1.6 | chap01\_<wbr>05\_<wbr>Change of Basis, Position, Momentum, & Translation |
| 06 | 1‑8 | §1.7 | chap01\_<wbr>06\_<wbr>Wave Function in Position and Momentum Space |
| 07 | 2‑1 | §2.1 | 07\_<wbr>chap02\_<wbr>Time-evolution & Shrodinger equation\_<wbr>수정보완\_<wbr>01 |
| 08 | 2‑1, 2‑2 | §2.1, 2.2 | chap01\_<wbr>08\_<wbr>Shrodinger vs Heigenberg picture |
| 09 | 2‑3, 2‑4, 2‑5 | §2.3, 2.4 | 09\_<wbr>chap02\_<wbr>simple Harmonic oscillator |
| 10 | 2‑6, 2‑7 | §2.5.1, 2.7 | 10\_<wbr>chap02\_<wbr>Density of State - Gauge Transformation |
| 11 | 3‑1 | §3.1 | 11\_<wbr>chap03\_<wbr>Rotations and Angular Momentum Commutation Relations |
| 12 | 3‑2 | §3.2 | 12\_<wbr>chap03\_<wbr>spin system - finite rotation |
| 13 | 3‑2, 3‑3 | §3.2.5, 3.3.1, 3.3.2 | 13\_<wbr>chap03\_<wbr>SO3-SU2-Euler Rotation |
| 14 | 3‑4, 3‑5 | §3.5, 3.6.1 | 14\_<wbr>chap03\_<wbr>Eigenvalues and Eigenstates - Orbital Angular Momentum |

Neutrino oscillation(§2.1.6), neutron interferometry(§3.2.3), Euler rotation(§3.3.3), spherical harmonics(§3.6.2 이후)는 범위에 넣지 않았다. 연습문제는 세 문제 파일(연습문제_chapter1, 연습문제_chapter2, 연습문제_chapter3)의 29문제이고, 장마다 끝에 모은다.

## 읽는 법

- 모든 절은 출처 줄로 시작한다. 식의 번호는 교재의 번호이고, 번호가 없는 식은 교재에 없는 중간 계산이다.
- 절 제목의 ★은 중요도이다. ★★★은 반드시 알아야 할 내용이고, 별이 없는 (참고)는 접어 두었다.
- 연습문제에는 영어 지문과 우리말 지문을 함께 싣는다. 풀이는 접혀 있고, "풀이"를 누르면 열린다.
- 물리 용어는 처음 나올 때 한국어를 함께 적고, 그 뒤로는 영어로 쓴다.

식에 두른 상자의 색은 다음을 뜻한다.

| 상자 | 뜻 |
|:---:|:---|
| <span style="color:#ff6b6b">빨강</span> | 꼭 기억할 식 |
| <span style="color:#4da3ff">파랑</span> | 기억해 두면 좋은 식 |
| 글씨색 | 유도의 최종 결과, 문제의 답 |
| 검정색 박스 | 참고 문제의 풀이 1에서 틀린 곳 |

## 기호

기호는 교재를 따른다.

| 기호 | 뜻 |
|:---:|:---|
| $x'$, $\mathbf x'$ | 위치 operator의 eigenvalue. 프라임이 없는 $x$는 operator이다 |
| $\mathscr D(R)$ | Rotation $R$에 대응하는 rotation operator. 회전은 모두 active rotation이다 |
| $e$ | 전자의 전하. $e\lt 0$이고 단위계는 Gaussian이다 |
| $m_e$ | 전자의 질량. 질량과 양자수 $m$이 한 식에 함께 나올 때 구별해서 쓴다 |
