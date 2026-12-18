---
title: "대학원 고체물리 — Chapter 2 과제"
excerpt: "NaCl의 Bragg 반사, diamond의 structure factor, diatomic line의 회절 문제와 풀이."
subject: "대학원 고체물리"
order: 290
kind: exercise
---

<!-- 원고 documents/03_대학원_고체물리/07_ch2-ex_Chapter_2_과제.md 에서 _tools/grad-notes/publish_sp.py 로 만든 파일. 여기서 고치지 말 것 -->

> **이 편의 출처**
> - 필기 p.11–13
> - Kittel, *Introduction to Solid State Physics* 8판 2장 Problems (p.44–45)
{: .note-src}

2장에서 배정된 세 문제를 모았다. 먼저 문제를 읽고 직접 풀어본 다음, 「풀이」를 눌러 비교하면 된다. 문제 번호는 배정받은 번호이다. Kittel 8판에서는 번호가 다르므로 출처 줄에 함께 적었다. 풀이에서 쓰는 식 번호는 Kittel 2장의 것이다.

---

### Problem 5 회절의 최대 차수

> **출처** — 필기 p.11. Kittel 8판에는 없는 문제이다. [<span class="nb">2-1편</span>](/g/lphr6svo0euh/sp-2-1/)의 내용으로 푼다
{: .note-src}

> ***Maximum order of diffraction.*** An X-ray beam of wavelength $\lambda=0.84$ Å is used to study the structure of NaCl crystal. If the first order Bragg reflection is observed at an angle of 8°35′, what is the lattice spacing? Find the maximum order of diffraction pattern that can be observed in this experiment.
{: .note-stmt}

파장이 $\lambda=0.84$ Å인 x-ray로 NaCl 결정의 구조를 조사한다. 1차 Bragg 반사가 8°35′에서 관측되었다면 격자 간격은 얼마인가? 이 실험에서 관측할 수 있는 회절 무늬의 최대 차수를 구하라.

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

이웃한 두 plane(면)에서 반사된 x-ray의 경로 차이가 파장의 정수배이면 보강 간섭이 일어난다. 이것이 Bragg law(브래그 법칙)이다.

$$2d\sin\theta=n\lambda\tag{1}$$

$d$는 plane 사이의 간격이고, $\theta$는 plane에서 잰 각이다. 광학에서 쓰는 법선에서 잰 입사각과 다르다는 데 주의하자. 문제에서 구하라는 lattice spacing은 이 $d$를 뜻한다.

**1단계. Plane 사이의 간격**

1차 반사이므로 $n=1$이다. 각을 도로 바꾸면 $35'=35/60$도이므로 $\theta_1=8.5833^\circ$이고, $\sin\theta_1=0.14925$이다.

$$\bbox[6px, border: 2px solid currentColor]{d=\frac\lambda{2\sin\theta_1}=\frac{0.84\text{ Å}}{2\times0.14925}=2.81\text{ Å}}$$

**2단계. 최대 차수**

$n$차 반사가 일어나는 각을 $\theta_n$이라고 하자. $d$와 $\lambda$는 그대로이므로 (1)에서 다음 식을 얻는다.

$$\sin\theta_n=\frac{n\lambda}{2d}=n\sin\theta_1$$

그런데 $\sin\theta_n$은 1보다 클 수 없다. 따라서

$$n\le\frac{2d}\lambda=\frac1{\sin\theta_1}=6.70$$

이고, $n$은 정수이므로 최댓값은 6이다.

