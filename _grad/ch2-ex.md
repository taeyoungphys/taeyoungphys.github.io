---
title: "대학원 양자역학 — Chapter 2 연습문제"
excerpt: "Sakurai 2장에서 배정된 열여섯 문제와 풀이."
subject: "대학원 양자역학"
order: 290
kind: exercise
---

<!-- 원고 documents/02_대학원_양자역학/17_ch2-ex_Chapter_2_연습문제.md 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

> **이 편의 출처**
> - 연습문제_chapter1.pdf p.3–5, 연습문제_chapter2.pdf p.1–2 (Jinki Hong, *Quantum Physics I*)
> - Sakurai & Napolitano, *Modern Quantum Mechanics* 3판 2장 Problems (p.138–148)
{: .note-src}

2장에서 배정된 문제를 교재의 번호 순서대로 모았다. 먼저 문제를 읽고 직접 풀어본 다음, 「풀이」를 눌러 비교하면 된다. 풀이에서 쓰는 식은 각 문제의 「먼저 읽을 편」에서 다룬다.

---

### Problem 2.1

> **출처** — Sakurai Problem 2.1 (p.138) / 연습문제_chapter1.pdf p.3
{: .note-src}

> Consider the spin-precession problem discussed in the text. It can also be solved in the Heisenberg picture. Using the Hamiltonian
>
> $$H=-\left(\frac{eB}{mc}\right)S_z=\omega S_z,$$
>
> write the Heisenberg equations of motion for the time-dependent operators $S_x(t)$, $S_y(t)$, and $S_z(t)$. Solve them to obtain $S_{x,y,z}$ as functions of time.
{: .note-stmt}

본문에서 다룬 spin precession(스핀 세차 운동) 문제를 생각하자. 이 문제는 Heisenberg picture(하이젠베르크 묘사)에서도 풀 수 있다. 다음 Hamiltonian(해밀토니언)을 이용하여

$$H=-\left(\frac{eB}{mc}\right)S_z=\omega S_z$$

시간에 따라 변하는 operator(연산자) $S_x(t)$, $S_y(t)$, $S_z(t)$의 Heisenberg equation of motion(하이젠베르크 운동방정식)을 써라. 이를 풀어 $S_{x,y,z}$를 시간의 함수로 구하라.

**먼저 읽을 편.** [<span class="nb">2-1편</span>](/g/lphr6svo0euh/ch2-1/), [<span class="nb">2-2편</span>](/g/lphr6svo0euh/ch2-2/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

Spin operator에는 시간이 직접 들어 있지 않으므로 Heisenberg equation of motion (2.93)을 그대로 쓸 수 있다. $S_i(t)$는 Heisenberg picture의 operator이다. 1–3단계에서 시각을 적지 않은 $S_i$는 시각 $t$의 값 $S_i(t)$이고, 「확인」부터는 $t=0$의 값 $S_i(0)$을 $S_i$로 줄여 쓴다. 전자는 $e\lt0$이므로 $B\gt0$이면 $\omega\gt0$이다.

**1단계. 운동 방정식**

$H$는 시간이 지나도 변하지 않으므로 $H=\omega S_z(t)$로 써도 된다. 또한 같은 시각의 spin operator끼리는 $[S_i(t),\,S_j(t)]=i\hbar\varepsilon_{ijk}S_k(t)$를 만족한다. 따라서 세 식은 다음과 같다.

$$\begin{aligned}\frac{dS_x}{dt}&=\frac\omega{i\hbar}[S_x,\,S_z]=\frac\omega{i\hbar}(-i\hbar S_y)=-\omega S_y\\[5pt]\frac{dS_y}{dt}&=\frac\omega{i\hbar}[S_y,\,S_z]=\frac\omega{i\hbar}(i\hbar S_x)=\omega S_x\\[5pt]\frac{dS_z}{dt}&=\frac\omega{i\hbar}[S_z,\,S_z]=0\end{aligned}$$

**2단계. 두 식을 떼어놓기**

첫째와 둘째 식에는 $S_x$와 $S_y$가 섞여 있다. $S_\pm(t)=S_x(t)\pm iS_y(t)$를 만들면 식이 하나씩 떨어진다.

$$\frac{dS_\pm}{dt}=-\omega S_y\pm i\omega S_x=\pm i\omega\left(S_x\pm iS_y\right)=\pm i\omega S_\pm$$

$\omega$는 수이므로 보통의 미분방정식처럼 풀 수 있다.

$$S_\pm(t)=e^{\pm i\omega t}S_\pm(0)$$

**3단계. 처음 값으로 나타내기**

$S_x=(S_++S_-)/2$이고 $S_y=(S_+-S_-)/2i$이다. 위의 해를 넣고 $e^{\pm i\omega t}=\cos\omega t\pm i\sin\omega t$로 정리하자.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}S_x(t)&=S_x(0)\cos\omega t-S_y(0)\sin\omega t\\S_y(t)&=S_y(0)\cos\omega t+S_x(0)\sin\omega t\\S_z(t)&=S_z(0)\end{aligned}}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 1. Sx+에서 출발한 spin을 +z에서 내려다본 것. 왼쪽에서는 state가 변하여 ⟨S⟩가 반시계 방향으로 돌고, 오른쪽에서는 state가 그대로이고 Sx(t)와 Sy(t)가 가리키는 방향이 시계 방향으로 돈다. 파란 화살표의 끝에서 Sx 축에 점선을 내렸을 때, 원점에서 점선이 축과 만나는 곳까지의 길이가 ⟨Sx⟩이고 두 그림에서 같다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-1-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p2-1-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p2-1-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<line x1="240" y1="40" x2="240" y2="290" stroke="currentColor" stroke-width="1" opacity="0.22"/>
<text x="120.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">Schrödinger picture</text>
<polygon points="194.8,170.2 194.6,165.3 194.2,160.4 193.6,155.6 192.7,150.8 191.6,146.1 190.2,141.4 188.5,136.8 186.7,132.3 184.6,127.8 182.2,123.6 179.7,119.4 176.9,115.4 173.9,111.5 170.8,107.8 167.4,104.2 163.8,100.9 160.1,97.7 156.2,94.7 152.2,92.0 148.0,89.4 143.7,87.1 139.3,85.0 134.8,83.1 130.2,81.5 125.5,80.1 120.7,78.9 115.9,78.1 111.1,77.4 106.2,77.0 101.3,76.9 96.4,77.0 91.5,77.4 86.7,78.1 81.9,78.9 77.1,80.1 72.4,81.5 67.8,83.1 63.3,85.0 58.9,87.1 54.6,89.4 50.4,92.0 46.4,94.7 42.5,97.7 38.8,100.9 35.2,104.2 31.9,107.8 28.7,111.5 25.7,115.4 22.9,119.4 20.4,123.6 18.1,127.8 15.9,132.3 14.1,136.8 12.4,141.4 11.1,146.1 9.9,150.8 9.0,155.6 8.4,160.4 8.0,165.3 7.9,170.2 8.0,175.1 8.4,179.9 9.0,184.8 9.9,189.6 11.1,194.3 12.4,199.0 14.1,203.6 15.9,208.1 18.1,212.5 20.4,216.8 22.9,221.0 25.7,225.0 28.7,228.9 31.9,232.6 35.2,236.2 38.8,239.5 42.5,242.7 46.4,245.7 50.4,248.4 54.6,251.0 58.9,253.3 63.3,255.4 67.8,257.3 72.4,258.9 77.1,260.3 81.9,261.4 86.7,262.3 91.5,263.0 96.4,263.3 101.3,263.5 106.2,263.3 111.1,263.0 115.9,262.3 120.7,261.4 125.5,260.3 130.2,258.9 134.8,257.3 139.3,255.4 143.7,253.3 148.0,251.0 152.2,248.4 156.2,245.7 160.1,242.7 163.8,239.5 167.4,236.2 170.8,232.6 173.9,228.9 176.9,225.0 179.7,221.0 182.2,216.8 184.6,212.5 186.7,208.1 188.5,203.6 190.2,199.0 191.6,194.3 192.7,189.6 193.6,184.8 194.2,179.9 194.6,175.1 194.8,170.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none"/>
<polyline points="101.3,170.2 217.2,170.2" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-d95926)"/>
<text x="219.2" y="192.2" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan></text>
<polyline points="101.3,170.2 101.3,54.5" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-d95926)"/>
<text x="113.3" y="58.5" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan></text>
<polyline points="161.4,98.7 161.4,170.2" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" stroke-dasharray="4 4"/>
<polyline points="101.3,170.2 161.4,98.7" stroke="#3987e5" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-3987e5)"/>
<polyline points="135.0,170.2 134.9,169.1 134.9,168.0 134.8,167.0 134.7,165.9 134.5,164.8 134.3,163.8 134.1,162.7 133.9,161.7 133.6,160.7 133.2,159.6 132.9,158.6 132.5,157.6 132.1,156.6 131.6,155.6 131.1,154.7 130.6,153.7 130.1,152.8 129.5,151.9 128.9,151.0 128.3,150.1 127.6,149.3 127.0,148.5 126.2,147.7 125.5,146.9" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-currentColor)"/>
<text x="148.7" y="154.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
<text x="169.4" y="88.7" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">⟨<tspan font-weight="700">S</tspan>⟩</text>
<text x="360.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">Heisenberg picture</text>
<polygon points="434.8,170.2 434.6,165.3 434.2,160.4 433.6,155.6 432.7,150.8 431.6,146.1 430.2,141.4 428.5,136.8 426.7,132.3 424.6,127.8 422.2,123.6 419.7,119.4 416.9,115.4 413.9,111.5 410.8,107.8 407.4,104.2 403.8,100.9 400.1,97.7 396.2,94.7 392.2,92.0 388.0,89.4 383.7,87.1 379.3,85.0 374.8,83.1 370.2,81.5 365.5,80.1 360.7,78.9 355.9,78.1 351.1,77.4 346.2,77.0 341.3,76.9 336.4,77.0 331.5,77.4 326.7,78.1 321.9,78.9 317.1,80.1 312.4,81.5 307.8,83.1 303.3,85.0 298.9,87.1 294.6,89.4 290.4,92.0 286.4,94.7 282.5,97.7 278.8,100.9 275.2,104.2 271.9,107.8 268.7,111.5 265.7,115.4 262.9,119.4 260.4,123.6 258.1,127.8 255.9,132.3 254.1,136.8 252.4,141.4 251.1,146.1 249.9,150.8 249.0,155.6 248.4,160.4 248.0,165.3 247.9,170.2 248.0,175.1 248.4,179.9 249.0,184.8 249.9,189.6 251.1,194.3 252.4,199.0 254.1,203.6 255.9,208.1 258.1,212.5 260.4,216.8 262.9,221.0 265.7,225.0 268.7,228.9 271.9,232.6 275.2,236.2 278.8,239.5 282.5,242.7 286.4,245.7 290.4,248.4 294.6,251.0 298.9,253.3 303.3,255.4 307.8,257.3 312.4,258.9 317.1,260.3 321.9,261.4 326.7,262.3 331.5,263.0 336.4,263.3 341.3,263.5 346.2,263.3 351.1,263.0 355.9,262.3 360.7,261.4 365.5,260.3 370.2,258.9 374.8,257.3 379.3,255.4 383.7,253.3 388.0,251.0 392.2,248.4 396.2,245.7 400.1,242.7 403.8,239.5 407.4,236.2 410.8,232.6 413.9,228.9 416.9,225.0 419.7,221.0 422.2,216.8 424.6,212.5 426.7,208.1 428.5,203.6 430.2,199.0 431.6,194.3 432.7,189.6 433.6,184.8 434.2,179.9 434.6,175.1 434.8,170.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none"/>
<polyline points="341.3,170.2 451.6,170.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none" stroke-dasharray="4 4"/>
<polyline points="341.3,170.2 341.3,56.4" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none" stroke-dasharray="4 4"/>
<polyline points="341.3,170.2 415.8,258.8" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-d95926)"/>
<text x="419.8" y="278.8" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5">(</tspan><tspan font-style="italic">t</tspan><tspan>)</tspan></text>
<polyline points="341.3,170.2 430.1,95.8" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-d95926)"/>
<text x="434.1" y="86.8" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan><tspan dy="-4.5">(</tspan><tspan font-style="italic">t</tspan><tspan>)</tspan></text>
<polyline points="434.8,170.2 379.9,216.1" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" stroke-dasharray="4 4"/>
<polyline points="341.3,170.2 434.8,170.2" stroke="#3987e5" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-3987e5)"/>
<polyline points="375.0,170.2 374.9,171.3 374.9,172.3 374.8,173.4 374.7,174.5 374.5,175.5 374.3,176.6 374.1,177.7 373.9,178.7 373.6,179.7 373.2,180.8 372.9,181.8 372.5,182.8 372.1,183.8 371.6,184.7 371.1,185.7 370.6,186.6 370.1,187.6 369.5,188.5 368.9,189.4 368.3,190.2 367.6,191.1 367.0,191.9 366.2,192.7 365.5,193.5" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-1-currentColor)"/>
<text x="388.7" y="198.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
<text x="399.2" y="160.2" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">state</text>
</svg>
<figcaption><b>그림 1.</b> <i>S<sub>x</sub></i>+에서 출발한 spin을 +<i>z</i>에서 내려다본 것. 왼쪽에서는 state가 변하여 ⟨<b>S</b>⟩가 반시계 방향으로 돌고, 오른쪽에서는 state가 그대로이고 <i>S<sub>x</sub></i>(<i>t</i>)와 <i>S<sub>y</sub></i>(<i>t</i>)가 가리키는 방향이 시계 방향으로 돈다. 파란 화살표의 끝에서 <i>S<sub>x</sub></i> 축에 점선을 내렸을 때, 원점에서 점선이 축과 만나는 곳까지의 길이가 ⟨<i>S<sub>x</sub></i>⟩이고 두 그림에서 같다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $t=0$을 넣으면 처음 값이 나온다. 한 번 미분하면 1단계의 식을 만족한다.
- Commutator(교환자): 시간이 지나도 commutation relation(교환 관계)이 그대로여야 한다. 실제로 계산하면 $[S_x(t),\,S_y(t)]=(\cos^2\omega t+\sin^2\omega t)\,[S_x,\,S_y]=i\hbar S_z$이다.
- Expectation value(기댓값): 처음 state(상태)가 $S_x+$이면 $\langle S_x\rangle=\hbar/2$이고 $\langle S_y\rangle=\langle S_z\rangle=0$이다. 답에 넣으면 $\langle S_x\rangle_t=\frac\hbar2\cos\omega t$, $\langle S_y\rangle_t=\frac\hbar2\sin\omega t$이고, <span class="nb">2-1편</span>에서 Schrödinger picture(슈뢰딩거 묘사)로 구한 (2.61), (2.62a)와 같다.

**도는 방향**

$S_x(t)=S_x\cos\omega t-S_y\sin\omega t$는 $x$축에서 $-\omega t$만큼 돌아간 방향의 spin 성분이다. 즉 $\langle\mathbf S\rangle$는 반시계 방향으로 도는데 operator가 가리키는 방향은 시계 방향으로 돈다(그림 1). 측정 결과는 state와 operator 사이의 각으로 정해지므로, state를 앞으로 돌리는 것과 operator를 뒤로 돌리는 것은 같은 결과를 준다. <span class="nb">2-2편</span>에서 Heisenberg picture의 base ket(기저 켓)이 state ket과 반대 방향으로 움직였던 것과 같은 까닭이다.

</details>

---

### Problem 2.3

> **출처** — Sakurai Problem 2.3 (p.138) / 연습문제_chapter1.pdf p.3
{: .note-src}

> An electron is subject to a uniform, time-independent magnetic field of strength $B$ in the positive $z$-direction. At $t=0$ the electron is known to be in an eigenstate of $\mathbf S\cdot\hat{\mathbf n}$ with eigenvalue $\hbar/2$, where $\hat{\mathbf n}$ is a unit vector, lying in the $xz$-plane, that makes an angle $\beta$ with the $z$-axis.
>
> a. Obtain the probability for finding the electron in the $S_x=\hbar/2$ state as a function of time.
>
> b. Find the expectation value of $S_x$ as a function of time.
>
> c. For your own peace of mind show that your answers make good sense in the extreme cases (i) $\beta\to0$ and (ii) $\beta\to\pi/2$.
{: .note-stmt}

전자가 $+z$ 방향을 향하고 세기가 $B$인 균일한 자기장 속에 있다. 자기장은 시간에 따라 변하지 않는다. $t=0$에서 전자는 $\mathbf S\cdot\hat{\mathbf n}$의 eigenvalue(고윳값)가 $\hbar/2$인 eigenstate(고유상태)에 있다. $\hat{\mathbf n}$은 $xz$평면에 놓인 단위벡터이고 $z$축과 각 $\beta$를 이룬다.

a. 전자가 $S_x=\hbar/2$인 state에서 발견될 확률을 시간의 함수로 구하라.

b. $S_x$의 expectation value를 시간의 함수로 구하라.

c. 마음을 놓을 수 있도록, 구한 답이 양극단인 (i) $\beta\to0$과 (ii) $\beta\to\pi/2$에서 이치에 맞는다는 것을 보여라.

**먼저 읽을 편.** [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/), [<span class="nb">2-1편</span>](/g/lphr6svo0euh/ch2-1/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

자기장이 $z$ 방향이므로 $H=\omega S_z$이고 $\omega=\lvert e\rvert B/m_ec$이다. 처음 state를 $H$의 eigenket(고유켓)인 $\lvert\pm\rangle$로 전개하고 각 항에 phase(위상)를 붙이면 된다.

**1단계. 처음 state**

$xz$평면에서 $z$축과 각 $\beta$를 이루는 방향의 eigenket은 [Problem 1.15](/g/lphr6svo0euh/ch1-ex/#problem-115)의 1단계에서 구했다.

$$|\alpha\rangle=|\mathbf S\cdot\hat{\mathbf n};+\rangle=\cos\frac\beta2\,|+\rangle+\sin\frac\beta2\,|-\rangle$$

**2단계. 시간에 따른 변화**

(2.56)에 $c_+=\cos(\beta/2)$와 $c_-=\sin(\beta/2)$를 넣는다.

$$|\alpha;t\rangle=\cos\frac\beta2\,e^{-i\omega t/2}\,|+\rangle+\sin\frac\beta2\,e^{i\omega t/2}\,|-\rangle$$

**(a) $S_x=\hbar/2$일 확률**

$\langle S_x;+\rvert=\frac1{\sqrt2}\left(\langle+\rvert+\langle-\rvert\right)$를 곱하여 크기를 제곱한다.

$$\begin{aligned}|\langle S_x;+|\alpha;t\rangle|^2&=\frac12\left|\cos\frac\beta2\,e^{-i\omega t/2}+\sin\frac\beta2\,e^{i\omega t/2}\right|^2\\&=\frac12\left(\cos^2\frac\beta2+\sin^2\frac\beta2+2\sin\frac\beta2\cos\frac\beta2\cos\omega t\right)\end{aligned}$$

$2\sin(\beta/2)\cos(\beta/2)=\sin\beta$이므로 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{|\langle S_x;+|\alpha;t\rangle|^2=\frac12\left(1+\sin\beta\cos\omega t\right)}$$

**(b) Expectation value**

$S_x$의 측정값은 $\pm\hbar/2$ 둘뿐이다. (a)의 확률을 $P$라고 하면 $-\hbar/2$가 나올 확률은 $1-P$이다.

$$\langle S_x\rangle=\frac\hbar2P-\frac\hbar2(1-P)=\hbar\left(P-\frac12\right)$$

$$\bbox[6px, border: 2px solid currentColor]{\langle S_x\rangle=\frac\hbar2\sin\beta\cos\omega t}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 2. Sx를 재어 +ħ/2를 얻을 확률. 언제나 1/2을 가운데로 진동하고, 진폭은 sin β의 절반이다. 처음 spin이 자기장과 나란하면(β = 0) 변하지 않고, 수직이면(β = π/2) 0과 1 사이를 오간다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-3-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="46.0,212.0 376.0,212.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-3-currentColor)"/>
<polyline points="46.0,212.0 46.0,34.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-3-currentColor)"/>
<polyline points="46.0,50.2 366.4,50.2" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="46.0,131.1 47.3,131.1 48.7,131.1 50.0,131.1 51.3,131.1 52.7,131.1 54.0,131.1 55.3,131.1 56.7,131.1 58.0,131.1 59.3,131.1 60.7,131.1 62.0,131.1 63.4,131.1 64.7,131.1 66.0,131.1 67.4,131.1 68.7,131.1 70.0,131.1 71.4,131.1 72.7,131.1 74.0,131.1 75.4,131.1 76.7,131.1 78.0,131.1 79.4,131.1 80.7,131.1 82.0,131.1 83.4,131.1 84.7,131.1 86.0,131.1 87.4,131.1 88.7,131.1 90.1,131.1 91.4,131.1 92.7,131.1 94.1,131.1 95.4,131.1 96.7,131.1 98.1,131.1 99.4,131.1 100.7,131.1 102.1,131.1 103.4,131.1 104.7,131.1 106.1,131.1 107.4,131.1 108.7,131.1 110.1,131.1 111.4,131.1 112.7,131.1 114.1,131.1 115.4,131.1 116.8,131.1 118.1,131.1 119.4,131.1 120.8,131.1 122.1,131.1 123.4,131.1 124.8,131.1 126.1,131.1 127.4,131.1 128.8,131.1 130.1,131.1 131.4,131.1 132.8,131.1 134.1,131.1 135.4,131.1 136.8,131.1 138.1,131.1 139.4,131.1 140.8,131.1 142.1,131.1 143.5,131.1 144.8,131.1 146.1,131.1 147.5,131.1 148.8,131.1 150.1,131.1 151.5,131.1 152.8,131.1 154.1,131.1 155.5,131.1 156.8,131.1 158.1,131.1 159.5,131.1 160.8,131.1 162.1,131.1 163.5,131.1 164.8,131.1 166.1,131.1 167.5,131.1 168.8,131.1 170.2,131.1 171.5,131.1 172.8,131.1 174.2,131.1 175.5,131.1 176.8,131.1 178.2,131.1 179.5,131.1 180.8,131.1 182.2,131.1 183.5,131.1 184.8,131.1 186.2,131.1 187.5,131.1 188.8,131.1 190.2,131.1 191.5,131.1 192.8,131.1 194.2,131.1 195.5,131.1 196.8,131.1 198.2,131.1 199.5,131.1 200.9,131.1 202.2,131.1 203.5,131.1 204.9,131.1 206.2,131.1 207.5,131.1 208.9,131.1 210.2,131.1 211.5,131.1 212.9,131.1 214.2,131.1 215.5,131.1 216.9,131.1 218.2,131.1 219.5,131.1 220.9,131.1 222.2,131.1 223.5,131.1 224.9,131.1 226.2,131.1 227.6,131.1 228.9,131.1 230.2,131.1 231.6,131.1 232.9,131.1 234.2,131.1 235.6,131.1 236.9,131.1 238.2,131.1 239.6,131.1 240.9,131.1 242.2,131.1 243.6,131.1 244.9,131.1 246.2,131.1 247.6,131.1 248.9,131.1 250.2,131.1 251.6,131.1 252.9,131.1 254.3,131.1 255.6,131.1 256.9,131.1 258.3,131.1 259.6,131.1 260.9,131.1 262.3,131.1 263.6,131.1 264.9,131.1 266.3,131.1 267.6,131.1 268.9,131.1 270.3,131.1 271.6,131.1 272.9,131.1 274.3,131.1 275.6,131.1 276.9,131.1 278.3,131.1 279.6,131.1 281.0,131.1 282.3,131.1 283.6,131.1 285.0,131.1 286.3,131.1 287.6,131.1 289.0,131.1 290.3,131.1 291.6,131.1 293.0,131.1 294.3,131.1 295.6,131.1 297.0,131.1 298.3,131.1 299.6,131.1 301.0,131.1 302.3,131.1 303.6,131.1 305.0,131.1 306.3,131.1 307.7,131.1 309.0,131.1 310.3,131.1 311.7,131.1 313.0,131.1 314.3,131.1 315.7,131.1 317.0,131.1 318.3,131.1 319.7,131.1 321.0,131.1 322.3,131.1 323.7,131.1 325.0,131.1 326.3,131.1 327.7,131.1 329.0,131.1 330.3,131.1 331.7,131.1 333.0,131.1 334.3,131.1 335.7,131.1 337.0,131.1 338.4,131.1 339.7,131.1 341.0,131.1 342.4,131.1 343.7,131.1 345.0,131.1 346.4,131.1 347.7,131.1 349.0,131.1 350.4,131.1 351.7,131.1 353.0,131.1 354.4,131.1 355.7,131.1 357.0,131.1 358.4,131.1 359.7,131.1 361.0,131.1 362.4,131.1 363.7,131.1 365.1,131.1 366.4,131.1" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="46.0,73.9 47.3,74.0 48.7,74.2 50.0,74.6 51.3,75.1 52.7,75.8 54.0,76.7 55.3,77.7 56.7,78.8 58.0,80.1 59.3,81.5 60.7,83.1 62.0,84.8 63.4,86.6 64.7,88.6 66.0,90.6 67.4,92.8 68.7,95.1 70.0,97.5 71.4,99.9 72.7,102.5 74.0,105.1 75.4,107.8 76.7,110.6 78.0,113.4 79.4,116.3 80.7,119.2 82.0,122.1 83.4,125.1 84.7,128.1 86.0,131.1 87.4,134.1 88.7,137.1 90.1,140.0 91.4,143.0 92.7,145.9 94.1,148.8 95.4,151.6 96.7,154.4 98.1,157.1 99.4,159.7 100.7,162.3 102.1,164.7 103.4,167.1 104.7,169.4 106.1,171.5 107.4,173.6 108.7,175.6 110.1,177.4 111.4,179.1 112.7,180.6 114.1,182.1 115.4,183.4 116.8,184.5 118.1,185.5 119.4,186.4 120.8,187.1 122.1,187.6 123.4,188.0 124.8,188.2 126.1,188.3 127.4,188.2 128.8,188.0 130.1,187.6 131.4,187.1 132.8,186.4 134.1,185.5 135.4,184.5 136.8,183.4 138.1,182.1 139.4,180.6 140.8,179.1 142.1,177.4 143.5,175.6 144.8,173.6 146.1,171.5 147.5,169.4 148.8,167.1 150.1,164.7 151.5,162.3 152.8,159.7 154.1,157.1 155.5,154.4 156.8,151.6 158.1,148.8 159.5,145.9 160.8,143.0 162.1,140.0 163.5,137.1 164.8,134.1 166.1,131.1 167.5,128.1 168.8,125.1 170.2,122.1 171.5,119.2 172.8,116.3 174.2,113.4 175.5,110.6 176.8,107.8 178.2,105.1 179.5,102.5 180.8,99.9 182.2,97.5 183.5,95.1 184.8,92.8 186.2,90.6 187.5,88.6 188.8,86.6 190.2,84.8 191.5,83.1 192.8,81.5 194.2,80.1 195.5,78.8 196.8,77.7 198.2,76.7 199.5,75.8 200.9,75.1 202.2,74.6 203.5,74.2 204.9,74.0 206.2,73.9 207.5,74.0 208.9,74.2 210.2,74.6 211.5,75.1 212.9,75.8 214.2,76.7 215.5,77.7 216.9,78.8 218.2,80.1 219.5,81.5 220.9,83.1 222.2,84.8 223.5,86.6 224.9,88.6 226.2,90.6 227.6,92.8 228.9,95.1 230.2,97.5 231.6,99.9 232.9,102.5 234.2,105.1 235.6,107.8 236.9,110.6 238.2,113.4 239.6,116.3 240.9,119.2 242.2,122.1 243.6,125.1 244.9,128.1 246.2,131.1 247.6,134.1 248.9,137.1 250.2,140.0 251.6,143.0 252.9,145.9 254.3,148.8 255.6,151.6 256.9,154.4 258.3,157.1 259.6,159.7 260.9,162.3 262.3,164.7 263.6,167.1 264.9,169.4 266.3,171.5 267.6,173.6 268.9,175.6 270.3,177.4 271.6,179.1 272.9,180.6 274.3,182.1 275.6,183.4 276.9,184.5 278.3,185.5 279.6,186.4 281.0,187.1 282.3,187.6 283.6,188.0 285.0,188.2 286.3,188.3 287.6,188.2 289.0,188.0 290.3,187.6 291.6,187.1 293.0,186.4 294.3,185.5 295.6,184.5 297.0,183.4 298.3,182.1 299.6,180.6 301.0,179.1 302.3,177.4 303.6,175.6 305.0,173.6 306.3,171.5 307.7,169.4 309.0,167.1 310.3,164.7 311.7,162.3 313.0,159.7 314.3,157.1 315.7,154.4 317.0,151.6 318.3,148.8 319.7,145.9 321.0,143.0 322.3,140.0 323.7,137.1 325.0,134.1 326.3,131.1 327.7,128.1 329.0,125.1 330.3,122.1 331.7,119.2 333.0,116.3 334.3,113.4 335.7,110.6 337.0,107.8 338.4,105.1 339.7,102.5 341.0,99.9 342.4,97.5 343.7,95.1 345.0,92.8 346.4,90.6 347.7,88.6 349.0,86.6 350.4,84.8 351.7,83.1 353.0,81.5 354.4,80.1 355.7,78.8 357.0,77.7 358.4,76.7 359.7,75.8 361.0,75.1 362.4,74.6 363.7,74.2 365.1,74.0 366.4,73.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="46.0,50.2 47.3,50.3 48.7,50.6 50.0,51.2 51.3,51.9 52.7,52.9 54.0,54.1 55.3,55.6 56.7,57.2 58.0,59.0 59.3,61.0 60.7,63.2 62.0,65.6 63.4,68.2 64.7,71.0 66.0,73.9 67.4,77.0 68.7,80.2 70.0,83.5 71.4,87.0 72.7,90.6 74.0,94.4 75.4,98.2 76.7,102.1 78.0,106.1 79.4,110.2 80.7,114.3 82.0,118.4 83.4,122.6 84.7,126.9 86.0,131.1 87.4,135.3 88.7,139.5 90.1,143.7 91.4,147.9 92.7,152.0 94.1,156.1 95.4,160.1 96.7,164.0 98.1,167.8 99.4,171.5 100.7,175.2 102.1,178.6 103.4,182.0 104.7,185.2 106.1,188.3 107.4,191.2 108.7,194.0 110.1,196.5 111.4,198.9 112.7,201.2 114.1,203.2 115.4,205.0 116.8,206.6 118.1,208.0 119.4,209.2 120.8,210.2 122.1,211.0 123.4,211.6 124.8,211.9 126.1,212.0 127.4,211.9 128.8,211.6 130.1,211.0 131.4,210.2 132.8,209.2 134.1,208.0 135.4,206.6 136.8,205.0 138.1,203.2 139.4,201.2 140.8,198.9 142.1,196.5 143.5,194.0 144.8,191.2 146.1,188.3 147.5,185.2 148.8,182.0 150.1,178.6 151.5,175.2 152.8,171.5 154.1,167.8 155.5,164.0 156.8,160.1 158.1,156.1 159.5,152.0 160.8,147.9 162.1,143.7 163.5,139.5 164.8,135.3 166.1,131.1 167.5,126.9 168.8,122.6 170.2,118.4 171.5,114.3 172.8,110.2 174.2,106.1 175.5,102.1 176.8,98.2 178.2,94.4 179.5,90.6 180.8,87.0 182.2,83.5 183.5,80.2 184.8,77.0 186.2,73.9 187.5,71.0 188.8,68.2 190.2,65.6 191.5,63.2 192.8,61.0 194.2,59.0 195.5,57.2 196.8,55.6 198.2,54.1 199.5,52.9 200.9,51.9 202.2,51.2 203.5,50.6 204.9,50.3 206.2,50.2 207.5,50.3 208.9,50.6 210.2,51.2 211.5,51.9 212.9,52.9 214.2,54.1 215.5,55.6 216.9,57.2 218.2,59.0 219.5,61.0 220.9,63.2 222.2,65.6 223.5,68.2 224.9,71.0 226.2,73.9 227.6,77.0 228.9,80.2 230.2,83.5 231.6,87.0 232.9,90.6 234.2,94.4 235.6,98.2 236.9,102.1 238.2,106.1 239.6,110.2 240.9,114.3 242.2,118.4 243.6,122.6 244.9,126.9 246.2,131.1 247.6,135.3 248.9,139.5 250.2,143.7 251.6,147.9 252.9,152.0 254.3,156.1 255.6,160.1 256.9,164.0 258.3,167.8 259.6,171.5 260.9,175.2 262.3,178.6 263.6,182.0 264.9,185.2 266.3,188.3 267.6,191.2 268.9,194.0 270.3,196.5 271.6,198.9 272.9,201.2 274.3,203.2 275.6,205.0 276.9,206.6 278.3,208.0 279.6,209.2 281.0,210.2 282.3,211.0 283.6,211.6 285.0,211.9 286.3,212.0 287.6,211.9 289.0,211.6 290.3,211.0 291.6,210.2 293.0,209.2 294.3,208.0 295.6,206.6 297.0,205.0 298.3,203.2 299.6,201.2 301.0,198.9 302.3,196.5 303.6,194.0 305.0,191.2 306.3,188.3 307.7,185.2 309.0,182.0 310.3,178.6 311.7,175.2 313.0,171.5 314.3,167.8 315.7,164.0 317.0,160.1 318.3,156.1 319.7,152.0 321.0,147.9 322.3,143.7 323.7,139.5 325.0,135.3 326.3,131.1 327.7,126.9 329.0,122.6 330.3,118.4 331.7,114.3 333.0,110.2 334.3,106.1 335.7,102.1 337.0,98.2 338.4,94.4 339.7,90.6 341.0,87.0 342.4,83.5 343.7,80.2 345.0,77.0 346.4,73.9 347.7,71.0 349.0,68.2 350.4,65.6 351.7,63.2 353.0,61.0 354.4,59.0 355.7,57.2 357.0,55.6 358.4,54.1 359.7,52.9 361.0,51.9 362.4,51.2 363.7,50.6 365.1,50.3 366.4,50.2" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="38.0" y="217.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">0</text>
<text x="38.0" y="136.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1/2</text>
<text x="38.0" y="55.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1</text>
<polyline points="126.1,215.2 126.1,208.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="126.1" y="234.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π</text>
<polyline points="206.2,215.2 206.2,208.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="206.2" y="234.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">2π</text>
<polyline points="286.3,215.2 286.3,208.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="286.3" y="234.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">3π</text>
<polyline points="366.4,215.2 366.4,208.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="366.4" y="234.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">4π</text>
<text x="388.0" y="218.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
<text x="52.0" y="20.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90"><tspan>probability of </tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5"> = +ħ/2</tspan></text>
<text x="380.4" y="56.2" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">β</tspan><tspan> = π/2</tspan></text>
<text x="380.4" y="79.9" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">β</tspan><tspan> = π/4</tspan></text>
<text x="380.4" y="137.1" fill="currentColor" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">β</tspan><tspan> = 0</tspan></text>
</svg>
<figcaption><b>그림 2.</b> <i>S<sub>x</sub></i>를 재어 +ħ/2를 얻을 확률. 언제나 1/2을 가운데로 진동하고, 진폭은 sin <i>β</i>의 절반이다. 처음 spin이 자기장과 나란하면(<i>β</i> = 0) 변하지 않고, 수직이면(<i>β</i> = π/2) 0과 1 사이를 오간다. (직접 그림)</figcaption>
</figure></div>

**(c) 양극단**

- (i) $\beta\to0$이면 확률은 $\frac12$이고 $\langle S_x\rangle=0$이다. 처음 state가 $H$의 eigenket $\lvert+\rangle$이므로 시간에 따라 변하는 것이 없고, $S_x$를 재면 두 값이 반씩 나온다.
- (ii) $\beta\to\pi/2$이면 확률은 $\frac12(1+\cos\omega t)=\cos^2(\omega t/2)$이고 $\langle S_x\rangle=\frac\hbar2\cos\omega t$이다. 처음 state가 $\lvert S_x;+\rangle$이므로 <span class="nb">2-1편</span>의 (2.60), (2.61)과 같아야 하고, 실제로 같다.

**확인**

- Problem 2.1의 답으로도 구할 수 있다. 처음 state에서 $\langle S_x\rangle=\frac\hbar2\sin\beta$이고 $\langle S_y\rangle=0$이므로 $\langle S_x(t)\rangle=\frac\hbar2\sin\beta\cos\omega t$이다.
- $\langle S_z\rangle=\frac\hbar2\cos\beta$는 변하지 않는다. 즉 $\langle\mathbf S\rangle$는 $z$축과 각 $\beta$를 유지한 채 그 둘레를 돌고, $xy$평면에 내린 길이가 $\frac\hbar2\sin\beta$이다. 이 길이가 (b)의 진폭이다.

</details>

---

### Problem 2.5

> **출처** — Sakurai Problem 2.5 (p.138) / 연습문제_chapter1.pdf p.3
{: .note-src}

> Let $x(t)$ be the coordinate operator for a free particle in one dimension in the Heisenberg picture. Evaluate
>
> $$[x(t),\,x(0)].$$
{: .note-stmt}

$x(t)$는 1차원에서 움직이는 free particle(자유 입자)의 위치 operator를 Heisenberg picture로 나타낸 것이다. 다음을 구하라.

$$[x(t),\,x(0)]$$

**먼저 읽을 편.** [<span class="nb">2-2편</span>](/g/lphr6svo0euh/ch2-2/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

같은 시각의 $x$끼리는 당연히 commute한다. 그러나 $x(t)$에는 $p(0)$이 들어 있으므로 시각이 다르면 사정이 달라진다. 먼저 $x(t)$를 $x(0)$과 $p(0)$으로 나타내자.

**1단계. 운동 방정식 풀기**

$H=p^2/2m$이므로 Heisenberg equation of motion은 다음과 같다.

$$\frac{dp}{dt}=\frac1{i\hbar}[p,\,H]=0,\qquad\frac{dx}{dt}=\frac1{i\hbar}\left[x,\,\frac{p^2}{2m}\right]=\frac pm$$

$p$는 변하지 않으므로 $x$는 시간에 비례하여 변한다.

$$x(t)=x(0)+\frac{p(0)}m\,t$$

**2단계. Commutator**

$x(0)$은 자신과 commute하므로 둘째 항만 남는다. $[p(0),\,x(0)]=-i\hbar$를 넣자.

$$[x(t),\,x(0)]=\frac tm\,[p(0),\,x(0)]$$

$$\bbox[6px, border: 2px solid currentColor]{[x(t),\,x(0)]=-\frac{i\hbar t}m}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 3. x(0)과 p(0)의 계수를 가로와 세로로 나타낸 것. Commutator의 크기는 두 화살표가 만드는 평행사변형의 넓이에 ħ를 곱한 값이다. 시간이 흐르면 x(t)의 화살표가 위로 올라가 넓이가 t에 비례하여 커진다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-5-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p2-5-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p2-5-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polygon points="59.2,201.8 219.5,201.8 379.8,77.6 219.5,77.6" stroke="#199e70" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.22"/>
<polyline points="43.2,201.8 460.0,201.8" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-gqm-p2-5-currentColor)"/>
<polyline points="59.2,217.0 59.2,20.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-gqm-p2-5-currentColor)"/>
<polyline points="59.2,201.8 219.5,201.8" stroke="#3987e5" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-5-3987e5)"/>
<polyline points="59.2,201.8 219.5,77.6" stroke="#d95926" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-5-d95926)"/>
<polyline points="59.2,77.6 219.5,77.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<text x="51.2" y="83.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">t</tspan><tspan>/</tspan><tspan font-style="italic">m</tspan></text>
<text x="219.5" y="225.8" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan><tspan>(0)</tspan></text>
<text x="215.5" y="65.6" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan><tspan>(</tspan><tspan font-style="italic">t</tspan><tspan>)</tspan></text>
<text x="240.4" y="145.7" fill="#199e70" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>area = </tspan><tspan font-style="italic">t</tspan><tspan>/</tspan><tspan font-style="italic">m</tspan></text>
<text x="460.0" y="225.8" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>coefficient of </tspan><tspan font-style="italic">x</tspan><tspan>(0)</tspan></text>
<text x="71.2" y="28.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>coefficient of </tspan><tspan font-style="italic">p</tspan><tspan>(0)</tspan></text>
</svg>
<figcaption><b>그림 3.</b> <i>x</i>(0)과 <i>p</i>(0)의 계수를 가로와 세로로 나타낸 것. Commutator의 크기는 두 화살표가 만드는 평행사변형의 넓이에 ħ를 곱한 값이다. 시간이 흐르면 <i>x</i>(<i>t</i>)의 화살표가 위로 올라가 넓이가 <i>t</i>에 비례하여 커진다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $t=0$이면 0이다.
- Hermitian(에르미트)인 두 operator의 commutator는 anti-Hermitian(반에르미트)이어야 한다. $-i\hbar t/m$은 순허수이므로 맞는다.
- 단위: $\hbar$의 단위는 길이와 운동량의 곱이고 $t/m$의 단위는 길이를 운동량으로 나눈 것이므로, 둘을 곱하면 길이의 제곱이 된다.