$$\bbox[6px, border: 2px solid currentColor]{n_{\max}=6}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 428" width="100%" role="img" aria-label="그림 1. 위: 이웃한 두 plane에서 반사된 x-ray의 경로 차이(주황색)는 2d sin θ이다. 각은 알아보기 쉽게 실제보다 크게 그렸다. 아래: 차수에 따른 sin θn. 막대 위의 숫자는 θn이다. n = 7에서는 1을 넘으므로 반사가 일어날 수 없다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-p2-5-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gsp-p2-5-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<line x1="14.0" y1="96.0" x2="340.0" y2="96.0" stroke="currentColor" stroke-width="1.2" opacity="0.45"/>
<circle cx="32.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="80.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="128.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="176.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="224.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="272.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="320.0" cy="96.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<line x1="14.0" y1="170.0" x2="340.0" y2="170.0" stroke="currentColor" stroke-width="1.2" opacity="0.45"/>
<circle cx="32.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="80.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="128.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="176.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="224.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="272.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<circle cx="320.0" cy="170.0" r="5.0" fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.0" stroke-opacity="1.00"/>
<line x1="39.0" y1="35.0" x2="172.0" y2="94.0" stroke="#3987e5" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-5-3987e5)"/>
<line x1="176.0" y1="96.0" x2="313.0" y2="35.0" stroke="#3987e5" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-5-3987e5)"/>
<line x1="39.0" y1="109.0" x2="172.0" y2="168.0" stroke="#3987e5" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-5-3987e5)"/>
<line x1="176.0" y1="170.0" x2="313.0" y2="109.0" stroke="#3987e5" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-5-3987e5)"/>
<line x1="176.0" y1="96.0" x2="148.5" y2="157.8" stroke="currentColor" stroke-width="1.3" opacity="0.80" stroke-dasharray="4 3"/>
<line x1="176.0" y1="170.0" x2="148.5" y2="157.8" stroke="#d95926" stroke-width="4.0" opacity="1.00"/>
<line x1="176.0" y1="96.0" x2="203.5" y2="157.8" stroke="currentColor" stroke-width="1.3" opacity="0.80" stroke-dasharray="4 3"/>
<line x1="176.0" y1="170.0" x2="203.5" y2="157.8" stroke="#d95926" stroke-width="4.0" opacity="1.00"/>
<line x1="176.0" y1="96.0" x2="176.0" y2="170.0" stroke="currentColor" stroke-width="1.1" opacity="0.60" stroke-dasharray="2 3"/>
<path d="M134.0,96.0 A42,42 0 0 1 137.6,78.9" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="120.0" y="89.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">θ</tspan></text>
<text x="228.0" y="192.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">d</tspan><tspan> sin </tspan><tspan font-style="italic">θ</tspan></text>
<line x1="356.0" y1="96.0" x2="356.0" y2="170.0" stroke="currentColor" stroke-width="1.4" opacity="0.90" marker-end="url(#ah-gsp-p2-5-currentColor)" marker-start="url(#ah-gsp-p2-5-currentColor)"/>
<text x="366.0" y="138.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">d</tspan><tspan> = 2.81 Å</tspan></text>
<polyline points="54.0,384.0 454.0,384.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polygon points="70.7,384.0 70.7,365.1 104.0,365.1 104.0,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="87.3" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>1</tspan></text>
<text x="87.3" y="359.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>8.6°</tspan></text>
<polygon points="126.2,384.0 126.2,346.2 159.6,346.2 159.6,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="142.9" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>2</tspan></text>
<text x="142.9" y="340.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>17.4°</tspan></text>
<polygon points="181.8,384.0 181.8,327.3 215.1,327.3 215.1,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="198.4" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>3</tspan></text>
<text x="198.4" y="321.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>26.6°</tspan></text>
<polygon points="237.3,384.0 237.3,308.4 270.7,308.4 270.7,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="254.0" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>4</tspan></text>
<text x="254.0" y="302.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>36.7°</tspan></text>
<polygon points="292.9,384.0 292.9,289.5 326.2,289.5 326.2,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="309.6" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>5</tspan></text>
<text x="309.6" y="283.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>48.3°</tspan></text>
<polygon points="348.4,384.0 348.4,270.6 381.8,270.6 381.8,384.0" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.40"/>
<text x="365.1" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>6</tspan></text>
<text x="365.1" y="251.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>63.6°</tspan></text>
<polygon points="404.0,384.0 404.0,251.7 437.3,251.7 437.3,384.0" stroke="#d95926" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.08" stroke-dasharray="4 3"/>
<text x="420.7" y="404.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>7</tspan></text>
<polyline points="54.0,257.3 454.0,257.3" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none" stroke-dasharray="6 4"/>
<text x="46.0" y="262.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>1</tspan></text>
<text x="46.0" y="389.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>0</tspan></text>
<text x="59.6" y="247.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>sin </tspan><tspan font-style="italic">θ</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">n</tspan><tspan dy="-4.5" dx="1.0"> = </tspan><tspan font-style="italic">nλ</tspan><tspan>/2</tspan><tspan font-style="italic">d</tspan></text>
<text x="254.0" y="424.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>order </tspan><tspan font-style="italic">n</tspan></text>
</svg>
<figcaption><b>그림 1.</b> 위: 이웃한 두 plane에서 반사된 x-ray의 경로 차이(주황색)는 2<i>d</i> sin <i>θ</i>이다. 각은 알아보기 쉽게 실제보다 크게 그렸다. 아래: 차수에 따른 sin <i>θ<sub>n</sub></i>. 막대 위의 숫자는 <i>θ<sub>n</sub></i>이다. <i>n</i> = 7에서는 1을 넘으므로 반사가 일어날 수 없다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 각도: $n=6$이면 $\sin\theta_6=0.895$이고 $\theta_6=63.6^\circ$이다. $n=7$이면 $7\sin\theta_1=1.045$가 되어 이를 만족하는 각이 없다(그림 1).
- 격자상수: Kittel 1장의 표에서 NaCl의 격자상수는 $a=5.63$ Å이다. 양이온과 음이온이 $a/2$마다 번갈아 놓이므로 cube의 면에 나란한 plane의 간격은 $a/2=2.815$ Å이고, 구한 값과 맞는다. 따라서 $d$는 격자상수가 아니라 이웃한 plane 사이의 간격이다.
- 파장: 차수가 하나라도 나타나려면 $\lambda\le2d=5.63$ Å이어야 한다. 최대 차수를 더 늘리려면 더 짧은 파장을 써야 한다.

</details>

---

### Problem 8 Diamond의 structure factor

> **출처** — 필기 p.12 / Kittel 8판 2장 Problem 5 (p.44)와 Fig. 18 (p.45). <span class="nb">1-3편</span> (준비 중)과 [<span class="nb">2-2편</span>](/g/lphr6svo0euh/sp-2-2/)의 내용으로 푼다
{: .note-src}

> ***Structure factor of diamond.*** The crystal structure of diamond is described in Chapter 1. The basis consists of eight atoms if the cell is taken as the conventional cube.
>
> (a) Find the structure factor $S$ of this basis.
>
> (b) Find the zeros of $S$ and show that the allowed reflections of the diamond structure satisfy $v_1+v_2+v_3=4n$, where all indices are even and $n$ is any integer, or else all indices are odd (Fig. 18). (Notice that $h$, $k$, $l$ may be written for $v_1$, $v_2$, $v_3$ and this is often done.)
{: .note-stmt}

Diamond의 결정 구조는 1장에서 설명하였다. Conventional cube를 cell로 잡으면 basis는 원자 여덟 개로 이루어진다.

- (a) 이 basis의 structure factor $S$를 구하라.
- (b) $S$가 0이 되는 경우를 찾고, diamond 구조에서 허용되는 반사는 모든 지수가 짝수이면서 $v_1+v_2+v_3=4n$($n$은 임의의 정수)을 만족하거나, 아니면 모든 지수가 홀수임을 보여라(Fig. 18). ($v_1$, $v_2$, $v_3$ 대신 $h$, $k$, $l$로 쓸 수 있고, 실제로 자주 그렇게 쓴다.)

Fig. 18은 diamond 가루의 neutron diffraction 무늬이다. (111), (220), (311), (400)의 네 봉우리가 보인다.

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

Structure factor(구조 인자)는 cell 안의 원자마다 phase(위상)를 붙여 더한 것이다. Cube의 변을 축으로 잡고 $j$번째 원자의 위치를 $(x_j,y_j,z_j)a$로 쓰면 다음과 같다.

$$S(v_1v_2v_3)=\sum_jf_j\exp\left[-i2\pi(v_1x_j+v_2y_j+v_3z_j)\right]\tag{46}$$

모든 원자가 탄소이므로 atomic form factor(원자 형태 인자)는 $f_j=f$로 같다.

**1단계. 원자 여덟 개의 자리**

Diamond는 fcc lattice의 점마다 원자를 두 개씩, $(0,0,0)$과 $(\frac14,\frac14,\frac14)$에 놓은 구조이다(그림 2). 따라서 여덟 원자는 fcc의 네 자리와 이를 $(\frac14,\frac14,\frac14)$만큼 옮긴 네 자리에 있다.

$$(0,0,0),\quad\left(0,\tfrac12,\tfrac12\right),\quad\left(\tfrac12,0,\tfrac12\right),\quad\left(\tfrac12,\tfrac12,0\right)$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 330" width="100%" role="img" aria-label="그림 2. Diamond의 conventional cell을 z축에서 내려다본 것. 원 안의 숫자는 원자의 높이를 a로 나눈 값이다. 파란 원자만 보면 fcc이고, 이를 화살표처럼 (¼, ¼, ¼)만큼 옮기면 주황색 원자가 된다. 모서리와 면의 원자를 한 번씩만 세면 파란색 네 개, 주황색 네 개이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-p2-8-cell-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="40.0,292.0 40.0,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="40.0,292.0 310.0,292.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="107.5,292.0 107.5,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="40.0,224.5 310.0,224.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="175.0,292.0 175.0,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="40.0,157.0 310.0,157.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="242.5,292.0 242.5,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="40.0,89.5 310.0,89.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.16" fill="none"/>
<polyline points="310.0,292.0 310.0,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="40.0,22.0 310.0,22.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="40.0" cy="292.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="40.0" cy="292.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="40.0" y="298.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<circle cx="310.0" cy="292.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="310.0" cy="292.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="310.0" y="298.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<circle cx="40.0" cy="22.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="40.0" cy="22.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="40.0" y="28.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<circle cx="310.0" cy="22.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="310.0" cy="22.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="310.0" y="28.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<circle cx="175.0" cy="157.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="175.0" cy="157.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="175.0" y="163.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<circle cx="175.0" cy="292.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="175.0" cy="292.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="175.0" y="298.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>½</tspan></text>
<circle cx="40.0" cy="157.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="40.0" cy="157.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="40.0" y="163.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>½</tspan></text>
<circle cx="310.0" cy="157.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="310.0" cy="157.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="310.0" y="163.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>½</tspan></text>
<circle cx="175.0" cy="22.0" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="175.0" cy="22.0" r="16.0" fill="#3987e5" fill-opacity="0.40" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="175.0" y="28.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>½</tspan></text>
<circle cx="107.5" cy="224.5" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="107.5" cy="224.5" r="16.0" fill="#d95926" fill-opacity="0.40" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="107.5" y="230.5" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>¼</tspan></text>
<circle cx="242.5" cy="89.5" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="242.5" cy="89.5" r="16.0" fill="#d95926" fill-opacity="0.40" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="242.5" y="95.5" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>¼</tspan></text>
<circle cx="242.5" cy="224.5" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="242.5" cy="224.5" r="16.0" fill="#d95926" fill-opacity="0.40" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="242.5" y="230.5" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>¾</tspan></text>
<circle cx="107.5" cy="89.5" r="16.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="107.5" cy="89.5" r="16.0" fill="#d95926" fill-opacity="0.40" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="107.5" y="95.5" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>¾</tspan></text>
<line x1="59.0" y1="273.0" x2="93.5" y2="238.5" stroke="currentColor" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-8-cell-currentColor)"/>
<text x="340.0" y="92.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>fcc at</tspan></text>
<text x="340.0" y="114.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>(0, 0, 0)</tspan></text>
<text x="340.0" y="172.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>fcc shifted by</tspan></text>
<text x="340.0" y="194.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>(¼, ¼, ¼)</tspan></text>
<text x="340.0" y="252.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.85"><tspan>numbers: height</tspan></text>
<text x="340.0" y="274.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.85"><tspan font-style="italic">z</tspan><tspan dx="1.0">/</tspan><tspan font-style="italic">a</tspan></text>
<text x="310.0" y="324.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="12.0" y="27.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
</svg>
<figcaption><b>그림 2.</b> Diamond의 conventional cell을 <i>z</i>축에서 내려다본 것. 원 안의 숫자는 원자의 높이를 <i>a</i>로 나눈 값이다. 파란 원자만 보면 fcc이고, 이를 화살표처럼 (¼, ¼, ¼)만큼 옮기면 주황색 원자가 된다. 모서리와 면의 원자를 한 번씩만 세면 파란색 네 개, 주황색 네 개이다. (직접 그림)</figcaption>
</figure></div>