**0이 아니라는 것의 뜻**

$x(t)$와 $x(0)$이 commute하지 않으므로 두 위치를 함께 정확히 정할 수 없다. 이 commutator를 uncertainty relation(불확정성 관계)에 넣은 결과가 <span class="nb">2-2편</span>의 (2.104)이다.

$$\langle(\Delta x)^2\rangle_t\,\langle(\Delta x)^2\rangle_{t=0}\ge\frac{\hbar^2t^2}{4m^2}$$

처음 위치를 좁게 정할수록 나중 위치는 넓게 퍼진다. 고전역학에서는 처음 위치와 속도를 모두 정할 수 있으므로 이런 제한이 없다. 그림 3처럼 operator를 $x(0)$과 $p(0)$의 계수로 나타내면 commutator는 넓이로 읽을 수 있다. 실제로 수 $a$, $b$, $c$, $d$에 대해 $[ax+bp,\,cx+dp]=i\hbar(ad-bc)$이고, 지금은 $a=1$, $b=t/m$, $c=1$, $d=0$이다.

</details>

---

### Problem 2.6

> **출처** — Sakurai Problem 2.6 (p.138–139) / 연습문제_chapter1.pdf p.4
{: .note-src}

> Consider a particle in one dimension whose Hamiltonian is given by
>
> $$H=\frac{p^2}{2m}+V(x).$$
>
> By calculating $[[H,x],x]$ prove
>
> $$\sum_{a'}|\langle a^{\prime\prime}|x|a'\rangle|^2(E_{a'}-E_{a^{\prime\prime}})=\frac{\hbar^2}{2m},$$
>
> where $\lvert a'\rangle$ is an energy eigenket with eigenvalue $E_{a'}$.
{: .note-stmt}

1차원에서 움직이는 입자의 Hamiltonian이 다음과 같다.

$$H=\frac{p^2}{2m}+V(x)$$

$[[H,\,x],\,x]$를 계산하여 다음 식을 증명하라.

$$\sum_{a'}|\langle a^{\prime\prime}|x|a'\rangle|^2(E_{a'}-E_{a^{\prime\prime}})=\frac{\hbar^2}{2m}$$

여기서 $\lvert a'\rangle$은 eigenvalue가 $E_{a'}$인 energy eigenket이다.

**먼저 읽을 편.** [<span class="nb">1-3편</span>](/g/lphr6svo0euh/ch1-3/), [<span class="nb">2-2편</span>](/g/lphr6svo0euh/ch2-2/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$[[H,\,x],\,x]$를 두 가지 방법으로 계산한다. 한 번은 commutation relation으로 수를 얻고, 한 번은 $\lvert a^{\prime\prime}\rangle$에서의 expectation value를 구한다. 둘을 비교하면 증명할 식이 나온다.

**1단계. Commutator로 계산하기**

$V(x)$는 $x$와 commute하므로 운동 에너지만 남는다.

$$[H,\,x]=\frac1{2m}[p^2,\,x]=\frac1{2m}\left(p\,[p,\,x]+[p,\,x]\,p\right)=-\frac{i\hbar}mp$$

한 번 더 $x$와의 commutator를 구하면 operator가 모두 사라진다.

$$[[H,\,x],\,x]=-\frac{i\hbar}m[p,\,x]=-\frac{\hbar^2}m$$

**2단계. Expectation value로 계산하기**

이번에는 commutator를 풀어 쓴다.

$$[[H,\,x],\,x]=(Hx-xH)x-x(Hx-xH)=Hx^2+x^2H-2xHx$$

$H\lvert a^{\prime\prime}\rangle=E_{a^{\prime\prime}}\lvert a^{\prime\prime}\rangle$을 이용하여 expectation value를 구하자.

$$\langle a^{\prime\prime}|[[H,\,x],\,x]|a^{\prime\prime}\rangle=2E_{a^{\prime\prime}}\langle a^{\prime\prime}|x^2|a^{\prime\prime}\rangle-2\langle a^{\prime\prime}|xHx|a^{\prime\prime}\rangle$$

두 항의 가운데에 $\sum_{a'}\lvert a'\rangle\langle a'\rvert=1$을 끼워 넣는다. $x$가 Hermitian이므로 $\langle a^{\prime\prime}\vert x\vert a'\rangle\langle a'\vert x\vert a^{\prime\prime}\rangle=\lvert\langle a^{\prime\prime}\vert x\vert a'\rangle\rvert^2$이다.

$$\begin{aligned}\langle a^{\prime\prime}|x^2|a^{\prime\prime}\rangle&=\sum_{a'}|\langle a^{\prime\prime}|x|a'\rangle|^2\\\langle a^{\prime\prime}|xHx|a^{\prime\prime}\rangle&=\sum_{a'}E_{a'}\,|\langle a^{\prime\prime}|x|a'\rangle|^2\end{aligned}$$

둘을 넣으면 다음과 같다.

$$\langle a^{\prime\prime}|[[H,\,x],\,x]|a^{\prime\prime}\rangle=-2\sum_{a'}|\langle a^{\prime\prime}|x|a'\rangle|^2\left(E_{a'}-E_{a^{\prime\prime}}\right)$$

**3단계. 비교하기**

1단계의 결과는 수이므로 normalize(정규화)된 state에서의 expectation value도 $-\hbar^2/m$이다. 양변을 $-2$로 나누면 증명이 끝난다.

$$\bbox[6px, border: 2px solid currentColor]{\sum_{a'}|\langle a^{\prime\prime}|x|a'\rangle|^2\left(E_{a'}-E_{a^{\prime\prime}}\right)=\frac{\hbar^2}{2m}}$$

오른쪽에는 $V(x)$도 $a^{\prime\prime}$도 없다. 어떤 퍼텐셜의 어떤 energy eigenstate에서 출발해도 합이 같다는 뜻이다(그림 4).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 302" width="100%" role="img" aria-label="그림 4. Energy eigenstate n에서 본 합을 ħ2/2m으로 나눈 것. 파랑은 에너지가 더 높은 state들의 항, 주황은 더 낮은 state들의 항을 더한 값이다. Ground state에는 주황이 없고, 다른 state에서는 둘이 함께 커진다. 어느 경우에나 둘을 더하면 점선의 값 1이 된다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="132.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">harmonic oscillator</text>
<polyline points="34.0,129.8 230.0,129.8" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" stroke-dasharray="5 4"/>
<polygon points="48.9,156.2 48.9,129.8 75.1,129.8 75.1,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="62.0" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<polygon points="95.6,156.2 95.6,103.4 121.7,103.4 121.7,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<polygon points="95.6,156.2 95.6,182.6 121.7,182.6 121.7,156.2" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="108.7" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">1</text>
<polygon points="142.3,156.2 142.3,77.0 168.4,77.0 168.4,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<polygon points="142.3,156.2 142.3,209.0 168.4,209.0 168.4,156.2" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="155.3" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">2</text>
<polygon points="188.9,156.2 188.9,50.6 215.1,50.6 215.1,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<polygon points="188.9,156.2 188.9,235.4 215.1,235.4 215.1,156.2" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="202.0" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">3</text>
<polyline points="34.0,156.2 230.0,156.2" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="28.0" y="161.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">0</text>
<text x="28.0" y="135.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1</text>
<text x="132.0" y="286.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan></text>
<text x="376.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">two rigid walls</text>
<polyline points="278.0,129.8 474.0,129.8" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" stroke-dasharray="5 4"/>
<polygon points="297.6,156.2 297.6,129.8 331.9,129.8 331.9,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="314.8" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">1</text>
<polygon points="358.8,156.2 358.8,104.4 393.1,104.4 393.1,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<polygon points="358.8,156.2 358.8,181.6 393.1,181.6 393.1,156.2" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="376.0" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">2</text>
<polygon points="420.1,156.2 420.1,80.5 454.4,80.5 454.4,156.2" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<polygon points="420.1,156.2 420.1,205.5 454.4,205.5 454.4,156.2" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="437.2" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">3</text>
<polyline points="278.0,156.2 474.0,156.2" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="376.0" y="286.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan></text>
</svg>
<figcaption><b>그림 4.</b> Energy eigenstate <i>n</i>에서 본 합을 ħ<sup>2</sup>/2<i>m</i>으로 나눈 것. 파랑은 에너지가 더 높은 state들의 항, 주황은 더 낮은 state들의 항을 더한 값이다. Ground state에는 주황이 없고, 다른 state에서는 둘이 함께 커진다. 어느 경우에나 둘을 더하면 점선의 값 1이 된다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Harmonic oscillator(조화진동자): (2.146a)에 따르면 $\lvert n\rangle$과 이어지는 것은 $n+1$과 $n-1$뿐이다. 크기를 제곱하면 각각 $\frac\hbar{2m\omega}(n+1)$과 $\frac\hbar{2m\omega}n$이고 에너지 차이는 $+\hbar\omega$와 $-\hbar\omega$이다. 합은 $\frac\hbar{2m\omega}\cdot\hbar\omega\,[(n+1)-n]=\frac{\hbar^2}{2m}$이다.
- 두 벽 사이의 입자: $n$번째와 $k$번째 state에서 얻는 항을 $\hbar^2/2m$으로 나누면, $n$과 $k$ 가운데 하나만 짝수일 때 $\frac{64}{\pi^2}\frac{n^2k^2}{(k^2-n^2)^3}$이고 그 밖에는 0이다. $n=1$이면 $k=2$, $4$, $6$에서 차례로 $0.961$, $0.031$, $0.005$이고, 모든 $k$에 대해 더하면 1이 된다.

**합의 뜻**

에너지가 더 높은 state에서 얻는 항은 양수이고 더 낮은 state에서 얻는 항은 음수이다. Ground state(바닥상태)에서 출발하면 낮은 state가 없으므로 모든 항이 0 이상이고, 어느 한 항도 $\hbar^2/2m$보다 클 수 없다. 이 식을 이용하면 matrix element(행렬 요소)를 하나하나 구하지 않고도 전체 크기를 알 수 있다. 교재 5장에서는 원자가 빛을 흡수하는 세기를 더할 때 같은 식이 나오고, 그 이름은 Thomas–Reiche–Kuhn sum rule(합 규칙)이다(p.349). 한편 2단계에서는 energy eigenket이 완전한 집합을 이룬다는 것만 썼다. 에너지가 연속인 state도 있으면 그 부분의 합을 적분으로 바꾼다.

</details>

---

### Problem 2.7

> **출처** — Sakurai Problem 2.7 (p.139) / 연습문제_chapter1.pdf p.4, 배정된 부분은 첫 식까지
{: .note-src}

> Consider a particle in three dimensions whose Hamiltonian is given by
>
> $$H=\frac{\mathbf p^2}{2m}+V(\mathbf x).$$
>
> By calculating $[\mathbf x\cdot\mathbf p,H]$ obtain
>
> $$\frac d{dt}\langle\mathbf x\cdot\mathbf p\rangle=\left\langle\frac{\mathbf p^2}m\right\rangle-\langle\mathbf x\cdot\boldsymbol\nabla V\rangle.$$
{: .note-stmt}

3차원에서 움직이는 입자의 Hamiltonian이 다음과 같다.

$$H=\frac{\mathbf p^2}{2m}+V(\mathbf x)$$

$[\mathbf x\cdot\mathbf p,\,H]$를 계산하여 다음 식을 얻어라.

$$\frac d{dt}\langle\mathbf x\cdot\mathbf p\rangle=\left\langle\frac{\mathbf p^2}m\right\rangle-\langle\mathbf x\cdot\boldsymbol\nabla V\rangle$$

**먼저 읽을 편.** [<span class="nb">2-2편</span>](/g/lphr6svo0euh/ch2-2/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

Heisenberg picture에서는 state ket이 변하지 않으므로, (2.93)의 양변을 state ket 사이에 넣으면 expectation value의 시간 변화를 얻는다.

$$\frac d{dt}\langle\mathbf x\cdot\mathbf p\rangle=\frac1{i\hbar}\langle[\mathbf x\cdot\mathbf p,\,H]\rangle$$

Expectation value는 두 picture에서 같으므로 이 식은 Schrödinger picture에서도 성립한다. 이제 commutator를 운동 에너지와 퍼텐셜 에너지로 나누어 구하자.

**1단계. 운동 에너지**

$\mathbf x\cdot\mathbf p=\sum_ix_ip_i$이고 $p_i$는 $\mathbf p^2$과 commute한다. 남는 것은 $x_i$와의 commutator이다.

$$\left[x_ip_i,\,\frac{\mathbf p^2}{2m}\right]=\left[x_i,\,\frac{\mathbf p^2}{2m}\right]p_i=i\hbar\,\frac{p_i}m\,p_i$$

세 성분을 더하면 $i\hbar\,\mathbf p^2/m$이다.

**2단계. 퍼텐셜 에너지**

이번에는 $x_i$가 $V(\mathbf x)$와 commute하고, $p_i$와의 commutator는 (2.97b)로 구한다.

$$[x_ip_i,\,V(\mathbf x)]=x_i\,[p_i,\,V(\mathbf x)]=-i\hbar\,x_i\frac{\partial V}{\partial x_i}$$

세 성분을 더하면 $-i\hbar\,\mathbf x\cdot\boldsymbol\nabla V$이다.

**3단계. 모으기**

$$[\mathbf x\cdot\mathbf p,\,H]=i\hbar\left(\frac{\mathbf p^2}m-\mathbf x\cdot\boldsymbol\nabla V\right)$$

$i\hbar$로 나누고 expectation value를 취하면 구하는 식이 된다.

$$\bbox[6px, border: 2px solid currentColor]{\frac d{dt}\langle\mathbf x\cdot\mathbf p\rangle=\left\langle\frac{\mathbf p^2}m\right\rangle-\langle\mathbf x\cdot\boldsymbol\nabla V\rangle}$$

**확인**

- 순서: $\mathbf x\cdot\mathbf p$는 Hermitian이 아니다. 하지만 $\mathbf p\cdot\mathbf x=\mathbf x\cdot\mathbf p-3i\hbar$로 차이가 상수이므로, 어느 쪽을 써도 시간 미분은 같다.
- 고전역학: $\frac d{dt}(\mathbf x\cdot\mathbf p)=\dot{\mathbf x}\cdot\mathbf p+\mathbf x\cdot\dot{\mathbf p}$에 $\dot{\mathbf x}=\mathbf p/m$과 $\dot{\mathbf p}=-\boldsymbol\nabla V$를 넣으면 같은 꼴이 된다.
- Harmonic oscillator: 1차원에서 $\langle x\rangle=a\cos\omega t$로 움직이는 [Problem 2.14](#problem-214)의 state를 생각하자. $\langle p^2/m\rangle=\frac12\hbar\omega+m\omega^2a^2\sin^2\omega t$이고 $\langle x\,dV/dx\rangle=\frac12\hbar\omega+m\omega^2a^2\cos^2\omega t$이므로 차이는 $-m\omega^2a^2\cos2\omega t$이다. 한편 $\langle xp\rangle=\frac{i\hbar}2-\frac12m\omega a^2\sin2\omega t$를 미분해도 같은 값이 나온다(그림 5).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 372" width="100%" role="img" aria-label="그림 5. Harmonic oscillator 안에서 ⟨x⟩ = a cos ωt로 움직이는 wave packet (a = 2x0). 아래 곡선의 기울기는 위의 파란 값에서 주황 값을 뺀 것과 같다. 두 값은 매 순간 다르지만 한 주기 동안 평균하면 같다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-7-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="40.0,180.0 340.0,180.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-7-currentColor)"/>
<polyline points="40.0,180.0 40.0,40.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-7-currentColor)"/>
<polyline points="40.0,110.0 325.7,110.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" stroke-dasharray="5 4"/>
<polyline points="40.0,166.0 41.8,165.8 43.6,165.3 45.4,164.5 47.1,163.3 48.9,161.7 50.7,159.9 52.5,157.7 54.3,155.3 56.1,152.6 57.9,149.6 59.6,146.4 61.4,142.9 63.2,139.3 65.0,135.4 66.8,131.4 68.6,127.3 70.4,123.1 72.1,118.8 73.9,114.4 75.7,110.0 77.5,105.6 79.3,101.2 81.1,96.9 82.9,92.7 84.6,88.6 86.4,84.6 88.2,80.7 90.0,77.1 91.8,73.6 93.6,70.4 95.4,67.4 97.1,64.7 98.9,62.3 100.7,60.1 102.5,58.3 104.3,56.7 106.1,55.5 107.9,54.7 109.6,54.2 111.4,54.0 113.2,54.2 115.0,54.7 116.8,55.5 118.6,56.7 120.4,58.3 122.1,60.1 123.9,62.3 125.7,64.7 127.5,67.4 129.3,70.4 131.1,73.6 132.9,77.1 134.6,80.7 136.4,84.6 138.2,88.6 140.0,92.7 141.8,96.9 143.6,101.2 145.4,105.6 147.1,110.0 148.9,114.4 150.7,118.8 152.5,123.1 154.3,127.3 156.1,131.4 157.9,135.4 159.6,139.3 161.4,142.9 163.2,146.4 165.0,149.6 166.8,152.6 168.6,155.3 170.4,157.7 172.1,159.9 173.9,161.7 175.7,163.3 177.5,164.5 179.3,165.3 181.1,165.8 182.9,166.0 184.6,165.8 186.4,165.3 188.2,164.5 190.0,163.3 191.8,161.7 193.6,159.9 195.4,157.7 197.1,155.3 198.9,152.6 200.7,149.6 202.5,146.4 204.3,142.9 206.1,139.3 207.9,135.4 209.6,131.4 211.4,127.3 213.2,123.1 215.0,118.8 216.8,114.4 218.6,110.0 220.4,105.6 222.1,101.2 223.9,96.9 225.7,92.7 227.5,88.6 229.3,84.6 231.1,80.7 232.9,77.1 234.6,73.6 236.4,70.4 238.2,67.4 240.0,64.7 241.8,62.3 243.6,60.1 245.4,58.3 247.1,56.7 248.9,55.5 250.7,54.7 252.5,54.2 254.3,54.0 256.1,54.2 257.9,54.7 259.6,55.5 261.4,56.7 263.2,58.3 265.0,60.1 266.8,62.3 268.6,64.7 270.4,67.4 272.1,70.4 273.9,73.6 275.7,77.1 277.5,80.7 279.3,84.6 281.1,88.6 282.9,92.7 284.6,96.9 286.4,101.2 288.2,105.6 290.0,110.0 291.8,114.4 293.6,118.8 295.4,123.1 297.1,127.3 298.9,131.4 300.7,135.4 302.5,139.3 304.3,142.9 306.1,146.4 307.9,149.6 309.6,152.6 311.4,155.3 313.2,157.7 315.0,159.9 316.8,161.7 318.6,163.3 320.4,164.5 322.1,165.3 323.9,165.8 325.7,166.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="40.0,54.0 41.8,54.2 43.6,54.7 45.4,55.5 47.1,56.7 48.9,58.3 50.7,60.1 52.5,62.3 54.3,64.7 56.1,67.4 57.9,70.4 59.6,73.6 61.4,77.1 63.2,80.7 65.0,84.6 66.8,88.6 68.6,92.7 70.4,96.9 72.1,101.2 73.9,105.6 75.7,110.0 77.5,114.4 79.3,118.8 81.1,123.1 82.9,127.3 84.6,131.4 86.4,135.4 88.2,139.3 90.0,142.9 91.8,146.4 93.6,149.6 95.4,152.6 97.1,155.3 98.9,157.7 100.7,159.9 102.5,161.7 104.3,163.3 106.1,164.5 107.9,165.3 109.6,165.8 111.4,166.0 113.2,165.8 115.0,165.3 116.8,164.5 118.6,163.3 120.4,161.7 122.1,159.9 123.9,157.7 125.7,155.3 127.5,152.6 129.3,149.6 131.1,146.4 132.9,142.9 134.6,139.3 136.4,135.4 138.2,131.4 140.0,127.3 141.8,123.1 143.6,118.8 145.4,114.4 147.1,110.0 148.9,105.6 150.7,101.2 152.5,96.9 154.3,92.7 156.1,88.6 157.9,84.6 159.6,80.7 161.4,77.1 163.2,73.6 165.0,70.4 166.8,67.4 168.6,64.7 170.4,62.3 172.1,60.1 173.9,58.3 175.7,56.7 177.5,55.5 179.3,54.7 181.1,54.2 182.9,54.0 184.6,54.2 186.4,54.7 188.2,55.5 190.0,56.7 191.8,58.3 193.6,60.1 195.4,62.3 197.1,64.7 198.9,67.4 200.7,70.4 202.5,73.6 204.3,77.1 206.1,80.7 207.9,84.6 209.6,88.6 211.4,92.7 213.2,96.9 215.0,101.2 216.8,105.6 218.6,110.0 220.4,114.4 222.1,118.8 223.9,123.1 225.7,127.3 227.5,131.4 229.3,135.4 231.1,139.3 232.9,142.9 234.6,146.4 236.4,149.6 238.2,152.6 240.0,155.3 241.8,157.7 243.6,159.9 245.4,161.7 247.1,163.3 248.9,164.5 250.7,165.3 252.5,165.8 254.3,166.0 256.1,165.8 257.9,165.3 259.6,164.5 261.4,163.3 263.2,161.7 265.0,159.9 266.8,157.7 268.6,155.3 270.4,152.6 272.1,149.6 273.9,146.4 275.7,142.9 277.5,139.3 279.3,135.4 281.1,131.4 282.9,127.3 284.6,123.1 286.4,118.8 288.2,114.4 290.0,110.0 291.8,105.6 293.6,101.2 295.4,96.9 297.1,92.7 298.9,88.6 300.7,84.6 302.5,80.7 304.3,77.1 306.1,73.6 307.9,70.4 309.6,67.4 311.4,64.7 313.2,62.3 315.0,60.1 316.8,58.3 318.6,56.7 320.4,55.5 322.1,54.7 323.9,54.2 325.7,54.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="352.0" y="64.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">x</tspan><tspan> </tspan><tspan font-style="italic">dV</tspan><tspan>/</tspan><tspan font-style="italic">dx</tspan><tspan>⟩</tspan></text>
<text x="352.0" y="116.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00">time average</text>
<text x="352.0" y="170.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">p</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7">/</tspan><tspan font-style="italic">m</tspan><tspan>⟩</tspan></text>
<text x="40.0" y="24.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90"><tspan>units of ħ</tspan><tspan font-style="italic">ω</tspan></text>
<polyline points="40.0,279.0 340.0,279.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-7-currentColor)"/>
<polyline points="40.0,334.0 40.0,224.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-7-currentColor)"/>
<polyline points="40.0,279.0 41.8,282.8 43.6,286.5 45.4,290.2 47.1,293.8 48.9,297.3 50.7,300.7 52.5,304.0 54.3,307.1 56.1,310.1 57.9,312.8 59.6,315.4 61.4,317.7 63.2,319.8 65.0,321.6 66.8,323.2 68.6,324.5 70.4,325.5 72.1,326.2 73.9,326.7 75.7,326.8 77.5,326.7 79.3,326.2 81.1,325.5 82.9,324.5 84.6,323.2 86.4,321.6 88.2,319.8 90.0,317.7 91.8,315.4 93.6,312.8 95.4,310.1 97.1,307.1 98.9,304.0 100.7,300.7 102.5,297.3 104.3,293.8 106.1,290.2 107.9,286.5 109.6,282.8 111.4,279.0 113.2,275.2 115.0,271.5 116.8,267.8 118.6,264.2 120.4,260.7 122.1,257.3 123.9,254.0 125.7,250.9 127.5,247.9 129.3,245.2 131.1,242.6 132.9,240.3 134.6,238.2 136.4,236.4 138.2,234.8 140.0,233.5 141.8,232.5 143.6,231.8 145.4,231.3 147.1,231.2 148.9,231.3 150.7,231.8 152.5,232.5 154.3,233.5 156.1,234.8 157.9,236.4 159.6,238.2 161.4,240.3 163.2,242.6 165.0,245.2 166.8,247.9 168.6,250.9 170.4,254.0 172.1,257.3 173.9,260.7 175.7,264.2 177.5,267.8 179.3,271.5 181.1,275.2 182.9,279.0 184.6,282.8 186.4,286.5 188.2,290.2 190.0,293.8 191.8,297.3 193.6,300.7 195.4,304.0 197.1,307.1 198.9,310.1 200.7,312.8 202.5,315.4 204.3,317.7 206.1,319.8 207.9,321.6 209.6,323.2 211.4,324.5 213.2,325.5 215.0,326.2 216.8,326.7 218.6,326.8 220.4,326.7 222.1,326.2 223.9,325.5 225.7,324.5 227.5,323.2 229.3,321.6 231.1,319.8 232.9,317.7 234.6,315.4 236.4,312.8 238.2,310.1 240.0,307.1 241.8,304.0 243.6,300.7 245.4,297.3 247.1,293.8 248.9,290.2 250.7,286.5 252.5,282.8 254.3,279.0 256.1,275.2 257.9,271.5 259.6,267.8 261.4,264.2 263.2,260.7 265.0,257.3 266.8,254.0 268.6,250.9 270.4,247.9 272.1,245.2 273.9,242.6 275.7,240.3 277.5,238.2 279.3,236.4 281.1,234.8 282.9,233.5 284.6,232.5 286.4,231.8 288.2,231.3 290.0,231.2 291.8,231.3 293.6,231.8 295.4,232.5 297.1,233.5 298.9,234.8 300.7,236.4 302.5,238.2 304.3,240.3 306.1,242.6 307.9,245.2 309.6,247.9 311.4,250.9 313.2,254.0 315.0,257.3 316.8,260.7 318.6,264.2 320.4,267.8 322.1,271.5 323.9,275.2 325.7,279.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="352.0" y="265.0" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>Re ⟨</tspan><tspan font-style="italic">xp</tspan><tspan>⟩</tspan></text>
<text x="352.0" y="291.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90">(units of ħ)</text>
<polyline points="182.9,180.0 182.9,176.3" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="182.9,279.0 182.9,276.1" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="182.9" y="358.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π</text>
<polyline points="325.7,180.0 325.7,176.3" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="325.7,279.0 325.7,276.1" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="325.7" y="358.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">2π</text>
<text x="254.3" y="358.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
</svg>
<figcaption><b>그림 5.</b> Harmonic oscillator 안에서 ⟨<i>x</i>⟩ = <i>a</i> cos <i>ωt</i>로 움직이는 wave packet (<i>a</i> = 2<i>x</i><sub>0</sub>). 아래 곡선의 기울기는 위의 파란 값에서 주황 값을 뺀 것과 같다. 두 값은 매 순간 다르지만 한 주기 동안 평균하면 같다. (직접 그림)</figcaption>
</figure></div>

</details>

배정된 것은 위의 식까지이지만, 교재의 문제에는 물음이 하나 더 있다. 이것도 짧게 풀어둔다.

> To identify the preceding relation with the quantum-mechanical analogue of the virial theorem it is essential that the left-hand side vanish. Under what condition would this happen?
{: .note-stmt}

위의 관계식을 virial theorem(비리얼 정리)에 해당하는 양자역학의 식으로 보려면 반드시 왼쪽이 0이어야 한다. 어떤 조건에서 그렇게 되는가?

<details class="qm-sol" markdown="1">
<summary>덧붙임: 왼쪽이 0이 되는 조건</summary>

Energy eigenstate에서는 시간이 지나도 전체 phase만 바뀌므로, $\mathbf x\cdot\mathbf p$와 같이 시간이 직접 들어 있지 않은 operator의 expectation value가 변하지 않는다. 따라서 **stationary state(정상상태)이면 왼쪽이 0이고** 다음 식을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{\left\langle\frac{\mathbf p^2}m\right\rangle=2\langle T\rangle=\langle\mathbf x\cdot\boldsymbol\nabla V\rangle\qquad(\text{stationary state})}$$

$T=\mathbf p^2/2m$은 운동 에너지이다. 이때 state는 normalize할 수 있는 bound state(속박 상태)여야 한다. 예를 들어 free particle의 plane wave(평면파)는 energy eigenstate이지만 normalize할 수 없고 $\langle\mathbf x\cdot\mathbf p\rangle$도 정해지지 않는다. 그대로 넣으면 왼쪽은 0인데 오른쪽은 $\mathbf p^2/m\ne0$이 되어 식이 맞지 않는다.

Stationary state가 아니어도 $\langle\mathbf x\cdot\mathbf p\rangle$의 크기가 어떤 값을 넘지 않으면, 긴 시간 동안 평균한 왼쪽은 0에 가까워진다. 그림 5에서 두 곡선의 평균이 같은 것이 그 예이다. 고전역학의 virial theorem도 시간에 대해 평균한 식이다.

모든 좌표를 $\lambda$배 했을 때 $V$가 $\lambda^n$배가 되면 $\mathbf x\cdot\boldsymbol\nabla V=nV$이므로 $2\langle T\rangle=n\langle V\rangle$가 된다.

- Harmonic oscillator는 $n=2$이므로 $\langle T\rangle=\langle V\rangle$이다. [<span class="nb">2-3편</span>](/g/lphr6svo0euh/qm-01/)에서 energy eigenstate마다 두 에너지가 같았던 결과이다.
- Coulomb 퍼텐셜은 $n=-1$이므로 $2\langle T\rangle=-\langle V\rangle$이다. 1차원의 $\delta$-function도 $\delta(\lambda x)=\delta(x)/\lambda$ $(\lambda\gt0)$이므로 $n=-1$이고, [Problem 2.29](#problem-229)의 ground state에서 구할 $\langle T\rangle$와 $\langle V\rangle$도 이 관계를 만족한다.

</details>

---

### Problem 2.8

> **출처** — Sakurai Problem 2.8 (p.139) / 연습문제_chapter1.pdf p.4
{: .note-src}

> Consider a free-particle wave packet in one dimension. At $t=0$ it satisfies the minimum uncertainty relation
>
> $$\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle=\frac{\hbar^2}4\qquad(t=0).$$
>
> In addition, we know
>
> $$\langle x\rangle=\langle p\rangle=0\qquad(t=0).$$
>
> *Using the Heisenberg picture*, obtain $\langle(\Delta x)^2\rangle_t$ as a function of $t(t\ge0)$ when $\langle(\Delta x)^2\rangle_{t=0}$ is given. (*Hint:* Take advantage of the property of the minimum-uncertainty wave packet you worked out in Chapter 1, Problem 1.20.)
{: .note-stmt}

1차원에서 움직이는 free particle의 wave packet(파속)을 생각하자. $t=0$에서 이 wave packet은 minimum uncertainty relation(최소 불확정성 관계)을 만족한다.

$$\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle=\frac{\hbar^2}4\qquad(t=0)$$

또한 다음을 알고 있다.

$$\langle x\rangle=\langle p\rangle=0\qquad(t=0)$$

$\langle(\Delta x)^2\rangle_{t=0}$이 주어졌을 때, *Heisenberg picture를 이용하여* $\langle(\Delta x)^2\rangle_t$를 $t\,(t\ge0)$의 함수로 구하라. (*힌트:* 1장의 Problem 1.20에서 밝힌 minimum-uncertainty wave packet의 성질을 이용하라.)

**먼저 읽을 편.** [<span class="nb">1-5편</span>](/g/lphr6svo0euh/ch1-5/), [<span class="nb">2-2편</span>](/g/lphr6svo0euh/ch2-2/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$x(t)=x(0)+p(0)t/m$을 제곱하여 처음 state에서의 expectation value를 구하면 된다. 이때 $x(0)p(0)+p(0)x(0)$이 나오는데, 이 항이 0이라는 것이 힌트에서 말하는 성질이다. 아래에서는 $x(0)$과 $p(0)$을 $x$와 $p$로 쓴다.

**1단계. Minimum-uncertainty wave packet의 성질**

$\langle x\rangle=\langle p\rangle=0$이므로 $\Delta x=x$, $\Delta p=p$이다. 두 ket $x\lvert\alpha\rangle$와 $p\lvert\alpha\rangle$에 Schwarz inequality(슈바르츠 부등식)를 쓰자.

$$\langle x^2\rangle\langle p^2\rangle\ge|\langle xp\rangle|^2$$

$xp$를 commutator와 anticommutator(반교환자)로 나누면 $xp=\frac12[x,\,p]+\frac12\lbrace x,\,p\rbrace$이다. 첫째 항은 $i\hbar/2$이고, $\lbrace x,\,p\rbrace=xp+px$는 Hermitian이므로 그 expectation value는 실수이다. 따라서 크기의 제곱은 허수부와 실수부의 제곱을 더한 것이다.

$$|\langle xp\rangle|^2=\frac{\hbar^2}4+\frac14\langle\{x,\,p\}\rangle^2$$

그런데 처음 state에서는 $\langle x^2\rangle\langle p^2\rangle=\hbar^2/4$이다. 두 식을 함께 만족하려면 둘째 항이 0이어야 한다.

$$\langle xp+px\rangle=0\qquad(t=0)$$

이 풀이에는 이 성질만 있으면 된다. 교재의 Problem 1.20은 같은 성질을 $\Delta x\lvert\alpha\rangle=\lambda\,\Delta p\lvert\alpha\rangle$이고 $\lambda$가 순허수라는 꼴로 다룬다. 위의 부등식이 등식이 되었으므로 두 ket은 비례한다. $x\lvert\alpha\rangle=\lambda p\lvert\alpha\rangle$에 $\langle\alpha\rvert p$를 곱하면 $\langle px\rangle=\lambda\langle p^2\rangle$이고, 위의 결과에서 $\langle px\rangle=-i\hbar/2$이므로 $\lambda=-i\hbar/2\langle p^2\rangle$은 순허수이다.

**2단계. 시각 $t$의 expectation value**

$\langle x(t)\rangle=\langle x\rangle+\langle p\rangle t/m=0$이므로 $\langle(\Delta x)^2\rangle_t=\langle x(t)^2\rangle$이다. $x$와 $p$의 순서에 주의하여 제곱한다.

$$\langle x(t)^2\rangle=\langle x^2\rangle+\frac tm\langle xp+px\rangle+\frac{t^2}{m^2}\langle p^2\rangle$$

가운데 항은 1단계에서 0이다. 또한 $t=0$의 minimum uncertainty relation에서 $\langle p^2\rangle=\hbar^2/4\langle x^2\rangle$이다. 이를 넣으면 답이 나온다.

$$\bbox[6px, border: 2px solid currentColor]{\langle(\Delta x)^2\rangle_t=\langle(\Delta x)^2\rangle_{t=0}+\frac{\hbar^2t^2}{4m^2\,\langle(\Delta x)^2\rangle_{t=0}}}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 6. 처음 폭이 다른 두 free wave packet에서 ±√⟨(Δx)2⟩t의 범위. 처음 폭의 비는 1 : 2.5이다. 좁게 시작한 쪽(주황)이 운동량은 더 넓게 퍼져 있으므로 빠르게 퍼져서 넓게 시작한 쪽(파랑)을 앞지른다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-8-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="31.6,126.2 34.5,126.1 37.4,126.0 40.3,125.8 43.2,125.6 46.1,125.2 49.0,124.8 51.9,124.4 54.8,123.9 57.7,123.3 60.5,122.7 63.4,122.1 66.3,121.4 69.2,120.7 72.1,120.0 75.0,119.2 77.9,118.5 80.8,117.7 83.7,116.9 86.6,116.1 89.5,115.2 92.4,114.4 95.3,113.5 98.2,112.6 101.1,111.8 104.0,110.9 106.9,110.0 109.8,109.1 112.7,108.2 115.6,107.2 118.5,106.3 121.4,105.4 124.3,104.5 127.2,103.5 130.1,102.6 133.0,101.7 135.9,100.7 138.8,99.8 141.6,98.8 144.5,97.9 147.4,96.9 150.3,96.0 153.2,95.0 156.1,94.1 159.0,93.1 161.9,92.1 164.8,91.2 167.7,90.2 170.6,89.2 173.5,88.3 176.4,87.3 179.3,86.3 182.2,85.4 185.1,84.4 188.0,83.4 190.9,82.4 193.8,81.5 196.7,80.5 199.6,79.5 202.5,78.5 205.4,77.6 208.3,76.6 211.2,75.6 214.1,74.6 217.0,73.6 219.8,72.6 222.7,71.7 225.6,70.7 228.5,69.7 231.4,68.7 234.3,67.7 237.2,66.7 240.1,65.8 243.0,64.8 245.9,63.8 248.8,62.8 251.7,61.8 254.6,60.8 257.5,59.8 260.4,58.8 263.3,57.9 266.2,56.9 269.1,55.9 272.0,54.9 274.9,53.9 277.8,52.9 280.7,51.9 283.6,50.9 286.5,49.9 289.4,48.9 292.3,47.9 295.2,47.0 298.0,46.0 300.9,45.0 303.8,44.0 306.7,43.0 309.6,42.0 312.5,41.0 315.4,40.0 318.3,39.0 321.2,38.0 324.1,37.0 327.0,36.0 329.9,35.0 332.8,34.0 335.7,33.1 338.6,32.1 341.5,31.1 344.4,30.1 347.3,29.1 350.2,28.1 353.1,27.1 356.0,26.1 358.9,25.1 361.8,24.1 364.7,23.1 367.6,22.1 370.5,21.1 373.4,20.1 376.2,19.1 379.1,18.1 379.1,259.9 376.2,258.9 373.4,257.9 370.5,256.9 367.6,255.9 364.7,254.9 361.8,253.9 358.9,252.9 356.0,251.9 353.1,250.9 350.2,249.9 347.3,248.9 344.4,247.9 341.5,246.9 338.6,245.9 335.7,244.9 332.8,244.0 329.9,243.0 327.0,242.0 324.1,241.0 321.2,240.0 318.3,239.0 315.4,238.0 312.5,237.0 309.6,236.0 306.7,235.0 303.8,234.0 300.9,233.0 298.0,232.0 295.2,231.0 292.3,230.1 289.4,229.1 286.5,228.1 283.6,227.1 280.7,226.1 277.8,225.1 274.9,224.1 272.0,223.1 269.1,222.1 266.2,221.1 263.3,220.1 260.4,219.2 257.5,218.2 254.6,217.2 251.7,216.2 248.8,215.2 245.9,214.2 243.0,213.2 240.1,212.2 237.2,211.3 234.3,210.3 231.4,209.3 228.5,208.3 225.6,207.3 222.7,206.3 219.8,205.4 217.0,204.4 214.1,203.4 211.2,202.4 208.3,201.4 205.4,200.4 202.5,199.5 199.6,198.5 196.7,197.5 193.8,196.5 190.9,195.6 188.0,194.6 185.1,193.6 182.2,192.6 179.3,191.7 176.4,190.7 173.5,189.7 170.6,188.8 167.7,187.8 164.8,186.8 161.9,185.9 159.0,184.9 156.1,183.9 153.2,183.0 150.3,182.0 147.4,181.1 144.5,180.1 141.6,179.2 138.8,178.2 135.9,177.3 133.0,176.3 130.1,175.4 127.2,174.5 124.3,173.5 121.4,172.6 118.5,171.7 115.6,170.8 112.7,169.8 109.8,168.9 106.9,168.0 104.0,167.1 101.1,166.2 98.2,165.4 95.3,164.5 92.4,163.6 89.5,162.8 86.6,161.9 83.7,161.1 80.8,160.3 77.9,159.5 75.0,158.8 72.1,158.0 69.2,157.3 66.3,156.6 63.4,155.9 60.5,155.3 57.7,154.7 54.8,154.1 51.9,153.6 49.0,153.2 46.1,152.8 43.2,152.4 40.3,152.2 37.4,152.0 34.5,151.9 31.6,151.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.20"/>
<polyline points="31.6,126.2 34.5,126.1 37.4,126.0 40.3,125.8 43.2,125.6 46.1,125.2 49.0,124.8 51.9,124.4 54.8,123.9 57.7,123.3 60.5,122.7 63.4,122.1 66.3,121.4 69.2,120.7 72.1,120.0 75.0,119.2 77.9,118.5 80.8,117.7 83.7,116.9 86.6,116.1 89.5,115.2 92.4,114.4 95.3,113.5 98.2,112.6 101.1,111.8 104.0,110.9 106.9,110.0 109.8,109.1 112.7,108.2 115.6,107.2 118.5,106.3 121.4,105.4 124.3,104.5 127.2,103.5 130.1,102.6 133.0,101.7 135.9,100.7 138.8,99.8 141.6,98.8 144.5,97.9 147.4,96.9 150.3,96.0 153.2,95.0 156.1,94.1 159.0,93.1 161.9,92.1 164.8,91.2 167.7,90.2 170.6,89.2 173.5,88.3 176.4,87.3 179.3,86.3 182.2,85.4 185.1,84.4 188.0,83.4 190.9,82.4 193.8,81.5 196.7,80.5 199.6,79.5 202.5,78.5 205.4,77.6 208.3,76.6 211.2,75.6 214.1,74.6 217.0,73.6 219.8,72.6 222.7,71.7 225.6,70.7 228.5,69.7 231.4,68.7 234.3,67.7 237.2,66.7 240.1,65.8 243.0,64.8 245.9,63.8 248.8,62.8 251.7,61.8 254.6,60.8 257.5,59.8 260.4,58.8 263.3,57.9 266.2,56.9 269.1,55.9 272.0,54.9 274.9,53.9 277.8,52.9 280.7,51.9 283.6,50.9 286.5,49.9 289.4,48.9 292.3,47.9 295.2,47.0 298.0,46.0 300.9,45.0 303.8,44.0 306.7,43.0 309.6,42.0 312.5,41.0 315.4,40.0 318.3,39.0 321.2,38.0 324.1,37.0 327.0,36.0 329.9,35.0 332.8,34.0 335.7,33.1 338.6,32.1 341.5,31.1 344.4,30.1 347.3,29.1 350.2,28.1 353.1,27.1 356.0,26.1 358.9,25.1 361.8,24.1 364.7,23.1 367.6,22.1 370.5,21.1 373.4,20.1 376.2,19.1 379.1,18.1" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="31.6,151.8 34.5,151.9 37.4,152.0 40.3,152.2 43.2,152.4 46.1,152.8 49.0,153.2 51.9,153.6 54.8,154.1 57.7,154.7 60.5,155.3 63.4,155.9 66.3,156.6 69.2,157.3 72.1,158.0 75.0,158.8 77.9,159.5 80.8,160.3 83.7,161.1 86.6,161.9 89.5,162.8 92.4,163.6 95.3,164.5 98.2,165.4 101.1,166.2 104.0,167.1 106.9,168.0 109.8,168.9 112.7,169.8 115.6,170.8 118.5,171.7 121.4,172.6 124.3,173.5 127.2,174.5 130.1,175.4 133.0,176.3 135.9,177.3 138.8,178.2 141.6,179.2 144.5,180.1 147.4,181.1 150.3,182.0 153.2,183.0 156.1,183.9 159.0,184.9 161.9,185.9 164.8,186.8 167.7,187.8 170.6,188.8 173.5,189.7 176.4,190.7 179.3,191.7 182.2,192.6 185.1,193.6 188.0,194.6 190.9,195.6 193.8,196.5 196.7,197.5 199.6,198.5 202.5,199.5 205.4,200.4 208.3,201.4 211.2,202.4 214.1,203.4 217.0,204.4 219.8,205.4 222.7,206.3 225.6,207.3 228.5,208.3 231.4,209.3 234.3,210.3 237.2,211.3 240.1,212.2 243.0,213.2 245.9,214.2 248.8,215.2 251.7,216.2 254.6,217.2 257.5,218.2 260.4,219.2 263.3,220.1 266.2,221.1 269.1,222.1 272.0,223.1 274.9,224.1 277.8,225.1 280.7,226.1 283.6,227.1 286.5,228.1 289.4,229.1 292.3,230.1 295.2,231.0 298.0,232.0 300.9,233.0 303.8,234.0 306.7,235.0 309.6,236.0 312.5,237.0 315.4,238.0 318.3,239.0 321.2,240.0 324.1,241.0 327.0,242.0 329.9,243.0 332.8,244.0 335.7,244.9 338.6,245.9 341.5,246.9 344.4,247.9 347.3,248.9 350.2,249.9 353.1,250.9 356.0,251.9 358.9,252.9 361.8,253.9 364.7,254.9 367.6,255.9 370.5,256.9 373.4,257.9 376.2,258.9 379.1,259.9" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polygon points="31.6,106.9 34.5,106.9 37.4,106.9 40.3,106.9 43.2,106.9 46.1,106.9 49.0,106.9 51.9,106.8 54.8,106.8 57.7,106.7 60.5,106.7 63.4,106.6 66.3,106.6 69.2,106.5 72.1,106.5 75.0,106.4 77.9,106.3 80.8,106.2 83.7,106.1 86.6,106.1 89.5,106.0 92.4,105.9 95.3,105.8 98.2,105.7 101.1,105.5 104.0,105.4 106.9,105.3 109.8,105.2 112.7,105.0 115.6,104.9 118.5,104.8 121.4,104.6 124.3,104.5 127.2,104.3 130.1,104.2 133.0,104.0 135.9,103.9 138.8,103.7 141.6,103.5 144.5,103.3 147.4,103.2 150.3,103.0 153.2,102.8 156.1,102.6 159.0,102.4 161.9,102.2 164.8,102.0 167.7,101.8 170.6,101.6 173.5,101.4 176.4,101.2 179.3,101.0 182.2,100.8 185.1,100.6 188.0,100.3 190.9,100.1 193.8,99.9 196.7,99.6 199.6,99.4 202.5,99.2 205.4,98.9 208.3,98.7 211.2,98.5 214.1,98.2 217.0,98.0 219.8,97.7 222.7,97.4 225.6,97.2 228.5,96.9 231.4,96.7 234.3,96.4 237.2,96.1 240.1,95.9 243.0,95.6 245.9,95.3 248.8,95.1 251.7,94.8 254.6,94.5 257.5,94.2 260.4,94.0 263.3,93.7 266.2,93.4 269.1,93.1 272.0,92.8 274.9,92.5 277.8,92.2 280.7,91.9 283.6,91.6 286.5,91.4 289.4,91.1 292.3,90.8 295.2,90.5 298.0,90.2 300.9,89.9 303.8,89.5 306.7,89.2 309.6,88.9 312.5,88.6 315.4,88.3 318.3,88.0 321.2,87.7 324.1,87.4 327.0,87.1 329.9,86.7 332.8,86.4 335.7,86.1 338.6,85.8 341.5,85.5 344.4,85.2 347.3,84.8 350.2,84.5 353.1,84.2 356.0,83.9 358.9,83.5 361.8,83.2 364.7,82.9 367.6,82.5 370.5,82.2 373.4,81.9 376.2,81.6 379.1,81.2 379.1,196.8 376.2,196.4 373.4,196.1 370.5,195.8 367.6,195.5 364.7,195.1 361.8,194.8 358.9,194.5 356.0,194.1 353.1,193.8 350.2,193.5 347.3,193.2 344.4,192.8 341.5,192.5 338.6,192.2 335.7,191.9 332.8,191.6 329.9,191.3 327.0,190.9 324.1,190.6 321.2,190.3 318.3,190.0 315.4,189.7 312.5,189.4 309.6,189.1 306.7,188.8 303.8,188.5 300.9,188.1 298.0,187.8 295.2,187.5 292.3,187.2 289.4,186.9 286.5,186.6 283.6,186.4 280.7,186.1 277.8,185.8 274.9,185.5 272.0,185.2 269.1,184.9 266.2,184.6 263.3,184.3 260.4,184.0 257.5,183.8 254.6,183.5 251.7,183.2 248.8,182.9 245.9,182.7 243.0,182.4 240.1,182.1 237.2,181.9 234.3,181.6 231.4,181.3 228.5,181.1 225.6,180.8 222.7,180.6 219.8,180.3 217.0,180.0 214.1,179.8 211.2,179.5 208.3,179.3 205.4,179.1 202.5,178.8 199.6,178.6 196.7,178.4 193.8,178.1 190.9,177.9 188.0,177.7 185.1,177.4 182.2,177.2 179.3,177.0 176.4,176.8 173.5,176.6 170.6,176.4 167.7,176.2 164.8,176.0 161.9,175.8 159.0,175.6 156.1,175.4 153.2,175.2 150.3,175.0 147.4,174.8 144.5,174.7 141.6,174.5 138.8,174.3 135.9,174.1 133.0,174.0 130.1,173.8 127.2,173.7 124.3,173.5 121.4,173.4 118.5,173.2 115.6,173.1 112.7,173.0 109.8,172.8 106.9,172.7 104.0,172.6 101.1,172.5 98.2,172.3 95.3,172.2 92.4,172.1 89.5,172.0 86.6,171.9 83.7,171.9 80.8,171.8 77.9,171.7 75.0,171.6 72.1,171.5 69.2,171.5 66.3,171.4 63.4,171.4 60.5,171.3 57.7,171.3 54.8,171.2 51.9,171.2 49.0,171.1 46.1,171.1 43.2,171.1 40.3,171.1 37.4,171.1 34.5,171.1 31.6,171.1" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.20"/>
<polyline points="31.6,106.9 34.5,106.9 37.4,106.9 40.3,106.9 43.2,106.9 46.1,106.9 49.0,106.9 51.9,106.8 54.8,106.8 57.7,106.7 60.5,106.7 63.4,106.6 66.3,106.6 69.2,106.5 72.1,106.5 75.0,106.4 77.9,106.3 80.8,106.2 83.7,106.1 86.6,106.1 89.5,106.0 92.4,105.9 95.3,105.8 98.2,105.7 101.1,105.5 104.0,105.4 106.9,105.3 109.8,105.2 112.7,105.0 115.6,104.9 118.5,104.8 121.4,104.6 124.3,104.5 127.2,104.3 130.1,104.2 133.0,104.0 135.9,103.9 138.8,103.7 141.6,103.5 144.5,103.3 147.4,103.2 150.3,103.0 153.2,102.8 156.1,102.6 159.0,102.4 161.9,102.2 164.8,102.0 167.7,101.8 170.6,101.6 173.5,101.4 176.4,101.2 179.3,101.0 182.2,100.8 185.1,100.6 188.0,100.3 190.9,100.1 193.8,99.9 196.7,99.6 199.6,99.4 202.5,99.2 205.4,98.9 208.3,98.7 211.2,98.5 214.1,98.2 217.0,98.0 219.8,97.7 222.7,97.4 225.6,97.2 228.5,96.9 231.4,96.7 234.3,96.4 237.2,96.1 240.1,95.9 243.0,95.6 245.9,95.3 248.8,95.1 251.7,94.8 254.6,94.5 257.5,94.2 260.4,94.0 263.3,93.7 266.2,93.4 269.1,93.1 272.0,92.8 274.9,92.5 277.8,92.2 280.7,91.9 283.6,91.6 286.5,91.4 289.4,91.1 292.3,90.8 295.2,90.5 298.0,90.2 300.9,89.9 303.8,89.5 306.7,89.2 309.6,88.9 312.5,88.6 315.4,88.3 318.3,88.0 321.2,87.7 324.1,87.4 327.0,87.1 329.9,86.7 332.8,86.4 335.7,86.1 338.6,85.8 341.5,85.5 344.4,85.2 347.3,84.8 350.2,84.5 353.1,84.2 356.0,83.9 358.9,83.5 361.8,83.2 364.7,82.9 367.6,82.5 370.5,82.2 373.4,81.9 376.2,81.6 379.1,81.2" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="31.6,171.1 34.5,171.1 37.4,171.1 40.3,171.1 43.2,171.1 46.1,171.1 49.0,171.1 51.9,171.2 54.8,171.2 57.7,171.3 60.5,171.3 63.4,171.4 66.3,171.4 69.2,171.5 72.1,171.5 75.0,171.6 77.9,171.7 80.8,171.8 83.7,171.9 86.6,171.9 89.5,172.0 92.4,172.1 95.3,172.2 98.2,172.3 101.1,172.5 104.0,172.6 106.9,172.7 109.8,172.8 112.7,173.0 115.6,173.1 118.5,173.2 121.4,173.4 124.3,173.5 127.2,173.7 130.1,173.8 133.0,174.0 135.9,174.1 138.8,174.3 141.6,174.5 144.5,174.7 147.4,174.8 150.3,175.0 153.2,175.2 156.1,175.4 159.0,175.6 161.9,175.8 164.8,176.0 167.7,176.2 170.6,176.4 173.5,176.6 176.4,176.8 179.3,177.0 182.2,177.2 185.1,177.4 188.0,177.7 190.9,177.9 193.8,178.1 196.7,178.4 199.6,178.6 202.5,178.8 205.4,179.1 208.3,179.3 211.2,179.5 214.1,179.8 217.0,180.0 219.8,180.3 222.7,180.6 225.6,180.8 228.5,181.1 231.4,181.3 234.3,181.6 237.2,181.9 240.1,182.1 243.0,182.4 245.9,182.7 248.8,182.9 251.7,183.2 254.6,183.5 257.5,183.8 260.4,184.0 263.3,184.3 266.2,184.6 269.1,184.9 272.0,185.2 274.9,185.5 277.8,185.8 280.7,186.1 283.6,186.4 286.5,186.6 289.4,186.9 292.3,187.2 295.2,187.5 298.0,187.8 300.9,188.1 303.8,188.5 306.7,188.8 309.6,189.1 312.5,189.4 315.4,189.7 318.3,190.0 321.2,190.3 324.1,190.6 327.0,190.9 329.9,191.3 332.8,191.6 335.7,191.9 338.6,192.2 341.5,192.5 344.4,192.8 347.3,193.2 350.2,193.5 353.1,193.8 356.0,194.1 358.9,194.5 361.8,194.8 364.7,195.1 367.6,195.5 370.5,195.8 373.4,196.1 376.2,196.4 379.1,196.8" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="31.6,139.0 400.0,139.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-8-currentColor)"/>
<polyline points="31.6,264.0 31.6,14.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-8-currentColor)"/>
<text x="43.6" y="26.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="408.0" y="145.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">t</tspan></text>
<text x="387.1" y="24.1" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">narrow</text>
<text x="387.1" y="83.2" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">wide</text>
<text x="37.6" y="290.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">t</tspan><tspan> = 0</tspan></text>
</svg>
<figcaption><b>그림 6.</b> 처음 폭이 다른 두 free wave packet에서 ±√⟨(Δ<i>x</i>)<sup>2</sup>⟩<sub><i>t</i></sub>의 범위. 처음 폭의 비는 1 : 2.5이다. 좁게 시작한 쪽(주황)이 운동량은 더 넓게 퍼져 있으므로 빠르게 퍼져서 넓게 시작한 쪽(파랑)을 앞지른다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $t=0$이면 처음 값이고, 시간이 지나면 커지기만 한다. $\hbar\to0$이면 퍼지지 않는다.
- <span class="nb">2-2편</span>의 (2.104): 양변에 $\langle(\Delta x)^2\rangle_{t=0}$을 곱하면 $\langle(\Delta x)^2\rangle_t\langle(\Delta x)^2\rangle_{t=0}=\langle(\Delta x)^2\rangle_{t=0}^2+\hbar^2t^2/4m^2$이다. 부등식의 하한보다 첫째 항만큼 크다.
- 오랜 시간 뒤: 둘째 항만 남아 폭은 $\sqrt{\langle p^2\rangle}\,t/m$이 된다. 속도의 폭에 시간을 곱한 값이므로, 빠른 성분과 느린 성분이 벌어지는 거리이다.

**얼마나 빨리 퍼지나**

분산이 처음의 두 배가 되는 시각은 $t=2m\langle(\Delta x)^2\rangle_{t=0}/\hbar$이다. 전자의 처음 폭이 1 Å이면 약 $1.7\times10^{-16}$ s이다. 폭을 10배로 하면 이 시간은 100배가 된다. 좁은 wave packet일수록 빨리 퍼지는 까닭은 $\langle p^2\rangle$이 크기 때문이다(그림 6). 한편 처음 state가 minimum uncertainty relation을 만족하지 않으면 가운데 항이 음수일 수도 있고, 이때는 잠시 좁아졌다가 퍼진다. 이 경우는 <span class="nb">2-2편</span>의 「항상 퍼지기만 할까」에서 다룬다.

</details>

---

### Problem 2.9

> **출처** — Sakurai Problem 2.9 (p.139) / 연습문제_chapter1.pdf p.5
{: .note-src}

> For a wave function $\langle x'\vert\alpha\rangle=A(x'-a)^2(x'+a)^2e^{ikx'}$ for $-a\le x'\le a$ and zero otherwise, carry out the following.
>
> a. Find the constant $A$.
>
> b. Find the expectation values $\langle x\rangle$, $\langle p\rangle$, $\langle x^2\rangle$, and $\langle p^2\rangle$.
>
> c. Find the expectation values $\langle(\Delta x)^2\rangle$ and $\langle(\Delta p)^2\rangle$, and compare their product to that for a Gaussian wave packet.
{: .note-stmt}

Wave function(파동함수)이 $-a\le x'\le a$에서는 $\langle x'\vert\alpha\rangle=A(x'-a)^2(x'+a)^2e^{ikx'}$이고 그 밖에서는 0이다. 다음을 구하라.

a. 상수 $A$를 구하라.

b. Expectation value $\langle x\rangle$, $\langle p\rangle$, $\langle x^2\rangle$, $\langle p^2\rangle$을 구하라.

c. Expectation value $\langle(\Delta x)^2\rangle$과 $\langle(\Delta p)^2\rangle$을 구하고, 둘의 곱을 Gaussian(가우스 함수) wave packet의 값과 비교하라.

**먼저 읽을 편.** [<span class="nb">1-8편</span>](/g/lphr6svo0euh/ch1-8/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$(x'-a)^2(x'+a)^2=(a^2-x'^2)^2$이다. Wave function을 $\psi(x')=f(x')\,e^{ikx'}$, $f(x')=A(a^2-x'^2)^2$으로 쓰면 $f$는 실수인 짝함수이고 양 끝에서 값과 기울기가 모두 0이다. 아래의 적분에서는 프라임을 떼고 $x$로 쓴다.

**(a) Normalization**

$\lvert e^{ikx}\rvert=1$이므로 $A^2\int_{-a}^a(a^2-x^2)^4\,dx=1$이면 된다. 괄호를 전개하여 항마다 적분한다.

$$\begin{aligned}\int_{-a}^a(a^2-x^2)^4dx&=2a^9\left(1-\frac43+\frac65-\frac47+\frac19\right)\\&=\frac{256}{315}\,a^9\end{aligned}$$

$A$를 양의 실수로 잡으면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{A=\sqrt{\frac{315}{256\,a^9}}=\frac3{16}\sqrt{\frac{35}{a^9}}}$$

**(b) 네 expectation value**

$\lvert\psi\rvert^2=f^2$은 짝함수이므로 $\langle x\rangle=0$이다. $\langle x^2\rangle$도 (a)와 같은 방법으로 구한다.

$$\begin{aligned}\langle x^2\rangle&=A^2\int_{-a}^ax^2(a^2-x^2)^4dx=A^2\cdot2a^{11}\left(\frac13-\frac45+\frac67-\frac49+\frac1{11}\right)\\&=\frac{315}{256\,a^9}\cdot\frac{256}{3465}\,a^{11}=\frac{a^2}{11}\end{aligned}$$

운동량은 $\psi$를 미분하여 구한다. $\psi^{\prime}=(f^{\prime}+ikf)\,e^{ikx}$이고, $f$가 양 끝에서 0이므로 $\int ff^{\prime}dx=\frac12\big[f^2\big]_{-a}^a=0$이다.

$$\langle p\rangle=-i\hbar\int_{-a}^a\psi^*\psi^{\prime}\,dx=-i\hbar\int_{-a}^a\left(ff^{\prime}+ikf^2\right)dx=\hbar k$$

$\langle p^2\rangle$은 $p\lvert\alpha\rangle$의 norm(노름)을 제곱한 것이므로 일계도함수만 있으면 된다.

$$\langle p^2\rangle=\hbar^2\int_{-a}^a|\psi^{\prime}|^2dx=\hbar^2\int_{-a}^a\left(f^{\prime2}+k^2f^2\right)dx=\hbar^2\int_{-a}^af^{\prime2}dx+\hbar^2k^2$$

$f^{\prime}=-4Ax(a^2-x^2)$을 넣어 남은 적분을 계산하자.

$$\int_{-a}^af^{\prime2}dx=16A^2\int_{-a}^ax^2(a^2-x^2)^2dx=16\cdot\frac{315}{256\,a^9}\cdot\frac{16}{105}\,a^7=\frac3{a^2}$$

네 값을 모으면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{\langle x\rangle=0,\qquad\langle p\rangle=\hbar k,\qquad\langle x^2\rangle=\frac{a^2}{11},\qquad\langle p^2\rangle=\hbar^2k^2+\frac{3\hbar^2}{a^2}}$$

**(c) Uncertainty product**

$\langle p^2\rangle$에서 $\langle p\rangle^2=\hbar^2k^2$을 빼면 $k$가 사라진다.

$$\langle(\Delta x)^2\rangle=\frac{a^2}{11},\qquad\langle(\Delta p)^2\rangle=\frac{3\hbar^2}{a^2}$$

$$\bbox[6px, border: 2px solid currentColor]{\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle=\frac3{11}\hbar^2\approx0.273\,\hbar^2}$$

Gaussian wave packet의 값은 (1.273)에서 $\hbar^2/4=0.25\,\hbar^2$이다. 주어진 state의 곱은 그 $\frac{12}{11}$배로, 약 9% 크다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 272" width="100%" role="img" aria-label="그림 7. 주어진 state의 확률 밀도(파랑)와 ⟨(Δx)2⟩이 같은 Gaussian(주황 점선). 모양이 비슷해서 uncertainty product도 Gaussian의 12/11배로 조금 클 뿐이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-9-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<text x="155.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">probability density</text>
<polygon points="42.2,240.0 43.6,240.0 45.0,240.0 46.4,240.0 47.8,240.0 49.2,240.0 50.7,239.9 52.1,239.9 53.5,239.8 54.9,239.7 56.3,239.5 57.7,239.3 59.1,239.0 60.5,238.7 61.9,238.2 63.3,237.7 64.8,237.1 66.2,236.5 67.6,235.7 69.0,234.8 70.4,233.8 71.8,232.7 73.2,231.4 74.6,230.0 76.0,228.5 77.5,226.9 78.9,225.1 80.3,223.2 81.7,221.1 83.1,218.9 84.5,216.6 85.9,214.1 87.3,211.5 88.7,208.8 90.1,205.9 91.6,202.9 93.0,199.8 94.4,196.6 95.8,193.3 97.2,189.8 98.6,186.3 100.0,182.7 101.4,179.0 102.8,175.2 104.2,171.3 105.7,167.4 107.1,163.5 108.5,159.5 109.9,155.5 111.3,151.5 112.7,147.4 114.1,143.4 115.5,139.4 116.9,135.4 118.3,131.4 119.8,127.5 121.2,123.6 122.6,119.8 124.0,116.1 125.4,112.4 126.8,108.9 128.2,105.5 129.6,102.1 131.0,98.9 132.4,95.8 133.8,92.9 135.3,90.1 136.7,87.5 138.1,85.0 139.5,82.8 140.9,80.6 142.3,78.7 143.7,77.0 145.1,75.4 146.5,74.1 147.9,72.9 149.4,72.0 150.8,71.2 152.2,70.7 153.6,70.4 155.0,70.3 156.4,70.4 157.8,70.7 159.2,71.2 160.6,72.0 162.1,72.9 163.5,74.1 164.9,75.4 166.3,77.0 167.7,78.7 169.1,80.6 170.5,82.8 171.9,85.0 173.3,87.5 174.7,90.1 176.1,92.9 177.6,95.8 179.0,98.9 180.4,102.1 181.8,105.5 183.2,108.9 184.6,112.4 186.0,116.1 187.4,119.8 188.8,123.6 190.2,127.5 191.7,131.4 193.1,135.4 194.5,139.4 195.9,143.4 197.3,147.4 198.7,151.5 200.1,155.5 201.5,159.5 202.9,163.5 204.4,167.4 205.8,171.3 207.2,175.2 208.6,179.0 210.0,182.7 211.4,186.3 212.8,189.8 214.2,193.3 215.6,196.6 217.0,199.8 218.4,202.9 219.9,205.9 221.3,208.8 222.7,211.5 224.1,214.1 225.5,216.6 226.9,218.9 228.3,221.1 229.7,223.2 231.1,225.1 232.6,226.9 234.0,228.5 235.4,230.0 236.8,231.4 238.2,232.7 239.6,233.8 241.0,234.8 242.4,235.7 243.8,236.5 245.2,237.1 246.6,237.7 248.1,238.2 249.5,238.7 250.9,239.0 252.3,239.3 253.7,239.5 255.1,239.7 256.5,239.8 257.9,239.9 259.3,239.9 260.8,240.0 262.2,240.0 263.6,240.0 265.0,240.0 266.4,240.0 267.8,240.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.20"/>
<polyline points="17.4,239.9 19.1,239.9 20.8,239.9 22.5,239.9 24.3,239.9 26.0,239.9 27.7,239.8 29.4,239.8 31.1,239.8 32.9,239.7 34.6,239.7 36.3,239.6 38.0,239.5 39.7,239.4 41.5,239.3 43.2,239.2 44.9,239.0 46.6,238.9 48.3,238.7 50.1,238.4 51.8,238.2 53.5,237.9 55.2,237.5 56.9,237.1 58.7,236.7 60.4,236.2 62.1,235.6 63.8,235.0 65.5,234.3 67.3,233.4 69.0,232.5 70.7,231.5 72.4,230.4 74.2,229.2 75.9,227.8 77.6,226.3 79.3,224.7 81.0,222.9 82.8,220.9 84.5,218.7 86.2,216.4 87.9,213.9 89.6,211.2 91.4,208.3 93.1,205.2 94.8,201.9 96.5,198.4 98.2,194.7 100.0,190.7 101.7,186.6 103.4,182.3 105.1,177.8 106.8,173.0 108.6,168.2 110.3,163.1 112.0,157.9 113.7,152.6 115.4,147.2 117.2,141.7 118.9,136.2 120.6,130.6 122.3,125.0 124.0,119.4 125.8,113.9 127.5,108.5 129.2,103.1 130.9,98.0 132.6,93.0 134.4,88.2 136.1,83.7 137.8,79.4 139.5,75.5 141.2,71.8 143.0,68.6 144.7,65.7 146.4,63.2 148.1,61.2 149.8,59.6 151.6,58.4 153.3,57.7 155.0,57.5 156.7,57.7 158.4,58.4 160.2,59.6 161.9,61.2 163.6,63.2 165.3,65.7 167.0,68.6 168.8,71.8 170.5,75.5 172.2,79.4 173.9,83.7 175.6,88.2 177.4,93.0 179.1,98.0 180.8,103.1 182.5,108.5 184.2,113.9 186.0,119.4 187.7,125.0 189.4,130.6 191.1,136.2 192.8,141.7 194.6,147.2 196.3,152.6 198.0,157.9 199.7,163.1 201.4,168.2 203.2,173.0 204.9,177.8 206.6,182.3 208.3,186.6 210.0,190.7 211.8,194.7 213.5,198.4 215.2,201.9 216.9,205.2 218.6,208.3 220.4,211.2 222.1,213.9 223.8,216.4 225.5,218.7 227.2,220.9 229.0,222.9 230.7,224.7 232.4,226.3 234.1,227.8 235.8,229.2 237.6,230.4 239.3,231.5 241.0,232.5 242.7,233.4 244.5,234.3 246.2,235.0 247.9,235.6 249.6,236.2 251.3,236.7 253.1,237.1 254.8,237.5 256.5,237.9 258.2,238.2 259.9,238.4 261.7,238.7 263.4,238.9 265.1,239.0 266.8,239.2 268.5,239.3 270.3,239.4 272.0,239.5 273.7,239.6 275.4,239.7 277.1,239.7 278.9,239.8 280.6,239.8 282.3,239.8 284.0,239.9 285.7,239.9 287.5,239.9 289.2,239.9 290.9,239.9 292.6,239.9" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="6 4"/>
<polyline points="42.2,240.0 43.6,240.0 45.0,240.0 46.4,240.0 47.8,240.0 49.2,240.0 50.7,239.9 52.1,239.9 53.5,239.8 54.9,239.7 56.3,239.5 57.7,239.3 59.1,239.0 60.5,238.7 61.9,238.2 63.3,237.7 64.8,237.1 66.2,236.5 67.6,235.7 69.0,234.8 70.4,233.8 71.8,232.7 73.2,231.4 74.6,230.0 76.0,228.5 77.5,226.9 78.9,225.1 80.3,223.2 81.7,221.1 83.1,218.9 84.5,216.6 85.9,214.1 87.3,211.5 88.7,208.8 90.1,205.9 91.6,202.9 93.0,199.8 94.4,196.6 95.8,193.3 97.2,189.8 98.6,186.3 100.0,182.7 101.4,179.0 102.8,175.2 104.2,171.3 105.7,167.4 107.1,163.5 108.5,159.5 109.9,155.5 111.3,151.5 112.7,147.4 114.1,143.4 115.5,139.4 116.9,135.4 118.3,131.4 119.8,127.5 121.2,123.6 122.6,119.8 124.0,116.1 125.4,112.4 126.8,108.9 128.2,105.5 129.6,102.1 131.0,98.9 132.4,95.8 133.8,92.9 135.3,90.1 136.7,87.5 138.1,85.0 139.5,82.8 140.9,80.6 142.3,78.7 143.7,77.0 145.1,75.4 146.5,74.1 147.9,72.9 149.4,72.0 150.8,71.2 152.2,70.7 153.6,70.4 155.0,70.3 156.4,70.4 157.8,70.7 159.2,71.2 160.6,72.0 162.1,72.9 163.5,74.1 164.9,75.4 166.3,77.0 167.7,78.7 169.1,80.6 170.5,82.8 171.9,85.0 173.3,87.5 174.7,90.1 176.1,92.9 177.6,95.8 179.0,98.9 180.4,102.1 181.8,105.5 183.2,108.9 184.6,112.4 186.0,116.1 187.4,119.8 188.8,123.6 190.2,127.5 191.7,131.4 193.1,135.4 194.5,139.4 195.9,143.4 197.3,147.4 198.7,151.5 200.1,155.5 201.5,159.5 202.9,163.5 204.4,167.4 205.8,171.3 207.2,175.2 208.6,179.0 210.0,182.7 211.4,186.3 212.8,189.8 214.2,193.3 215.6,196.6 217.0,199.8 218.4,202.9 219.9,205.9 221.3,208.8 222.7,211.5 224.1,214.1 225.5,216.6 226.9,218.9 228.3,221.1 229.7,223.2 231.1,225.1 232.6,226.9 234.0,228.5 235.4,230.0 236.8,231.4 238.2,232.7 239.6,233.8 241.0,234.8 242.4,235.7 243.8,236.5 245.2,237.1 246.6,237.7 248.1,238.2 249.5,238.7 250.9,239.0 252.3,239.3 253.7,239.5 255.1,239.7 256.5,239.8 257.9,239.9 259.3,239.9 260.8,240.0 262.2,240.0 263.6,240.0 265.0,240.0 266.4,240.0 267.8,240.0" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="14.0,240.0 296.0,240.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-9-currentColor)"/>
<polyline points="42.2,242.1 42.2,235.9" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="42.2" y="262.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">a</tspan></text>
<polyline points="155.0,242.1 155.0,235.9" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="155.0" y="262.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<polyline points="267.8,242.1 267.8,235.9" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="267.8" y="262.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="296.0" y="230.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x′</tspan></text>
<text x="193.4" y="93.8" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">Gaussian</text>
<text x="103.1" y="121.4" fill="#3987e5" font-size="16" font-weight="700" text-anchor="end" opacity="1.00">given</text>
<text x="400.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>product / ħ</tspan><tspan dy="-6.7" font-size="11.5">2</tspan></text>
<polygon points="356.0,240.0 356.0,77.2 392.0,77.2 392.0,240.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.45"/>
<text x="374.0" y="69.2" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">3/11</text>
<polygon points="416.0,240.0 416.0,90.7 452.0,90.7 452.0,240.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.45"/>
<text x="434.0" y="82.7" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">1/4</text>
<polyline points="338.0,240.0 470.0,240.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="374.0" y="262.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">given</text>
<text x="440.0" y="262.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">Gaussian</text>
</svg>
<figcaption><b>그림 7.</b> 주어진 state의 확률 밀도(파랑)와 ⟨(Δ<i>x</i>)<sup>2</sup>⟩이 같은 Gaussian(주황 점선). 모양이 비슷해서 uncertainty product도 Gaussian의 12/11배로 조금 클 뿐이다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Uncertainty relation: $\frac3{11}\gt\frac14$이므로 하한을 지킨다. 등호는 Gaussian일 때만 성립하고, 주어진 wave function은 유한한 구간에만 있으므로 Gaussian이 아니다.
- $e^{ikx'}$의 역할: 이 인수는 운동량 전체를 $\hbar k$만큼 옮긴다. 그래서 $\langle p\rangle$와 $\langle p^2\rangle$에만 들어가고 두 분산에는 나타나지 않는다.
- 단위와 크기: $a$를 크게 하면 위치는 넓어지고 운동량은 좁아지지만 곱은 변하지 않는다. 곱을 결정하는 것은 크기가 아니라 모양이다.

</details>

---

### Problem 2.10

> **출처** — Sakurai Problem 2.10 (p.139–140) / 연습문제_chapter1.pdf p.5
{: .note-src}

> Let $\lvert a'\rangle$ and $\lvert a^{\prime\prime}\rangle$ be eigenstates of a Hermitian operator $A$ with eigenvalues $a'$ and $a^{\prime\prime}$, respectively $(a'\ne a^{\prime\prime})$. The Hamiltonian operator is given by
>
> $$H=|a'\rangle\delta\langle a^{\prime\prime}|+|a^{\prime\prime}\rangle\delta\langle a'|,$$
>
> where $\delta$ is just a real number.
>
> a. Clearly, $\lvert a'\rangle$ and $\lvert a^{\prime\prime}\rangle$ are not eigenstates of the Hamiltonian. Write down the eigenstates of the Hamiltonian. What are their energy eigenvalues?
>
> b. Suppose the system is known to be in state $\lvert a'\rangle$ at $t=0$. Write down the state vector in the Schrödinger picture for $t\gt0$.
>
> c. What is the probability for finding the system in $\lvert a^{\prime\prime}\rangle$ for $t\gt0$ if the system is known to be in state $\lvert a'\rangle$ at $t=0$?
>
> d. Can you think of a physical situation corresponding to this problem?
{: .note-stmt}

$\lvert a'\rangle$과 $\lvert a^{\prime\prime}\rangle$은 Hermitian operator $A$의 eigenstate이고 eigenvalue는 각각 $a'$과 $a^{\prime\prime}$이다 $(a'\ne a^{\prime\prime})$. Hamiltonian operator는 다음과 같다.

$$H=|a'\rangle\delta\langle a^{\prime\prime}|+|a^{\prime\prime}\rangle\delta\langle a'|$$

여기서 $\delta$는 실수이다.

a. $\lvert a'\rangle$과 $\lvert a^{\prime\prime}\rangle$은 분명히 Hamiltonian의 eigenstate가 아니다. Hamiltonian의 eigenstate를 써라. 에너지 eigenvalue는 얼마인가?

b. $t=0$에서 계가 $\lvert a'\rangle$에 있다고 하자. $t\gt0$에서의 state vector를 Schrödinger picture로 써라.

c. $t=0$에서 계가 $\lvert a'\rangle$에 있다면, $t\gt0$에서 계가 $\lvert a^{\prime\prime}\rangle$에서 발견될 확률은 얼마인가?

d. 이 문제에 해당하는 물리적 상황을 생각할 수 있는가?

**먼저 읽을 편.** [<span class="nb">1-6편</span>](/g/lphr6svo0euh/ch1-6/), [<span class="nb">2-1편</span>](/g/lphr6svo0euh/ch2-1/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$\lvert a'\rangle$과 $\lvert a^{\prime\prime}\rangle$은 eigenvalue가 다르므로 서로 직교한다. 둘을 normalize된 base ket으로 하는 two-state system으로 생각하자. $H$를 작용하면 두 ket이 서로 바뀐다.

$$H|a'\rangle=\delta\,|a^{\prime\prime}\rangle,\qquad H|a^{\prime\prime}\rangle=\delta\,|a'\rangle$$

**(a) Energy eigenstate**

두 식을 더하거나 빼면 바로 eigenstate를 얻는다.

$$H\left(|a'\rangle\pm|a^{\prime\prime}\rangle\right)=\delta\left(|a^{\prime\prime}\rangle\pm|a'\rangle\right)=\pm\delta\left(|a'\rangle\pm|a^{\prime\prime}\rangle\right)$$

Normalize하면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{|E_\pm\rangle=\frac1{\sqrt2}\left(|a'\rangle\pm|a^{\prime\prime}\rangle\right),\qquad E_\pm=\pm\delta}$$

**(b) State vector**

처음 state를 energy eigenstate로 전개하고 각 항에 phase를 곱한다.

$$|a'\rangle=\frac1{\sqrt2}\left(|E_+\rangle+|E_-\rangle\right)\quad\to\quad|\alpha;t\rangle=\frac1{\sqrt2}\left(e^{-i\delta t/\hbar}|E_+\rangle+e^{i\delta t/\hbar}|E_-\rangle\right)$$

(a)를 넣어 $\lvert a'\rangle$과 $\lvert a^{\prime\prime}\rangle$의 계수를 모은다.

$$\bbox[6px, border: 2px solid currentColor]{|\alpha;t\rangle=\cos\left(\frac{\delta t}\hbar\right)|a'\rangle-i\sin\left(\frac{\delta t}\hbar\right)|a^{\prime\prime}\rangle}$$

**(c) 확률**

$\lvert a^{\prime\prime}\rangle$의 계수의 크기를 제곱한다.

$$\bbox[6px, border: 2px solid currentColor]{|\langle a^{\prime\prime}|\alpha;t\rangle|^2=\sin^2\left(\frac{\delta t}\hbar\right)}$$

확률은 $0$에서 $1$까지 진동한다. $t=\pi\hbar/2\lvert\delta\rvert$이면 계는 완전히 $\lvert a^{\prime\prime}\rangle$으로 옮겨가고, 다시 그만큼 지나면 $\lvert a'\rangle$으로 돌아온다(그림 8).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 8. δ &gt; 0일 때의 에너지(왼쪽)와, |a′⟩에서 출발한 계가 |a′⟩과 |a″⟩에서 발견될 확률(오른쪽). δ가 0이면 두 state의 에너지가 같고, δ가 둘을 이으면 준위가 ±δ로 갈라진다. 확률은 두 state 사이를 완전히 오간다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-10-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<text x="106.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">energy</text>
<polyline points="14.0,121.3 72.0,121.3" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="14.0,126.7 72.0,126.7" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="43.0" y="110.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|<tspan font-style="italic">a′</tspan>⟩, |<tspan font-style="italic">a″</tspan>⟩</text>
<polyline points="72.0,124.0 118.0,64.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<polyline points="118.0,64.0 178.0,64.0" stroke="#d95926" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="148.0" y="54.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>+</tspan><tspan font-style="italic">δ</tspan></text>
<polyline points="72.0,124.0 118.0,184.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<polyline points="118.0,184.0 178.0,184.0" stroke="#3987e5" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="148.0" y="206.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">δ</tspan></text>
<polyline points="252.0,214.0 452.0,214.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-10-currentColor)"/>
<polyline points="252.0,214.0 252.0,44.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-10-currentColor)"/>
<text x="352.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">probability</text>
<polyline points="252.0,62.2 253.5,62.3 255.1,62.6 256.6,63.1 258.2,63.9 259.7,64.8 261.3,65.9 262.8,67.3 264.3,68.8 265.9,70.5 267.4,72.4 269.0,74.5 270.5,76.7 272.1,79.1 273.6,81.7 275.1,84.4 276.7,87.3 278.2,90.3 279.8,93.5 281.3,96.8 282.9,100.2 284.4,103.7 286.0,107.2 287.5,110.9 289.0,114.7 290.6,118.5 292.1,122.3 293.7,126.2 295.2,130.2 296.8,134.1 298.3,138.1 299.8,142.1 301.4,146.0 302.9,150.0 304.5,153.9 306.0,157.7 307.6,161.6 309.1,165.3 310.6,169.0 312.2,172.6 313.7,176.1 315.3,179.4 316.8,182.7 318.4,185.9 319.9,188.9 321.4,191.8 323.0,194.5 324.5,197.1 326.1,199.5 327.6,201.8 329.2,203.8 330.7,205.7 332.2,207.4 333.8,209.0 335.3,210.3 336.9,211.4 338.4,212.3 340.0,213.1 341.5,213.6 343.0,213.9 344.6,214.0 346.1,213.9 347.7,213.6 349.2,213.1 350.8,212.3 352.3,211.4 353.9,210.3 355.4,209.0 356.9,207.4 358.5,205.7 360.0,203.8 361.6,201.8 363.1,199.5 364.7,197.1 366.2,194.5 367.7,191.8 369.3,188.9 370.8,185.9 372.4,182.7 373.9,179.4 375.5,176.1 377.0,172.6 378.5,169.0 380.1,165.3 381.6,161.6 383.2,157.7 384.7,153.9 386.3,150.0 387.8,146.0 389.3,142.1 390.9,138.1 392.4,134.1 394.0,130.2 395.5,126.2 397.1,122.3 398.6,118.5 400.1,114.7 401.7,110.9 403.2,107.2 404.8,103.7 406.3,100.2 407.9,96.8 409.4,93.5 411.0,90.3 412.5,87.3 414.0,84.4 415.6,81.7 417.1,79.1 418.7,76.7 420.2,74.5 421.8,72.4 423.3,70.5 424.8,68.8 426.4,67.3 427.9,65.9 429.5,64.8 431.0,63.9 432.6,63.1 434.1,62.6 435.6,62.3 437.2,62.2" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="252.0,214.0 253.5,213.9 255.1,213.6 256.6,213.1 258.2,212.3 259.7,211.4 261.3,210.3 262.8,209.0 264.3,207.4 265.9,205.7 267.4,203.8 269.0,201.8 270.5,199.5 272.1,197.1 273.6,194.5 275.1,191.8 276.7,188.9 278.2,185.9 279.8,182.7 281.3,179.4 282.9,176.1 284.4,172.6 286.0,169.0 287.5,165.3 289.0,161.6 290.6,157.7 292.1,153.9 293.7,150.0 295.2,146.0 296.8,142.1 298.3,138.1 299.8,134.1 301.4,130.2 302.9,126.2 304.5,122.3 306.0,118.5 307.6,114.7 309.1,110.9 310.6,107.2 312.2,103.7 313.7,100.2 315.3,96.8 316.8,93.5 318.4,90.3 319.9,87.3 321.4,84.4 323.0,81.7 324.5,79.1 326.1,76.7 327.6,74.5 329.2,72.4 330.7,70.5 332.2,68.8 333.8,67.3 335.3,65.9 336.9,64.8 338.4,63.9 340.0,63.1 341.5,62.6 343.0,62.3 344.6,62.2 346.1,62.3 347.7,62.6 349.2,63.1 350.8,63.9 352.3,64.8 353.9,65.9 355.4,67.3 356.9,68.8 358.5,70.5 360.0,72.4 361.6,74.5 363.1,76.7 364.7,79.1 366.2,81.7 367.7,84.4 369.3,87.3 370.8,90.3 372.4,93.5 373.9,96.8 375.5,100.2 377.0,103.7 378.5,107.2 380.1,110.9 381.6,114.7 383.2,118.5 384.7,122.3 386.3,126.2 387.8,130.2 389.3,134.1 390.9,138.1 392.4,142.1 394.0,146.0 395.5,150.0 397.1,153.9 398.6,157.7 400.1,161.6 401.7,165.3 403.2,169.0 404.8,172.6 406.3,176.1 407.9,179.4 409.4,182.7 411.0,185.9 412.5,188.9 414.0,191.8 415.6,194.5 417.1,197.1 418.7,199.5 420.2,201.8 421.8,203.8 423.3,205.7 424.8,207.4 426.4,209.0 427.9,210.3 429.5,211.4 431.0,212.3 432.6,213.1 434.1,213.6 435.6,213.9 437.2,214.0" stroke="#199e70" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="344.6" y="53.2" fill="#199e70" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">a″</tspan><tspan>⟩</tspan></text>
<text x="273.2" y="66.8" fill="currentColor" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">a′</tspan><tspan>⟩</tspan></text>
<text x="244.0" y="219.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">0</text>
<text x="244.0" y="67.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1</text>
<polyline points="344.6,217.0 344.6,211.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="344.6" y="236.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π/2</text>
<polyline points="437.2,217.0 437.2,211.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="437.2" y="236.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π</text>
<text x="344.6" y="258.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">δt</tspan><tspan>/ħ</tspan></text>
</svg>
<figcaption><b>그림 8.</b> <i>δ</i> &gt; 0일 때의 에너지(왼쪽)와, |<i>a</i>′⟩에서 출발한 계가 |<i>a</i>′⟩과 |<i>a</i>″⟩에서 발견될 확률(오른쪽). <i>δ</i>가 0이면 두 state의 에너지가 같고, <i>δ</i>가 둘을 이으면 준위가 ±<i>δ</i>로 갈라진다. 확률은 두 state 사이를 완전히 오간다. (직접 그림)</figcaption>
</figure></div>

**(d) 물리적 상황**

- **자기장 속의 spin 1/2.** $\lvert a'\rangle=\lvert+\rangle$, $\lvert a^{\prime\prime}\rangle=\lvert-\rangle$, $A=S_z$로 놓으면 $H=\delta\sigma_x=(2\delta/\hbar)S_x$이다. 즉 $x$ 방향의 자기장 속에 있는 spin이고 $\delta=\hbar\omega/2$이다. $z$ 방향을 향하던 spin은 자기장의 둘레를 돌며 $-z$ 방향을 향했다가 되돌아온다. 이때 (c)의 확률은 $\sin^2(\omega t/2)$이고 <span class="nb">2-1편</span>의 (2.60)과 같은 꼴이다.
- **두 우물.** 가운데의 벽이 유한한 두 우물에서 입자가 왼쪽에 있는 state와 오른쪽에 있는 state를 $\lvert a'\rangle$과 $\lvert a^{\prime\prime}\rangle$으로 볼 수 있다. $A$는 어느 쪽에 있는지를 나타내는 operator이고, $\delta$는 벽을 뚫고 지나가는 tunneling(터널링)의 세기를 나타낸다. 벽이 무한히 높으면 $\delta=0$이고 입자는 처음의 우물에 머문다. 교재 4장에서는 NH₃ 분자의 N 원자가 세 H 원자가 이루는 평면의 위와 아래를 오가는 것을 예로 든다(p.262–263).

**확인**

- 확률의 합: $\cos^2(\delta t/\hbar)+\sin^2(\delta t/\hbar)=1$이다. $t=0$이면 $\lvert a'\rangle$에 있다.
- 에너지: $\langle H\rangle$는 $t=0$에서 $\langle a'\vert H\vert a'\rangle=0$이고, 시간이 지나도 $\lvert E_\pm\rangle$이 나올 확률이 $\frac12$씩이므로 계속 0이다. 계가 두 state를 오가도 에너지는 보존된다.
- 진동수: 확률의 각진동수는 $2\lvert\delta\rvert/\hbar=\lvert E_+-E_-\rvert/\hbar$로, Bohr frequency(보어 진동수) (2.48)과 같다.

</details>

---

### Problem 2.14

> **출처** — Sakurai Problem 2.14 (p.141) / 연습문제_chapter2.pdf p.1
{: .note-src}

> Consider a particle subject to a one-dimensional simple harmonic oscillator potential. Suppose at $t=0$ the state vector is given by
>
> $$\exp\left(\frac{-ipa}\hbar\right)|0\rangle,$$
>
> where $p$ is the momentum operator, $a$ is some number with dimension of length, and the state $\lvert0\rangle$ is the one for which $\langle x\rangle=0=\langle p\rangle$. Using the Heisenberg picture, evaluate the expectation value $\langle x\rangle$ for $t\ge0$.
{: .note-stmt}

1차원 simple harmonic oscillator 퍼텐셜 속에 입자가 있다. $t=0$에서 state vector가 다음과 같다고 하자.

$$\exp\left(\frac{-ipa}\hbar\right)|0\rangle$$

여기서 $p$는 운동량 operator, $a$는 길이의 차원을 가진 수이고, $\lvert0\rangle$은 $\langle x\rangle=0=\langle p\rangle$인 state이다. Heisenberg picture를 이용하여 $t\ge0$에서 expectation value $\langle x\rangle$를 구하라.

**먼저 읽을 편.** [<span class="nb">2-4편</span>](/g/lphr6svo0euh/qm-02/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

Heisenberg picture에서는 state ket이 변하지 않고 operator $x(t)$만 변한다. 그러므로 $x(t)$의 식 (2.166a)를 $t=0$의 state ket 사이에 넣으면 된다.

**1단계. $t=0$의 expectation value로 바꾸기**

주어진 state를 $\lvert\alpha\rangle=e^{-ipa/\hbar}\lvert0\rangle$이라고 하자. $a$는 길이의 차원을 가진 수이고 annihilation operator(소멸 연산자)와 관계가 없다. 헷갈리지 않도록 이 문제와 다음 문제의 풀이에서는 annihilation operator를 쓰지 않는다. (2.166a)의 expectation value는 다음과 같다.

$$\langle x\rangle_t=\langle\alpha|x(0)|\alpha\rangle\cos\omega t+\frac{\langle\alpha|p(0)|\alpha\rangle}{m\omega}\sin\omega t$$

따라서 $t=0$에서 $x$와 $p$의 expectation value만 구하면 된다. 아래에서는 $x(0)$과 $p(0)$을 $x$와 $p$로 쓴다.

**2단계. Translation operator(병진 연산자)가 하는 일**

$\langle\alpha\vert x\vert\alpha\rangle=\langle0\vert\,e^{ipa/\hbar}\,x\,e^{-ipa/\hbar}\,\vert0\rangle$이므로 가운데의 operator를 계산해야 한다. Baker–Hausdorff lemma (2.168)에 $G=p$, $\lambda=a/\hbar$, $A=x$를 넣어보자. $[p,x]=-i\hbar$가 수이므로 그다음 commutator는 모두 0이고, 첫 commutator까지만 남는다.

$$e^{ipa/\hbar}\,x\,e^{-ipa/\hbar}=x+\frac{ia}\hbar[p,x]=x+a$$

한편 $p$는 $e^{\pm ipa/\hbar}$와 commute하므로 변하지 않는다.

$$e^{ipa/\hbar}\,p\,e^{-ipa/\hbar}=p$$

**3단계. 처음 값 넣기**

$\lvert0\rangle$에서는 $\langle x\rangle=\langle p\rangle=0$이므로 다음과 같다.

$$\langle\alpha|x|\alpha\rangle=\langle0|(x+a)|0\rangle=a,\qquad\langle\alpha|p|\alpha\rangle=\langle0|p|0\rangle=0$$

즉 위치는 $a$만큼 옮겨졌고 운동량은 0인 채로 있다. 이를 1단계의 식에 넣으면 답을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{\langle x\rangle=a\cos\omega t\qquad(t\ge0)}$$

용수철을 $a$만큼 당겼다가 가만히 놓은 고전 입자와 같은 운동이다(그림 9).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 9. 포물선 퍼텐셜 안에서 a와 −a 사이를 오가는 wave packet. a = 2.6x0일 때 |ψ(x′, t)|2을 그렸고, 가로선의 높이는 ⟨H⟩이다. 중심은 a cos ωt로 움직이고 모양은 변하지 않는다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-14-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="60.7,25.1 63.7,32.3 66.7,39.4 69.7,46.4 72.7,53.3 75.7,60.0 78.7,66.7 81.6,73.2 84.6,79.6 87.6,85.8 90.6,92.0 93.6,98.0 96.6,103.9 99.6,109.7 102.6,115.3 105.5,120.8 108.5,126.3 111.5,131.6 114.5,136.7 117.5,141.8 120.5,146.7 123.5,151.5 126.5,156.2 129.5,160.7 132.4,165.2 135.4,169.5 138.4,173.7 141.4,177.8 144.4,181.7 147.4,185.6 150.4,189.3 153.4,192.9 156.3,196.3 159.3,199.7 162.3,202.9 165.3,206.0 168.3,209.0 171.3,211.8 174.3,214.6 177.3,217.2 180.2,219.7 183.2,222.0 186.2,224.3 189.2,226.4 192.2,228.4 195.2,230.3 198.2,232.1 201.2,233.7 204.1,235.2 207.1,236.6 210.1,237.9 213.1,239.1 216.1,240.1 219.1,241.0 222.1,241.8 225.1,242.5 228.0,243.0 231.0,243.5 234.0,243.8 237.0,243.9 240.0,244.0 243.0,243.9 246.0,243.8 249.0,243.5 252.0,243.0 254.9,242.5 257.9,241.8 260.9,241.0 263.9,240.1 266.9,239.1 269.9,237.9 272.9,236.6 275.9,235.2 278.8,233.7 281.8,232.1 284.8,230.3 287.8,228.4 290.8,226.4 293.8,224.3 296.8,222.0 299.8,219.7 302.7,217.2 305.7,214.6 308.7,211.8 311.7,209.0 314.7,206.0 317.7,202.9 320.7,199.7 323.7,196.3 326.6,192.9 329.6,189.3 332.6,185.6 335.6,181.7 338.6,177.8 341.6,173.7 344.6,169.5 347.6,165.2 350.5,160.7 353.5,156.2 356.5,151.5 359.5,146.7 362.5,141.8 365.5,136.7 368.5,131.6 371.5,126.3 374.5,120.8 377.4,115.3 380.4,109.7 383.4,103.9 386.4,98.0 389.4,92.0 392.4,85.8 395.4,79.6 398.4,73.2 401.3,66.7 404.3,60.0 407.3,53.3 410.3,46.4 413.3,39.4 416.3,32.3 419.3,25.1" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none"/>
<polyline points="16.0,244.0 464.0,244.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-14-currentColor)"/>
<polyline points="26.2,107.0 453.8,107.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polygon points="117.8,107.0 117.8,106.8 119.9,106.8 121.9,106.7 123.9,106.6 126.0,106.6 128.0,106.5 130.0,106.4 132.1,106.3 134.1,106.2 136.1,106.0 138.2,105.9 140.2,105.7 142.3,105.4 144.3,105.2 146.3,104.9 148.4,104.6 150.4,104.2 152.4,103.8 154.5,103.3 156.5,102.8 158.5,102.2 160.6,101.6 162.6,100.9 164.7,100.1 166.7,99.2 168.7,98.3 170.8,97.3 172.8,96.2 174.8,95.0 176.9,93.7 178.9,92.3 180.9,90.9 183.0,89.4 185.0,87.7 187.1,86.0 189.1,84.3 191.1,82.4 193.2,80.5 195.2,78.5 197.2,76.5 199.3,74.4 201.3,72.3 203.3,70.2 205.4,68.1 207.4,66.0 209.5,63.9 211.5,61.8 213.5,59.8 215.6,57.9 217.6,56.1 219.6,54.3 221.7,52.7 223.7,51.2 225.7,49.9 227.8,48.6 229.8,47.6 231.9,46.8 233.9,46.1 235.9,45.6 238.0,45.3 240.0,45.2 242.0,45.3 244.1,45.6 246.1,46.1 248.1,46.8 250.2,47.6 252.2,48.6 254.3,49.9 256.3,51.2 258.3,52.7 260.4,54.3 262.4,56.1 264.4,57.9 266.5,59.8 268.5,61.8 270.5,63.9 272.6,66.0 274.6,68.1 276.7,70.2 278.7,72.3 280.7,74.4 282.8,76.5 284.8,78.5 286.8,80.5 288.9,82.4 290.9,84.3 292.9,86.0 295.0,87.7 297.0,89.4 299.1,90.9 301.1,92.3 303.1,93.7 305.2,95.0 307.2,96.2 309.2,97.3 311.3,98.3 313.3,99.2 315.3,100.1 317.4,100.9 319.4,101.6 321.5,102.2 323.5,102.8 325.5,103.3 327.6,103.8 329.6,104.2 331.6,104.6 333.7,104.9 335.7,105.2 337.7,105.4 339.8,105.7 341.8,105.9 343.9,106.0 345.9,106.2 347.9,106.3 350.0,106.4 352.0,106.5 354.0,106.6 356.1,106.6 358.1,106.7 360.1,106.8 362.2,106.8 362.2,107.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.10"/>
<polyline points="117.8,106.8 119.9,106.8 121.9,106.7 123.9,106.6 126.0,106.6 128.0,106.5 130.0,106.4 132.1,106.3 134.1,106.2 136.1,106.0 138.2,105.9 140.2,105.7 142.3,105.4 144.3,105.2 146.3,104.9 148.4,104.6 150.4,104.2 152.4,103.8 154.5,103.3 156.5,102.8 158.5,102.2 160.6,101.6 162.6,100.9 164.7,100.1 166.7,99.2 168.7,98.3 170.8,97.3 172.8,96.2 174.8,95.0 176.9,93.7 178.9,92.3 180.9,90.9 183.0,89.4 185.0,87.7 187.1,86.0 189.1,84.3 191.1,82.4 193.2,80.5 195.2,78.5 197.2,76.5 199.3,74.4 201.3,72.3 203.3,70.2 205.4,68.1 207.4,66.0 209.5,63.9 211.5,61.8 213.5,59.8 215.6,57.9 217.6,56.1 219.6,54.3 221.7,52.7 223.7,51.2 225.7,49.9 227.8,48.6 229.8,47.6 231.9,46.8 233.9,46.1 235.9,45.6 238.0,45.3 240.0,45.2 242.0,45.3 244.1,45.6 246.1,46.1 248.1,46.8 250.2,47.6 252.2,48.6 254.3,49.9 256.3,51.2 258.3,52.7 260.4,54.3 262.4,56.1 264.4,57.9 266.5,59.8 268.5,61.8 270.5,63.9 272.6,66.0 274.6,68.1 276.7,70.2 278.7,72.3 280.7,74.4 282.8,76.5 284.8,78.5 286.8,80.5 288.9,82.4 290.9,84.3 292.9,86.0 295.0,87.7 297.0,89.4 299.1,90.9 301.1,92.3 303.1,93.7 305.2,95.0 307.2,96.2 309.2,97.3 311.3,98.3 313.3,99.2 315.3,100.1 317.4,100.9 319.4,101.6 321.5,102.2 323.5,102.8 325.5,103.3 327.6,103.8 329.6,104.2 331.6,104.6 333.7,104.9 335.7,105.2 337.7,105.4 339.8,105.7 341.8,105.9 343.9,106.0 345.9,106.2 347.9,106.3 350.0,106.4 352.0,106.5 354.0,106.6 356.1,106.6 358.1,106.7 360.1,106.8 362.2,106.8" stroke="#199e70" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="5 4"/>
<polyline points="240.0,244.0 240.0,107.0" stroke="#199e70" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="3 4"/>
<polygon points="26.2,107.0 26.2,102.2 27.9,101.7 29.6,101.1 31.3,100.5 33.0,99.8 34.7,99.1 36.4,98.3 38.1,97.4 39.8,96.5 41.5,95.6 43.2,94.6 44.8,93.5 46.5,92.3 48.2,91.1 49.9,89.9 51.6,88.6 53.3,87.2 55.0,85.7 56.7,84.3 58.4,82.7 60.1,81.1 61.8,79.5 63.5,77.8 65.2,76.1 66.9,74.4 68.6,72.7 70.3,70.9 72.0,69.1 73.7,67.4 75.4,65.6 77.1,63.9 78.8,62.2 80.5,60.5 82.2,58.9 83.9,57.3 85.6,55.8 87.3,54.3 89.0,53.0 90.7,51.7 92.4,50.5 94.1,49.4 95.8,48.5 97.5,47.6 99.2,46.9 100.8,46.3 102.5,45.8 104.2,45.5 105.9,45.3 107.6,45.2 109.3,45.3 111.0,45.5 112.7,45.8 114.4,46.3 116.1,46.9 117.8,47.6 119.5,48.5 121.2,49.4 122.9,50.5 124.6,51.7 126.3,53.0 128.0,54.3 129.7,55.8 131.4,57.3 133.1,58.9 134.8,60.5 136.5,62.2 138.2,63.9 139.9,65.6 141.6,67.4 143.3,69.1 145.0,70.9 146.7,72.7 148.4,74.4 150.1,76.1 151.8,77.8 153.5,79.5 155.2,81.1 156.8,82.7 158.5,84.3 160.2,85.7 161.9,87.2 163.6,88.6 165.3,89.9 167.0,91.1 168.7,92.3 170.4,93.5 172.1,94.6 173.8,95.6 175.5,96.5 177.2,97.4 178.9,98.3 180.6,99.1 182.3,99.8 184.0,100.5 185.7,101.1 187.4,101.7 189.1,102.2 190.8,102.7 192.5,103.1 194.2,103.6 195.9,103.9 197.6,104.3 199.3,104.6 201.0,104.8 202.7,105.1 204.4,105.3 206.1,105.5 207.8,105.7 209.5,105.9 211.2,106.0 212.8,106.1 214.5,106.2 216.2,106.3 217.9,106.4 219.6,106.5 221.3,106.6 223.0,106.6 224.7,106.7 226.4,106.7 228.1,106.8 229.8,106.8 229.8,107.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.18"/>
<polyline points="26.2,102.2 27.9,101.7 29.6,101.1 31.3,100.5 33.0,99.8 34.7,99.1 36.4,98.3 38.1,97.4 39.8,96.5 41.5,95.6 43.2,94.6 44.8,93.5 46.5,92.3 48.2,91.1 49.9,89.9 51.6,88.6 53.3,87.2 55.0,85.7 56.7,84.3 58.4,82.7 60.1,81.1 61.8,79.5 63.5,77.8 65.2,76.1 66.9,74.4 68.6,72.7 70.3,70.9 72.0,69.1 73.7,67.4 75.4,65.6 77.1,63.9 78.8,62.2 80.5,60.5 82.2,58.9 83.9,57.3 85.6,55.8 87.3,54.3 89.0,53.0 90.7,51.7 92.4,50.5 94.1,49.4 95.8,48.5 97.5,47.6 99.2,46.9 100.8,46.3 102.5,45.8 104.2,45.5 105.9,45.3 107.6,45.2 109.3,45.3 111.0,45.5 112.7,45.8 114.4,46.3 116.1,46.9 117.8,47.6 119.5,48.5 121.2,49.4 122.9,50.5 124.6,51.7 126.3,53.0 128.0,54.3 129.7,55.8 131.4,57.3 133.1,58.9 134.8,60.5 136.5,62.2 138.2,63.9 139.9,65.6 141.6,67.4 143.3,69.1 145.0,70.9 146.7,72.7 148.4,74.4 150.1,76.1 151.8,77.8 153.5,79.5 155.2,81.1 156.8,82.7 158.5,84.3 160.2,85.7 161.9,87.2 163.6,88.6 165.3,89.9 167.0,91.1 168.7,92.3 170.4,93.5 172.1,94.6 173.8,95.6 175.5,96.5 177.2,97.4 178.9,98.3 180.6,99.1 182.3,99.8 184.0,100.5 185.7,101.1 187.4,101.7 189.1,102.2 190.8,102.7 192.5,103.1 194.2,103.6 195.9,103.9 197.6,104.3 199.3,104.6 201.0,104.8 202.7,105.1 204.4,105.3 206.1,105.5 207.8,105.7 209.5,105.9 211.2,106.0 212.8,106.1 214.5,106.2 216.2,106.3 217.9,106.4 219.6,106.5 221.3,106.6 223.0,106.6 224.7,106.7 226.4,106.7 228.1,106.8 229.8,106.8" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="107.6,244.0 107.6,107.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="3 4"/>
<polygon points="250.2,107.0 250.2,106.8 251.9,106.8 253.6,106.7 255.3,106.7 257.0,106.6 258.7,106.6 260.4,106.5 262.1,106.4 263.8,106.3 265.5,106.2 267.2,106.1 268.8,106.0 270.5,105.9 272.2,105.7 273.9,105.5 275.6,105.3 277.3,105.1 279.0,104.8 280.7,104.6 282.4,104.3 284.1,103.9 285.8,103.6 287.5,103.1 289.2,102.7 290.9,102.2 292.6,101.7 294.3,101.1 296.0,100.5 297.7,99.8 299.4,99.1 301.1,98.3 302.8,97.4 304.5,96.5 306.2,95.6 307.9,94.6 309.6,93.5 311.3,92.3 313.0,91.1 314.7,89.9 316.4,88.6 318.1,87.2 319.8,85.7 321.5,84.3 323.2,82.7 324.8,81.1 326.5,79.5 328.2,77.8 329.9,76.1 331.6,74.4 333.3,72.7 335.0,70.9 336.7,69.1 338.4,67.4 340.1,65.6 341.8,63.9 343.5,62.2 345.2,60.5 346.9,58.9 348.6,57.3 350.3,55.8 352.0,54.3 353.7,53.0 355.4,51.7 357.1,50.5 358.8,49.4 360.5,48.5 362.2,47.6 363.9,46.9 365.6,46.3 367.3,45.8 369.0,45.5 370.7,45.3 372.4,45.2 374.1,45.3 375.8,45.5 377.5,45.8 379.2,46.3 380.8,46.9 382.5,47.6 384.2,48.5 385.9,49.4 387.6,50.5 389.3,51.7 391.0,53.0 392.7,54.3 394.4,55.8 396.1,57.3 397.8,58.9 399.5,60.5 401.2,62.2 402.9,63.9 404.6,65.6 406.3,67.4 408.0,69.1 409.7,70.9 411.4,72.7 413.1,74.4 414.8,76.1 416.5,77.8 418.2,79.5 419.9,81.1 421.6,82.7 423.3,84.3 425.0,85.7 426.7,87.2 428.4,88.6 430.1,89.9 431.8,91.1 433.5,92.3 435.2,93.5 436.8,94.6 438.5,95.6 440.2,96.5 441.9,97.4 443.6,98.3 445.3,99.1 447.0,99.8 448.7,100.5 450.4,101.1 452.1,101.7 453.8,102.2 453.8,107.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.26"/>
<polyline points="250.2,106.8 251.9,106.8 253.6,106.7 255.3,106.7 257.0,106.6 258.7,106.6 260.4,106.5 262.1,106.4 263.8,106.3 265.5,106.2 267.2,106.1 268.8,106.0 270.5,105.9 272.2,105.7 273.9,105.5 275.6,105.3 277.3,105.1 279.0,104.8 280.7,104.6 282.4,104.3 284.1,103.9 285.8,103.6 287.5,103.1 289.2,102.7 290.9,102.2 292.6,101.7 294.3,101.1 296.0,100.5 297.7,99.8 299.4,99.1 301.1,98.3 302.8,97.4 304.5,96.5 306.2,95.6 307.9,94.6 309.6,93.5 311.3,92.3 313.0,91.1 314.7,89.9 316.4,88.6 318.1,87.2 319.8,85.7 321.5,84.3 323.2,82.7 324.8,81.1 326.5,79.5 328.2,77.8 329.9,76.1 331.6,74.4 333.3,72.7 335.0,70.9 336.7,69.1 338.4,67.4 340.1,65.6 341.8,63.9 343.5,62.2 345.2,60.5 346.9,58.9 348.6,57.3 350.3,55.8 352.0,54.3 353.7,53.0 355.4,51.7 357.1,50.5 358.8,49.4 360.5,48.5 362.2,47.6 363.9,46.9 365.6,46.3 367.3,45.8 369.0,45.5 370.7,45.3 372.4,45.2 374.1,45.3 375.8,45.5 377.5,45.8 379.2,46.3 380.8,46.9 382.5,47.6 384.2,48.5 385.9,49.4 387.6,50.5 389.3,51.7 391.0,53.0 392.7,54.3 394.4,55.8 396.1,57.3 397.8,58.9 399.5,60.5 401.2,62.2 402.9,63.9 404.6,65.6 406.3,67.4 408.0,69.1 409.7,70.9 411.4,72.7 413.1,74.4 414.8,76.1 416.5,77.8 418.2,79.5 419.9,81.1 421.6,82.7 423.3,84.3 425.0,85.7 426.7,87.2 428.4,88.6 430.1,89.9 431.8,91.1 433.5,92.3 435.2,93.5 436.8,94.6 438.5,95.6 440.2,96.5 441.9,97.4 443.6,98.3 445.3,99.1 447.0,99.8 448.7,100.5 450.4,101.1 452.1,101.7 453.8,102.2" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="372.4,244.0 372.4,107.0" stroke="#3987e5" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="3 4"/>
<polyline points="329.1,133.5 150.9,133.5" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none" marker-end="url(#ah-gqm-p2-14-currentColor)"/>
<polyline points="150.9,151.1 329.1,151.1" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none" marker-end="url(#ah-gqm-p2-14-currentColor)"/>
<text x="107.6" y="265.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">a</tspan></text>
<text x="372.4" y="265.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="240.0" y="265.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<text x="462.0" y="266.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x′</tspan></text>
<text x="372.4" y="289.0" fill="#3987e5" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">t</tspan><tspan> = 0</tspan></text>
<text x="107.6" y="289.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">t</tspan><tspan> = π/ω</tspan></text>
<text x="240.0" y="289.0" fill="#199e70" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">t</tspan><tspan> = π/2ω</tspan></text>
</svg>
<figcaption><b>그림 9.</b> 포물선 퍼텐셜 안에서 <i>a</i>와 −<i>a</i> 사이를 오가는 wave packet. <i>a</i> = 2.6<i>x</i><sub>0</sub>일 때 |<i>ψ</i>(<i>x</i>′, <i>t</i>)|<sup>2</sup>을 그렸고, 가로선의 높이는 ⟨<i>H</i>⟩이다. 중심은 <i>a</i> cos <i>ωt</i>로 움직이고 모양은 변하지 않는다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $t=0$이면 $\langle x\rangle=a$이다. $a=0$이면 ground state이므로 움직이지 않는다.
- (2.166b)에 같은 값을 넣으면 $\langle p\rangle=-m\omega a\sin\omega t$이고, 이는 $m\,d\langle x\rangle/dt$와 같다.
- 에너지: $\langle\alpha\vert H\vert\alpha\rangle$에서 $x$를 $x+a$로 바꾸면 $\langle H\rangle=\frac12\hbar\omega+\frac12m\omega^2a^2$이다. Ground state 에너지에 $a$만큼 당긴 용수철의 퍼텐셜 에너지가 더해진 값이다.

</details>

---

### Problem 2.15

> **출처** — Sakurai Problem 2.15 (p.141) / 연습문제_chapter2.pdf p.1
{: .note-src}

> a. Write down the wave function (in coordinate space) for the state specified in Problem 2.14 at $t=0$. You may use
>
> $$\langle x'|0\rangle=\pi^{-1/4}x_0^{-1/2}\exp\left[-\frac12\left(\frac{x'}{x_0}\right)^2\right],\qquad x_0\equiv\left(\frac\hbar{m\omega}\right)^{1/2}.$$
>
> b. Obtain a simple expression for the probability that the state is found in the ground state at $t=0$. Does this probability change for $t\gt0$?
{: .note-stmt}

a. Problem 2.14에서 정한 state의 $t=0$에서의 wave function을 위치 공간에서 써라. 다음 식을 이용해도 된다.

$$\langle x'|0\rangle=\pi^{-1/4}x_0^{-1/2}\exp\left[-\frac12\left(\frac{x'}{x_0}\right)^2\right],\qquad x_0\equiv\left(\frac\hbar{m\omega}\right)^{1/2}$$

b. $t=0$에서 이 state가 ground state에서 발견될 확률을 간단한 식으로 구하라. $t\gt0$에서 이 확률은 변하는가?

**먼저 읽을 편.** [<span class="nb">1-7편</span>](/g/lphr6svo0euh/ch1-7/), [<span class="nb">2-3편</span>](/g/lphr6svo0euh/qm-01/), [<span class="nb">2-4편</span>](/g/lphr6svo0euh/qm-02/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

**(a) 옮겨진 wave function**

$\langle x'\vert e^{-ipa/\hbar}\vert0\rangle$을 구하면 된다. (1.217)에 따르면 $e^{-ipa/\hbar}\lvert x'\rangle=\lvert x'+a\rangle$이다. Wave function에서는 이 operator가 왼쪽의 bra에 작용하므로 방향에 주의해야 한다. $p$가 Hermitian이므로 $e^{-ipa/\hbar}$의 Hermitian conjugate(에르미트 켤레)는 $e^{ipa/\hbar}$이고, 이는 반대 방향으로 $a$만큼 옮긴다.

$$\langle x'|\,e^{-ipa/\hbar}=\left(e^{ipa/\hbar}|x'\rangle\right)^\dagger=\langle x'-a|$$

따라서 ground state의 wave function에서 $x'$을 $x'-a$로 바꾸면 된다.

$$\bbox[6px, border: 2px solid currentColor]{\langle x'|\alpha\rangle=\langle x'-a|0\rangle=\pi^{-1/4}x_0^{-1/2}\exp\left[-\frac12\left(\frac{x'-a}{x_0}\right)^2\right]}$$

중심이 $x'=a$로 옮겨졌고 모양은 그대로이다(그림 10의 주황색 곡선).

**(b) Ground state에서 발견될 확률**

확률은 두 state의 overlap(겹침) $\langle0\vert\alpha\rangle$의 절댓값을 제곱한 것이다. (a)의 결과를 쓰면 다음과 같다.

$$\langle0|\alpha\rangle=\int_{-\infty}^\infty dx'\,\langle0|x'\rangle\langle x'|\alpha\rangle=\frac1{\sqrt\pi\,x_0}\int_{-\infty}^\infty dx'\exp\left[-\frac{x'^2+(x'-a)^2}{2x_0^2}\right]$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 10. Ground state의 wave function(파랑)과 이를 a만큼 옮긴 것(주황). a = 2x0일 때를 그렸다. 초록은 두 함수의 곱이고, 그 넓이가 overlap ⟨0|α⟩이다. a가 커지면 겹치는 부분이 줄어들어 넓이도 작아진다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-15-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="60.8,212.0 63.0,212.0 65.3,212.0 67.5,212.0 69.8,212.0 72.0,212.0 74.2,212.0 76.5,212.0 78.7,212.0 81.0,212.0 83.2,212.0 85.4,212.0 87.7,212.0 89.9,212.0 92.2,212.0 94.4,212.0 96.6,212.0 98.9,212.0 101.1,212.0 103.4,212.0 105.6,212.0 107.8,212.0 110.1,211.9 112.3,211.9 114.6,211.9 116.8,211.9 119.0,211.9 121.3,211.8 123.5,211.8 125.8,211.8 128.0,211.7 130.2,211.6 132.5,211.6 134.7,211.5 137.0,211.4 139.2,211.2 141.4,211.1 143.7,210.9 145.9,210.7 148.2,210.5 150.4,210.2 152.6,209.9 154.9,209.5 157.1,209.1 159.4,208.7 161.6,208.1 163.8,207.6 166.1,206.9 168.3,206.2 170.6,205.4 172.8,204.5 175.0,203.6 177.3,202.6 179.5,201.4 181.8,200.3 184.0,199.0 186.2,197.6 188.5,196.2 190.7,194.7 193.0,193.1 195.2,191.5 197.4,189.8 199.7,188.0 201.9,186.3 204.2,184.5 206.4,182.7 208.6,180.9 210.9,179.2 213.1,177.5 215.4,175.9 217.6,174.3 219.8,172.8 222.1,171.4 224.3,170.2 226.6,169.1 228.8,168.1 231.0,167.3 233.3,166.7 235.5,166.2 237.8,165.9 240.0,165.8 242.2,165.9 244.5,166.2 246.7,166.7 249.0,167.3 251.2,168.1 253.4,169.1 255.7,170.2 257.9,171.4 260.2,172.8 262.4,174.3 264.6,175.9 266.9,177.5 269.1,179.2 271.4,180.9 273.6,182.7 275.8,184.5 278.1,186.3 280.3,188.0 282.6,189.8 284.8,191.5 287.0,193.1 289.3,194.7 291.5,196.2 293.8,197.6 296.0,199.0 298.2,200.3 300.5,201.4 302.7,202.6 305.0,203.6 307.2,204.5 309.4,205.4 311.7,206.2 313.9,206.9 316.2,207.6 318.4,208.1 320.6,208.7 322.9,209.1 325.1,209.5 327.4,209.9 329.6,210.2 331.8,210.5 334.1,210.7 336.3,210.9 338.6,211.1 340.8,211.2 343.0,211.4 345.3,211.5 347.5,211.6 349.8,211.6 352.0,211.7 354.2,211.8 356.5,211.8 358.7,211.8 361.0,211.9 363.2,211.9 365.4,211.9 367.7,211.9 369.9,211.9 372.2,212.0 374.4,212.0 376.6,212.0 378.9,212.0 381.1,212.0 383.4,212.0 385.6,212.0 387.8,212.0 390.1,212.0 392.3,212.0 394.6,212.0 396.8,212.0 399.0,212.0 401.3,212.0 403.5,212.0 405.8,212.0 408.0,212.0 410.2,212.0 412.5,212.0 414.7,212.0 417.0,212.0 419.2,212.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.40"/>
<polyline points="60.8,212.0 63.0,212.0 65.3,212.0 67.5,212.0 69.8,212.0 72.0,212.0 74.2,212.0 76.5,212.0 78.7,212.0 81.0,212.0 83.2,212.0 85.4,212.0 87.7,212.0 89.9,212.0 92.2,212.0 94.4,212.0 96.6,212.0 98.9,212.0 101.1,212.0 103.4,212.0 105.6,212.0 107.8,212.0 110.1,211.9 112.3,211.9 114.6,211.9 116.8,211.9 119.0,211.9 121.3,211.8 123.5,211.8 125.8,211.8 128.0,211.7 130.2,211.6 132.5,211.6 134.7,211.5 137.0,211.4 139.2,211.2 141.4,211.1 143.7,210.9 145.9,210.7 148.2,210.5 150.4,210.2 152.6,209.9 154.9,209.5 157.1,209.1 159.4,208.7 161.6,208.1 163.8,207.6 166.1,206.9 168.3,206.2 170.6,205.4 172.8,204.5 175.0,203.6 177.3,202.6 179.5,201.4 181.8,200.3 184.0,199.0 186.2,197.6 188.5,196.2 190.7,194.7 193.0,193.1 195.2,191.5 197.4,189.8 199.7,188.0 201.9,186.3 204.2,184.5 206.4,182.7 208.6,180.9 210.9,179.2 213.1,177.5 215.4,175.9 217.6,174.3 219.8,172.8 222.1,171.4 224.3,170.2 226.6,169.1 228.8,168.1 231.0,167.3 233.3,166.7 235.5,166.2 237.8,165.9 240.0,165.8 242.2,165.9 244.5,166.2 246.7,166.7 249.0,167.3 251.2,168.1 253.4,169.1 255.7,170.2 257.9,171.4 260.2,172.8 262.4,174.3 264.6,175.9 266.9,177.5 269.1,179.2 271.4,180.9 273.6,182.7 275.8,184.5 278.1,186.3 280.3,188.0 282.6,189.8 284.8,191.5 287.0,193.1 289.3,194.7 291.5,196.2 293.8,197.6 296.0,199.0 298.2,200.3 300.5,201.4 302.7,202.6 305.0,203.6 307.2,204.5 309.4,205.4 311.7,206.2 313.9,206.9 316.2,207.6 318.4,208.1 320.6,208.7 322.9,209.1 325.1,209.5 327.4,209.9 329.6,210.2 331.8,210.5 334.1,210.7 336.3,210.9 338.6,211.1 340.8,211.2 343.0,211.4 345.3,211.5 347.5,211.6 349.8,211.6 352.0,211.7 354.2,211.8 356.5,211.8 358.7,211.8 361.0,211.9 363.2,211.9 365.4,211.9 367.7,211.9 369.9,211.9 372.2,212.0 374.4,212.0 376.6,212.0 378.9,212.0 381.1,212.0 383.4,212.0 385.6,212.0 387.8,212.0 390.1,212.0 392.3,212.0 394.6,212.0 396.8,212.0 399.0,212.0 401.3,212.0 403.5,212.0 405.8,212.0 408.0,212.0 410.2,212.0 412.5,212.0 414.7,212.0 417.0,212.0 419.2,212.0" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="21.0,211.5 23.4,211.4 25.8,211.3 28.3,211.2 30.7,211.0 33.1,210.9 35.5,210.7 38.0,210.4 40.4,210.2 42.8,209.9 45.2,209.6 47.7,209.2 50.1,208.8 52.5,208.4 55.0,207.8 57.4,207.3 59.8,206.6 62.2,205.9 64.7,205.1 67.1,204.2 69.5,203.2 71.9,202.1 74.4,200.9 76.8,199.5 79.2,198.1 81.6,196.5 84.1,194.8 86.5,192.9 88.9,190.9 91.4,188.8 93.8,186.4 96.2,183.9 98.6,181.2 101.1,178.4 103.5,175.4 105.9,172.2 108.3,168.8 110.8,165.3 113.2,161.5 115.6,157.6 118.0,153.6 120.5,149.4 122.9,145.0 125.3,140.6 127.8,136.0 130.2,131.3 132.6,126.5 135.0,121.6 137.5,116.7 139.9,111.8 142.3,106.8 144.7,101.9 147.2,97.0 149.6,92.2 152.0,87.5 154.4,82.9 156.9,78.5 159.3,74.2 161.7,70.1 164.2,66.3 166.6,62.7 169.0,59.4 171.4,56.4 173.9,53.7 176.3,51.3 178.7,49.3 181.1,47.6 183.6,46.4 186.0,45.5 188.4,45.0 190.8,44.9 193.3,45.2 195.7,45.9 198.1,47.0 200.6,48.4 203.0,50.3 205.4,52.5 207.8,55.0 210.3,57.9 212.7,61.1 215.1,64.5 217.5,68.2 220.0,72.2 222.4,76.4 224.8,80.7 227.2,85.3 229.7,89.9 232.1,94.7 234.5,99.5 237.0,104.4 239.4,109.4 241.8,114.3 244.2,119.2 246.7,124.1 249.1,128.9 251.5,133.7 253.9,138.3 256.4,142.9 258.8,147.3 261.2,151.6 263.6,155.7 266.1,159.7 268.5,163.5 270.9,167.1 273.4,170.6 275.8,173.8 278.2,177.0 280.6,179.9 283.1,182.6 285.5,185.2 287.9,187.6 290.3,189.9 292.8,192.0 295.2,193.9 297.6,195.7 300.0,197.3 302.5,198.9 304.9,200.2 307.3,201.5 309.8,202.6 312.2,203.7 314.6,204.6 317.0,205.5 319.5,206.3 321.9,206.9 324.3,207.6 326.7,208.1 329.2,208.6 331.6,209.0 334.0,209.4 336.4,209.8 338.9,210.1 341.3,210.3 343.7,210.6 346.2,210.8 348.6,210.9 351.0,211.1 353.4,211.2 355.9,211.3 358.3,211.4 360.7,211.5 363.1,211.6 365.6,211.7 368.0,211.7 370.4,211.8 372.8,211.8 375.3,211.8 377.7,211.9 380.1,211.9 382.6,211.9 385.0,211.9 387.4,211.9 389.8,211.9 392.3,212.0 394.7,212.0 397.1,212.0 399.5,212.0 402.0,212.0 404.4,212.0 406.8,212.0 409.2,212.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="80.7,212.0 83.0,212.0 85.4,212.0 87.7,212.0 90.0,211.9 92.4,211.9 94.7,211.9 97.0,211.9 99.4,211.9 101.7,211.9 104.0,211.8 106.4,211.8 108.7,211.8 111.0,211.7 113.4,211.7 115.7,211.6 118.0,211.6 120.4,211.5 122.7,211.4 125.0,211.3 127.4,211.2 129.7,211.1 132.0,210.9 134.4,210.7 136.7,210.5 139.0,210.3 141.4,210.0 143.7,209.7 146.0,209.4 148.4,209.0 150.7,208.6 153.0,208.2 155.4,207.6 157.7,207.1 160.0,206.4 162.4,205.7 164.7,204.9 167.0,204.0 169.4,203.0 171.7,202.0 174.0,200.8 176.4,199.5 178.7,198.1 181.0,196.6 183.4,195.0 185.7,193.2 188.0,191.3 190.4,189.2 192.7,187.0 195.0,184.7 197.4,182.2 199.7,179.5 202.0,176.6 204.4,173.6 206.7,170.5 209.0,167.1 211.4,163.7 213.7,160.0 216.0,156.2 218.4,152.3 220.7,148.2 223.0,144.0 225.4,139.6 227.7,135.2 230.0,130.7 232.4,126.0 234.7,121.4 237.0,116.6 239.4,111.9 241.7,107.2 244.0,102.4 246.4,97.7 248.7,93.1 251.0,88.5 253.4,84.1 255.7,79.8 258.0,75.6 260.4,71.6 262.7,67.8 265.0,64.3 267.4,61.0 269.7,57.9 272.0,55.2 274.4,52.7 276.7,50.5 279.0,48.7 281.4,47.2 283.7,46.1 286.0,45.3 288.4,44.9 290.7,44.9 293.0,45.2 295.4,45.9 297.7,47.0 300.0,48.4 302.4,50.1 304.7,52.2 307.0,54.6 309.4,57.3 311.7,60.3 314.0,63.6 316.4,67.1 318.7,70.9 321.0,74.8 323.4,78.9 325.7,83.2 328.0,87.6 330.4,92.2 332.7,96.8 335.0,101.5 337.4,106.2 339.7,111.0 342.0,115.7 344.4,120.4 346.7,125.1 349.0,129.7 351.4,134.3 353.7,138.7 356.0,143.1 358.4,147.3 360.7,151.5 363.0,155.4 365.4,159.3 367.7,162.9 370.0,166.5 372.4,169.8 374.7,173.0 377.0,176.1 379.4,178.9 381.7,181.6 384.0,184.2 386.4,186.6 388.7,188.8 391.0,190.9 393.4,192.8 395.7,194.6 398.0,196.3 400.4,197.8 402.7,199.3 405.0,200.6 407.4,201.7 409.7,202.8 412.0,203.8 414.4,204.7 416.7,205.5 419.0,206.3 421.4,206.9 423.7,207.5 426.0,208.1 428.4,208.5 430.7,209.0 433.0,209.3 435.4,209.7 437.7,210.0 440.0,210.2 442.4,210.5 444.7,210.7 447.0,210.9 449.4,211.0 451.7,211.2 454.0,211.3" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="16.0,212.0 464.0,212.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-15-currentColor)"/>
<polyline points="190.2,212.0 190.2,44.9" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 4"/>
<text x="190.2" y="233.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<polyline points="289.8,212.0 289.8,44.9" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 4"/>
<text x="289.8" y="233.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="462.0" y="234.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x′</tspan></text>
<text x="186.2" y="34.9" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">x′</tspan><tspan>|0⟩</tspan></text>
<text x="293.8" y="34.9" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">x′</tspan><tspan> − </tspan><tspan font-style="italic">a</tspan><tspan>|0⟩</tspan></text>
<text x="240.0" y="196.4" fill="currentColor" font-size="16" font-weight="600" text-anchor="middle" opacity="1.00">product</text>
</svg>
<figcaption><b>그림 10.</b> Ground state의 wave function(파랑)과 이를 <i>a</i>만큼 옮긴 것(주황). <i>a</i> = 2<i>x</i><sub>0</sub>일 때를 그렸다. 초록은 두 함수의 곱이고, 그 넓이가 overlap ⟨0|<i>α</i>⟩이다. <i>a</i>가 커지면 겹치는 부분이 줄어들어 넓이도 작아진다. (직접 그림)</figcaption>
</figure></div>

지수의 분자를 완전제곱으로 정리하자.

$$x'^2+(x'-a)^2=2x'^2-2ax'+a^2=2\left(x'-\frac a2\right)^2+\frac{a^2}2$$

둘째 항은 적분 밖으로 나오고, 첫째 항의 적분은 중심이 $a/2$인 가우스 적분으로 그 값은 $\sqrt\pi\,x_0$이다.

$$\langle0|\alpha\rangle=e^{-a^2/(4x_0^2)}\cdot\frac1{\sqrt\pi\,x_0}\int_{-\infty}^\infty dx'\,e^{-(x'-a/2)^2/x_0^2}=e^{-a^2/(4x_0^2)}$$

이를 제곱하면 $t=0$에서의 확률을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{\lvert\langle0|\alpha\rangle\rvert^2=\exp\left(-\frac{a^2}{2x_0^2}\right)=\exp\left(-\frac{m\omega a^2}{2\hbar}\right)}$$

$t\gt0$에서는 어떻게 될까? Schrödinger picture에서 state ket은 $e^{-iHt/\hbar}\lvert\alpha\rangle$이다. $\lvert0\rangle$은 $H$의 eigenket이므로 $H$를 왼쪽의 bra에 작용할 수 있다.

$$\langle0|\,e^{-iHt/\hbar}|\alpha\rangle=e^{-iE_0t/\hbar}\langle0|\alpha\rangle=e^{-i\omega t/2}\,\langle0|\alpha\rangle$$

Phase만 곱해졌으므로 절댓값의 제곱은 같다. 즉 **이 확률은 $t\gt0$에서도 변하지 않는다.**

**확인**

- $a=0$이면 확률이 1이고, $a$가 $x_0$보다 훨씬 크면 0으로 간다. $a=x_0$이면 0.607, $2x_0$이면 0.135, $3x_0$이면 0.011이다.
- <span class="nb">2-4편</span>의 (2.175)에서도 같은 값이 나온다. 이 state는 $\bar n=a^2/(2x_0^2)$인 coherent state(결맞는 상태)이므로 $n=0$일 확률은 $e^{-\bar n}=e^{-a^2/(2x_0^2)}$이다.

Wave packet은 $\omega t=\pi/2$일 때 원점을 지난다. 이때에는 ground state와 똑같은 자리에 같은 모양으로 놓이는데도 ground state에서 발견될 확률은 커지지 않는다. Wave packet이 운동량 $-m\omega a$를 가지고 지나가기 때문이다. 이 운동량은 wave function의 phase를 위치에 따라 변하게 하므로 overlap의 적분에서 서로 지워지는 부분이 생긴다. 위치의 분포가 같아도 phase가 다르면 다른 state인 것이다.

</details>

---

### Problem 2.24

> **출처** — Sakurai Problem 2.24 (p.143) / 연습문제_chapter2.pdf p.1
{: .note-src}

> This exercise has to do with proving conservation laws in classical and quantum physics.
>
> a. Show that if a quantity $Q$ with a density $\rho(\mathbf x,t)$ in some region $\mathscr R$ can only be changed by a flux density $\mathbf j(\mathbf x,t)$ through the surface bordering $\mathscr R$, then
>
> $$\frac{\partial\rho}{\partial t}+\boldsymbol\nabla\cdot\mathbf j=0.$$
>
> b. Prove that Maxwell's equations imply that electric charge is conserved.
>
> c. Prove that Schrödinger's equation implies that probability is conserved, i.e. (2.190).
{: .note-stmt}

고전물리와 양자물리의 보존 법칙을 증명하는 문제이다.

a. 어떤 영역 $\mathscr R$ 안에서 밀도가 $\rho(\mathbf x,t)$인 양 $Q$가, $\mathscr R$의 경계면을 지나는 flux density(흐름 밀도) $\mathbf j(\mathbf x,t)$로만 변할 수 있다고 하자. 다음 식이 성립함을 보여라.

$$\frac{\partial\rho}{\partial t}+\boldsymbol\nabla\cdot\mathbf j=0$$

b. Maxwell 방정식에서 전하가 보존된다는 결과가 나옴을 증명하라.

c. Schrödinger equation(슈뢰딩거 방정식)에서 확률이 보존된다는 결과, 즉 (2.190)이 나옴을 증명하라.

**먼저 읽을 편.** [<span class="nb">2-5편</span>](/g/lphr6svo0euh/qm-03/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

**(a) 일반적인 보존 법칙**

문제의 영역 $\mathscr R$을 풀이에서는 $R$로 쓴다. 영역 $R$ 안에 있는 양은 밀도를 적분한 $Q=\int_R\rho\,d^3x$이다. $\mathbf j\cdot\mathbf n\,da$는 단위 시간에 경계면의 작은 넓이 $da$를 지나 밖으로 나가는 양이다(그림 11). $Q$는 이렇게 나가거나 들어온 만큼만 변하므로 다음과 같다.

$$\frac{dQ}{dt}=-\oint_{\partial R}\mathbf j\cdot\mathbf n\,da$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 280" width="100%" role="img" aria-label="그림 11. 영역 R의 경계면을 지나는 흐름. R 안의 양 Q는 경계면을 지나는 j로만 변한다. 바깥쪽 법선 n에 대해 j·n이 양수인 곳에서는 나가고 음수인 곳에서는 들어온다. 개형만 그렸다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-24-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p2-24-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="349.2,140.0 348.7,136.5 347.9,133.0 346.8,129.6 345.4,126.3 343.7,123.1 341.8,120.0 339.7,117.0 337.3,114.1 334.8,111.3 332.0,108.7 329.2,106.3 326.2,104.0 323.1,101.8 320.0,99.8 316.8,98.0 313.5,96.2 310.2,94.6 307.0,93.1 303.7,91.7 300.5,90.4 297.3,89.2 294.2,88.0 291.1,86.9 288.0,85.9 285.0,84.8 282.0,83.8 279.1,82.8 276.2,81.8 273.3,80.8 270.4,79.8 267.6,78.7 264.7,77.7 261.8,76.6 258.9,75.6 255.9,74.5 252.9,73.5 249.8,72.4 246.6,71.4 243.3,70.4 240.0,69.5 236.6,68.7 233.1,67.9 229.5,67.2 225.8,66.6 222.1,66.2 218.3,65.9 214.4,65.7 210.5,65.7 206.6,65.9 202.7,66.2 198.8,66.7 194.9,67.5 191.1,68.4 187.3,69.5 183.6,70.8 180.0,72.3 176.5,73.9 173.1,75.8 169.9,77.8 166.8,80.0 163.9,82.3 161.1,84.8 158.6,87.4 156.2,90.1 154.1,92.9 152.1,95.9 150.3,98.8 148.7,101.9 147.4,105.0 146.2,108.1 145.1,111.3 144.3,114.5 143.6,117.7 143.1,120.9 142.7,124.1 142.5,127.3 142.4,130.5 142.5,133.7 142.7,136.9 143.0,140.0 143.4,143.1 144.0,146.2 144.6,149.3 145.4,152.3 146.2,155.3 147.2,158.3 148.3,161.2 149.5,164.1 150.8,167.0 152.3,169.8 153.8,172.6 155.5,175.3 157.3,178.0 159.2,180.6 161.3,183.1 163.4,185.6 165.7,188.0 168.2,190.3 170.7,192.5 173.4,194.6 176.2,196.6 179.1,198.5 182.1,200.2 185.2,201.8 188.4,203.3 191.6,204.7 195.0,205.9 198.3,207.0 201.8,208.0 205.2,208.8 208.7,209.5 212.2,210.0 215.8,210.4 219.3,210.7 222.8,210.9 226.3,211.0 229.7,211.0 233.2,210.9 236.6,210.7 240.0,210.5 243.4,210.2 246.7,209.8 250.0,209.4 253.3,208.9 256.6,208.4 259.9,207.8 263.1,207.2 266.4,206.6 269.7,205.9 273.0,205.3 276.3,204.5 279.6,203.7 283.0,202.9 286.4,202.0 289.8,201.1 293.2,200.0 296.7,198.9 300.2,197.7 303.6,196.4 307.1,195.0 310.6,193.5 314.0,191.8 317.4,190.0 320.7,188.1 323.9,186.0 327.1,183.7 330.1,181.4 333.0,178.8 335.7,176.1 338.2,173.3 340.5,170.4 342.5,167.3 344.4,164.1 345.9,160.8 347.2,157.5 348.2,154.1 348.9,150.6 349.3,147.1 349.4,143.5 349.2,140.0" stroke="#199e70" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.18"/>
<polyline points="108.6,186.8 166.0,169.2" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="103.1,89.4 156.1,117.5" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="186.8,251.5 215.0,198.5" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="314.1,105.3 381.1,91.1" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="319.0,176.1 359.8,221.4" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="255.2,85.7 281.4,42.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="204.7,77.1 200.4,36.3" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-d95926)"/>
<polyline points="349.4,144.7 391.9,145.2" stroke="currentColor" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-24-currentColor)"/>
<text x="399.9" y="150.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-weight="700">n</tspan></text>
<line x1="347.8" y1="155.6" x2="348.1" y2="133.8" stroke="currentColor" stroke-width="5"/>
<text x="339.4" y="149.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">da</tspan></text>
<text x="212.5" y="127.5" fill="currentColor" font-size="16" font-weight="600" text-anchor="middle" opacity="1.00"><tspan font-style="italic">Q</tspan><tspan> = ∫</tspan><tspan font-style="italic">ρ</tspan><tspan> </tspan><tspan font-style="italic">d</tspan><tspan dy="-6.7" dx="1.5" font-size="11.5">3</tspan><tspan dy="6.7" dx="1.0" font-style="italic">x</tspan></text>
<text x="392.5" y="63.5" fill="#d95926" font-size="18" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-weight="700">j</tspan></text>
<text x="215.0" y="187.5" fill="#199e70" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">R</tspan></text>
</svg>
<figcaption><b>그림 11.</b> 영역 <i>R</i>의 경계면을 지나는 흐름. <i>R</i> 안의 양 <i>Q</i>는 경계면을 지나는 <b>j</b>로만 변한다. 바깥쪽 법선 <b>n</b>에 대해 <b>j</b>·<b>n</b>이 양수인 곳에서는 나가고 음수인 곳에서는 들어온다. 개형만 그렸다. (직접 그림)</figcaption>
</figure></div>

영역 $R$은 움직이지 않으므로 왼쪽의 시간 미분을 적분 안에 넣을 수 있고, 오른쪽은 발산 정리로 부피 적분으로 바꿀 수 있다.

$$\int_R\frac{\partial\rho}{\partial t}\,d^3x=-\int_R\nabla\cdot\mathbf j\,d^3x\quad\Rightarrow\quad\int_R\left(\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf j\right)d^3x=0$$

적분이 0이라고 해서 적분하는 함수가 0인 것은 아니다. 그런데 이 식은 어떤 영역 $R$을 골라도 성립한다. 만약 어떤 점에서 괄호 안이 양수라면, 연속인 함수이므로 그 점을 둘러싼 작은 영역에서도 양수이다. $R$을 그 영역으로 잡으면 적분이 양수가 되어 모순이다. 음수일 때도 마찬가지이므로 괄호 안은 모든 점에서 0이다.

**(b) 전하**

교재의 Gaussian 단위에서 필요한 두 식은 다음과 같다. 교재의 (2.393)과, 전류가 없을 때의 (7.160d)에 (A.20a)의 전류 항을 더한 것이다.

$$\nabla\cdot\mathbf E=4\pi\rho,\qquad\nabla\times\mathbf B-\frac1c\frac{\partial\mathbf E}{\partial t}=\frac{4\pi}c\,\mathbf j$$

둘째 식의 발산을 취하자. $\nabla\cdot(\nabla\times\mathbf B)$는 항상 0이므로 왼쪽에는 $\mathbf E$의 항만 남는다.

$$-\frac1c\frac\partial{\partial t}(\nabla\cdot\mathbf E)=\frac{4\pi}c\,\nabla\cdot\mathbf j$$

첫째 식을 넣으면 $-\frac{4\pi}c\frac{\partial\rho}{\partial t}=\frac{4\pi}c\nabla\cdot\mathbf j$이다. 양변을 $4\pi/c$로 나누어 한쪽으로 모으면 (a)의 식이 된다. 여기서 $\partial\mathbf E/\partial t$ 항이 없으면 $\nabla\cdot\mathbf j=0$만 남아 전하가 쌓이는 경우를 다룰 수 없다.

**(c) 확률**

Schrödinger equation과 그 켤레는 $V$가 실수일 때 다음과 같다.

$$\frac{\partial\psi}{\partial t}=\frac{i\hbar}{2m}\nabla^2\psi-\frac i\hbar V\psi,\qquad\frac{\partial\psi^*}{\partial t}=-\frac{i\hbar}{2m}\nabla^2\psi^*+\frac i\hbar V\psi^*$$

첫째 식에 $\psi^\ast$를, 둘째 식에 $\psi$를 곱하여 더하면 $V$의 항이 지워진다.

$$\frac\partial{\partial t}(\psi^*\psi)=\frac{i\hbar}{2m}\left[\psi^*\nabla^2\psi-(\nabla^2\psi^*)\psi\right]=\frac{i\hbar}{2m}\nabla\cdot\left[\psi^*\nabla\psi-(\nabla\psi^*)\psi\right]$$

$\rho=\psi^\ast\psi$이고 $\mathbf j=-\frac{i\hbar}{2m}\left[\psi^\ast\nabla\psi-(\nabla\psi^\ast)\psi\right]$이므로 이 식도 (a)의 식이다. 따라서 세 경우의 답은 하나로 쓸 수 있다.

$$\bbox[6px, border: 2px solid currentColor]{\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf j=0\qquad\begin{cases}\rho:\text{전하 밀도},&\mathbf j:\text{전류 밀도}\\\rho=\psi^*\psi,&\mathbf j=\dfrac\hbar m\,\text{Im}(\psi^*\nabla\psi)\end{cases}}$$

**확인**

<span class="nb">2-5편</span>에서는 폭이 $L$인 무한히 깊은 우물에서 $n=1$과 $n=2$의 state를 같은 크기로 더해 실제 흐름을 구했다. $\rho=\frac12(u_1^2+u_2^2)+u_1u_2\cos\omega t$이고 $\omega=(E_2-E_1)/\hbar=3\pi^2\hbar/2mL^2$이다. 이 예에서 왼쪽 절반 $0\lt x\lt L/2$를 영역 $R$로 잡아보자. $\int_0^{L/2}u_1^2\,dx=\int_0^{L/2}u_2^2\,dx=\frac12$이고

$$\int_0^{L/2}u_1u_2\,dx=\frac2L\int_0^{L/2}2\sin^2\frac{\pi x}L\cos\frac{\pi x}L\,dx=\frac4\pi\int_0^1s^2\,ds=\frac4{3\pi}$$

이므로 왼쪽 절반에 있을 확률은 $\frac12+\frac4{3\pi}\cos\omega t$이다. $t=0$에서 약 0.92이고, 반 주기 뒤에는 약 0.08이 된다. 이를 미분하면

$$-\frac{4\omega}{3\pi}\sin\omega t=-\frac4{3\pi}\cdot\frac{3\pi^2\hbar}{2mL^2}\sin\omega t=-\frac{2\pi\hbar}{mL^2}\sin\omega t$$

이다. 왼쪽 벽에서는 흐름이 없으므로 이 값은 가운데를 지나 나가는 흐름 $-j(L/2,t)$와 같아야 한다. <span class="nb">2-5편</span>에서 구한 $j$에 $x=L/2$를 넣으면 $\frac{2\pi\hbar}{mL^2}\sin\omega t$이므로 실제로 같다.

</details>

---

### Problem 2.28

> **출처** — Sakurai Problem 2.28 (p.144) / 연습문제_chapter2.pdf p.1
{: .note-src}

> A particle in one dimension is trapped between two rigid walls:
>
> $$V(x)=\begin{cases}0,&\text{for }0\lt x\lt L\\\infty,&\text{for }x\lt0,\ x\gt L.\end{cases}$$
>
> At $t=0$ it is known to be exactly at $x=L/2$ with certainty. What are the *relative* probabilities for the particle to be found in various energy eigenstates? Write down the wave function for $t\ge0$. (You need not worry about absolute normalization, convergence, and other mathematical subtleties.)
{: .note-stmt}

1차원에서 움직이는 입자가 두 단단한 벽 사이에 갇혀 있다.

$$V(x)=\begin{cases}0&(0\lt x\lt L)\\\infty&(x\lt0,\ x\gt L)\end{cases}$$

$t=0$에 이 입자가 정확히 $x=L/2$에 있다는 것이 확실하다. 입자가 여러 energy eigenstate에서 발견될 *상대* 확률은 얼마인가? $t\ge0$에서의 wave function을 써라. (절댓값까지 맞춘 normalization, 수렴과 같은 수학적인 세부 사항은 걱정하지 않아도 된다.)

**먼저 읽을 편.** [<span class="nb">2-1편</span>](/g/lphr6svo0euh/ch2-1/), [<span class="nb">2-5편</span>](/g/lphr6svo0euh/qm-03/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

입자의 위치가 정확히 $L/2$로 정해진 state는 위치의 eigenket $\lvert x'=L/2\rangle$이다. 이를 energy eigenket으로 전개하면 된다.

**1단계. Energy eigenfunction(고유함수)**

벽에서 0이 되는 해는 <span class="nb">2-5편</span>에서 (B.12)를 구할 때 나온 것이다. Normalize하면 다음과 같다.

$$u_n(x)=\sqrt{\frac2L}\sin\frac{n\pi x}L,\qquad E_n=\frac{n^2\pi^2\hbar^2}{2mL^2}\qquad(n=1,\ 2,\ 3,\ \cdots)$$

**2단계. 전개 계수**

$t=0$의 wave function은 $\psi(x,0)=\delta(x-L/2)$이다. $n$째 계수는 $u_n$과의 내적이고, $\delta$-function이 $x=L/2$에서의 값만 골라낸다.

$$c_n=\int_0^Lu_n(x)\,\delta\left(x-\frac L2\right)dx=u_n\left(\frac L2\right)=\sqrt{\frac2L}\sin\frac{n\pi}2$$

$n$이 짝수이면 $\sin(n\pi/2)=0$이다. 이때의 eigenfunction은 가운데에 node(마디)가 있어서, 정확히 가운데에 있는 입자와 겹치지 않는다. $n$이 홀수이면 $\sin(n\pi/2)=(-1)^{(n-1)/2}$이고 크기가 모두 1이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 282" width="100%" role="img" aria-label="그림 12. 왼쪽은 홀수 n의 eigenfunction을 작은 n부터 같은 크기로 더해 normalize한 |ψ|2이다. 더하는 항이 많을수록 L/2에 모인다. 오른쪽은 energy eigenstate n에서 발견될 상대 확률이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="123.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">t</tspan><tspan> = 0</tspan></text>
<polygon points="16.0,234.0 30.8,234.0 30.8,34.0 16.0,34.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.16"/>
<polygon points="215.2,234.0 230.0,234.0 230.0,34.0 215.2,34.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.16"/>
<polyline points="30.8,234.0 30.8,34.0" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none"/>
<polyline points="215.2,234.0 215.2,34.0" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none"/>
<polyline points="30.8,234.0 215.2,234.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="30.8,234.0 31.2,234.0 31.7,234.0 32.1,234.0 32.6,234.0 33.1,233.9 33.5,233.9 34.0,233.9 34.4,233.9 34.9,233.8 35.4,233.8 35.8,233.7 36.3,233.7 36.8,233.6 37.2,233.6 37.7,233.5 38.1,233.5 38.6,233.4 39.1,233.3 39.5,233.2 40.0,233.2 40.4,233.1 40.9,233.0 41.4,233.0 41.8,232.9 42.3,232.8 42.8,232.7 43.2,232.6 43.7,232.6 44.1,232.5 44.6,232.4 45.1,232.3 45.5,232.2 46.0,232.2 46.4,232.1 46.9,232.0 47.4,231.9 47.8,231.9 48.3,231.8 48.7,231.7 49.2,231.7 49.7,231.6 50.1,231.6 50.6,231.5 51.1,231.5 51.5,231.4 52.0,231.4 52.4,231.4 52.9,231.3 53.4,231.3 53.8,231.3 54.3,231.3 54.7,231.3 55.2,231.2 55.7,231.2 56.1,231.3 56.6,231.3 57.0,231.3 57.5,231.3 58.0,231.3 58.4,231.4 58.9,231.4 59.4,231.4 59.8,231.5 60.3,231.5 60.7,231.6 61.2,231.6 61.7,231.7 62.1,231.8 62.6,231.8 63.0,231.9 63.5,232.0 64.0,232.1 64.4,232.1 64.9,232.2 65.3,232.3 65.8,232.4 66.3,232.5 66.7,232.6 67.2,232.7 67.7,232.8 68.1,232.9 68.6,233.0 69.0,233.0 69.5,233.1 70.0,233.2 70.4,233.3 70.9,233.4 71.3,233.5 71.8,233.5 72.3,233.6 72.7,233.7 73.2,233.7 73.7,233.8 74.1,233.9 74.6,233.9 75.0,233.9 75.5,234.0 76.0,234.0 76.4,234.0 76.9,234.0 77.3,234.0 77.8,234.0 78.3,234.0 78.7,233.9 79.2,233.9 79.6,233.8 80.1,233.8 80.6,233.7 81.0,233.6 81.5,233.5 82.0,233.4 82.4,233.2 82.9,233.1 83.3,232.9 83.8,232.8 84.3,232.6 84.7,232.4 85.2,232.2 85.6,231.9 86.1,231.7 86.6,231.4 87.0,231.1 87.5,230.9 87.9,230.6 88.4,230.2 88.9,229.9 89.3,229.6 89.8,229.2 90.3,228.8 90.7,228.4 91.2,228.0 91.6,227.6 92.1,227.2 92.6,226.7 93.0,226.3 93.5,225.8 93.9,225.3 94.4,224.8 94.9,224.3 95.3,223.8 95.8,223.3 96.2,222.7 96.7,222.2 97.2,221.6 97.6,221.1 98.1,220.5 98.6,219.9 99.0,219.3 99.5,218.7 99.9,218.1 100.4,217.5 100.9,216.9 101.3,216.3 101.8,215.7 102.2,215.1 102.7,214.5 103.2,213.9 103.6,213.2 104.1,212.6 104.6,212.0 105.0,211.4 105.5,210.8 105.9,210.2 106.4,209.6 106.9,209.0 107.3,208.4 107.8,207.8 108.2,207.2 108.7,206.7 109.2,206.1 109.6,205.6 110.1,205.0 110.5,204.5 111.0,204.0 111.5,203.5 111.9,203.0 112.4,202.5 112.9,202.1 113.3,201.7 113.8,201.2 114.2,200.8 114.7,200.4 115.2,200.1 115.6,199.7 116.1,199.4 116.5,199.1 117.0,198.8 117.5,198.5 117.9,198.2 118.4,198.0 118.8,197.8 119.3,197.6 119.8,197.4 120.2,197.3 120.7,197.1 121.2,197.0 121.6,197.0 122.1,196.9 122.5,196.9 123.0,196.9 123.5,196.9 123.9,196.9 124.4,197.0 124.8,197.0 125.3,197.1 125.8,197.3 126.2,197.4 126.7,197.6 127.2,197.8 127.6,198.0 128.1,198.2 128.5,198.5 129.0,198.8 129.5,199.1 129.9,199.4 130.4,199.7 130.8,200.1 131.3,200.4 131.8,200.8 132.2,201.2 132.7,201.7 133.1,202.1 133.6,202.5 134.1,203.0 134.5,203.5 135.0,204.0 135.5,204.5 135.9,205.0 136.4,205.6 136.8,206.1 137.3,206.7 137.8,207.2 138.2,207.8 138.7,208.4 139.1,209.0 139.6,209.6 140.1,210.2 140.5,210.8 141.0,211.4 141.4,212.0 141.9,212.6 142.4,213.2 142.8,213.9 143.3,214.5 143.8,215.1 144.2,215.7 144.7,216.3 145.1,216.9 145.6,217.5 146.1,218.1 146.5,218.7 147.0,219.3 147.4,219.9 147.9,220.5 148.4,221.1 148.8,221.6 149.3,222.2 149.7,222.7 150.2,223.3 150.7,223.8 151.1,224.3 151.6,224.8 152.1,225.3 152.5,225.8 153.0,226.3 153.4,226.7 153.9,227.2 154.4,227.6 154.8,228.0 155.3,228.4 155.7,228.8 156.2,229.2 156.7,229.6 157.1,229.9 157.6,230.2 158.1,230.6 158.5,230.9 159.0,231.1 159.4,231.4 159.9,231.7 160.4,231.9 160.8,232.2 161.3,232.4 161.7,232.6 162.2,232.8 162.7,232.9 163.1,233.1 163.6,233.2 164.0,233.4 164.5,233.5 165.0,233.6 165.4,233.7 165.9,233.8 166.4,233.8 166.8,233.9 167.3,233.9 167.7,234.0 168.2,234.0 168.7,234.0 169.1,234.0 169.6,234.0 170.0,234.0 170.5,234.0 171.0,233.9 171.4,233.9 171.9,233.9 172.3,233.8 172.8,233.7 173.3,233.7 173.7,233.6 174.2,233.5 174.7,233.5 175.1,233.4 175.6,233.3 176.0,233.2 176.5,233.1 177.0,233.0 177.4,233.0 177.9,232.9 178.3,232.8 178.8,232.7 179.3,232.6 179.7,232.5 180.2,232.4 180.7,232.3 181.1,232.2 181.6,232.1 182.0,232.1 182.5,232.0 183.0,231.9 183.4,231.8 183.9,231.8 184.3,231.7 184.8,231.6 185.3,231.6 185.7,231.5 186.2,231.5 186.6,231.4 187.1,231.4 187.6,231.4 188.0,231.3 188.5,231.3 189.0,231.3 189.4,231.3 189.9,231.3 190.3,231.2 190.8,231.2 191.3,231.3 191.7,231.3 192.2,231.3 192.6,231.3 193.1,231.3 193.6,231.4 194.0,231.4 194.5,231.4 194.9,231.5 195.4,231.5 195.9,231.6 196.3,231.6 196.8,231.7 197.3,231.7 197.7,231.8 198.2,231.9 198.6,231.9 199.1,232.0 199.6,232.1 200.0,232.2 200.5,232.2 200.9,232.3 201.4,232.4 201.9,232.5 202.3,232.6 202.8,232.6 203.2,232.7 203.7,232.8 204.2,232.9 204.6,233.0 205.1,233.0 205.6,233.1 206.0,233.2 206.5,233.2 206.9,233.3 207.4,233.4 207.9,233.5 208.3,233.5 208.8,233.6 209.2,233.6 209.7,233.7 210.2,233.7 210.6,233.8 211.1,233.8 211.6,233.9 212.0,233.9 212.5,233.9 212.9,233.9 213.4,234.0 213.9,234.0 214.3,234.0 214.8,234.0 215.2,234.0" stroke="#199e70" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="30.8,234.0 31.2,234.0 31.7,234.0 32.1,233.9 32.6,233.8 33.1,233.8 33.5,233.7 34.0,233.6 34.4,233.6 34.9,233.5 35.4,233.5 35.8,233.5 36.3,233.6 36.8,233.6 37.2,233.7 37.7,233.8 38.1,233.8 38.6,233.9 39.1,234.0 39.5,234.0 40.0,234.0 40.4,234.0 40.9,234.0 41.4,233.9 41.8,233.8 42.3,233.8 42.8,233.7 43.2,233.6 43.7,233.6 44.1,233.5 44.6,233.5 45.1,233.5 45.5,233.6 46.0,233.6 46.4,233.7 46.9,233.7 47.4,233.8 47.8,233.9 48.3,234.0 48.7,234.0 49.2,234.0 49.7,234.0 50.1,234.0 50.6,233.9 51.1,233.8 51.5,233.7 52.0,233.7 52.4,233.6 52.9,233.5 53.4,233.5 53.8,233.5 54.3,233.5 54.7,233.5 55.2,233.6 55.7,233.6 56.1,233.7 56.6,233.8 57.0,233.9 57.5,233.9 58.0,234.0 58.4,234.0 58.9,234.0 59.4,233.9 59.8,233.9 60.3,233.8 60.7,233.7 61.2,233.6 61.7,233.5 62.1,233.4 62.6,233.4 63.0,233.4 63.5,233.4 64.0,233.4 64.4,233.5 64.9,233.6 65.3,233.7 65.8,233.8 66.3,233.9 66.7,233.9 67.2,234.0 67.7,234.0 68.1,234.0 68.6,233.9 69.0,233.8 69.5,233.7 70.0,233.6 70.4,233.5 70.9,233.4 71.3,233.3 71.8,233.2 72.3,233.2 72.7,233.2 73.2,233.3 73.7,233.3 74.1,233.4 74.6,233.6 75.0,233.7 75.5,233.8 76.0,233.9 76.4,234.0 76.9,234.0 77.3,234.0 77.8,233.9 78.3,233.8 78.7,233.7 79.2,233.5 79.6,233.3 80.1,233.2 80.6,233.0 81.0,232.9 81.5,232.9 82.0,232.9 82.4,233.0 82.9,233.1 83.3,233.2 83.8,233.4 84.3,233.6 84.7,233.7 85.2,233.9 85.6,234.0 86.1,234.0 86.6,234.0 87.0,233.9 87.5,233.7 87.9,233.5 88.4,233.2 88.9,233.0 89.3,232.7 89.8,232.5 90.3,232.4 90.7,232.3 91.2,232.3 91.6,232.4 92.1,232.5 92.6,232.8 93.0,233.0 93.5,233.3 93.9,233.6 94.4,233.8 94.9,233.9 95.3,234.0 95.8,233.9 96.2,233.8 96.7,233.5 97.2,233.1 97.6,232.7 98.1,232.2 98.6,231.7 99.0,231.3 99.5,231.0 99.9,230.8 100.4,230.8 100.9,230.9 101.3,231.2 101.8,231.6 102.2,232.1 102.7,232.6 103.2,233.1 103.6,233.6 104.1,233.9 104.6,234.0 105.0,233.9 105.5,233.5 105.9,232.8 106.4,231.9 106.9,230.8 107.3,229.6 107.8,228.4 108.2,227.2 108.7,226.2 109.2,225.5 109.6,225.1 110.1,225.2 110.5,225.7 111.0,226.6 111.5,227.9 111.9,229.4 112.4,231.0 112.9,232.5 113.3,233.6 113.8,234.0 114.2,233.5 114.7,231.8 115.2,228.6 115.6,223.8 116.1,217.2 116.5,208.8 117.0,198.5 117.5,186.6 117.9,173.2 118.4,158.6 118.8,143.2 119.3,127.5 119.8,111.9 120.2,97.1 120.7,83.4 121.2,71.4 121.6,61.6 122.1,54.3 122.5,49.8 123.0,48.3 123.5,49.8 123.9,54.3 124.4,61.6 124.8,71.4 125.3,83.4 125.8,97.1 126.2,111.9 126.7,127.5 127.2,143.2 127.6,158.6 128.1,173.2 128.5,186.6 129.0,198.5 129.5,208.8 129.9,217.2 130.4,223.8 130.8,228.6 131.3,231.8 131.8,233.5 132.2,234.0 132.7,233.6 133.1,232.5 133.6,231.0 134.1,229.4 134.5,227.9 135.0,226.6 135.5,225.7 135.9,225.2 136.4,225.1 136.8,225.5 137.3,226.2 137.8,227.2 138.2,228.4 138.7,229.6 139.1,230.8 139.6,231.9 140.1,232.8 140.5,233.5 141.0,233.9 141.4,234.0 141.9,233.9 142.4,233.6 142.8,233.1 143.3,232.6 143.8,232.1 144.2,231.6 144.7,231.2 145.1,230.9 145.6,230.8 146.1,230.8 146.5,231.0 147.0,231.3 147.4,231.7 147.9,232.2 148.4,232.7 148.8,233.1 149.3,233.5 149.7,233.8 150.2,233.9 150.7,234.0 151.1,233.9 151.6,233.8 152.1,233.6 152.5,233.3 153.0,233.0 153.4,232.8 153.9,232.5 154.4,232.4 154.8,232.3 155.3,232.3 155.7,232.4 156.2,232.5 156.7,232.7 157.1,233.0 157.6,233.2 158.1,233.5 158.5,233.7 159.0,233.9 159.4,234.0 159.9,234.0 160.4,234.0 160.8,233.9 161.3,233.7 161.7,233.6 162.2,233.4 162.7,233.2 163.1,233.1 163.6,233.0 164.0,232.9 164.5,232.9 165.0,232.9 165.4,233.0 165.9,233.2 166.4,233.3 166.8,233.5 167.3,233.7 167.7,233.8 168.2,233.9 168.7,234.0 169.1,234.0 169.6,234.0 170.0,233.9 170.5,233.8 171.0,233.7 171.4,233.6 171.9,233.4 172.3,233.3 172.8,233.3 173.3,233.2 173.7,233.2 174.2,233.2 174.7,233.3 175.1,233.4 175.6,233.5 176.0,233.6 176.5,233.7 177.0,233.8 177.4,233.9 177.9,234.0 178.3,234.0 178.8,234.0 179.3,233.9 179.7,233.9 180.2,233.8 180.7,233.7 181.1,233.6 181.6,233.5 182.0,233.4 182.5,233.4 183.0,233.4 183.4,233.4 183.9,233.4 184.3,233.5 184.8,233.6 185.3,233.7 185.7,233.8 186.2,233.9 186.6,233.9 187.1,234.0 187.6,234.0 188.0,234.0 188.5,233.9 189.0,233.9 189.4,233.8 189.9,233.7 190.3,233.6 190.8,233.6 191.3,233.5 191.7,233.5 192.2,233.5 192.6,233.5 193.1,233.5 193.6,233.6 194.0,233.7 194.5,233.7 194.9,233.8 195.4,233.9 195.9,234.0 196.3,234.0 196.8,234.0 197.3,234.0 197.7,234.0 198.2,233.9 198.6,233.8 199.1,233.7 199.6,233.7 200.0,233.6 200.5,233.6 200.9,233.5 201.4,233.5 201.9,233.5 202.3,233.6 202.8,233.6 203.2,233.7 203.7,233.8 204.2,233.8 204.6,233.9 205.1,234.0 205.6,234.0 206.0,234.0 206.5,234.0 206.9,234.0 207.4,233.9 207.9,233.8 208.3,233.8 208.8,233.7 209.2,233.6 209.7,233.6 210.2,233.5 210.6,233.5 211.1,233.5 211.6,233.6 212.0,233.6 212.5,233.7 212.9,233.8 213.4,233.8 213.9,233.9 214.3,234.0 214.8,234.0 215.2,234.0" stroke="#3987e5" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="135.0" y="62.6" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">10 terms</text>
<text x="211.6" y="187.6" fill="#199e70" font-size="16" font-weight="700" text-anchor="end" opacity="1.00">2 terms</text>
<text x="30.8" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<text x="123.0" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">L</tspan><tspan>/2</tspan></text>
<text x="215.2" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">L</tspan></text>
<text x="370.0" y="20.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">relative probability</text>
<polyline points="272.0,234.0 468.0,234.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="272.0,64.5 468.0,64.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="4 4"/>
<polygon points="279.5,234.0 279.5,64.5 293.7,64.5 293.7,234.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<text x="286.6" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">1</text>
<circle cx="307.4" cy="234.0" r="3.4" fill="#d95926"/>
<text x="307.4" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">2</text>
<polygon points="321.2,234.0 321.2,64.5 335.4,64.5 335.4,234.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<text x="328.3" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">3</text>
<circle cx="349.1" cy="234.0" r="3.4" fill="#d95926"/>
<text x="349.1" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">4</text>
<polygon points="362.9,234.0 362.9,64.5 377.1,64.5 377.1,234.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<text x="370.0" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">5</text>
<circle cx="390.9" cy="234.0" r="3.4" fill="#d95926"/>
<text x="390.9" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">6</text>
<polygon points="404.6,234.0 404.6,64.5 418.8,64.5 418.8,234.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<text x="411.7" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">7</text>
<circle cx="432.6" cy="234.0" r="3.4" fill="#d95926"/>
<text x="432.6" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">8</text>
<polygon points="446.3,234.0 446.3,64.5 460.5,64.5 460.5,234.0" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<text x="453.4" y="256.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">9</text>
<text x="370.0" y="276.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan></text>
<text x="264.0" y="69.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1</text>
</svg>
<figcaption><b>그림 12.</b> 왼쪽은 홀수 <i>n</i>의 eigenfunction을 작은 <i>n</i>부터 같은 크기로 더해 normalize한 |<i>ψ</i>|<sup>2</sup>이다. 더하는 항이 많을수록 <i>L</i>/2에 모인다. 오른쪽은 energy eigenstate <i>n</i>에서 발견될 상대 확률이다. (직접 그림)</figcaption>
</figure></div>

**3단계. 상대 확률과 시간에 따른 변화**

각 energy eigenstate에서 발견될 확률은 $\lvert c_n\rvert^2$에 비례한다. 시간이 지나면 계수마다 $e^{-iE_nt/\hbar}$가 곱해지는데, 이 phase는 크기를 바꾸지 않으므로 상대 확률은 변하지 않는다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{gathered}P_1:P_2:P_3:P_4:P_5:\cdots=1:0:1:0:1:\cdots\\\psi(x,t)\propto\sum_{n=1,3,5,\cdots}(-1)^{(n-1)/2}\sin\frac{n\pi x}L\,\exp\left(-\frac{iE_nt}\hbar\right),\qquad E_n=\frac{n^2\pi^2\hbar^2}{2mL^2}\end{gathered}}$$

처음 state를 $\delta(x-L/2)$로 잡으면 비례 상수는 $2/L$이다. 홀수 $n$이 무한히 많고 확률이 모두 같으므로 합을 1로 맞출 수는 없다. $\lvert x'\rangle$이 normalize되지 않는 ket이기 때문에 생기는 일이고, 문제에서 상대 확률을 물은 까닭도 여기에 있다.

**확인**

- 대칭성: 홀수 $n$의 $\sin(n\pi x/L)$는 $x\to L-x$로 바꾸어도 같다. 따라서 $\psi(x,t)$는 언제나 가운데에 대해 대칭이다. 처음 state와 퍼텐셜이 모두 대칭이므로 그래야 한다.
- 폭이 있는 state로 근사하기: $\delta$-function 대신 가운데에 놓인 폭 $0.02L$의 좁은 Gaussian $e^{-(x-L/2)^2/2(0.02L)^2}$으로 계수를 구하면, $P_n/P_1$은 $n=1$부터 차례로 1, 0, 0.969, 0, 0.910, 0, 0.827이다. $n$이 커지면 파장이 짧아져서 폭을 느끼므로 조금씩 줄어든다. 폭을 좁힐수록 홀수 $n$의 값이 모두 1에 가까워진다.
- 되돌아오는 시간: 홀수 $n$에서 $n^2-1=(n-1)(n+1)$은 이웃한 두 짝수의 곱이므로 8의 배수이다. 따라서 $8E_1t/\hbar=2\pi$가 되는 시각에는 모든 항의 phase가 $e^{-iE_1t/\hbar}$로 같아진다. 이 시각은 $t=mL^2/2\pi\hbar$이고, 이때 입자는 다시 $L/2$에 모인다.

</details>

---

### Problem 2.29

> **출처** — Sakurai Problem 2.29 (p.144) / 연습문제_chapter2.pdf p.2
{: .note-src}

> Consider a particle in one dimension bound to a fixed center by a $\delta$-function potential of the form
>
> $$V(x)=-\nu_0\delta(x)$$
>
> where $\nu_0$ is real and positive. Find the wave function and the binding energy of the ground state. Are there excited bound states?
{: .note-stmt}

1차원에서 입자가 다음과 같은 $\delta$-function 퍼텐셜에 의해 고정된 중심에 묶여 있다.

$$V(x)=-\nu_0\,\delta(x)$$

$\nu_0$은 양의 실수이다. Ground state의 wave function과 binding energy(결합 에너지)를 구하라. Excited bound state도 있는가?

**먼저 읽을 편.** [<span class="nb">2-5편</span>](/g/lphr6svo0euh/qm-03/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$x\ne0$에서는 $V=0$이므로 원점의 양쪽에서 따로 풀고, 원점에서 이어 붙인다.

**1단계. 원점 밖의 해**

먼 곳에서 $V=0$이므로 bound state의 에너지는 $E\lt0$이다. $\kappa=\sqrt{-2mE}/\hbar\gt0$이라고 하면 $x\ne0$에서 $u^{\prime\prime}=\kappa^2u$이고, 먼 곳에서 커지는 해를 버리면 다음이 남는다.

$$u(x)=\begin{cases}A\,e^{\kappa x}&(x\lt0)\\B\,e^{-\kappa x}&(x\gt0)\end{cases}$$

**2단계. 원점에서의 조건**

(2.186)을 $-\varepsilon$에서 $\varepsilon$까지 적분해보자.

$$-\frac{\hbar^2}{2m}\left[u^{\prime}(\varepsilon)-u^{\prime}(-\varepsilon)\right]-\nu_0\,u(0)=E\int_{-\varepsilon}^\varepsilon u\,dx$$

$u$가 유한하므로 $\varepsilon\to0$에서 오른쪽은 0이 된다. 따라서 기울기는 원점에서 다음만큼 꺾인다.

$$u^{\prime}(0^+)-u^{\prime}(0^-)=-\frac{2m\nu_0}{\hbar^2}\,u(0)$$

기울기가 유한한 크기로 꺾이므로 $u$ 자체는 원점에서 이어진다. 즉 $A=B=u(0)$이다.

**3단계. κ와 에너지**

$u^{\prime}(0^+)=-\kappa u(0)$이고 $u^{\prime}(0^-)=+\kappa u(0)$이므로(그림 13) 위의 조건은 다음과 같다.

$$-2\kappa\,u(0)=-\frac{2m\nu_0}{\hbar^2}\,u(0)$$

$u(0)\ne0$이면 $\kappa=m\nu_0/\hbar^2$이다. 에너지는 $E=-\hbar^2\kappa^2/2m=-m\nu_0^2/2\hbar^2$이다. Normalization은 $\int_{-\infty}^\infty A^2e^{-2\kappa\lvert x\rvert}dx=A^2/\kappa=1$에서 $A=\sqrt\kappa$이다.

$$\bbox[6px, border: 2px solid currentColor]{u(x)=\sqrt\kappa\,e^{-\kappa|x|},\qquad\kappa=\frac{m\nu_0}{\hbar^2},\qquad(\text{binding energy})=-E=\frac{m\nu_0^2}{2\hbar^2}}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 286" width="100%" role="img" aria-label="그림 13. δ-function 퍼텐셜의 bound state. 원점 밖에서는 지수함수로 줄어들고 원점에서 기울기가 꺾인다. 기울기가 꺾이는 크기 2κu(0)이 퍼텐셜의 세기 ν0으로 정해지므로 κ는 한 값뿐이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-29-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p2-29-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="20.0,148.2 460.0,148.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-29-currentColor)"/>
<polyline points="33.3,143.7 35.6,143.5 37.9,143.3 40.2,143.2 42.5,143.0 44.8,142.8 47.1,142.6 49.4,142.4 51.7,142.2 54.0,142.0 56.3,141.8 58.6,141.6 60.9,141.3 63.2,141.1 65.5,140.8 67.8,140.6 70.1,140.3 72.4,140.0 74.7,139.7 77.0,139.4 79.3,139.1 81.6,138.8 83.9,138.5 86.1,138.1 88.4,137.8 90.7,137.4 93.0,137.0 95.3,136.6 97.6,136.2 99.9,135.8 102.2,135.4 104.5,134.9 106.8,134.4 109.1,134.0 111.4,133.5 113.7,132.9 116.0,132.4 118.3,131.9 120.6,131.3 122.9,130.7 125.2,130.1 127.5,129.4 129.8,128.8 132.1,128.1 134.4,127.4 136.7,126.6 139.0,125.9 141.3,125.1 143.6,124.3 145.9,123.5 148.1,122.6 150.4,121.7 152.7,120.8 155.0,119.8 157.3,118.8 159.6,117.8 161.9,116.7 164.2,115.6 166.5,114.4 168.8,113.3 171.1,112.0 173.4,110.8 175.7,109.5 178.0,108.1 180.3,106.7 182.6,105.2 184.9,103.7 187.2,102.2 189.5,100.6 191.8,98.9 194.1,97.2 196.4,95.4 198.7,93.5 201.0,91.6 203.3,89.6 205.6,87.5 207.9,85.4 210.1,83.2 212.4,80.9 214.7,78.6 217.0,76.1 219.3,73.6 221.6,71.0 223.9,68.3 226.2,65.5 228.5,62.6 230.8,59.6 233.1,56.5 235.4,53.3 237.7,49.9 240.0,46.5 240.0,46.5 242.3,49.9 244.6,53.3 246.9,56.5 249.2,59.6 251.5,62.6 253.8,65.5 256.1,68.3 258.4,71.0 260.7,73.6 263.0,76.1 265.3,78.6 267.6,80.9 269.9,83.2 272.1,85.4 274.4,87.5 276.7,89.6 279.0,91.6 281.3,93.5 283.6,95.4 285.9,97.2 288.2,98.9 290.5,100.6 292.8,102.2 295.1,103.7 297.4,105.2 299.7,106.7 302.0,108.1 304.3,109.5 306.6,110.8 308.9,112.0 311.2,113.3 313.5,114.4 315.8,115.6 318.1,116.7 320.4,117.8 322.7,118.8 325.0,119.8 327.3,120.8 329.6,121.7 331.9,122.6 334.1,123.5 336.4,124.3 338.7,125.1 341.0,125.9 343.3,126.6 345.6,127.4 347.9,128.1 350.2,128.8 352.5,129.4 354.8,130.1 357.1,130.7 359.4,131.3 361.7,131.9 364.0,132.4 366.3,132.9 368.6,133.5 370.9,134.0 373.2,134.4 375.5,134.9 377.8,135.4 380.1,135.8 382.4,136.2 384.7,136.6 387.0,137.0 389.3,137.4 391.6,137.8 393.9,138.1 396.1,138.5 398.4,138.8 400.7,139.1 403.0,139.4 405.3,139.7 407.6,140.0 409.9,140.3 412.2,140.6 414.5,140.8 416.8,141.1 419.1,141.3 421.4,141.6 423.7,141.8 426.0,142.0 428.3,142.2 430.6,142.4 432.9,142.6 435.2,142.8 437.5,143.0 439.8,143.2 442.1,143.3 444.4,143.5 446.7,143.7" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="240.0,148.2 240.0,241.9" stroke="#d95926" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-29-d95926)"/>
<text x="252.0" y="211.3" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">V</tspan><tspan> = −</tspan><tspan font-style="italic">ν</tspan><tspan dy="4.5" font-size="11.5">0</tspan><tspan dy="-4.5" font-style="italic">δ</tspan><tspan>(</tspan><tspan font-style="italic">x</tspan><tspan>)</tspan></text>
<polyline points="240.0,46.5 178.7,140.1" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" stroke-dasharray="5 4"/>
<polyline points="240.0,46.5 301.3,140.1" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" stroke-dasharray="5 4"/>
<text x="220.0" y="40.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>slope +</tspan><tspan font-style="italic">κu</tspan><tspan>(0)</tspan></text>
<text x="260.0" y="40.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>slope −</tspan><tspan font-style="italic">κu</tspan><tspan>(0)</tspan></text>
<polyline points="306.7,148.2 306.7,110.8" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="3 3"/>
<text x="306.7" y="169.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>1/</tspan><tspan font-style="italic">κ</tspan></text>
<text x="343.3" y="111.6" fill="#3987e5" font-size="18" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">e</tspan><tspan dy="-7.6" font-size="13.0" font-style="italic">−κ|x|</tspan></text>
<text x="456.7" y="169.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
</svg>
<figcaption><b>그림 13.</b> <i>δ</i>-function 퍼텐셜의 bound state. 원점 밖에서는 지수함수로 줄어들고 원점에서 기울기가 꺾인다. 기울기가 꺾이는 크기 2<i>κu</i>(0)이 퍼텐셜의 세기 <i>ν</i><sub>0</sub>으로 정해지므로 <i>κ</i>는 한 값뿐이다. (직접 그림)</figcaption>
</figure></div>

**4단계. Excited bound state**

Excited bound state는 없다. 1단계에서 $E\lt0$인 모든 해를 생각했고, 원점에서의 연속 조건은 $A=B$를 요구한다. 이때 $u(0)\ne0$이면 $\kappa$는 위의 한 값뿐이다. $u(0)=0$이면 $A=B=0$이 되어 해가 아니다. 원점에서 0이 되는 홀함수도 여기에 들어간다. 홀함수는 $\delta$-function이 있는 자리에서 0이므로 퍼텐셜을 전혀 느끼지 못하고, free particle과 같아져서 묶일 수 없다.

**확인**

- 단위: $\delta(x)$의 단위가 길이의 역수이므로 $\nu_0$의 단위는 에너지와 길이의 곱이다. 따라서 $\hbar^2/m\nu_0$은 길이이고 $m\nu_0^2/\hbar^2$은 에너지이다.
- Expectation value: 운동 에너지와 퍼텐셜 에너지를 따로 구해 더해도 같은 값이 나온다.

  $$\begin{aligned}\langle T\rangle&=\frac{\hbar^2}{2m}\int_{-\infty}^\infty\lvert u^{\prime}\rvert^2dx=\frac{\hbar^2\kappa^2}{2m}=\frac{m\nu_0^2}{2\hbar^2}\\\langle V\rangle&=-\nu_0\,\lvert u(0)\rvert^2=-\nu_0\kappa=-\frac{m\nu_0^2}{\hbar^2}\end{aligned}$$

- 좁은 우물의 극한: $\delta$-function 대신 폭이 $2a$이고 깊이가 $\nu_0/2a$인 우물의 ground state 에너지를 수치로 구하고 $a$를 줄여보자. $\hbar=m=\nu_0=1$로 놓으면 답은 $-0.5$이다. $a=0.5$, $0.1$, $0.01$, $0.001$에서 구한 값은 $-0.308$, $-0.442$, $-0.4934$, $-0.4993$으로 $-0.5$에 가까워진다. 네 경우 모두 bound state는 하나뿐이다.

</details>

---

### Problem 2.35

> **출처** — Sakurai Problem 2.35 (p.146) / 연습문제_chapter2.pdf p.2
{: .note-src}

> Derive an expression for the density of free-particle states in *two* dimensions, normalized with periodic boundary conditions inside a box of side length $L$.
{: .note-stmt}

*2차원*에서 움직이는 free particle의 density of states(상태 밀도)를 나타내는 식을 유도하라. State는 한 변의 길이가 $L$인 상자 안에서 periodic boundary condition(주기적 경계조건)으로 normalize한다.

**먼저 읽을 편.** [<span class="nb">2-6편</span>](/g/lphr6svo0euh/qm-04/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

<span class="nb">2-6편</span>에서 (2.214)를 얻은 방법을 그대로 쓰되, 3차원의 shell(껍질)을 2차원의 고리로 바꾼다.

**1단계. State와 격자점**

2차원에서도 separation of variables(변수 분리)로 plane wave를 얻는다. 상자의 넓이가 $L^2$이므로 normalization 상수는 $1/L$이다.

$$u_E(\mathbf x)=\frac1L\,e^{i(k_xx+k_yy)},\qquad k_x=\frac{2\pi}Ln_x,\quad k_y=\frac{2\pi}Ln_y,\qquad E=\frac{\hbar^2k^2}{2m}$$

$n_x$와 $n_y$는 모든 정수이고 $k^2=k_x^2+k_y^2$이다. 따라서 2차원 $k$-space의 격자점 하나가 state 하나이고, state 하나가 차지하는 넓이는 $(2\pi/L)^2$이다.

**2단계. 고리 안의 state 수**

에너지가 $E$와 $E+dE$ 사이인 state는 반지름이 $k$와 $k+dk$인 두 원 사이의 고리에 들어 있다(그림 14). 고리의 넓이 $2\pi k\,dk$를 state 하나가 차지하는 넓이로 나누면 state 수가 된다.

$$dN=\frac{2\pi k\,dk}{(2\pi/L)^2}=\frac{L^2}{2\pi}\,k\,dk$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 330" width="100%" role="img" aria-label="그림 14. 2차원 k-space의 격자점과 고리. 반지름이 k와 k + dk인 두 원 사이의 넓이를 state 하나가 차지하는 넓이 (2π/L)2으로 나누면 고리 안의 state 수가 된다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-35-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<path d="M263.3,168.0 L263.2,162.7 L262.8,157.4 L262.1,152.1 L261.1,146.9 L259.9,141.8 L258.4,136.7 L256.6,131.7 L254.6,126.8 L252.3,122.0 L249.8,117.3 L247.0,112.8 L244.0,108.4 L240.8,104.2 L237.3,100.2 L233.7,96.3 L229.8,92.7 L225.8,89.2 L221.6,86.0 L217.2,83.0 L212.7,80.2 L208.0,77.7 L203.2,75.4 L198.3,73.4 L193.3,71.6 L188.2,70.1 L183.1,68.9 L177.9,67.9 L172.6,67.2 L167.3,66.8 L162.0,66.7 L156.7,66.8 L151.4,67.2 L146.1,67.9 L140.9,68.9 L135.8,70.1 L130.7,71.6 L125.7,73.4 L120.8,75.4 L116.0,77.7 L111.3,80.2 L106.8,83.0 L102.4,86.0 L98.2,89.2 L94.2,92.7 L90.3,96.3 L86.7,100.2 L83.2,104.2 L80.0,108.4 L77.0,112.8 L74.2,117.3 L71.7,122.0 L69.4,126.8 L67.4,131.7 L65.6,136.7 L64.1,141.8 L62.9,146.9 L61.9,152.1 L61.2,157.4 L60.8,162.7 L60.7,168.0 L60.8,173.3 L61.2,178.6 L61.9,183.9 L62.9,189.1 L64.1,194.2 L65.6,199.3 L67.4,204.3 L69.4,209.2 L71.7,214.0 L74.2,218.7 L77.0,223.2 L80.0,227.6 L83.2,231.8 L86.7,235.8 L90.3,239.7 L94.2,243.3 L98.2,246.8 L102.4,250.0 L106.8,253.0 L111.3,255.8 L116.0,258.3 L120.8,260.6 L125.7,262.6 L130.7,264.4 L135.8,265.9 L140.9,267.1 L146.1,268.1 L151.4,268.8 L156.7,269.2 L162.0,269.3 L167.3,269.2 L172.6,268.8 L177.9,268.1 L183.1,267.1 L188.2,265.9 L193.3,264.4 L198.3,262.6 L203.2,260.6 L208.0,258.3 L212.7,255.8 L217.2,253.0 L221.6,250.0 L225.8,246.8 L229.8,243.3 L233.7,239.7 L237.3,235.8 L240.8,231.8 L244.0,227.6 L247.0,223.2 L249.8,218.7 L252.3,214.0 L254.6,209.2 L256.6,204.3 L258.4,199.3 L259.9,194.2 L261.1,189.1 L262.1,183.9 L262.8,178.6 L263.2,173.3 L263.3,168.0 Z M243.1,168.0 L243.0,163.8 L242.6,159.5 L242.1,155.3 L241.3,151.1 L240.3,147.0 L239.1,142.9 L237.7,138.9 L236.1,135.0 L234.2,131.2 L232.2,127.5 L230.0,123.8 L227.6,120.4 L225.0,117.0 L222.2,113.8 L219.3,110.7 L216.2,107.8 L213.0,105.0 L209.6,102.4 L206.2,100.0 L202.5,97.8 L198.8,95.8 L195.0,93.9 L191.1,92.3 L187.1,90.9 L183.0,89.7 L178.9,88.7 L174.7,87.9 L170.5,87.4 L166.2,87.0 L162.0,86.9 L157.8,87.0 L153.5,87.4 L149.3,87.9 L145.1,88.7 L141.0,89.7 L136.9,90.9 L132.9,92.3 L129.0,93.9 L125.2,95.8 L121.5,97.8 L117.8,100.0 L114.4,102.4 L111.0,105.0 L107.8,107.8 L104.7,110.7 L101.8,113.8 L99.0,117.0 L96.4,120.4 L94.0,123.8 L91.8,127.5 L89.8,131.2 L87.9,135.0 L86.3,138.9 L84.9,142.9 L83.7,147.0 L82.7,151.1 L81.9,155.3 L81.4,159.5 L81.0,163.8 L80.9,168.0 L81.0,172.2 L81.4,176.5 L81.9,180.7 L82.7,184.9 L83.7,189.0 L84.9,193.1 L86.3,197.1 L87.9,201.0 L89.8,204.8 L91.8,208.5 L94.0,212.2 L96.4,215.6 L99.0,219.0 L101.8,222.2 L104.7,225.3 L107.8,228.2 L111.0,231.0 L114.4,233.6 L117.8,236.0 L121.5,238.2 L125.2,240.2 L129.0,242.1 L132.9,243.7 L136.9,245.1 L141.0,246.3 L145.1,247.3 L149.3,248.1 L153.5,248.6 L157.8,249.0 L162.0,249.1 L166.2,249.0 L170.5,248.6 L174.7,248.1 L178.9,247.3 L183.0,246.3 L187.1,245.1 L191.1,243.7 L195.0,242.1 L198.8,240.2 L202.5,238.2 L206.2,236.0 L209.6,233.6 L213.0,231.0 L216.2,228.2 L219.3,225.3 L222.2,222.2 L225.0,219.0 L227.6,215.6 L230.0,212.2 L232.2,208.5 L234.2,204.8 L236.1,201.0 L237.7,197.1 L239.1,193.1 L240.3,189.0 L241.3,184.9 L242.1,180.7 L242.6,176.5 L243.0,172.2 L243.1,168.0 Z" fill="#d95926" fill-opacity="0.22" fill-rule="evenodd"/>
<polygon points="243.1,168.0 243.0,163.8 242.6,159.5 242.1,155.3 241.3,151.1 240.3,147.0 239.1,142.9 237.7,138.9 236.1,135.0 234.2,131.2 232.2,127.5 230.0,123.8 227.6,120.4 225.0,117.0 222.2,113.8 219.3,110.7 216.2,107.8 213.0,105.0 209.6,102.4 206.2,100.0 202.5,97.8 198.8,95.8 195.0,93.9 191.1,92.3 187.1,90.9 183.0,89.7 178.9,88.7 174.7,87.9 170.5,87.4 166.2,87.0 162.0,86.9 157.8,87.0 153.5,87.4 149.3,87.9 145.1,88.7 141.0,89.7 136.9,90.9 132.9,92.3 129.0,93.9 125.2,95.8 121.5,97.8 117.8,100.0 114.4,102.4 111.0,105.0 107.8,107.8 104.7,110.7 101.8,113.8 99.0,117.0 96.4,120.4 94.0,123.8 91.8,127.5 89.8,131.2 87.9,135.0 86.3,138.9 84.9,142.9 83.7,147.0 82.7,151.1 81.9,155.3 81.4,159.5 81.0,163.8 80.9,168.0 81.0,172.2 81.4,176.5 81.9,180.7 82.7,184.9 83.7,189.0 84.9,193.1 86.3,197.1 87.9,201.0 89.8,204.8 91.8,208.5 94.0,212.2 96.4,215.6 99.0,219.0 101.8,222.2 104.7,225.3 107.8,228.2 111.0,231.0 114.4,233.6 117.8,236.0 121.5,238.2 125.2,240.2 129.0,242.1 132.9,243.7 136.9,245.1 141.0,246.3 145.1,247.3 149.3,248.1 153.5,248.6 157.8,249.0 162.0,249.1 166.2,249.0 170.5,248.6 174.7,248.1 178.9,247.3 183.0,246.3 187.1,245.1 191.1,243.7 195.0,242.1 198.8,240.2 202.5,238.2 206.2,236.0 209.6,233.6 213.0,231.0 216.2,228.2 219.3,225.3 222.2,222.2 225.0,219.0 227.6,215.6 230.0,212.2 232.2,208.5 234.2,204.8 236.1,201.0 237.7,197.1 239.1,193.1 240.3,189.0 241.3,184.9 242.1,180.7 242.6,176.5 243.0,172.2 243.1,168.0" stroke="#d95926" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polygon points="263.3,168.0 263.2,162.7 262.8,157.4 262.1,152.1 261.1,146.9 259.9,141.8 258.4,136.7 256.6,131.7 254.6,126.8 252.3,122.0 249.8,117.3 247.0,112.8 244.0,108.4 240.8,104.2 237.3,100.2 233.7,96.3 229.8,92.7 225.8,89.2 221.6,86.0 217.2,83.0 212.7,80.2 208.0,77.7 203.2,75.4 198.3,73.4 193.3,71.6 188.2,70.1 183.1,68.9 177.9,67.9 172.6,67.2 167.3,66.8 162.0,66.7 156.7,66.8 151.4,67.2 146.1,67.9 140.9,68.9 135.8,70.1 130.7,71.6 125.7,73.4 120.8,75.4 116.0,77.7 111.3,80.2 106.8,83.0 102.4,86.0 98.2,89.2 94.2,92.7 90.3,96.3 86.7,100.2 83.2,104.2 80.0,108.4 77.0,112.8 74.2,117.3 71.7,122.0 69.4,126.8 67.4,131.7 65.6,136.7 64.1,141.8 62.9,146.9 61.9,152.1 61.2,157.4 60.8,162.7 60.7,168.0 60.8,173.3 61.2,178.6 61.9,183.9 62.9,189.1 64.1,194.2 65.6,199.3 67.4,204.3 69.4,209.2 71.7,214.0 74.2,218.7 77.0,223.2 80.0,227.6 83.2,231.8 86.7,235.8 90.3,239.7 94.2,243.3 98.2,246.8 102.4,250.0 106.8,253.0 111.3,255.8 116.0,258.3 120.8,260.6 125.7,262.6 130.7,264.4 135.8,265.9 140.9,267.1 146.1,268.1 151.4,268.8 156.7,269.2 162.0,269.3 167.3,269.2 172.6,268.8 177.9,268.1 183.1,267.1 188.2,265.9 193.3,264.4 198.3,262.6 203.2,260.6 208.0,258.3 212.7,255.8 217.2,253.0 221.6,250.0 225.8,246.8 229.8,243.3 233.7,239.7 237.3,235.8 240.8,231.8 244.0,227.6 247.0,223.2 249.8,218.7 252.3,214.0 254.6,209.2 256.6,204.3 258.4,199.3 259.9,194.2 261.1,189.1 262.1,183.9 262.8,178.6 263.2,173.3 263.3,168.0" stroke="#d95926" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="10.0,168.0 314.0,168.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-35-currentColor)"/>
<polyline points="162.0,320.0 162.0,16.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-35-currentColor)"/>
<polygon points="121.5,208.5 141.7,208.5 141.7,188.3 121.5,188.3" stroke="#199e70" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.45"/>
<circle cx="40.4" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="40.4" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="40.4" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="40.4" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="40.4" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="60.7" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="80.9" cy="249.1" r="2.8" fill="#3987e5"/>
<circle cx="80.9" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="80.9" cy="208.5" r="3.8" fill="#d95926"/>
<circle cx="80.9" cy="188.3" r="3.8" fill="#d95926"/>
<circle cx="80.9" cy="168.0" r="3.8" fill="#d95926"/>
<circle cx="80.9" cy="147.7" r="3.8" fill="#d95926"/>
<circle cx="80.9" cy="127.5" r="3.8" fill="#d95926"/>
<circle cx="80.9" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="80.9" cy="86.9" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="249.1" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="228.8" r="3.8" fill="#d95926"/>
<circle cx="101.2" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="107.2" r="3.8" fill="#d95926"/>
<circle cx="101.2" cy="86.9" r="2.8" fill="#3987e5"/>
<circle cx="101.2" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="289.6" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="249.1" r="3.8" fill="#d95926"/>
<circle cx="121.5" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="86.9" r="3.8" fill="#d95926"/>
<circle cx="121.5" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="121.5" cy="46.4" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="289.6" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="249.1" r="3.8" fill="#d95926"/>
<circle cx="141.7" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="86.9" r="3.8" fill="#d95926"/>
<circle cx="141.7" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="141.7" cy="46.4" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="289.6" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="249.1" r="3.8" fill="#d95926"/>
<circle cx="162.0" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="86.9" r="3.8" fill="#d95926"/>
<circle cx="162.0" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="162.0" cy="46.4" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="289.6" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="249.1" r="3.8" fill="#d95926"/>
<circle cx="182.3" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="86.9" r="3.8" fill="#d95926"/>
<circle cx="182.3" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="182.3" cy="46.4" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="289.6" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="249.1" r="3.8" fill="#d95926"/>
<circle cx="202.5" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="86.9" r="3.8" fill="#d95926"/>
<circle cx="202.5" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="202.5" cy="46.4" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="269.3" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="249.1" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="228.8" r="3.8" fill="#d95926"/>
<circle cx="222.8" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="107.2" r="3.8" fill="#d95926"/>
<circle cx="222.8" cy="86.9" r="2.8" fill="#3987e5"/>
<circle cx="222.8" cy="66.7" r="2.8" fill="#3987e5"/>
<circle cx="243.1" cy="249.1" r="2.8" fill="#3987e5"/>
<circle cx="243.1" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="243.1" cy="208.5" r="3.8" fill="#d95926"/>
<circle cx="243.1" cy="188.3" r="3.8" fill="#d95926"/>
<circle cx="243.1" cy="168.0" r="3.8" fill="#d95926"/>
<circle cx="243.1" cy="147.7" r="3.8" fill="#d95926"/>
<circle cx="243.1" cy="127.5" r="3.8" fill="#d95926"/>
<circle cx="243.1" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="243.1" cy="86.9" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="228.8" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="127.5" r="2.8" fill="#3987e5"/>
<circle cx="263.3" cy="107.2" r="2.8" fill="#3987e5"/>
<circle cx="283.6" cy="208.5" r="2.8" fill="#3987e5"/>
<circle cx="283.6" cy="188.3" r="2.8" fill="#3987e5"/>
<circle cx="283.6" cy="168.0" r="2.8" fill="#3987e5"/>
<circle cx="283.6" cy="147.7" r="2.8" fill="#3987e5"/>
<circle cx="283.6" cy="127.5" r="2.8" fill="#3987e5"/>
<polyline points="162.0,168.0 205.0,99.3" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.95" fill="none" marker-end="url(#ah-gqm-p2-35-currentColor)"/>
<text x="174.6" y="125.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">k</tspan></text>
<text x="312.0" y="190.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">k</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan></text>
<text x="172.0" y="29.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">k</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan></text>
<text x="330.0" y="96.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">ring</text>
<text x="330.0" y="119.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>area 2π</tspan><tspan font-style="italic">k</tspan><tspan> </tspan><tspan font-style="italic">dk</tspan></text>
<text x="330.0" y="172.0" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">cell</text>
<text x="330.0" y="195.0" fill="#199e70" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>area (2π/</tspan><tspan font-style="italic">L</tspan><tspan>)</tspan><tspan dy="-6.7" font-size="11.5">2</tspan></text>
</svg>
<figcaption><b>그림 14.</b> 2차원 <i>k</i>-space의 격자점과 고리. 반지름이 <i>k</i>와 <i>k</i> + <i>dk</i>인 두 원 사이의 넓이를 state 하나가 차지하는 넓이 (2π/<i>L</i>)<sup>2</sup>으로 나누면 고리 안의 state 수가 된다. (직접 그림)</figcaption>
</figure></div>

**3단계. 에너지로 바꾸기**

$E=\hbar^2k^2/2m$을 미분하면 $dE=\hbar^2k\,dk/m$이므로 $k\,dk=m\,dE/\hbar^2$이다. 이를 대입하면 $k$가 남지 않는다.

$$\bbox[6px, border: 2px solid currentColor]{\frac{dN}{dE}=\frac{mL^2}{2\pi\hbar^2}\qquad(E\gt0)}$$

즉 2차원의 density of states는 에너지와 관계없는 상수이다. $E\lt0$인 state는 없으므로 그때의 값은 0이다. 운동량의 방향까지 구별하려면 각도 $d\phi$에 해당하는 몫 $d\phi/2\pi$를 곱하여 $dN=\frac{mL^2}{4\pi^2\hbar^2}\,dE\,d\phi$로 쓴다.

**확인**

- 단위: $\hbar^2/mL^2$의 단위는 에너지이다. 따라서 답의 단위는 에너지의 역수이고, $dN/dE$의 단위와 같다.
- <span class="nb">2-6편</span>의 다른 방법: 강의의 손글씨처럼 (1.264)에서 출발할 수도 있다. 2차원에서는 단위 넓이와 단위 $k$-space 넓이마다 state가 $(1/2\pi)^2$개 있다. 여기에 고리의 넓이와 상자의 넓이를 곱하면 같은 답이 나온다.

  $$\frac{dN}{dE}=\left(\frac1{2\pi}\right)^2\cdot2\pi k\,\frac{dk}{dE}\cdot L^2=\frac{L^2}{2\pi}\cdot\frac m{\hbar^2}$$

- 직접 세기: 답을 적분하면 에너지가 $E$ 이하인 state의 수는 $mL^2E/2\pi\hbar^2=\pi n^2$이어야 한다. 반지름이 $n=10$인 원 안에는 격자점이 317개 있고 $\pi n^2$은 314.2이다. $n=30$이면 2,821개와 2,827.4이다.

**차원에 따른 비교**

1차원에서는 반지름이 $k$인 구면에 해당하는 것이 $+k$와 $-k$의 두 점이므로 $dN=2\,dk/(2\pi/L)$이다. 여기에 $dk=\sqrt{m/2\hbar^2E}\,dE$를 넣고 세 경우를 나란히 쓰면 다음과 같다.

$$\frac{dN}{dE}=\begin{cases}\dfrac L{\pi\hbar}\sqrt{\dfrac m{2E}}&(1\text{차원})\\[2ex]\dfrac{mL^2}{2\pi\hbar^2}&(2\text{차원})\\[2ex]\dfrac{m^{3/2}E^{1/2}L^3}{\sqrt2\,\pi^2\hbar^3}&(3\text{차원})\end{cases}$$

$d$차원에서 shell의 크기는 $k^{d-1}$에 비례하고 두께 $dk$는 $1/k$에 비례하므로, density of states는 $k^{d-2}$ 즉 $E^{(d-2)/2}$에 비례한다. 2차원에서는 고리가 길어지는 효과와 얇아지는 효과가 정확히 지워져서 상수가 된다(그림 15).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 268" width="100%" role="img" aria-label="그림 15. 차원에 따른 density of states의 모양. 세 곡선을 한 점에서 만나도록 크기를 맞추어 그렸으므로 곡선의 모양만 비교한다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-35-dims-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="60.8,20.0 62.9,29.5 65.1,37.8 67.2,45.1 69.3,51.6 71.4,57.4 73.6,62.6 75.7,67.4 77.8,71.7 80.0,75.7 82.1,79.4 84.2,82.9 86.4,86.0 88.5,89.0 90.6,91.8 92.7,94.4 94.9,96.9 97.0,99.2 99.1,101.4 101.3,103.5 103.4,105.5 105.5,107.3 107.7,109.1 109.8,110.8 111.9,112.5 114.0,114.0 116.2,115.5 118.3,116.9 120.4,118.3 122.6,119.6 124.7,120.9 126.8,122.1 129.0,123.3 131.1,124.4 133.2,125.5 135.3,126.6 137.5,127.6 139.6,128.6 141.7,129.6 143.9,130.5 146.0,131.4 148.1,132.3 150.3,133.1 152.4,134.0 154.5,134.8 156.6,135.6 158.8,136.3 160.9,137.1 163.0,137.8 165.2,138.5 167.3,139.2 169.4,139.8 171.6,140.5 173.7,141.1 175.8,141.7 177.9,142.3 180.1,142.9 182.2,143.5 184.3,144.1 186.5,144.6 188.6,145.2 190.7,145.7 192.9,146.2 195.0,146.7 197.1,147.2 199.2,147.7 201.4,148.2 203.5,148.7 205.6,149.1 207.8,149.6 209.9,150.0 212.0,150.5 214.2,150.9 216.3,151.3 218.4,151.7 220.5,152.1 222.7,152.5 224.8,152.9 226.9,153.3 229.1,153.7 231.2,154.0 233.3,154.4 235.5,154.8 237.6,155.1 239.7,155.5 241.8,155.8 244.0,156.1 246.1,156.5 248.2,156.8 250.4,157.1 252.5,157.4 254.6,157.7 256.8,158.1 258.9,158.4 261.0,158.7 263.1,158.9 265.3,159.2 267.4,159.5 269.5,159.8 271.7,160.1 273.8,160.4 275.9,160.6 278.1,160.9 280.2,161.2 282.3,161.4 284.4,161.7 286.6,161.9 288.7,162.2 290.8,162.4 293.0,162.7 295.1,162.9 297.2,163.1 299.4,163.4 301.5,163.6 303.6,163.8 305.7,164.1 307.9,164.3 310.0,164.5 312.1,164.7 314.3,164.9 316.4,165.1 318.5,165.4 320.7,165.6 322.8,165.8 324.9,166.0 327.0,166.2 329.2,166.4 331.3,166.6 333.4,166.8 335.6,167.0 337.7,167.1 339.8,167.3 342.0,167.5 344.1,167.7 346.2,167.9 348.3,168.1 350.5,168.2 352.6,168.4 354.7,168.6 356.9,168.8 359.0,168.9" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="40.0,133.0 359.0,133.0" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="40.0,220.0 40.0,218.8 40.1,217.5 40.2,216.3 40.4,215.1 40.6,213.8 40.8,212.6 41.1,211.4 41.4,210.1 41.8,208.9 42.2,207.7 42.7,206.4 43.2,205.2 43.7,204.0 44.3,202.7 45.0,201.5 45.7,200.3 46.4,199.0 47.2,197.8 48.0,196.6 48.9,195.3 49.8,194.1 50.7,192.9 51.7,191.6 52.8,190.4 53.8,189.1 55.0,187.9 56.1,186.7 57.4,185.4 58.6,184.2 59.9,183.0 61.3,181.7 62.7,180.5 64.1,179.3 65.6,178.0 67.1,176.8 68.7,175.6 70.3,174.3 72.0,173.1 73.7,171.9 75.4,170.6 77.2,169.4 79.1,168.2 81.0,166.9 82.9,165.7 84.9,164.5 86.9,163.2 88.9,162.0 91.0,160.8 93.2,159.5 95.4,158.3 97.6,157.1 99.9,155.8 102.2,154.6 104.6,153.4 107.0,152.1 109.5,150.9 112.0,149.7 114.5,148.4 117.1,147.2 119.8,146.0 122.4,144.7 125.2,143.5 127.9,142.3 130.7,141.0 133.6,139.8 136.5,138.6 139.4,137.3 142.4,136.1 145.5,134.9 148.5,133.6 151.7,132.4 154.8,131.2 158.1,129.9 161.3,128.7 164.6,127.4 168.0,126.2 171.3,125.0 174.8,123.7 178.3,122.5 181.8,121.3 185.3,120.0 189.0,118.8 192.6,117.6 196.3,116.3 200.1,115.1 203.8,113.9 207.7,112.6 211.6,111.4 215.5,110.2 219.4,108.9 223.4,107.7 227.5,106.5 231.6,105.2 235.7,104.0 239.9,102.8 244.2,101.5 248.4,100.3 252.8,99.1 257.1,97.8 261.5,96.6 266.0,95.4 270.5,94.1 275.0,92.9 279.6,91.7 284.2,90.4 288.9,89.2 293.6,88.0 298.4,86.7 303.2,85.5 308.0,84.3 312.9,83.0 317.9,81.8 322.9,80.6 327.9,79.3 333.0,78.1 338.1,76.9 343.2,75.6 348.5,74.4 353.7,73.2 359.0,71.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="40.0,220.0 370.0,220.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-35-dims-currentColor)"/>
<polyline points="40.0,220.0 40.0,20.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p2-35-dims-currentColor)"/>
<text x="370.0" y="242.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">E</tspan></text>
<text x="108.2" y="37.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">dN</tspan><tspan>/</tspan><tspan font-style="italic">dE</tspan></text>
<text x="369.0" y="76.9" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>3D  </tspan><tspan font-style="italic">E</tspan><tspan dy="-6.7" font-size="11.5">1/2</tspan></text>
<text x="369.0" y="134.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">2D  const.</text>
<text x="369.0" y="180.9" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>1D  </tspan><tspan font-style="italic">E</tspan><tspan dy="-6.7" font-size="11.5">−1/2</tspan></text>
</svg>
<figcaption><b>그림 15.</b> 차원에 따른 density of states의 모양. 세 곡선을 한 점에서 만나도록 크기를 맞추어 그렸으므로 곡선의 모양만 비교한다. (직접 그림)</figcaption>
</figure></div>

</details>

---

### Problem 2.39

> **출처** — Sakurai Problem 2.39 (p.146) / 연습문제_chapter2.pdf p.2
{: .note-src}

> Using spherical coordinates, obtain an expression for $\mathbf j$ for the ground and excited states of the hydrogen atom. Show, in particular, that for $m_l\ne0$ states, there is a circulating flux in the sense that $\mathbf j$ is in the direction of increasing or decreasing $\phi$, depending on whether $m_l$ is positive or negative.
{: .note-stmt}

Spherical coordinate(구면좌표)를 써서 수소 원자의 ground state와 excited state(들뜬상태)에 대한 $\mathbf j$의 식을 구하라. 특히 $m_l\ne0$인 state에서는 $m_l$이 양수인지 음수인지에 따라 $\mathbf j$가 $\phi$가 늘어나는 방향 또는 줄어드는 방향을 향한다는 뜻에서, 돌고 있는 흐름이 있음을 보여라.

**먼저 읽을 편.** [<span class="nb">2-5편</span>](/g/lphr6svo0euh/qm-03/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

전자의 질량을 $m_e$로, 양자수를 $m_l$로 써서 구별한다. Wave function의 자세한 꼴은 2장의 범위 밖이므로 다음 사실만 주어진 것으로 쓴다. 수소 원자의 energy eigenfunction은 $\phi$에 $e^{im_l\phi}$로만 의존하고, 나머지 $r$과 $\theta$의 함수는 실수로 잡을 수 있다 ((3.319), (3.235)).

$$\psi_{nlm_l}(r,\theta,\phi)=F(r,\theta)\,e^{im_l\phi},\qquad F(r,\theta)\text{는 실수}$$

시간에 따른 phase $e^{-iEt/\hbar}$는 $\psi^\ast\nabla\psi$에서 지워지므로 쓰지 않았다.

**1단계. 성분마다 계산하기**

Spherical coordinate에서 $\nabla$는 다음과 같다.

$$\nabla=\hat{\mathbf r}\frac\partial{\partial r}+\hat{\boldsymbol\theta}\,\frac1r\frac\partial{\partial\theta}+\hat{\boldsymbol\phi}\,\frac1{r\sin\theta}\frac\partial{\partial\phi}$$

이를 $\psi$에 작용하고 $\psi^\ast=F\,e^{-im_l\phi}$를 곱하면 지수가 모두 지워진다.

$$\psi^*\nabla\psi=\hat{\mathbf r}\,F\frac{\partial F}{\partial r}+\hat{\boldsymbol\theta}\,\frac Fr\frac{\partial F}{\partial\theta}+\hat{\boldsymbol\phi}\,\frac{im_l}{r\sin\theta}\,F^2$$

**2단계. 허수부**

$F$가 실수이므로 $r$ 성분과 $\theta$ 성분은 실수이고, 허수부는 $\phi$ 성분에만 있다. $F^2=\lvert\psi\rvert^2$이므로 (2.191)에서 다음을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{\mathbf j=\hat{\boldsymbol\phi}\,\frac{\hbar m_l}{m_e\,r\sin\theta}\,\lvert\psi_{nlm_l}\rvert^2}$$

$r\sin\theta$는 $z$축까지의 거리이므로 항상 양수이다. 따라서 $\mathbf j$의 방향은 $m_l$의 부호만으로 정해진다. $m_l\gt0$이면 $\phi$가 늘어나는 방향으로, $m_l\lt0$이면 줄어드는 방향으로 $z$축 둘레를 돈다(그림 16).

Ground state는 $l=0$, $m_l=0$이고 wave function이 $(\pi a_0^3)^{-1/2}e^{-r/a_0}$으로 실수이다. 따라서 $\mathbf j=0$이다. Excited state도 $m_l=0$이면 $\mathbf j=0$이다.

**3단계. 예**

$n=2$, $l=1$, $m_l=\pm1$의 wave function은 다음과 같다. $a_0$은 Bohr 반지름이다.

$$\psi_{21\pm1}=\mp\frac1{8\sqrt\pi\,a_0^{5/2}}\,r\,e^{-r/2a_0}\sin\theta\,e^{\pm i\phi}$$

크기를 제곱하여 위의 답에 넣으면 $r$과 $\sin\theta$가 하나씩 약분된다.

$$\mathbf j=\pm\hat{\boldsymbol\phi}\,\frac\hbar{64\pi\,m_e\,a_0^5}\,r\,e^{-r/a_0}\sin\theta$$

흐름은 $z=0$인 평면 위의 $r=a_0$에서 가장 세고, 그 값은 $\hbar e^{-1}/64\pi m_ea_0^4$이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 296" width="100%" role="img" aria-label="그림 16. 수소 원자의 n = 2, l = 1인 두 state에서 z = 0인 평면의 j를 z축 위에서 내려다본 것. 화살표의 길이는 그 화살표 가운데에서의 j의 크기에 비례하고, 원의 반지름은 a0, 2a0, 3a0이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-39-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p2-39-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p2-39-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<text x="117.0" y="20.0" fill="#3987e5" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">m</tspan><tspan dy="4.8" font-size="12.2" font-style="italic">l</tspan><tspan dy="-4.8"> = +1</tspan></text>
<polyline points="10.0,143.0 224.0,143.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" marker-end="url(#ah-gqm-p2-39-currentColor)"/>
<polyline points="117.0,250.0 117.0,36.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" marker-end="url(#ah-gqm-p2-39-currentColor)"/>
<polygon points="144.4,143.0 144.4,141.1 144.2,139.2 143.8,137.3 143.4,135.4 142.8,133.6 142.1,131.8 141.2,130.1 140.3,128.5 139.2,126.9 138.0,125.4 136.7,123.9 135.4,122.6 133.9,121.4 132.3,120.3 130.7,119.2 129.0,118.3 127.3,117.6 125.5,116.9 123.6,116.4 121.8,116.0 119.9,115.7 118.0,115.6 116.0,115.6 114.1,115.7 112.2,116.0 110.4,116.4 108.5,116.9 106.7,117.6 105.0,118.3 103.3,119.2 101.7,120.3 100.1,121.4 98.6,122.6 97.3,123.9 96.0,125.4 94.8,126.9 93.7,128.5 92.8,130.1 91.9,131.8 91.2,133.6 90.6,135.4 90.2,137.3 89.8,139.2 89.6,141.1 89.6,143.0 89.6,144.9 89.8,146.8 90.2,148.7 90.6,150.6 91.2,152.4 91.9,154.2 92.8,155.9 93.7,157.5 94.8,159.1 96.0,160.6 97.3,162.1 98.6,163.4 100.1,164.6 101.7,165.7 103.3,166.8 105.0,167.7 106.7,168.4 108.5,169.1 110.4,169.6 112.2,170.0 114.1,170.3 116.0,170.4 118.0,170.4 119.9,170.3 121.8,170.0 123.6,169.6 125.5,169.1 127.3,168.4 129.0,167.7 130.7,166.8 132.3,165.7 133.9,164.6 135.4,163.4 136.7,162.1 138.0,160.6 139.2,159.1 140.3,157.5 141.2,155.9 142.1,154.2 142.8,152.4 143.4,150.6 143.8,148.7 144.2,146.8 144.4,144.9 144.4,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="148.2,150.2 138.0,118.9" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="133.5,115.6 100.5,115.6" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="96.0,118.9 85.8,150.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="87.6,155.5 114.2,174.9" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="119.8,174.9 146.4,155.5" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polygon points="171.9,143.0 171.7,139.2 171.3,135.4 170.7,131.6 169.7,127.9 168.6,124.2 167.1,120.7 165.4,117.2 163.5,113.9 161.4,110.7 159.0,107.7 156.5,104.9 153.7,102.2 150.8,99.8 147.7,97.5 144.4,95.5 141.1,93.7 137.6,92.1 134.0,90.8 130.3,89.8 126.5,89.0 122.7,88.4 118.9,88.2 115.1,88.2 111.3,88.4 107.5,89.0 103.7,89.8 100.0,90.8 96.4,92.1 92.9,93.7 89.6,95.5 86.3,97.5 83.2,99.8 80.3,102.2 77.5,104.9 75.0,107.7 72.6,110.7 70.5,113.9 68.6,117.2 66.9,120.7 65.4,124.2 64.3,127.9 63.3,131.6 62.7,135.4 62.3,139.2 62.1,143.0 62.3,146.8 62.7,150.6 63.3,154.4 64.3,158.1 65.4,161.8 66.9,165.3 68.6,168.8 70.5,172.1 72.6,175.3 75.0,178.3 77.5,181.1 80.3,183.8 83.2,186.2 86.3,188.5 89.6,190.5 92.9,192.3 96.4,193.9 100.0,195.2 103.7,196.2 107.5,197.0 111.3,197.6 115.1,197.8 118.9,197.8 122.7,197.6 126.5,197.0 130.3,196.2 134.0,195.2 137.6,193.9 141.1,192.3 144.4,190.5 147.7,188.5 150.8,186.2 153.7,183.8 156.5,181.1 159.0,178.3 161.4,175.3 163.5,172.1 165.4,168.8 167.1,165.3 168.6,161.8 169.7,158.1 170.7,154.4 171.3,150.6 171.7,146.8 171.9,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="172.3,133.2 163.1,110.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="149.2,96.9 126.8,87.7" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="107.2,87.7 84.8,96.9" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="70.9,110.8 61.7,133.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="61.7,152.8 70.9,175.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="84.8,189.1 107.2,198.3" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="126.8,198.3 149.2,189.1" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="163.1,175.2 172.3,152.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polygon points="199.3,143.0 199.1,137.3 198.5,131.5 197.5,125.9 196.1,120.3 194.3,114.8 192.2,109.5 189.7,104.4 186.8,99.4 183.6,94.6 180.1,90.1 176.2,85.8 172.1,81.8 167.7,78.1 163.0,74.8 158.2,71.7 153.1,69.0 147.8,66.7 142.4,64.7 136.9,63.1 131.3,61.9 125.6,61.1 119.9,60.7 114.1,60.7 108.4,61.1 102.7,61.9 97.1,63.1 91.6,64.7 86.2,66.7 80.9,69.0 75.8,71.7 71.0,74.8 66.3,78.1 61.9,81.8 57.8,85.8 53.9,90.1 50.4,94.6 47.2,99.4 44.3,104.4 41.8,109.5 39.7,114.8 37.9,120.3 36.5,125.9 35.5,131.5 34.9,137.3 34.7,143.0 34.9,148.7 35.5,154.5 36.5,160.1 37.9,165.7 39.7,171.2 41.8,176.5 44.3,181.6 47.2,186.6 50.4,191.4 53.9,195.9 57.8,200.2 61.9,204.2 66.3,207.9 71.0,211.2 75.8,214.3 80.9,217.0 86.2,219.3 91.6,221.3 97.1,222.9 102.7,224.1 108.4,224.9 114.1,225.3 119.9,225.3 125.6,224.9 131.3,224.1 136.9,222.9 142.4,221.3 147.8,219.3 153.1,217.0 158.2,214.3 163.0,211.2 167.7,207.9 172.1,204.2 176.2,200.2 180.1,195.9 183.6,191.4 186.8,186.6 189.7,181.6 192.2,176.5 194.3,171.2 196.1,165.7 197.5,160.1 198.5,154.5 199.1,148.7 199.3,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="198.2,128.2 194.8,115.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="179.9,89.5 170.5,80.1" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="144.8,65.2 131.8,61.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="102.2,61.8 89.2,65.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="63.5,80.1 54.1,89.5" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="39.2,115.2 35.8,128.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="35.8,157.8 39.2,170.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="54.1,196.5 63.5,205.9" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="89.2,220.8 102.2,224.2" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="131.8,224.2 144.8,220.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="170.5,205.9 179.9,196.5" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<polyline points="194.8,170.8 198.2,157.8" stroke="#3987e5" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-3987e5)"/>
<circle cx="117.0" cy="143.0" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/>
<circle cx="117.0" cy="143.0" r="1.8" fill="currentColor"/>
<text x="222.0" y="163.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="126.0" y="47.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<text x="363.0" y="20.0" fill="#d95926" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">m</tspan><tspan dy="4.8" font-size="12.2" font-style="italic">l</tspan><tspan dy="-4.8"> = −1</tspan></text>
<polyline points="256.0,143.0 470.0,143.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" marker-end="url(#ah-gqm-p2-39-currentColor)"/>
<polyline points="363.0,250.0 363.0,36.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" marker-end="url(#ah-gqm-p2-39-currentColor)"/>
<polygon points="390.4,143.0 390.4,141.1 390.2,139.2 389.8,137.3 389.4,135.4 388.8,133.6 388.1,131.8 387.2,130.1 386.3,128.5 385.2,126.9 384.0,125.4 382.7,123.9 381.4,122.6 379.9,121.4 378.3,120.3 376.7,119.2 375.0,118.3 373.3,117.6 371.5,116.9 369.6,116.4 367.8,116.0 365.9,115.7 364.0,115.6 362.0,115.6 360.1,115.7 358.2,116.0 356.4,116.4 354.5,116.9 352.7,117.6 351.0,118.3 349.3,119.2 347.7,120.3 346.1,121.4 344.6,122.6 343.3,123.9 342.0,125.4 340.8,126.9 339.7,128.5 338.8,130.1 337.9,131.8 337.2,133.6 336.6,135.4 336.2,137.3 335.8,139.2 335.6,141.1 335.6,143.0 335.6,144.9 335.8,146.8 336.2,148.7 336.6,150.6 337.2,152.4 337.9,154.2 338.8,155.9 339.7,157.5 340.8,159.1 342.0,160.6 343.3,162.1 344.6,163.4 346.1,164.6 347.7,165.7 349.3,166.8 351.0,167.7 352.7,168.4 354.5,169.1 356.4,169.6 358.2,170.0 360.1,170.3 362.0,170.4 364.0,170.4 365.9,170.3 367.8,170.0 369.6,169.6 371.5,169.1 373.3,168.4 375.0,167.7 376.7,166.8 378.3,165.7 379.9,164.6 381.4,163.4 382.7,162.1 384.0,160.6 385.2,159.1 386.3,157.5 387.2,155.9 388.1,154.2 388.8,152.4 389.4,150.6 389.8,148.7 390.2,146.8 390.4,144.9 390.4,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="384.0,118.9 394.2,150.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="346.5,115.6 379.5,115.6" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="331.8,150.2 342.0,118.9" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="360.2,174.9 333.6,155.5" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="392.4,155.5 365.8,174.9" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polygon points="417.9,143.0 417.7,139.2 417.3,135.4 416.7,131.6 415.7,127.9 414.6,124.2 413.1,120.7 411.4,117.2 409.5,113.9 407.4,110.7 405.0,107.7 402.5,104.9 399.7,102.2 396.8,99.8 393.7,97.5 390.4,95.5 387.1,93.7 383.6,92.1 380.0,90.8 376.3,89.8 372.5,89.0 368.7,88.4 364.9,88.2 361.1,88.2 357.3,88.4 353.5,89.0 349.7,89.8 346.0,90.8 342.4,92.1 338.9,93.7 335.6,95.5 332.3,97.5 329.2,99.8 326.3,102.2 323.5,104.9 321.0,107.7 318.6,110.7 316.5,113.9 314.6,117.2 312.9,120.7 311.4,124.2 310.3,127.9 309.3,131.6 308.7,135.4 308.3,139.2 308.1,143.0 308.3,146.8 308.7,150.6 309.3,154.4 310.3,158.1 311.4,161.8 312.9,165.3 314.6,168.8 316.5,172.1 318.6,175.3 321.0,178.3 323.5,181.1 326.3,183.8 329.2,186.2 332.3,188.5 335.6,190.5 338.9,192.3 342.4,193.9 346.0,195.2 349.7,196.2 353.5,197.0 357.3,197.6 361.1,197.8 364.9,197.8 368.7,197.6 372.5,197.0 376.3,196.2 380.0,195.2 383.6,193.9 387.1,192.3 390.4,190.5 393.7,188.5 396.8,186.2 399.7,183.8 402.5,181.1 405.0,178.3 407.4,175.3 409.5,172.1 411.4,168.8 413.1,165.3 414.6,161.8 415.7,158.1 416.7,154.4 417.3,150.6 417.7,146.8 417.9,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="409.1,110.8 418.3,133.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="372.8,87.7 395.2,96.9" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="330.8,96.9 353.2,87.7" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="307.7,133.2 316.9,110.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="316.9,175.2 307.7,152.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="353.2,198.3 330.8,189.1" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="395.2,189.1 372.8,198.3" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="418.3,152.8 409.1,175.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polygon points="445.3,143.0 445.1,137.3 444.5,131.5 443.5,125.9 442.1,120.3 440.3,114.8 438.2,109.5 435.7,104.4 432.8,99.4 429.6,94.6 426.1,90.1 422.2,85.8 418.1,81.8 413.7,78.1 409.0,74.8 404.2,71.7 399.1,69.0 393.8,66.7 388.4,64.7 382.9,63.1 377.3,61.9 371.6,61.1 365.9,60.7 360.1,60.7 354.4,61.1 348.7,61.9 343.1,63.1 337.6,64.7 332.2,66.7 326.9,69.0 321.8,71.7 317.0,74.8 312.3,78.1 307.9,81.8 303.8,85.8 299.9,90.1 296.4,94.6 293.2,99.4 290.3,104.4 287.8,109.5 285.7,114.8 283.9,120.3 282.5,125.9 281.5,131.5 280.9,137.3 280.7,143.0 280.9,148.7 281.5,154.5 282.5,160.1 283.9,165.7 285.7,171.2 287.8,176.5 290.3,181.6 293.2,186.6 296.4,191.4 299.9,195.9 303.8,200.2 307.9,204.2 312.3,207.9 317.0,211.2 321.8,214.3 326.9,217.0 332.2,219.3 337.6,221.3 343.1,222.9 348.7,224.1 354.4,224.9 360.1,225.3 365.9,225.3 371.6,224.9 377.3,224.1 382.9,222.9 388.4,221.3 393.8,219.3 399.1,217.0 404.2,214.3 409.0,211.2 413.7,207.9 418.1,204.2 422.2,200.2 426.1,195.9 429.6,191.4 432.8,186.6 435.7,181.6 438.2,176.5 440.3,171.2 442.1,165.7 443.5,160.1 444.5,154.5 445.1,148.7 445.3,143.0" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="440.8,115.2 444.2,128.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="416.5,80.1 425.9,89.5" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="377.8,61.8 390.8,65.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="335.2,65.2 348.2,61.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="300.1,89.5 309.5,80.1" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="281.8,128.2 285.2,115.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="285.2,170.8 281.8,157.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="309.5,205.9 300.1,196.5" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="348.2,224.2 335.2,220.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="390.8,220.8 377.8,224.2" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="425.9,196.5 416.5,205.9" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<polyline points="444.2,157.8 440.8,170.8" stroke="#d95926" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-39-d95926)"/>
<circle cx="363.0" cy="143.0" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/>
<circle cx="363.0" cy="143.0" r="1.8" fill="currentColor"/>
<text x="468.0" y="163.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="372.0" y="47.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<text x="240.0" y="282.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90"><tspan font-style="italic">z</tspan><tspan> axis: out of the page</tspan></text>
</svg>
<figcaption><b>그림 16.</b> 수소 원자의 <i>n</i> = 2, <i>l</i> = 1인 두 state에서 <i>z</i> = 0인 평면의 <b>j</b>를 <i>z</i>축 위에서 내려다본 것. 화살표의 길이는 그 화살표 가운데에서의 <b>j</b>의 크기에 비례하고, 원의 반지름은 <i>a</i><sub>0</sub>, 2<i>a</i><sub>0</sub>, 3<i>a</i><sub>0</sub>이다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Stationary state의 조건: $\mathbf j$의 $\phi$ 성분은 $\phi$에 의존하지 않고 다른 성분은 0이므로 $\nabla\cdot\mathbf j=\frac1{r\sin\theta}\frac{\partial j_\phi}{\partial\phi}=0$이다. 확률이 흐르고 있어도 $\rho$는 변하지 않는다.
- $z$축에서의 값: 답에는 $1/r\sin\theta$가 있어서 축에서 커질 것처럼 보인다. 하지만 $m_l\ne0$이면 $F$가 $\sin^{\lvert m_l\rvert}\theta$를 포함하므로 축에서 $\mathbf j\to0$이다. 축 위에서는 $\psi=0$이어서 phase도 정해지지 않는다.
- Angular momentum(각운동량): 흐름이 나르는 $z$ 방향 angular momentum을 더하면 $L_z$의 eigenvalue가 나온다.

  $$m_e\int(\mathbf x\times\mathbf j)_z\,d^3x=m_e\int r\sin\theta\;j_\phi\,d^3x=\hbar m_l\int\lvert\psi\rvert^2d^3x=m_l\hbar$$

- Phase와의 관계: <span class="nb">2-5편</span>처럼 wave function의 phase를 $S/\hbar$로 쓰면 $S=\hbar m_l\phi-Et$이므로 $z$축을 한 바퀴 도는 길에서 $\oint\nabla S\cdot d\boldsymbol\ell=2\pi\hbar\,m_l$이다. 즉 <span class="nb">2-5편</span>의 「Phase의 뜻」 끝에 나온 정수 $n$이 바로 $m_l$이다.

전자의 전하가 $e\lt0$이므로 전류 $e\,\mathbf j$의 방향은 확률의 흐름과 반대이다.

</details>

---

### Problem 2.49

> **출처** — Sakurai Problem 2.49 (p.148) / 연습문제_chapter2.pdf p.2, 배정된 부분은 (a)
{: .note-src}

> An electron moves in the presence of a uniform magnetic field in the $z$-direction $(\mathbf B=B\hat{\mathbf z})$.
>
> a. Evaluate
>
> $$[\Pi_x,\,\Pi_y],$$
>
> where
>
> $$\Pi_x\equiv p_x-\frac{eA_x}c,\qquad\Pi_y\equiv p_y-\frac{eA_y}c.$$
{: .note-stmt}

전자가 $z$ 방향의 균일한 자기장 $(\mathbf B=B\hat{\mathbf z})$ 속에서 움직인다.

a. 다음을 계산하라.

$$[\Pi_x,\,\Pi_y]$$

여기서 $\Pi_x$와 $\Pi_y$는 다음과 같다.

$$\Pi_x\equiv p_x-\frac{eA_x}c,\qquad\Pi_y\equiv p_y-\frac{eA_y}c$$

**먼저 읽을 편.** [<span class="nb">2-7편</span>](/g/lphr6svo0euh/qm-05/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$[p_x,\,p_y]=0$이고 $[A_x,\,A_y]=0$이므로 두 항만 남는다. (2.97b)로 각각을 계산한다.

$$\begin{aligned}{}[\Pi_x,\,\Pi_y]&=-\frac ec\left([p_x,\,A_y]+[A_x,\,p_y]\right)\\&=-\frac ec\left(-i\hbar\frac{\partial A_y}{\partial x}+i\hbar\frac{\partial A_x}{\partial y}\right)\\&=\frac{i\hbar e}c\left(\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}\right)\end{aligned}$$

마지막 괄호는 $(\nabla\times\mathbf A)_z=B$이다.

$$\bbox[6px, border: 2px solid currentColor]{[\Pi_x,\,\Pi_y]=\frac{i\hbar eB}c}$$

이는 (2.345)에서 $i=x$, $j=y$로 놓은 것과 같다. $\mathbf A$를 정하지 않고 얻었으므로 어느 gauge(게이지)에서도 성립한다.

**확인**

- 부호: $x$와 $y$를 바꾸면 왼쪽과 오른쪽 모두 부호가 바뀐다. $[\Pi_y,\,\Pi_x]$에서는 $(\nabla\times\mathbf A)_z$의 두 항이 자리를 바꾸기 때문이다.
- 단위: Gaussian 단위에서 $eB/c$의 단위는 운동량을 길이로 나눈 것이다. 여기에 $\hbar$를 곱하면 운동량의 제곱이 되어 왼쪽의 단위와 같다.

</details>

배정된 것은 (a)뿐이지만 (b)도 풀어둔다. 여기에는 [<span class="nb">2-3편</span>](/g/lphr6svo0euh/qm-01/)의 방법을 쓴다.

> b. By comparing the Hamiltonian and the commutation relation obtained in (a) with those of the one-dimensional oscillator problem, show how we can immediately write the energy eigenvalues as
>
> $$E_{k,n}=\frac{\hbar^2k^2}{2m}+\left(\frac{|eB|\hbar}{mc}\right)\left(n+\frac12\right),$$
>
> where $\hbar k$ is the continuous eigenvalue of the $p_z$ operator and $n$ is a nonnegative integer including zero.
{: .note-stmt}

b. Hamiltonian과 (a)에서 얻은 commutation relation을 1차원 oscillator 문제의 것과 비교하여, energy eigenvalue를 바로 다음과 같이 쓸 수 있음을 보여라.

$$E_{k,n}=\frac{\hbar^2k^2}{2m}+\left(\frac{|eB|\hbar}{mc}\right)\left(n+\frac12\right)$$

여기서 $\hbar k$는 operator $p_z$의 연속적인 eigenvalue이고, $n$은 0을 포함하는 음이 아닌 정수이다.

<details class="qm-sol" markdown="1">
<summary>덧붙임: (b)의 풀이</summary>

**1단계. Hamiltonian을 둘로 나누기**

$\mathbf E=0$이므로 $\phi=0$으로 놓자. $\mathbf A$는 $A_z=0$이고 $A_x$와 $A_y$에 $z$가 없도록 고른다. (2.360)과 (2.361)이 모두 그렇다. 그러면 $\Pi_z=p_z$이고 Hamiltonian은 다음과 같다.

$$H=\frac{\Pi_x^2+\Pi_y^2}{2m}+\frac{p_z^2}{2m}$$

$p_z$는 $\Pi_x$, $\Pi_y$와 commute하므로 두 항의 eigenvalue를 따로 구해서 더하면 된다. $p_z$의 eigenvalue가 $\hbar k$이면 둘째 항은 $\hbar^2k^2/2m$이다.

**2단계. Harmonic oscillator와 비교하기**

Harmonic oscillator의 Hamiltonian은 $x$의 제곱과 $p$의 제곱을 더한 꼴이고 $[x,\,p]=i\hbar$이다. 지금도 두 operator의 제곱을 더한 꼴이고 (a)의 commutator가 수이므로, 같은 방법을 쓸 수 있다. <span class="nb">2-3편</span>의 (2.123)을 본떠 annihilation operator $a$를 만들어보자. 전자는 $e\lt0$이므로 $B\gt0$이면 $eB=-\lvert eB\rvert$이다. 이때는 다음과 같이 잡는다.

$$a=\sqrt{\frac c{2\hbar|eB|}}\,(\Pi_x-i\Pi_y),\qquad a^\dagger=\sqrt{\frac c{2\hbar|eB|}}\,(\Pi_x+i\Pi_y)$$

<span class="nb">2-3편</span>의 (2.124)에 해당하는 commutator를 확인하자.

$$\begin{aligned}{}[a,\,a^\dagger]&=\frac c{2\hbar|eB|}\left(i[\Pi_x,\,\Pi_y]-i[\Pi_y,\,\Pi_x]\right)\\&=\frac c{2\hbar|eB|}\cdot2i\cdot\frac{i\hbar eB}c=-\frac{eB}{|eB|}=1\end{aligned}$$

$eB\gt0$이면 $\Pi_y$ 앞의 부호를 바꾸어 $a\propto\Pi_x+i\Pi_y$로 잡아야 1이 된다. 부호를 잘못 고르면 $-1$이 되어 $a$와 $a^\dagger$의 역할이 바뀐다.

**3단계. 에너지**

<span class="nb">2-3편</span>의 (2.125), (2.126)과 같이 $N=a^\dagger a$를 전개한다.

$$a^\dagger a=\frac c{2\hbar|eB|}\left(\Pi_x^2+\Pi_y^2-i[\Pi_x,\,\Pi_y]\right)=\frac c{2\hbar|eB|}\left(\Pi_x^2+\Pi_y^2\right)-\frac12$$

마지막 등호에서는 $-i[\Pi_x,\,\Pi_y]=\hbar eB/c=-\hbar\lvert eB\rvert/c$를 사용했다. 이를 $\Pi_x^2+\Pi_y^2$에 대해 풀면 (2.127)과 같은 꼴이 된다.

$$\frac{\Pi_x^2+\Pi_y^2}{2m}=\hbar\omega\left(N+\frac12\right),\qquad\omega\equiv\frac{|eB|}{mc}$$

<span class="nb">2-3편</span>에서 $N$의 eigenvalue가 $0,1,2,\cdots$임을 보일 때에는 $[a,\,a^\dagger]=1$과, ket의 norm이 음수가 될 수 없다는 것만 사용했다. 여기에서도 두 조건이 성립하므로 $N$의 eigenvalue는 $n=0,1,2,\cdots$이다. $z$ 방향의 에너지를 더하면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{E_{k,n}=\frac{\hbar^2k^2}{2m}+\left(\frac{|eB|\hbar}{mc}\right)\left(n+\frac12\right)\qquad(n=0,\ 1,\ 2,\ \cdots)}$$

$xy$평면의 운동이 만드는 이 energy level(에너지 준위)을 Landau level(란다우 준위)이라고 한다(그림 17).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 320" width="100%" role="img" aria-label="그림 17. 종이 밖으로 나오는 B 속의 전자. 왼쪽은 고전 궤도를 +z 쪽에서 본 것으로, 힘이 늘 중심을 향하고 전자는 반시계 방향으로 돈다. 오른쪽은 (b)에서 얻는 에너지이다. xy평면의 운동은 간격이 ħω인 level이 되고, 여기에 z 방향의 운동 에너지 ħ²k²/2m이 더해진다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p2-49-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p2-49-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p2-49-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-gqm-p2-49-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<text x="108.0" y="22.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">xy</tspan><tspan> plane</tspan></text>
<circle cx="28.0" cy="220.0" r="7.0" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="28.0" cy="220.0" r="2.6" fill="currentColor"/>
<circle cx="28.0" cy="60.0" r="7.0" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="28.0" cy="60.0" r="2.6" fill="currentColor"/>
<circle cx="188.0" cy="220.0" r="7.0" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="188.0" cy="220.0" r="2.6" fill="currentColor"/>
<circle cx="188.0" cy="60.0" r="7.0" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="188.0" cy="60.0" r="2.6" fill="currentColor"/>
<text x="40.0" y="66.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-weight="700">B</tspan></text>
<polygon points="170.5,140.0 170.4,136.7 170.2,133.5 169.7,130.2 169.1,127.0 168.4,123.8 167.4,120.7 166.3,117.6 165.1,114.6 163.7,111.6 162.1,108.8 160.4,106.0 158.6,103.3 156.6,100.7 154.4,98.2 152.2,95.8 149.8,93.6 147.3,91.4 144.7,89.4 142.0,87.6 139.2,85.9 136.4,84.3 133.4,82.9 130.4,81.7 127.3,80.6 124.2,79.6 121.0,78.9 117.8,78.3 114.5,77.8 111.3,77.6 108.0,77.5 104.7,77.6 101.5,77.8 98.2,78.3 95.0,78.9 91.8,79.6 88.7,80.6 85.6,81.7 82.6,82.9 79.6,84.3 76.8,85.9 74.0,87.6 71.3,89.4 68.7,91.4 66.2,93.6 63.8,95.8 61.6,98.2 59.4,100.7 57.4,103.3 55.6,106.0 53.9,108.8 52.3,111.6 50.9,114.6 49.7,117.6 48.6,120.7 47.6,123.8 46.9,127.0 46.3,130.2 45.8,133.5 45.6,136.7 45.5,140.0 45.6,143.3 45.8,146.5 46.3,149.8 46.9,153.0 47.6,156.2 48.6,159.3 49.7,162.4 50.9,165.4 52.3,168.4 53.9,171.2 55.6,174.0 57.4,176.7 59.4,179.3 61.6,181.8 63.8,184.2 66.2,186.4 68.7,188.6 71.3,190.6 74.0,192.4 76.7,194.1 79.6,195.7 82.6,197.1 85.6,198.3 88.7,199.4 91.8,200.4 95.0,201.1 98.2,201.7 101.5,202.2 104.7,202.4 108.0,202.5 111.3,202.4 114.5,202.2 117.8,201.7 121.0,201.1 124.2,200.4 127.3,199.4 130.4,198.3 133.4,197.1 136.4,195.7 139.2,194.1 142.0,192.4 144.7,190.6 147.3,188.6 149.8,186.4 152.2,184.2 154.4,181.8 156.6,179.3 158.6,176.7 160.4,174.0 162.1,171.2 163.7,168.4 165.1,165.4 166.3,162.4 167.4,159.3 168.4,156.2 169.1,153.0 169.7,149.8 170.2,146.5 170.4,143.3 170.5,140.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="46.3,149.8 46.9,153.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-3987e5)"/>
<polyline points="147.3,188.6 149.8,186.4" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-3987e5)"/>
<polyline points="159.2,104.2 134.8,69.3" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-d95926)"/>
<polyline points="159.2,104.2 126.4,127.1" stroke="#199e70" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-199e70)"/>
<circle cx="159.2" cy="104.2" r="4.5" fill="currentColor"/>
<text x="126.8" y="73.3" fill="#d95926" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan font-weight="700">Π</tspan></text>
<text x="120.4" y="145.1" fill="#199e70" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">force</text>
<text x="108.0" y="268.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">e</tspan><tspan> &lt; 0</tspan></text>
<text x="338.0" y="22.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00">Landau levels</text>
<polyline points="258.0,252.0 418.0,252.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" marker-end="url(#ah-gqm-p2-49-currentColor)"/>
<polyline points="338.0,252.0 338.0,40.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-gqm-p2-49-currentColor)"/>
<polyline points="263.3,185.9 265.8,188.8 268.3,191.6 270.8,194.3 273.3,196.8 275.8,199.3 278.3,201.7 280.8,204.0 283.2,206.2 285.7,208.3 288.2,210.2 290.7,212.1 293.2,213.9 295.7,215.6 298.2,217.2 300.7,218.7 303.2,220.2 305.6,221.5 308.1,222.7 310.6,223.8 313.1,224.8 315.6,225.7 318.1,226.6 320.6,227.3 323.1,227.9 325.6,228.5 328.0,228.9 330.5,229.2 333.0,229.5 335.5,229.6 338.0,229.7 340.5,229.6 343.0,229.5 345.5,229.2 348.0,228.9 350.4,228.5 352.9,227.9 355.4,227.3 357.9,226.6 360.4,225.7 362.9,224.8 365.4,223.8 367.9,222.7 370.4,221.5 372.8,220.2 375.3,218.7 377.8,217.2 380.3,215.6 382.8,213.9 385.3,212.1 387.8,210.2 390.3,208.3 392.8,206.2 395.2,204.0 397.7,201.7 400.2,199.3 402.7,196.8 405.2,194.3 407.7,191.6 410.2,188.8 412.7,185.9" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<circle cx="338.0" cy="229.7" r="3.0" fill="currentColor"/>
<text x="420.7" y="193.9" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 0</tspan></text>
<polyline points="263.3,141.3 265.8,144.2 268.3,147.0 270.8,149.6 273.3,152.2 275.8,154.7 278.3,157.1 280.8,159.3 283.2,161.5 285.7,163.6 288.2,165.6 290.7,167.5 293.2,169.3 295.7,171.0 298.2,172.6 300.7,174.1 303.2,175.5 305.6,176.8 308.1,178.1 310.6,179.2 313.1,180.2 315.6,181.1 318.1,181.9 320.6,182.7 323.1,183.3 325.6,183.8 328.0,184.3 330.5,184.6 333.0,184.9 335.5,185.0 338.0,185.1 340.5,185.0 343.0,184.9 345.5,184.6 348.0,184.3 350.4,183.8 352.9,183.3 355.4,182.7 357.9,181.9 360.4,181.1 362.9,180.2 365.4,179.2 367.9,178.1 370.4,176.8 372.8,175.5 375.3,174.1 377.8,172.6 380.3,171.0 382.8,169.3 385.3,167.5 387.8,165.6 390.3,163.6 392.8,161.5 395.2,159.3 397.7,157.1 400.2,154.7 402.7,152.2 405.2,149.6 407.7,147.0 410.2,144.2 412.7,141.3" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<circle cx="338.0" cy="185.1" r="3.0" fill="currentColor"/>
<text x="420.7" y="149.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 1</tspan></text>
<polyline points="263.3,96.7 265.8,99.5 268.3,102.3 270.8,105.0 273.3,107.6 275.8,110.0 278.3,112.4 280.8,114.7 283.2,116.9 285.7,119.0 288.2,121.0 290.7,122.9 293.2,124.7 295.7,126.4 298.2,128.0 300.7,129.5 303.2,130.9 305.6,132.2 308.1,133.4 310.6,134.5 313.1,135.6 315.6,136.5 318.1,137.3 320.6,138.0 323.1,138.7 325.6,139.2 328.0,139.6 330.5,140.0 333.0,140.2 335.5,140.4 338.0,140.4 340.5,140.4 343.0,140.2 345.5,140.0 348.0,139.6 350.4,139.2 352.9,138.7 355.4,138.0 357.9,137.3 360.4,136.5 362.9,135.6 365.4,134.5 367.9,133.4 370.4,132.2 372.8,130.9 375.3,129.5 377.8,128.0 380.3,126.4 382.8,124.7 385.3,122.9 387.8,121.0 390.3,119.0 392.8,116.9 395.2,114.7 397.7,112.4 400.2,110.0 402.7,107.6 405.2,105.0 407.7,102.3 410.2,99.5 412.7,96.7" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<circle cx="338.0" cy="140.4" r="3.0" fill="currentColor"/>
<text x="420.7" y="104.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 2</tspan></text>
<polyline points="263.3,52.1 265.8,54.9 268.3,57.7 270.8,60.4 273.3,62.9 275.8,65.4 278.3,67.8 280.8,70.1 283.2,72.3 285.7,74.4 288.2,76.3 290.7,78.2 293.2,80.0 295.7,81.7 298.2,83.3 300.7,84.9 303.2,86.3 305.6,87.6 308.1,88.8 310.6,89.9 313.1,90.9 315.6,91.9 318.1,92.7 320.6,93.4 323.1,94.0 325.6,94.6 328.0,95.0 330.5,95.4 333.0,95.6 335.5,95.7 338.0,95.8 340.5,95.7 343.0,95.6 345.5,95.4 348.0,95.0 350.4,94.6 352.9,94.0 355.4,93.4 357.9,92.7 360.4,91.9 362.9,90.9 365.4,89.9 367.9,88.8 370.4,87.6 372.8,86.3 375.3,84.9 377.8,83.3 380.3,81.7 382.8,80.0 385.3,78.2 387.8,76.3 390.3,74.4 392.8,72.3 395.2,70.1 397.7,67.8 400.2,65.4 402.7,62.9 405.2,60.4 407.7,57.7 410.2,54.9 412.7,52.1" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<circle cx="338.0" cy="95.8" r="3.0" fill="currentColor"/>
<text x="420.7" y="60.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 3</tspan></text>
<polyline points="315.6,203.4 315.6,224.3" stroke="#3987e5" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-3987e5)"/>
<polyline points="315.6,203.4 315.6,182.4" stroke="#3987e5" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p2-49-3987e5)"/>
<text x="308.7" y="202.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan font-style="italic">ħω</tspan></text>
<text x="348.0" y="52.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">E</tspan></text>
<text x="418.0" y="272.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">k</tspan></text>
<text x="338.0" y="300.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">ω</tspan><tspan> = |</tspan><tspan font-style="italic">eB</tspan><tspan>|/</tspan><tspan font-style="italic">mc</tspan></text>
</svg>
<figcaption><b>그림 17.</b> 종이 밖으로 나오는 <b>B</b> 속의 전자. 왼쪽은 고전 궤도를 +<i>z</i> 쪽에서 본 것으로, 힘이 늘 중심을 향하고 전자는 반시계 방향으로 돈다. 오른쪽은 (b)에서 얻는 에너지이다. <i>xy</i>평면의 운동은 간격이 ħ<i>ω</i>인 level이 되고, 여기에 <i>z</i> 방향의 운동 에너지 ħ²<i>k</i>²/2<i>m</i>이 더해진다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 고전역학의 각진동수: 균일한 자기장에서는 (2.347)이 $d\boldsymbol\Pi/dt=(e/mc)\,\boldsymbol\Pi\times\mathbf B$가 된다. $eB=-\lvert eB\rvert$를 넣으면 $d\Pi_x/dt=-\omega\Pi_y$, $d\Pi_y/dt=+\omega\Pi_x$이다. 즉 $\boldsymbol\Pi$는 각속도 $\omega$로 반시계 방향으로 돌고, 이는 level의 간격 $\hbar\omega$에 들어 있는 $\omega$와 같다.
- 다른 방법: (2.361)을 쓰면 $\Pi_x=p_x+eBy/c$, $\Pi_y=p_y$이고 $p_x$가 보존된다. $p_x$를 그 eigenvalue로 바꾸면 $y_0=-cp_x/eB$를 중심으로 하는 harmonic oscillator $p_y^2/2m+\frac12m\omega^2(y-y_0)^2$이 되므로 같은 에너지를 얻는다.
- State의 수: 이 식에서 에너지는 $p_x$에 의존하지 않는다. $p_x$가 다르면 중심 $y_0$이 다를 뿐이므로, $k$와 $n$이 같은 state가 여럿 있다.
- 크기: $B=10^4$ G이면 $\hbar\omega=1.16\times10^{-4}$ eV이다. 온도로 바꾸면 약 1.3 K이므로, 상온의 열에너지에 비해 매우 작다. 전자의 spin이 자기장 속에서 갖는 에너지는 이 문제의 Hamiltonian에 들어 있지 않으며, [<span class="nb">3-2편</span>](/g/lphr6svo0euh/qm-07/)에서 다룬다.

</details>

---

← 이전 · [<span class="nb">2-7</span> Gauge transformation과 Aharonov–Bohm effect](/g/lphr6svo0euh/qm-05/) ｜ [전체 목차](/g/lphr6svo0euh/) ｜ [<span class="nb">3-1</span> Rotation과 angular momentum의 commutation relation](/g/lphr6svo0euh/qm-06/) · 다음 →
{: .notice--primary}