**2단계. (a) 두 인자로 나누기**

원자의 자리를 fcc의 자리와 $(0,0,0)$ 또는 $(\frac14,\frac14,\frac14)$의 합으로 쓸 수 있으므로, 지수함수의 합은 두 합의 곱이 된다.

$$S=f\,S_{\text{fcc}}\left[1+e^{-i\pi(v_1+v_2+v_3)/2}\right]$$

$S_{\text{fcc}}$는 1단계의 네 자리를 (46)에 넣은 것이다.

$$S_{\text{fcc}}=1+e^{-i\pi(v_2+v_3)}+e^{-i\pi(v_1+v_3)}+e^{-i\pi(v_1+v_2)}$$

이를 합치면 (a)의 답이 된다.

$$\bbox[6px, border: 2px solid currentColor]{S=f\left[1+e^{-i\pi(v_2+v_3)}+e^{-i\pi(v_1+v_3)}+e^{-i\pi(v_1+v_2)}\right]\left[1+e^{-i\pi(v_1+v_2+v_3)/2}\right]}$$

$S$가 0이 되려면 두 대괄호 가운데 하나가 0이면 된다. 하나씩 살펴보자.

**3단계. (b) 첫째 인자**

$m$이 정수이면 $e^{-i\pi m}$은 $m$이 짝수일 때 1, 홀수일 때 $-1$이다.

- 세 지수가 모두 짝수이거나 모두 홀수이면, 두 지수의 합은 언제나 짝수이다. 네 항이 모두 1이므로 $S_{\text{fcc}}=4$이다.
- 짝수와 홀수가 섞여 있으면, 셋 가운데 둘은 홀짝이 같고 하나는 다르다. 홀짝이 같은 두 지수의 합만 짝수이고 나머지 두 합은 홀수이므로 $S_{\text{fcc}}=1+1-1-1=0$이다.

**4단계. (b) 둘째 인자**

첫째 인자가 0이 아닌 경우만 보면 된다. $s=v_1+v_2+v_3$이라고 하자.

- 세 지수가 모두 홀수이면 $s$도 홀수이다. $e^{-i\pi s/2}$는 $s=4n+1$일 때 $-i$, $s=4n+3$일 때 $+i$이므로 둘째 인자는 $1\mp i$이고 0이 아니다.
- 세 지수가 모두 짝수이면 $s$도 짝수이다. $s=4n$이면 $e^{-i\pi s/2}=1$이어서 둘째 인자가 2이고, $s=4n+2$이면 $e^{-i\pi s/2}=-1$이어서 0이 된다.

두 인자를 곱하고 제곱한 결과를 표로 모으면 다음과 같다.

| 지수 | $S_{\text{fcc}}$ | 둘째 인자 | $\lvert S\rvert^2$ |
|:---:|:---:|:---:|:---:|
| 짝수와 홀수가 섞임 | 0 | — | 0 |
| 모두 홀수 | 4 | $1\mp i$ | $32f^2$ |
| 모두 짝수, $s=4n$ | 4 | 2 | $64f^2$ |
| 모두 짝수, $s=4n+2$ | 4 | 0 | 0 |

따라서 $S$는 지수의 홀짝이 섞여 있거나, 모두 짝수이면서 합이 $4n+2$일 때 0이다. 남는 반사는 다음 두 경우뿐이다.

$$\bbox[6px, border: 2px solid currentColor]{\text{모두 홀수},\quad\text{또는 모두 짝수이고 }v_1+v_2+v_3=4n}$$

**그림으로 보기**

그림 3은 이 결과를 $v_1^2+v_2^2+v_3^2$의 순서로 그린 것이다. 첫째 인자는 fcc lattice에서 오는 규칙이고, 둘째 인자는 원자를 두 개씩 놓았기 때문에 더해진 규칙이다. (200), (222), (420)은 fcc에서는 나타나는 반사인데, $(\frac14,\frac14,\frac14)$만큼 떨어진 두 원자의 파동이 정확히 반대 phase로 만나 사라진다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 330" width="100%" role="img" aria-label="그림 3. Diamond의 |S|2. 지수가 모두 홀수이거나 모두 짝수인 반사만 그렸다. 파란색은 모두 홀수, 초록색은 모두 짝수이고 합이 4n인 경우이다. 주황색 ×는 fcc에서는 나타나지만 diamond에서는 사라지는 반사이다. 높이는 structure factor만 비교한 것이며, f가 각도에 따라 작아지는 것은 넣지 않았다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-p2-8-sf-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="52.0,250.0 466.0,250.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="52.0,250.0 52.0,13.8" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-p2-8-sf-currentColor)"/>
<polyline points="52.0,250.0 466.0,250.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.00" fill="none"/>
<text x="44.0" y="255.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>0</tspan></text>
<polyline points="52.0,150.5 466.0,150.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.15" fill="none"/>
<text x="44.0" y="155.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>32</tspan></text>
<polyline points="52.0,51.1 466.0,51.1" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.15" fill="none"/>
<text x="44.0" y="56.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>64</tspan></text>
<line x1="100.7" y1="250.0" x2="100.7" y2="150.5" stroke="#3987e5" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(106.2,142.5) rotate(-90)" font-size="16" font-weight="600" fill="#3987e5" text-anchor="start">111</text>
<line x1="110.9" y1="256.0" x2="122.9" y2="244.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<line x1="110.9" y1="244.0" x2="122.9" y2="256.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<text transform="translate(122.4,236.0) rotate(-90)" font-size="16" font-weight="600" fill="#d95926" text-anchor="start">200</text>
<line x1="181.9" y1="250.0" x2="181.9" y2="51.1" stroke="#199e70" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(187.4,43.1) rotate(-90)" font-size="16" font-weight="600" fill="#199e70" text-anchor="start">220</text>
<line x1="230.6" y1="250.0" x2="230.6" y2="150.5" stroke="#3987e5" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(236.1,142.5) rotate(-90)" font-size="16" font-weight="600" fill="#3987e5" text-anchor="start">311</text>
<line x1="240.8" y1="256.0" x2="252.8" y2="244.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<line x1="240.8" y1="244.0" x2="252.8" y2="256.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<text transform="translate(252.3,236.0) rotate(-90)" font-size="16" font-weight="600" fill="#d95926" text-anchor="start">222</text>
<line x1="311.8" y1="250.0" x2="311.8" y2="51.1" stroke="#199e70" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(317.3,43.1) rotate(-90)" font-size="16" font-weight="600" fill="#199e70" text-anchor="start">400</text>
<line x1="360.5" y1="250.0" x2="360.5" y2="150.5" stroke="#3987e5" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(366.0,142.5) rotate(-90)" font-size="16" font-weight="600" fill="#3987e5" text-anchor="start">331</text>
<line x1="370.7" y1="256.0" x2="382.7" y2="244.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<line x1="370.7" y1="244.0" x2="382.7" y2="256.0" stroke="#d95926" stroke-width="2.6" opacity="1.00"/>
<text transform="translate(382.2,236.0) rotate(-90)" font-size="16" font-weight="600" fill="#d95926" text-anchor="start">420</text>
<line x1="441.6" y1="250.0" x2="441.6" y2="51.1" stroke="#199e70" stroke-width="6.0" opacity="1.00"/>
<text transform="translate(447.1,43.1) rotate(-90)" font-size="16" font-weight="600" fill="#199e70" text-anchor="start">422</text>
<text x="116.9" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>4</tspan></text>
<text x="181.9" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>8</tspan></text>
<text x="246.8" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>12</tspan></text>
<text x="311.8" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>16</tspan></text>
<text x="376.7" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>20</tspan></text>
<text x="441.6" y="275.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>24</tspan></text>
<text x="259.0" y="300.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">v</tspan><tspan dy="4.5" font-size="11.5">1</tspan><tspan dy="-11.2" font-size="11.5">2</tspan><tspan dy="6.7" dx="1.0"> + </tspan><tspan font-style="italic">v</tspan><tspan dy="4.5" font-size="11.5">2</tspan><tspan dy="-11.2" font-size="11.5">2</tspan><tspan dy="6.7" dx="1.0"> + </tspan><tspan font-style="italic">v</tspan><tspan dy="4.5" font-size="11.5">3</tspan><tspan dy="-11.2" font-size="11.5">2</tspan></text>
<text x="62.0" y="26.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">S</tspan><tspan>|</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7" dx="1.0">/</tspan><tspan font-style="italic">f</tspan><tspan dy="-6.7" font-size="11.5">2</tspan></text>
</svg>
<figcaption><b>그림 3.</b> Diamond의 |<i>S</i>|<sup>2</sup>. 지수가 모두 홀수이거나 모두 짝수인 반사만 그렸다. 파란색은 모두 홀수, 초록색은 모두 짝수이고 합이 4<i>n</i>인 경우이다. 주황색 ×는 fcc에서는 나타나지만 diamond에서는 사라지는 반사이다. 높이는 structure factor만 비교한 것이며, <i>f</i>가 각도에 따라 작아지는 것은 넣지 않았다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 직접 더하기: $v_1$, $v_2$, $v_3$에 $-4$부터 4까지 정수를 넣은 729가지에 대해 여덟 원자의 합을 (46)으로 직접 계산하면 모두 표와 같다.
- $(000)$: $S=8f$이다. 여덟 원자가 같은 phase로 더해지므로 그래야 한다.
- Fig. 18의 봉우리 이름: (111)과 (311)은 모두 홀수이고, (220)과 (400)은 모두 짝수이면서 합이 4이다. 네 봉우리가 모두 허용되는 반사이다.
- Fig. 18의 봉우리 자리: cube의 plane 간격은 $d=a/\sqrt{v_1^2+v_2^2+v_3^2}$이므로, $2d\sin\theta=\lambda$에서 다음 값은 모든 봉우리에서 같아야 한다.

  $$\frac{\sin^2\theta}{v_1^2+v_2^2+v_3^2}=\frac{\lambda^2}{4a^2}$$

  그래프에서 읽은 $2\theta$는 약 30°, 49°, 58°, 72°이다. 이를 넣으면 차례로 0.022, 0.021, 0.021, 0.022로 거의 같다. 이 값으로 계산하면 (200)은 34°, (222)는 61° 부근에 있어야 하는데, 그래프의 그 자리에는 봉우리가 없다.

</details>

---

### Problem 10 두 종류의 원자로 된 줄

> **출처** — 필기 p.13 / Kittel 8판 2장 Problem 7 (p.45). [<span class="nb">2-2편</span>](/g/lphr6svo0euh/sp-2-2/)의 내용으로 푼다
{: .note-src}

> ***Diatomic line.*** Consider a line of atoms $ABAB\ldots AB$, with an $A$—$B$ bond length of $\frac12a$. The form factors are $f_A$, $f_B$ for atoms $A$, $B$, respectively. The incident beam of x-rays is perpendicular to the line of atoms.
>
> (a) Show that the interference condition is $n\lambda=a\cos\theta$, where $\theta$ is the angle between the diffracted beam and the line of atoms.
>
> (b) Show that the intensity of the diffracted beam is proportional to $\lvert f_A-f_B\rvert^2$ for $n$ odd, and to $\lvert f_A+f_B\rvert^2$ for $n$ even.
>
> (c) Explain what happens if $f_A=f_B$.
{: .note-stmt}

$A$—$B$ 결합의 길이가 $\frac12a$인 원자의 줄 $ABAB\ldots AB$를 생각하자. 원자 $A$, $B$의 form factor는 각각 $f_A$, $f_B$이다. 입사하는 x-ray는 원자의 줄에 수직이다.

- (a) 회절된 빔과 원자의 줄이 이루는 각을 $\theta$라고 할 때, 간섭 조건이 $n\lambda=a\cos\theta$임을 보여라.
- (b) 회절된 빔의 세기가 $n$이 홀수이면 $\lvert f_A-f_B\rvert^2$에, $n$이 짝수이면 $\lvert f_A+f_B\rvert^2$에 비례함을 보여라.
- (c) $f_A=f_B$이면 어떻게 되는지 설명하라.

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

이 줄은 길이 $a$마다 되풀이되고, cell 하나에 $A$와 $B$가 하나씩 들어 있다. $m$번째 cell의 $A$는 $x=ma$에, $B$는 $x=ma+\frac12a$에 있다고 하자. 먼저 cell과 cell 사이의 간섭에서 (a)를 얻고, cell 안의 두 원자 사이의 간섭에서 (b)를 얻는다.

**1단계. (a) 간섭 조건**

입사하는 x-ray의 wavevector(파수 벡터)를 $\mathbf k$, 회절된 x-ray의 wavevector를 $\mathbf k'$이라고 하자. 산란에서 파장이 변하지 않으므로 두 벡터의 크기는 모두 $2\pi/\lambda$이다. 원자가 $x$축 위에만 있으므로 $x$ 성분만 필요하다(그림 4).

$$\mathbf k\cdot\hat{\mathbf x}=0,\qquad\mathbf k'\cdot\hat{\mathbf x}=\frac{2\pi}\lambda\cos\theta$$

첫째 식은 입사 방향이 줄에 수직이기 때문이다. Wavevector의 변화 $\Delta\mathbf k=\mathbf k'-\mathbf k$의 $x$ 성분은 다음과 같다.

$$\Delta k_x=\frac{2\pi}\lambda\cos\theta$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 4. 원자의 줄에 수직으로 들어와 줄과 각 θ를 이루며 나가는 x-ray. 들어올 때에는 모든 원자에 같은 phase로 닿으므로, 이웃한 두 A 원자에서 나온 파동의 경로 차이는 노란 선의 길이 a cos θ뿐이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-p2-10-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gsp-p2-10-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<line x1="20.0" y1="196.0" x2="462.0" y2="196.0" stroke="currentColor" stroke-width="1.2" opacity="0.40"/>
<line x1="74.0" y1="270.0" x2="74.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="74.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="74.0" cy="196.0" r="13.0" fill="#3987e5" fill-opacity="0.45" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="74.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>A</tspan></text>
<line x1="136.0" y1="270.0" x2="136.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="136.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="136.0" cy="196.0" r="13.0" fill="#d95926" fill-opacity="0.45" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="136.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>B</tspan></text>
<line x1="198.0" y1="270.0" x2="198.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="198.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="198.0" cy="196.0" r="13.0" fill="#3987e5" fill-opacity="0.45" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="198.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>A</tspan></text>
<line x1="260.0" y1="270.0" x2="260.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="260.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="260.0" cy="196.0" r="13.0" fill="#d95926" fill-opacity="0.45" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="260.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>B</tspan></text>
<line x1="322.0" y1="270.0" x2="322.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="322.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="322.0" cy="196.0" r="13.0" fill="#3987e5" fill-opacity="0.45" stroke="#3987e5" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="322.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>A</tspan></text>
<line x1="384.0" y1="270.0" x2="384.0" y2="214.0" stroke="currentColor" stroke-width="1.6" opacity="0.75" marker-end="url(#ah-gsp-p2-10-currentColor)"/>
<circle cx="384.0" cy="196.0" r="13.0" fill="#252a34" fill-opacity="1.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<circle cx="384.0" cy="196.0" r="13.0" fill="#d95926" fill-opacity="0.45" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="384.0" y="202.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>B</tspan></text>
<line x1="82.0" y1="185.8" x2="178.7" y2="62.0" stroke="#199e70" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-10-199e70)"/>
<line x1="144.0" y1="185.8" x2="240.7" y2="62.0" stroke="#199e70" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-10-199e70)"/>
<line x1="206.0" y1="185.8" x2="302.7" y2="62.0" stroke="#199e70" stroke-width="2.0" opacity="1.00" marker-end="url(#ah-gsp-p2-10-199e70)"/>
<line x1="198.0" y1="196.0" x2="121.0" y2="135.8" stroke="currentColor" stroke-width="1.3" opacity="0.80" stroke-dasharray="4 3"/>
<line x1="82.0" y1="185.8" x2="121.0" y2="135.8" stroke="#e0b040" stroke-width="4.5" opacity="1.00"/>
<path d="M232.0,196.0 A34,34 0 0 0 218.9,169.2" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="241.0" y="182.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">θ</tspan></text>
<text x="85.5" y="159.9" fill="#e0b040" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan font-style="italic">a</tspan><tspan> cos </tspan><tspan font-style="italic">θ</tspan></text>
<line x1="198.0" y1="288.0" x2="322.0" y2="288.0" stroke="currentColor" stroke-width="1.4" opacity="0.90" marker-end="url(#ah-gsp-p2-10-currentColor)" marker-start="url(#ah-gsp-p2-10-currentColor)"/>
<text x="334.0" y="293.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="462.0" y="184.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="318.7" y="84.0" fill="#199e70" font-size="16" font-weight="600" text-anchor="start" opacity="1.00"><tspan>diffracted beam</tspan></text>
<text x="400.0" y="246.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.85"><tspan>incident</tspan></text>
</svg>
<figcaption><b>그림 4.</b> 원자의 줄에 수직으로 들어와 줄과 각 <i>θ</i>를 이루며 나가는 x-ray. 들어올 때에는 모든 원자에 같은 phase로 닿으므로, 이웃한 두 A 원자에서 나온 파동의 경로 차이는 노란 선의 길이 <i>a</i> cos <i>θ</i>뿐이다. (직접 그림)</figcaption>
</figure></div>

위치 $x$에서 산란된 파동에는 phase factor $e^{-i\Delta k_xx}$가 붙는다. 이웃한 두 cell의 phase 차이는 $a\Delta k_x$이므로, 모든 cell의 파동이 같은 phase로 더해지려면 이 값이 $2\pi$의 정수배이어야 한다.

$$a\Delta k_x=\frac{2\pi a}\lambda\cos\theta=2\pi n$$

$$\bbox[6px, border: 2px solid currentColor]{n\lambda=a\cos\theta}$$

경로 차이로 보아도 같다. 입사파는 모든 원자에 동시에 닿으므로 경로 차이는 나가는 쪽에서만 생기고, 그 길이는 그림 4의 $a\cos\theta$이다.

**2단계. (b) 세기**

Cell 하나에서 나온 파동의 진폭은 두 원자의 파동을 더한 것이다. $A$를 원점에 두면 $B$는 $\frac12a$에 있으므로 다음과 같다.

$$F=f_A+f_B\,e^{-i\Delta k_xa/2}$$

간섭 조건을 만족하는 방향에서는 $a\Delta k_x=2\pi n$이므로 지수는 $-i\pi n$이 된다.

$$F=f_A+f_B\,e^{-i\pi n}=f_A+(-1)^nf_B$$

Cell이 $M$개이면 전체 진폭은 $MF$이고, 세기는 진폭의 제곱에 비례한다.

$$\bbox[6px, border: 2px solid currentColor]{I\propto\lvert F\rvert^2=\begin{cases}\lvert f_A-f_B\rvert^2&(n\text{이 홀수})\\[1ex]\lvert f_A+f_B\rvert^2&(n\text{이 짝수})\end{cases}}$$

이웃한 $A$와 $B$의 경로 차이는 $\frac12a\cos\theta=\frac12n\lambda$이다. $n$이 짝수이면 파장의 정수배여서 두 파동이 보강되고, 홀수이면 반파장이 남아서 상쇄된다.

**3단계. (c) $f_A=f_B$인 경우**

$f_A=f_B=f$이면 홀수 차수의 세기는 0이 되고, 짝수 차수의 세기는 $4f^2$에 비례한다(그림 5).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 5. 차수 n에 따른 세기. 파란색은 짝수 차수, 주황색은 홀수 차수이다. 두 그림에서 fA + fB의 값을 같게 놓았다. fA = fB이면 홀수 차수(×)가 사라진다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="144.0" y="22.0" fill="currentColor" font-size="16" font-weight="600" text-anchor="middle" opacity="1.00"><tspan font-style="italic">f</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">A</tspan><tspan dy="-4.5" dx="1.0"> = 3</tspan><tspan font-style="italic">f</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">B</tspan></text>
<polyline points="44.0,230.0 244.0,230.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<line x1="57.0" y1="230.0" x2="57.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="57.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−4</tspan></text>
<line x1="78.8" y1="230.0" x2="78.8" y2="188.7" stroke="#d95926" stroke-width="7.0" opacity="1.00"/>
<line x1="100.5" y1="230.0" x2="100.5" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="100.5" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−2</tspan></text>
<line x1="122.3" y1="230.0" x2="122.3" y2="188.7" stroke="#d95926" stroke-width="7.0" opacity="1.00"/>
<line x1="144.0" y1="230.0" x2="144.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="144.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<line x1="165.7" y1="230.0" x2="165.7" y2="188.7" stroke="#d95926" stroke-width="7.0" opacity="1.00"/>
<line x1="187.5" y1="230.0" x2="187.5" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="187.5" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>2</tspan></text>
<line x1="209.2" y1="230.0" x2="209.2" y2="188.7" stroke="#d95926" stroke-width="7.0" opacity="1.00"/>
<line x1="231.0" y1="230.0" x2="231.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="231.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>4</tspan></text>
<text x="144.0" y="278.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan></text>
<text x="372.0" y="22.0" fill="currentColor" font-size="16" font-weight="600" text-anchor="middle" opacity="1.00"><tspan font-style="italic">f</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">A</tspan><tspan dy="-4.5" dx="1.0"> = </tspan><tspan font-style="italic">f</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">B</tspan></text>
<polyline points="272.0,230.0 472.0,230.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<line x1="285.0" y1="230.0" x2="285.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="285.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−4</tspan></text>
<line x1="301.8" y1="235.0" x2="311.8" y2="225.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="301.8" y1="225.0" x2="311.8" y2="235.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="328.5" y1="230.0" x2="328.5" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="328.5" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−2</tspan></text>
<line x1="345.3" y1="235.0" x2="355.3" y2="225.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="345.3" y1="225.0" x2="355.3" y2="235.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="372.0" y1="230.0" x2="372.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="372.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<line x1="388.7" y1="235.0" x2="398.7" y2="225.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="388.7" y1="225.0" x2="398.7" y2="235.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="415.5" y1="230.0" x2="415.5" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="415.5" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>2</tspan></text>
<line x1="432.2" y1="235.0" x2="442.2" y2="225.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="432.2" y1="225.0" x2="442.2" y2="235.0" stroke="#d95926" stroke-width="2.4" opacity="1.00"/>
<line x1="459.0" y1="230.0" x2="459.0" y2="64.7" stroke="#3987e5" stroke-width="7.0" opacity="1.00"/>
<text x="459.0" y="254.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>4</tspan></text>
<text x="372.0" y="278.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan></text>
<text transform="translate(26,137) rotate(-90)" font-size="16" fill="currentColor" text-anchor="middle">intensity</text>
</svg>
<figcaption><b>그림 5.</b> 차수 <i>n</i>에 따른 세기. 파란색은 짝수 차수, 주황색은 홀수 차수이다. 두 그림에서 <i>f<sub>A</sub></i> + <i>f<sub>B</sub></i>의 값을 같게 놓았다. <i>f<sub>A</sub></i> = <i>f<sub>B</sub></i>이면 홀수 차수(×)가 사라진다. (직접 그림)</figcaption>
</figure></div>

왜 홀수 차수가 사라질까? 두 원자가 x-ray를 똑같이 산란하면 $A$와 $B$를 구별할 수 없으므로, 이 줄은 원자가 $\frac12a$마다 하나씩 놓인 줄과 같다. 실제 주기가 $\frac12a$인 것이다. (a)의 $a$를 $\frac12a$로 바꾸면 간섭 조건은

$$n'\lambda=\frac a2\cos\theta$$

이고, 양변에 2를 곱하면 $2n'\lambda=a\cos\theta$이다. 즉 $n=2n'$인 짝수 차수만 남는다. 홀수 차수는 주기를 $a$로 잡았기 때문에 나온 것이므로, 두 원자가 같아지면 없어져야 한다.

**확인**

- $n=0$: $\theta=90^\circ$이므로 줄에 수직인 방향이고, 모든 원자의 파동이 같은 phase로 더해진다. 세기는 짝수 차수의 식 $\lvert f_A+f_B\rvert^2$을 따른다.
- 차수의 범위: $\lvert\cos\theta\rvert\le1$이므로 $\lvert n\rvert\le a/\lambda$이다. $\lambda\gt a$이면 $n=0$만 남는다.
- 3차원에서 보면: (a)는 $\theta$만 정하고 줄 둘레의 방향은 정하지 않는다. 그러므로 차수마다 회절된 x-ray는 줄을 축으로 하는 cone(원뿔)을 이룬다. Laue equation 하나가 $\Delta\mathbf k$의 cone 하나를 정하는 것과 같은 내용이다 (Kittel p.32).
- Problem 8과의 관계: 같은 원자를 cell 안의 다른 자리에 하나 더 놓아서 일부 반사가 사라진다는 점이 같다. Diamond에서는 (200)과 (222)가 이 문제의 홀수 차수에 해당한다.

</details>

---

← 이전 · [<span class="nb">2-2</span> Laue condition과 structure factor](/g/lphr6svo0euh/sp-2-2/) ｜ [전체 목차](/g/lphr6svo0euh/sp/) ｜ [<span class="nb">3-1</span> Inert gas와 van der Waals–London interaction](/g/lphr6svo0euh/sp-3-1/) · 다음 →
{: .notice--primary}
