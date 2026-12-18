---
title: "대학원 양자역학 — Chapter 1 연습문제"
excerpt: "Sakurai 1장에서 배정된 여섯 문제와 풀이."
subject: "대학원 양자역학"
order: 190
kind: exercise
---

<!-- 원고 documents/02_대학원_양자역학/09_ch1-ex_Chapter_1_연습문제.md 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

> **이 편의 출처**
> - 연습문제_chapter1.pdf p.1–2 (Jinki Hong, *Quantum Physics I*)
> - Sakurai & Napolitano, *Modern Quantum Mechanics* 3판 1장 Problems (p.56–61)
{: .note-src}

1장에서 배정된 문제를 교재의 번호 순서대로 모았다. 먼저 문제를 읽고 직접 풀어본 다음, 「풀이」를 눌러 비교하면 된다. 풀이에서 쓰는 식은 각 문제의 「먼저 읽을 편」에서 다룬다.

---

### Problem 1.12

> **출처** — Sakurai Problem 1.12 (p.56) / 연습문제_chapter1.pdf p.1
{: .note-src}

> The Hamiltonian operator for a two-state system is given by
>
> $$H=a(|1\rangle\langle1|-|2\rangle\langle2|+|1\rangle\langle2|+|2\rangle\langle1|),$$
>
> where $a$ is a number with the dimension of energy. Find the energy eigenvalues and the corresponding energy eigenkets (as linear combinations of $\lvert1\rangle$ and $\lvert2\rangle$).
{: .note-stmt}

어떤 two-state system의 Hamiltonian(해밀토니언) operator(연산자)가 다음과 같다.

$$H=a(|1\rangle\langle1|-|2\rangle\langle2|+|1\rangle\langle2|+|2\rangle\langle1|)$$

여기서 $a$는 에너지의 차원을 가진 수이다. 에너지 eigenvalue(고윳값)와 이에 대응하는 에너지 eigenket(고유켓)을 구하라. Eigenket은 $\lvert1\rangle$과 $\lvert2\rangle$의 linear combination으로 나타내라.

**먼저 읽을 편.** [<span class="nb">1-6편</span>](/g/lphr6svo0euh/ch1-6/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$\lvert1\rangle$과 $\lvert2\rangle$는 서로 직교하고 normalize(정규화)되어 있다. 이 둘을 basis(기저)로 하여 $H$를 2×2 matrix(행렬)로 쓰고, 그 eigenvalue와 eigenvector를 구하면 된다.

**1단계. Matrix로 쓰기**

Matrix element(행렬 요소) $\langle i\vert H\vert j\rangle$는 $\lvert i\rangle\langle j\rvert$의 계수이므로 주어진 식에서 바로 읽을 수 있다.

$$H\doteq a\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$

**2단계. Eigenvalue**

Eigenket이 0이 아니려면 $H-E$의 determinant(행렬식)가 0이어야 한다.

$$\det\begin{pmatrix}a-E&a\\a&-a-E\end{pmatrix}=-(a-E)(a+E)-a^2=E^2-2a^2=0$$

$$\bbox[6px, border: 2px solid currentColor]{E_\pm=\pm\sqrt2\,a}$$

**3단계. Eigenket**

Eigenket을 $c_1\lvert1\rangle+c_2\lvert2\rangle$라고 하자. $H-E$를 곱한 결과의 둘째 성분에서 다음 식을 얻는다.

$$a\,c_1-(a+E_\pm)\,c_2=0\quad\Rightarrow\quad c_1=(1\pm\sqrt2)\,c_2$$

Determinant가 0이므로 첫째 성분의 식도 같은 비를 준다. $c_2=1$로 놓으면 길이의 제곱은 $(1\pm\sqrt2)^2+1=4\pm2\sqrt2$이다. 이 값의 제곱근으로 나누면 normalize된다.

$$\bbox[6px, border: 2px solid currentColor]{|E_\pm\rangle=\frac1{\sqrt{4\pm2\sqrt2}}\left[(1\pm\sqrt2)\,|1\rangle+|2\rangle\right]}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 1. |1⟩과 |2⟩를 잇는 항이 없을 때(왼쪽)와 있을 때(가운데)의 에너지를 a &gt; 0으로 놓고 그린 것. 오른쪽은 각 eigenket에서 |1⟩과 |2⟩가 나올 확률이다. 높은 에너지의 state에는 |1⟩이, 낮은 에너지의 state에는 |2⟩가 많이 들어 있다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="70.0" y="18.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">no coupling</text>
<text x="226.0" y="18.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">with coupling</text>
<text x="395.0" y="18.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">probabilities</text>
<polyline points="30.0,77.6 110.0,77.6" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="70.0" y="69.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|1⟩</text>
<text x="70.0" y="98.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan></tspan><tspan font-style="italic">a</tspan></text>
<polyline points="30.0,220.4 110.0,220.4" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="70.0" y="212.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|2⟩</text>
<text x="70.0" y="241.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">a</tspan></text>
<polyline points="186.0,48.0 266.0,48.0" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="110.0,77.6 186.0,48.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<text x="226.0" y="70.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>√2 </tspan><tspan font-style="italic">a</tspan></text>
<polyline points="330.0,124.0 460.0,124.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polygon points="347.7,124.0 347.7,64.3 383.2,64.3 383.2,124.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="365.5" y="59.3" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0.854</text>
<text x="365.5" y="143.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|1⟩</text>
<polygon points="406.8,124.0 406.8,113.7 442.3,113.7 442.3,124.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="424.5" y="108.7" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0.146</text>
<text x="424.5" y="143.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|2⟩</text>
<polyline points="186.0,250.0 266.0,250.0" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="110.0,220.4 186.0,250.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<text x="226.0" y="240.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>−√2 </tspan><tspan font-style="italic">a</tspan></text>
<polyline points="330.0,248.0 460.0,248.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polygon points="347.7,248.0 347.7,237.7 383.2,237.7 383.2,248.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="365.5" y="232.7" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0.146</text>
<text x="365.5" y="267.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|1⟩</text>
<polygon points="406.8,248.0 406.8,188.3 442.3,188.3 442.3,248.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="424.5" y="183.3" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0.854</text>
<text x="424.5" y="267.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|2⟩</text>
</svg>
<figcaption><b>그림 1.</b> |1⟩과 |2⟩를 잇는 항이 없을 때(왼쪽)와 있을 때(가운데)의 에너지를 <i>a</i> &gt; 0으로 놓고 그린 것. 오른쪽은 각 eigenket에서 |1⟩과 |2⟩가 나올 확률이다. 높은 에너지의 state에는 |1⟩이, 낮은 에너지의 state에는 |2⟩가 많이 들어 있다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 직접 곱하기: 주어진 $H$를 두 번 곱하면 $H^2=2a^2$이다. 따라서 $E^2=2a^2$이고, trace(대각합)가 0이므로 두 eigenvalue의 합도 0이어야 한다. 구한 값은 둘을 모두 만족한다.
- 직교성: $\langle E_+\vert E_-\rangle$는 $(1+\sqrt2)(1-\sqrt2)+1=-1+1=0$에 비례한다.
- Expectation value(기댓값): $\lvert1\rangle$에서 $E_+$와 $E_-$가 나올 확률은 각각 $(2+\sqrt2)/4\approx0.854$와 $(2-\sqrt2)/4\approx0.146$이다. 이 확률로 평균하면 $\sqrt2\,a\,(0.854-0.146)=a$가 되어 $\langle1\vert H\vert1\rangle=a$와 같다.

**Spin 1/2로 읽기**

$\lvert1\rangle$을 $\lvert+\rangle$, $\lvert2\rangle$를 $\lvert-\rangle$로 생각하면 $H=a(\sigma_z+\sigma_x)$이다. $xz$평면에서 $z$축과 45°를 이루는 단위벡터를 $\hat{\mathbf n}=(\hat{\mathbf x}+\hat{\mathbf z})/\sqrt2$라고 하면 $H=\sqrt2\,a\,\boldsymbol\sigma\cdot\hat{\mathbf n}$이 된다. $\boldsymbol\sigma\cdot\hat{\mathbf n}$의 eigenvalue는 방향에 관계없이 $\pm1$이므로 에너지가 $\pm\sqrt2\,a$인 것을 바로 알 수 있다. 또한 $\lvert E_+\rangle$의 성분은 45°의 절반을 쓴 $\cos(\pi/8)$과 $\sin(\pi/8)$이다. 실제로 $\tan(\pi/8)=\sqrt2-1=1/(1+\sqrt2)$이어서 위에서 구한 비와 같다. $\hat{\mathbf n}$ 방향의 spin(스핀) state(상태)에 half angle이 들어가는 까닭은 [<span class="nb">3-2편</span>](/g/lphr6svo0euh/qm-07/)의 (3.70)에서 볼 수 있다.

</details>

---

### Problem 1.15

> **출처** — Sakurai Problem 1.15 (p.57) / 연습문제_chapter1.pdf p.1
{: .note-src}

> A beam of spin $\frac12$ atoms goes through a series of Stern–Gerlach type measurements as follows.
>
> a. The first measurement accepts $s_z=\hbar/2$ atoms and rejects $s_z=-\hbar/2$ atoms.
>
> b. The second measurement accepts $s_n=\hbar/2$ atoms and rejects $s_n=-\hbar/2$ atoms, where $s_n$ is the eigenvalue of the operator $\mathbf S\cdot\hat{\mathbf n}$, with $\hat{\mathbf n}$ making an angle $\beta$ in the $xz$-plane with respect to the $z$-axis.
>
> c. The third measurement accepts $s_z=-\hbar/2$ atoms and rejects $s_z=\hbar/2$ atoms.
>
> What is the intensity of the final $s_z=-\hbar/2$ beam when the $s_z=\hbar/2$ beam surviving the first measurement is normalized to unity? How must we orient the second measuring apparatus if we are to maximize the intensity of the final $s_z=-\hbar/2$ beam?
{: .note-stmt}

Spin $\frac12$인 원자의 beam이 다음과 같이 이어진 Stern–Gerlach형 측정을 차례로 지난다.

a. 첫 번째 측정에서는 $s_z=\hbar/2$인 원자를 통과시키고 $s_z=-\hbar/2$인 원자를 막는다.

b. 두 번째 측정에서는 $s_n=\hbar/2$인 원자를 통과시키고 $s_n=-\hbar/2$인 원자를 막는다. $s_n$은 operator $\mathbf S\cdot\hat{\mathbf n}$의 eigenvalue이고, $\hat{\mathbf n}$은 $xz$평면에서 $z$축과 각 $\beta$를 이룬다.

c. 세 번째 측정에서는 $s_z=-\hbar/2$인 원자를 통과시키고 $s_z=\hbar/2$인 원자를 막는다.

첫 번째 측정을 통과한 $s_z=\hbar/2$ beam의 세기를 1로 하면 마지막에 나오는 $s_z=-\hbar/2$ beam의 세기는 얼마인가? 마지막 $s_z=-\hbar/2$ beam의 세기를 가장 크게 하려면 두 번째 측정 장치를 어느 방향으로 놓아야 하는가?

**먼저 읽을 편.** [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

측정을 하나 지날 때마다 확률 (1.97)을 곱하면 된다. 이를 위해 먼저 $\mathbf S\cdot\hat{\mathbf n}$의 eigenvalue가 $+\hbar/2$인 ket(켓)을 구하자.

**1단계. 두 번째 장치가 고르는 ket**

$\hat{\mathbf n}=\hat{\mathbf x}\sin\beta+\hat{\mathbf z}\cos\beta$이므로 $\mathbf S\cdot\hat{\mathbf n}=S_x\sin\beta+S_z\cos\beta$이다. $\lvert\mathbf S\cdot\hat{\mathbf n};+\rangle=c_+\lvert+\rangle+c_-\lvert-\rangle$라고 놓고 $\hbar/2$를 나누면 다음과 같다.

$$\begin{pmatrix}\cos\beta&\sin\beta\\\sin\beta&-\cos\beta\end{pmatrix}\begin{pmatrix}c_+\\c_-\end{pmatrix}=\begin{pmatrix}c_+\\c_-\end{pmatrix}$$

첫째 성분에서 $c_+(1-\cos\beta)=c_-\sin\beta$를 얻는다. $1-\cos\beta=2\sin^2(\beta/2)$이고 $\sin\beta=2\sin(\beta/2)\cos(\beta/2)$이므로 $c_-/c_+=\tan(\beta/2)$이다. Normalize하면 다음과 같다.

$$|\mathbf S\cdot\hat{\mathbf n};+\rangle=\cos\frac\beta2\,|+\rangle+\sin\frac\beta2\,|-\rangle$$

**2단계. 두 확률의 곱**

첫 번째 장치를 지난 원자는 모두 $\lvert+\rangle$이다. 두 번째 장치를 통과할 확률은

$$|\langle\mathbf S\cdot\hat{\mathbf n};+|+\rangle|^2=\cos^2\frac\beta2$$

이고, 통과한 원자의 state는 $\lvert\mathbf S\cdot\hat{\mathbf n};+\rangle$로 바뀐다. 따라서 세 번째 장치를 통과할 확률은 처음의 $\lvert+\rangle$ 대신 바뀐 ket으로 계산해야 한다.

$$|\langle-|\mathbf S\cdot\hat{\mathbf n};+\rangle|^2=\sin^2\frac\beta2$$

둘을 곱하면 마지막 beam의 세기가 된다.

$$\bbox[6px, border: 2px solid currentColor]{\cos^2\frac\beta2\,\sin^2\frac\beta2=\frac14\sin^2\beta}$$

**3단계. 세기가 가장 큰 방향**

$\sin^2\beta$는 $\beta=\pi/2$에서 가장 크다.

$$\bbox[6px, border: 2px solid currentColor]{\beta=\frac\pi2\text{일 때 최댓값 }\frac14}$$

즉 두 번째 장치를 $z$축에 수직으로, $x$축을 따라 놓아야 한다. $-x$ 방향으로 놓은 $\beta=3\pi/2$에서도 세기는 같다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 372" width="100%" role="img" aria-label="그림 2. 장치 세 개를 지나는 beam(위)과 마지막 Sz− beam의 세기(아래). 위의 파란 글자는 첫 번째 장치를 지난 세기를 1로 했을 때의 값이다. β = 0과 β = π에서는 아무것도 나오지 않고 가운데인 π/2에서 가장 세다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p1-15-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p1-15-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p1-15-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<rect x="52.0" y="34.0" width="62.0" height="56.0" rx="7" fill="currentColor" fill-opacity="0.07" stroke="currentColor" stroke-width="1.6"/>
<text x="83.0" y="68.0" fill="currentColor" font-size="18" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>SG</tspan><tspan font-weight="700">ẑ</tspan></text>
<rect x="196.0" y="34.0" width="62.0" height="56.0" rx="7" fill="currentColor" fill-opacity="0.07" stroke="currentColor" stroke-width="1.6"/>
<text x="227.0" y="68.0" fill="currentColor" font-size="18" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>SG</tspan><tspan font-weight="700">n</tspan><tspan dy="-6.8" dx="-9.9" font-size="13.0" font-weight="700">ˆ</tspan></text>
<rect x="340.0" y="34.0" width="62.0" height="56.0" rx="7" fill="currentColor" fill-opacity="0.07" stroke="currentColor" stroke-width="1.6"/>
<text x="371.0" y="68.0" fill="currentColor" font-size="18" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>SG</tspan><tspan font-weight="700">ẑ</tspan></text>
<polyline points="8.0,62.0 50.0,62.0" stroke="currentColor" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-15-currentColor)"/>
<polyline points="114.0,50.0 194.0,50.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-15-3987e5)"/>
<text x="154.0" y="24.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">1</text>
<polyline points="114.0,76.0 140.0,94.0" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="134.0,104.0 146.0,84.0" stroke="#d95926" stroke-width="5.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="258.0,50.0 338.0,50.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-15-3987e5)"/>
<text x="298.0" y="24.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>cos</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7">(</tspan><tspan font-style="italic">β</tspan><tspan>/2)</tspan></text>
<polyline points="258.0,76.0 284.0,94.0" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="278.0,104.0 290.0,84.0" stroke="#d95926" stroke-width="5.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="402.0,50.0 428.0,32.0" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="422.0,22.0 434.0,42.0" stroke="#d95926" stroke-width="5.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="402.0,74.0 446.0,98.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-15-199e70)"/>
<text x="472.0" y="122.0" fill="#199e70" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan>¼ sin</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7" font-style="italic">β</tspan></text>
<text x="146.0" y="126.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">−ħ/2</text>
<text x="290.0" y="126.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">−ħ/2</text>
<text x="440.0" y="28.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90">+ħ/2</text>
<polyline points="66.0,326.0 416.0,326.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p1-15-currentColor)"/>
<polyline points="66.0,326.0 66.0,166.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p1-15-currentColor)"/>
<polyline points="66.0,192.7 231.1,192.7 231.1,326.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="4 4"/>
<polyline points="66.0,326.0 68.8,325.9 71.5,325.6 74.3,325.2 77.0,324.5 79.8,323.7 82.5,322.7 85.3,321.6 88.0,320.2 90.8,318.7 93.5,317.1 96.3,315.2 99.0,313.3 101.8,311.1 104.5,308.9 107.3,306.5 110.0,303.9 112.8,301.3 115.5,298.5 118.3,295.6 121.0,292.7 123.8,289.6 126.5,286.4 129.3,283.2 132.0,279.9 134.8,276.6 137.5,273.2 140.3,269.8 143.0,266.3 145.8,262.8 148.5,259.3 151.3,255.8 154.1,252.4 156.8,248.9 159.6,245.5 162.3,242.1 165.1,238.7 167.8,235.4 170.6,232.2 173.3,229.1 176.1,226.0 178.8,223.0 181.6,220.1 184.3,217.4 187.1,214.7 189.8,212.2 192.6,209.8 195.3,207.5 198.1,205.4 200.8,203.4 203.6,201.6 206.3,199.9 209.1,198.4 211.8,197.1 214.6,195.9 217.3,194.9 220.1,194.1 222.8,193.5 225.6,193.0 228.3,192.8 231.1,192.7 233.8,192.8 236.6,193.0 239.3,193.5 242.1,194.1 244.9,194.9 247.6,195.9 250.4,197.1 253.1,198.4 255.9,199.9 258.6,201.6 261.4,203.4 264.1,205.4 266.9,207.5 269.6,209.8 272.4,212.2 275.1,214.7 277.9,217.4 280.6,220.1 283.4,223.0 286.1,226.0 288.9,229.1 291.6,232.2 294.4,235.4 297.1,238.7 299.9,242.1 302.6,245.5 305.4,248.9 308.1,252.4 310.9,255.8 313.6,259.3 316.4,262.8 319.1,266.3 321.9,269.8 324.6,273.2 327.4,276.6 330.2,279.9 332.9,283.2 335.7,286.4 338.4,289.6 341.2,292.7 343.9,295.6 346.7,298.5 349.4,301.3 352.2,303.9 354.9,306.5 357.7,308.9 360.4,311.1 363.2,313.3 365.9,315.2 368.7,317.1 371.4,318.7 374.2,320.2 376.9,321.6 379.7,322.7 382.4,323.7 385.2,324.5 387.9,325.2 390.7,325.6 393.4,325.9 396.2,326.0" stroke="#199e70" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<circle cx="231.1" cy="192.7" r="5.0" fill="#199e70"/>
<text x="66.0" y="348.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<text x="231.1" y="348.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π/2</text>
<text x="396.2" y="348.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">π</text>
<text x="424.0" y="332.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">β</tspan></text>
<text x="58.0" y="198.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">1/4</text>
<text x="76.0" y="174.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90">final intensity</text>
</svg>
<figcaption><b>그림 2.</b> 장치 세 개를 지나는 beam(위)과 마지막 <i>S<sub>z</sub></i>− beam의 세기(아래). 위의 파란 글자는 첫 번째 장치를 지난 세기를 1로 했을 때의 값이다. <i>β</i> = 0과 <i>β</i> = π에서는 아무것도 나오지 않고 가운데인 π/2에서 가장 세다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $\beta=0$이면 두 번째 장치도 $S_z+$만 고르므로 세 번째 장치에서 모두 막힌다. $\beta=\pi$이면 두 번째 장치가 $S_z-$를 고르므로 $\lvert+\rangle$가 이미 거기에서 막힌다. 두 경우 모두 식의 값이 0이다.
- $\beta=\pi/2$이면 두 번째 장치는 SG$\hat{\mathbf x}$이다. [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/)에서 계산한 $\frac12\times\frac12=\frac14$과 같다.

**장치를 더 놓으면**

가운데 장치가 없으면 마지막에 아무것도 나오지 않는데, 장치를 하나 끼우면 4분의 1까지 나온다. 장치를 더 늘려보자. 장치마다 방향을 $\pi/N$씩 기울여 $N$번째 장치가 $-z$ 방향을 향하게 하면, 한 번 지날 때의 확률은 $\cos^2(\pi/2N)$이다. 모두 통과할 확률은 $\cos^{2N}(\pi/2N)$이고 $N=2$이면 위에서 구한 1/4, $N=10$이면 약 0.78이다. $N$이 커지면 이 값은 1에 가까워진다. 측정이 state를 바꾸는 성질을 이용하여 거의 모든 원자를 $\lvert+\rangle$에서 $\lvert-\rangle$로 옮길 수 있다는 뜻이다.

</details>

---

### Problem 1.23

> **출처** — Sakurai Problem 1.23 (p.59) / 연습문제_chapter1.pdf p.1
{: .note-src}

> Evaluate the $x$-$p$ uncertainty product $\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle$ for a one-dimensional particle confined between two rigid walls
>
> $$V=\begin{cases}0&\text{for }0\lt x\lt a,\\\infty&\text{otherwise.}\end{cases}$$
>
> Do this for both the ground and excited states.
{: .note-stmt}

단단한 두 벽 사이에 갇힌 1차원 입자에 대해 $x$와 $p$의 uncertainty(불확정성) product $\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle$을 구하라.

$$V=\begin{cases}0&(0\lt x\lt a)\\\infty&(\text{그 밖의 곳})\end{cases}$$

Ground state(바닥상태)와 excited state(들뜬상태)에 대해 모두 계산하라.

**먼저 읽을 편.** [<span class="nb">1-8편</span>](/g/lphr6svo0euh/ch1-8/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$\langle(\Delta x)^2\rangle=\langle x^2\rangle-\langle x\rangle^2$이고 $p$도 마찬가지이다. 그러므로 wave function(파동함수)을 구한 다음 네 expectation value를 계산하면 된다.

**1단계. Wave function**

벽 안에서는 $V=0$이므로 $-\frac{\hbar^2}{2m}\psi^{\prime\prime}=E\psi$이고, 벽 밖에는 입자가 있을 수 없으므로 $\psi(0)=\psi(a)=0$이다. 이를 만족하는 normalize된 해는 다음과 같다.

$$\psi_n(x)=\sqrt{\frac2a}\,\sin\frac{n\pi x}a,\qquad n=1,\,2,\,3,\,\ldots$$

$n=1$이 ground state이고 $n\ge2$가 excited state이다.

**2단계. 위치**

$\lvert\psi_n\rvert^2$은 가운데 $x=a/2$에 대해 대칭이므로 $\langle x\rangle=a/2$이다. $\langle x^2\rangle$에서는 $2\sin^2\theta=1-\cos2\theta$를 이용한다.

$$\langle x^2\rangle=\frac2a\int_0^ax^2\sin^2\frac{n\pi x}a\,dx=\frac1a\int_0^ax^2\,dx-\frac1a\int_0^ax^2\cos\frac{2n\pi x}a\,dx$$

첫째 적분은 $a^3/3$이다. 둘째 적분은 $k=2n\pi/a$로 놓고 부분적분을 두 번 한다. $\sin ka=0$이고 $\cos ka=1$이므로 한 항만 남는다.

$$\int_0^ax^2\cos kx\,dx=\left[\frac{x^2\sin kx}k+\frac{2x\cos kx}{k^2}-\frac{2\sin kx}{k^3}\right]_0^a=\frac{2a}{k^2}=\frac{a^3}{2n^2\pi^2}$$

따라서 위치의 분산은 다음과 같다.

$$\langle(\Delta x)^2\rangle=\frac{a^2}3-\frac{a^2}{2n^2\pi^2}-\frac{a^2}4=a^2\left(\frac1{12}-\frac1{2n^2\pi^2}\right)$$

**3단계. 운동량**

$\psi_n$이 실수이고 양 끝에서 0이므로 $\langle p\rangle$는 0이다.

$$\langle p\rangle=-i\hbar\int_0^a\psi_n\frac{d\psi_n}{dx}\,dx=-\frac{i\hbar}2\Big[\psi_n^2\Big]_0^a=0$$

$\langle p^2\rangle$은 $p\lvert\psi_n\rangle$의 길이를 제곱한 것과 같다. 이렇게 쓰면 벽에서 기울기가 꺾이는 자리의 이계도함수를 따로 생각하지 않아도 된다.

$$\langle p^2\rangle=\hbar^2\int_0^a\left|\frac{d\psi_n}{dx}\right|^2dx=\hbar^2\left(\frac{n\pi}a\right)^2\frac2a\int_0^a\cos^2\frac{n\pi x}a\,dx=\frac{n^2\pi^2\hbar^2}{a^2}$$

**4단계. 곱**

두 분산을 곱하면 $a$가 지워진다.

$$\bbox[6px, border: 2px solid currentColor]{\langle(\Delta x)^2\rangle\langle(\Delta p)^2\rangle=\frac{\hbar^2}{12}\left(n^2\pi^2-6\right)}$$

Ground state에서는 $0.322\,\hbar^2$이고, 첫 번째와 두 번째 excited state에서는 각각 $2.79\,\hbar^2$과 $6.90\,\hbar^2$이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="100%" role="img" aria-label="그림 3. 두 벽 사이의 wave function(왼쪽)과 uncertainty product(오른쪽). 주황색 점선은 uncertainty relation이 허용하는 가장 작은 값 ħ2/4이다. Ground state의 값도 이 선보다 조금 위에 있다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p1-23-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<text x="100.0" y="20.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">wave functions</text>
<polyline points="34.0,224.0 166.0,224.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="34.0,224.0 35.3,223.1 36.6,222.1 38.0,221.2 39.3,220.3 40.6,219.4 41.9,218.5 43.2,217.6 44.6,216.6 45.9,215.8 47.2,214.9 48.5,214.0 49.8,213.1 51.2,212.3 52.5,211.4 53.8,210.6 55.1,209.8 56.4,209.0 57.8,208.2 59.1,207.4 60.4,206.6 61.7,205.9 63.0,205.2 64.4,204.4 65.7,203.8 67.0,203.1 68.3,202.4 69.6,201.8 71.0,201.2 72.3,200.6 73.6,200.1 74.9,199.5 76.2,199.0 77.6,198.6 78.9,198.1 80.2,197.7 81.5,197.2 82.8,196.9 84.2,196.5 85.5,196.2 86.8,195.9 88.1,195.6 89.4,195.4 90.8,195.1 92.1,195.0 93.4,194.8 94.7,194.7 96.0,194.6 97.4,194.5 98.7,194.4 100.0,194.4 101.3,194.4 102.6,194.5 104.0,194.6 105.3,194.7 106.6,194.8 107.9,195.0 109.2,195.1 110.6,195.4 111.9,195.6 113.2,195.9 114.5,196.2 115.8,196.5 117.2,196.9 118.5,197.2 119.8,197.7 121.1,198.1 122.4,198.6 123.8,199.0 125.1,199.5 126.4,200.1 127.7,200.6 129.0,201.2 130.4,201.8 131.7,202.4 133.0,203.1 134.3,203.8 135.6,204.4 137.0,205.2 138.3,205.9 139.6,206.6 140.9,207.4 142.2,208.2 143.6,209.0 144.9,209.8 146.2,210.6 147.5,211.4 148.8,212.3 150.2,213.1 151.5,214.0 152.8,214.9 154.1,215.8 155.4,216.6 156.8,217.6 158.1,218.5 159.4,219.4 160.7,220.3 162.0,221.2 163.4,222.1 164.7,223.1 166.0,224.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="176.0" y="229.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 1</tspan></text>
<polyline points="34.0,146.0 166.0,146.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="34.0,146.0 35.3,144.1 36.6,142.3 38.0,140.5 39.3,138.6 40.6,136.9 41.9,135.1 43.2,133.4 44.6,131.8 45.9,130.2 47.2,128.6 48.5,127.2 49.8,125.8 51.2,124.4 52.5,123.2 53.8,122.1 55.1,121.0 56.4,120.1 57.8,119.2 59.1,118.5 60.4,117.9 61.7,117.4 63.0,117.0 64.4,116.7 65.7,116.5 67.0,116.4 68.3,116.5 69.6,116.7 71.0,117.0 72.3,117.4 73.6,117.9 74.9,118.5 76.2,119.2 77.6,120.1 78.9,121.0 80.2,122.1 81.5,123.2 82.8,124.4 84.2,125.8 85.5,127.2 86.8,128.6 88.1,130.2 89.4,131.8 90.8,133.4 92.1,135.1 93.4,136.9 94.7,138.6 96.0,140.5 97.4,142.3 98.7,144.1 100.0,146.0 101.3,147.9 102.6,149.7 104.0,151.5 105.3,153.4 106.6,155.1 107.9,156.9 109.2,158.6 110.6,160.2 111.9,161.8 113.2,163.4 114.5,164.8 115.8,166.2 117.2,167.6 118.5,168.8 119.8,169.9 121.1,171.0 122.4,171.9 123.8,172.8 125.1,173.5 126.4,174.1 127.7,174.6 129.0,175.0 130.4,175.3 131.7,175.5 133.0,175.6 134.3,175.5 135.6,175.3 137.0,175.0 138.3,174.6 139.6,174.1 140.9,173.5 142.2,172.8 143.6,171.9 144.9,171.0 146.2,169.9 147.5,168.8 148.8,167.6 150.2,166.2 151.5,164.8 152.8,163.4 154.1,161.8 155.4,160.2 156.8,158.6 158.1,156.9 159.4,155.1 160.7,153.4 162.0,151.5 163.4,149.7 164.7,147.9 166.0,146.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="176.0" y="151.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 2</tspan></text>
<polyline points="34.0,68.0 166.0,68.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="34.0,68.0 35.3,65.2 36.6,62.5 38.0,59.8 39.3,57.1 40.6,54.6 41.9,52.2 43.2,49.9 44.6,47.8 45.9,45.8 47.2,44.1 48.5,42.6 49.8,41.2 51.2,40.2 52.5,39.4 53.8,38.8 55.1,38.5 56.4,38.4 57.8,38.7 59.1,39.1 60.4,39.9 61.7,40.9 63.0,42.1 64.4,43.5 65.7,45.2 67.0,47.1 68.3,49.2 69.6,51.4 71.0,53.8 72.3,56.3 73.6,58.9 74.9,61.6 76.2,64.3 77.6,67.1 78.9,69.9 80.2,72.6 81.5,75.4 82.8,78.0 84.2,80.6 85.5,83.0 86.8,85.4 88.1,87.6 89.4,89.6 90.8,91.4 92.1,93.0 93.4,94.3 94.7,95.5 96.0,96.4 97.4,97.0 98.7,97.4 100.0,97.6 101.3,97.4 102.6,97.0 104.0,96.4 105.3,95.5 106.6,94.3 107.9,93.0 109.2,91.4 110.6,89.6 111.9,87.6 113.2,85.4 114.5,83.0 115.8,80.6 117.2,78.0 118.5,75.4 119.8,72.6 121.1,69.9 122.4,67.1 123.8,64.3 125.1,61.6 126.4,58.9 127.7,56.3 129.0,53.8 130.4,51.4 131.7,49.2 133.0,47.1 134.3,45.2 135.6,43.5 137.0,42.1 138.3,40.9 139.6,39.9 140.9,39.1 142.2,38.7 143.6,38.4 144.9,38.5 146.2,38.8 147.5,39.4 148.8,40.2 150.2,41.2 151.5,42.6 152.8,44.1 154.1,45.8 155.4,47.8 156.8,49.9 158.1,52.2 159.4,54.6 160.7,57.1 162.0,59.8 163.4,62.5 164.7,65.2 166.0,68.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="176.0" y="73.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">n</tspan><tspan> = 3</tspan></text>
<line x1="34" y1="30" x2="34" y2="266" stroke="currentColor" stroke-width="2.4" opacity="0.8"/>
<line x1="166" y1="30" x2="166" y2="266" stroke="currentColor" stroke-width="2.4" opacity="0.8"/>
<text x="34.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<text x="166.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<polyline points="282.0,266.0 462.0,266.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p1-23-currentColor)"/>
<polyline points="282.0,266.0 282.0,40.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p1-23-currentColor)"/>
<polyline points="282.0,258.9 457.0,258.9" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="6 4"/>
<text x="462.0" y="249.9" fill="#d95926" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan>1/4</tspan></text>
<circle cx="317.0" cy="256.9" r="5.5" fill="#3987e5"/>
<text x="317.0" y="244.9" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0.322</text>
<text x="317.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">1</text>
<circle cx="367.0" cy="187.2" r="5.5" fill="#3987e5"/>
<text x="367.0" y="175.2" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">2.79</text>
<text x="367.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">2</text>
<circle cx="417.0" cy="71.0" r="5.5" fill="#3987e5"/>
<text x="413.0" y="59.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">6.90</text>
<text x="417.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">3</text>
<text x="462.0" y="288.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">n</tspan></text>
<text x="370.0" y="20.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>⟨(Δ</tspan><tspan font-style="italic">x</tspan><tspan>)</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7">⟩⟨(Δ</tspan><tspan font-style="italic">p</tspan><tspan>)</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7">⟩ / ħ</tspan><tspan dy="-6.7" font-size="11.5">2</tspan></text>
</svg>
<figcaption><b>그림 3.</b> 두 벽 사이의 wave function(왼쪽)과 uncertainty product(오른쪽). 주황색 점선은 uncertainty relation이 허용하는 가장 작은 값 ħ<sup>2</sup>/4이다. Ground state의 값도 이 선보다 조금 위에 있다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Uncertainty relation(불확정성 관계): 가장 작은 $n=1$의 값도 $\hbar^2/4=0.25\,\hbar^2$보다 크다. 등호가 성립하는 것은 wave function이 Gaussian(가우스 함수)일 때인데, $\sin$ 함수는 Gaussian이 아니므로 하한보다 커야 한다.
- 에너지: $\langle p^2\rangle/2m=n^2\pi^2\hbar^2/2ma^2$은 infinite square well(무한 사각 우물)의 에너지 $E_n$과 같다. 벽 안에는 운동 에너지만 있으므로 그래야 한다.
- 큰 $n$: $\langle(\Delta x)^2\rangle$은 $a^2/12$에 가까워진다. 이는 구간 $a$에 고르게 퍼진 확률 분포의 분산이고, 벽 사이를 일정한 속력으로 오가는 고전역학의 입자와 같다. 곱이 $n^2$에 비례하여 커지는 것은 $\langle p^2\rangle=n^2\pi^2\hbar^2/a^2$이 커지기 때문이다.

</details>

---

### Problem 1.26

> **출처** — Sakurai Problem 1.26 (p.59–60) / 연습문제_chapter1.pdf p.2, 배정된 부분은 (a)
{: .note-src}

> a. Prove that $(1/\sqrt2)(1+i\sigma_x)$, where the matrix $\sigma_x$ is given in (3.50), acting on a two-component spinor can be regarded as the matrix representation of the rotation operator about the $x$-axis by angle $-\pi/2$. (The minus sign signifies that the rotation is clockwise.)
{: .note-stmt}

a. Two-component spinor(두 성분 스피너)에 작용하는 $(1/\sqrt2)(1+i\sigma_x)$를 $x$축 둘레로 $-\pi/2$만큼 돌리는 rotation operator(회전 연산자)의 matrix representation(행렬 표현)으로 볼 수 있음을 증명하라. Matrix $\sigma_x$는 (3.50)에 주어져 있다. (음의 부호는 rotation이 시계 방향이라는 뜻이다.)

**먼저 읽을 편.** [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/), [<span class="nb">3-2편</span>](/g/lphr6svo0euh/qm-07/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$x$축 둘레로 $\phi$만큼 돌리는 rotation operator는 $\exp(-iS_x\phi/\hbar)$이다. $S_x\doteq\hbar\sigma_x/2$를 넣으면 2×2 matrix가 된다. 이 matrix를 계산한 다음 $\phi=-\pi/2$를 넣어 주어진 식과 비교하자. 일반적인 축에 대한 결과는 <span class="nb">3-2편</span>의 (3.62)이지만, 여기서는 $\sigma_x$만으로 다시 유도한다.

**1단계. 지수함수 계산**

$$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad\sigma_x^2=\begin{pmatrix}1&0\\0&1\end{pmatrix}=1$$

$\sigma_x$를 짝수 번 곱하면 1이고 홀수 번 곱하면 $\sigma_x$이다. 그러므로 지수함수의 급수를 짝수 차수의 항과 홀수 차수의 항으로 나눌 수 있다.

$$\begin{aligned}\exp\left(\frac{-i\sigma_x\phi}2\right)&=\left[1-\frac1{2!}\left(\frac\phi2\right)^2+\cdots\right]-i\sigma_x\left[\frac\phi2-\frac1{3!}\left(\frac\phi2\right)^3+\cdots\right]\\&=\cos\frac\phi2-i\sigma_x\sin\frac\phi2\end{aligned}$$

**2단계. $\phi=-\pi/2$ 대입**

$\cos(-\pi/4)=1/\sqrt2$이고 $\sin(-\pi/4)=-1/\sqrt2$이다.

$$\bbox[6px, border: 2px solid currentColor]{\exp\left[\frac{-i\sigma_x}2\left(-\frac\pi2\right)\right]=\frac1{\sqrt2}\left(1+i\sigma_x\right)}$$

따라서 주어진 matrix는 $x$축 둘레로 $-\pi/2$만큼 돌리는 rotation operator를 나타낸다.

**확인**

정말로 시계 방향으로 도는지 $\lvert+\rangle$에 작용하여 확인해보자.

$$\frac1{\sqrt2}\begin{pmatrix}1&i\\i&1\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix}=\frac1{\sqrt2}\begin{pmatrix}1\\i\end{pmatrix}$$

오른쪽은 (1.110)의 $\lvert S_y;+\rangle$이다. 즉 $+z$를 향하던 spin이 $+y$를 향하게 된다. 오른손 방향으로 90° 돌렸다면 $+z$는 $-y$로 갔을 것이므로, 이 rotation은 반대인 시계 방향이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 292" width="100%" role="img" aria-label="그림 4. (1 + iσx)/√2가 ⟨S⟩를 돌리는 방향. +x에서 원점을 바라보면 +z 방향의 spin이 시계 방향으로 90° 돌아 +y 방향을 향한다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p1-26-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p1-26-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p1-26-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="254.0,150.0 253.9,144.6 253.4,139.1 252.7,133.7 251.7,128.4 250.5,123.1 248.9,117.9 247.1,112.7 245.0,107.7 242.7,102.8 240.1,98.0 237.2,93.4 234.1,88.9 230.8,84.6 227.3,80.4 223.5,76.5 219.6,72.7 215.4,69.2 211.1,65.9 206.6,62.8 202.0,59.9 197.2,57.3 192.3,55.0 187.3,52.9 182.1,51.1 176.9,49.5 171.6,48.3 166.3,47.3 160.9,46.6 155.4,46.1 150.0,46.0 144.6,46.1 139.1,46.6 133.7,47.3 128.4,48.3 123.1,49.5 117.9,51.1 112.7,52.9 107.7,55.0 102.8,57.3 98.0,59.9 93.4,62.8 88.9,65.9 84.6,69.2 80.4,72.7 76.5,76.5 72.7,80.4 69.2,84.6 65.9,88.9 62.8,93.4 59.9,98.0 57.3,102.8 55.0,107.7 52.9,112.7 51.1,117.9 49.5,123.1 48.3,128.4 47.3,133.7 46.6,139.1 46.1,144.6 46.0,150.0 46.1,155.4 46.6,160.9 47.3,166.3 48.3,171.6 49.5,176.9 51.1,182.1 52.9,187.3 55.0,192.3 57.3,197.2 59.9,202.0 62.8,206.6 65.9,211.1 69.2,215.4 72.7,219.6 76.5,223.5 80.4,227.3 84.6,230.8 88.9,234.1 93.4,237.2 98.0,240.1 102.8,242.7 107.7,245.0 112.7,247.1 117.9,248.9 123.1,250.5 128.4,251.7 133.7,252.7 139.1,253.4 144.6,253.9 150.0,254.0 155.4,253.9 160.9,253.4 166.3,252.7 171.6,251.7 176.9,250.5 182.1,248.9 187.3,247.1 192.3,245.0 197.2,242.7 202.0,240.1 206.6,237.2 211.1,234.1 215.4,230.8 219.6,227.3 223.5,223.5 227.3,219.6 230.8,215.4 234.1,211.1 237.2,206.6 240.1,202.0 242.7,197.2 245.0,192.3 247.1,187.3 248.9,182.1 250.5,176.9 251.7,171.6 252.7,166.3 253.4,160.9 253.9,155.4 254.0,150.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="150.0,150.0 150.0,46.0" stroke="#3987e5" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-26-3987e5)"/>
<polyline points="150.0,150.0 254.0,150.0" stroke="#d95926" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-26-d95926)"/>
<polyline points="156.0,90.0 158.0,90.2 159.9,90.5 161.9,90.9 163.8,91.3 165.7,91.8 167.6,92.3 169.5,92.9 171.4,93.6 173.2,94.3 175.0,95.1 176.8,96.0 178.6,96.9 180.3,97.8 182.0,98.9 183.6,99.9 185.3,101.1 186.8,102.2 188.4,103.5 189.9,104.8 191.4,106.1 192.8,107.5 194.1,108.9 195.5,110.4 196.7,111.9 198.0,113.4 199.1,115.0 200.3,116.6 201.3,118.3 202.3,120.0 203.3,121.7 204.2,123.5 205.0,125.3 205.8,127.1 206.5,128.9 207.2,130.8 207.8,132.7 208.3,134.6 208.8,136.5 209.2,138.4 209.5,140.4" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-26-currentColor)"/>
<text x="208.2" y="89.8" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">90°</text>
<circle cx="150" cy="150" r="8" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="150" cy="150" r="2.6" fill="currentColor"/>
<text x="136.0" y="172.0" fill="currentColor" font-size="18" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="150.0" y="32.0" fill="#3987e5" font-size="18" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">z</tspan></text>
<text x="264.0" y="156.0" fill="#d95926" font-size="18" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<text x="312.0" y="92.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">before:</text>
<text x="312.0" y="116.0" fill="#3987e5" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>|+⟩</tspan></text>
<text x="312.0" y="166.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">after:</text>
<text x="312.0" y="190.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>(|+⟩ + </tspan><tspan font-style="italic">i</tspan><tspan>|−⟩)/√2</tspan></text>
<text x="312.0" y="214.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>= |</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan><tspan dy="-4.5">;+⟩</tspan></text>
<text x="150.0" y="282.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90"><tspan>seen from +</tspan><tspan font-style="italic">x</tspan><tspan>, with </tspan><tspan font-style="italic">x</tspan><tspan> toward the reader</tspan></text>
</svg>
<figcaption><b>그림 4.</b> (1 + <i>iσ<sub>x</sub></i>)/√2가 ⟨<b>S</b>⟩를 돌리는 방향. +<i>x</i>에서 원점을 바라보면 +<i>z</i> 방향의 spin이 시계 방향으로 90° 돌아 +<i>y</i> 방향을 향한다. (직접 그림)</figcaption>
</figure></div>

- 다른 성분: $U=(1+i\sigma_x)/\sqrt2$라고 하면 $U^\dagger\sigma_xU=\sigma_x$, $U^\dagger\sigma_yU=\sigma_z$, $U^\dagger\sigma_zU=-\sigma_y$이다. 새 $\langle S_y\rangle$는 이전의 $\langle S_z\rangle$이고 새 $\langle S_z\rangle$는 이전의 $-\langle S_y\rangle$이므로, $yz$평면의 모든 spin이 같은 방향으로 90° 돈다.
- 네 번 돌리기: $U^2=i\sigma_x$이고 $U^4=-1$이다. 90°씩 네 번 돌려 한 바퀴가 되면 spin 1/2의 ket은 부호가 바뀐다는 <span class="nb">3-2편</span>의 결과와 맞는다.

</details>

배정된 것은 (a)뿐이지만 (b)도 짧게 풀어둔다.

> b. Construct the matrix representation of $S_z$ when the eigenkets of $S_y$ are used as base vectors.
{: .note-stmt}

b. $S_y$의 eigenket을 base vector로 쓸 때 $S_z$의 matrix representation을 구하라.

<details class="qm-sol" markdown="1">
<summary>덧붙임: (b)의 풀이</summary>

$\lvert S_y;\pm\rangle=(\lvert+\rangle\pm i\lvert-\rangle)/\sqrt2$에 $S_z$를 작용하면 $\lvert-\rangle$ 항의 부호만 바뀌어 두 eigenket이 서로 바뀐다.

$$S_z|S_y;\pm\rangle=\frac\hbar2\,\frac1{\sqrt2}\Big\{|+\rangle\mp i|-\rangle\Big\}=\frac\hbar2\,|S_y;\mp\rangle$$

따라서 대각 성분은 0이고 나머지 두 성분은 $\hbar/2$이다. $\lvert S_y;+\rangle$를 첫째 base ket(기저 켓)으로 쓰면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{S_z\doteq\frac\hbar2\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad(S_y\text{ basis})}$$

이 basis에서 $S_y$는 대각 성분이 $\pm\hbar/2$인 matrix이므로 $S_y$와 $S_z$가 모두 실수이다. 그 대신 $S_x$의 성분이 순허수가 된다. $S_x\lvert S_y;\pm\rangle=\pm\frac{i\hbar}2\lvert S_y;\mp\rangle$이므로 $S_x$는 $S_z$ basis에서 $S_y$가 가졌던 $\hbar\sigma_y/2$의 꼴이 된다.

</details>

---

### Problem 1.28

> **출처** — Sakurai Problem 1.28 (p.60) / 연습문제_chapter1.pdf p.2
{: .note-src}

> Construct the transformation matrix that connects the $S_z$ diagonal basis to the $S_x$ diagonal basis. Show that your result is consistent with the general relation
>
> $$U=\sum_r|b^{(r)}\rangle\langle a^{(r)}|.$$
{: .note-stmt}

$S_z$가 대각인 basis와 $S_x$가 대각인 basis를 잇는 transformation matrix(변환 행렬)를 구하라. 구한 결과가 다음의 일반적인 관계와 맞는다는 것을 보여라.

$$U=\sum_r|b^{(r)}\rangle\langle a^{(r)}|$$

**먼저 읽을 편.** [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/), [<span class="nb">1-6편</span>](/g/lphr6svo0euh/ch1-6/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

이전의 base ket은 $\lvert a^{(1)}\rangle=\lvert+\rangle$, $\lvert a^{(2)}\rangle=\lvert-\rangle$이고, 새 base ket은 $\lvert b^{(1)}\rangle=\lvert S_x;+\rangle$, $\lvert b^{(2)}\rangle=\lvert S_x;-\rangle$이다. 새 base ket은 (1.110)에서 이미 구했다.

$$|S_x;\pm\rangle=\frac1{\sqrt2}\Big\{|+\rangle\pm|-\rangle\Big\}$$

**1단계. Matrix element**

Transformation matrix의 성분은 이전의 base bra와 새 base ket의 inner product(내적)이다.

$$\langle a^{(k)}|U|a^{(l)}\rangle=\langle a^{(k)}|b^{(l)}\rangle\tag{1.163}$$

$l$번째 열에 새 base ket의 성분을 세로로 적으면 된다.

$$\bbox[6px, border: 2px solid currentColor]{U\doteq\begin{pmatrix}\langle+|S_x;+\rangle&\langle+|S_x;-\rangle\\\langle-|S_x;+\rangle&\langle-|S_x;-\rangle\end{pmatrix}=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}}$$

**2단계. 일반적인 관계와 비교**

주어진 식에 두 쌍의 ket을 넣고 전개한다.

$$\begin{aligned}U&=|S_x;+\rangle\langle+|+|S_x;-\rangle\langle-|\\&=\frac1{\sqrt2}\Big\{ {|+\rangle}{\langle+|}+{|-\rangle}{\langle+|}+{|+\rangle}{\langle-|}-{|-\rangle}{\langle-|}\Big\}\end{aligned}$$

$\lvert+\rangle\langle+\rvert$, $\lvert+\rangle\langle-\rvert$, $\lvert-\rangle\langle+\rvert$의 계수는 $1/\sqrt2$이고 $\lvert-\rangle\langle-\rvert$의 계수는 $-1/\sqrt2$이다. 이 계수들을 matrix의 자리에 놓으면 1단계의 결과와 같다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 338" width="100%" role="img" aria-label="그림 5. 성분이 실수인 ket을 평면에 그린 것. |Sx;±⟩는 |±⟩의 축에서 45° 기울어져 있다. |+⟩에서 두 축에 내린 수선의 발까지의 길이가 새 basis에서의 성분이고, 둘 다 1/√2이다. 이 평면의 각은 공간에서 spin이 향하는 방향과 다르다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p1-28-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p1-28-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="270.9,320.2 274.4,318.0 277.8,315.6 281.1,313.1 284.4,310.6 287.6,308.0 290.7,305.3 293.8,302.5 296.8,299.6 299.7,296.7 302.5,293.7 305.3,290.6 308.0,287.4 310.6,284.2 313.1,280.9 315.5,277.6 317.9,274.1 320.1,270.7 322.3,267.1 324.4,263.6 326.4,259.9 328.2,256.2 330.0,252.5 331.7,248.7 333.3,244.9 334.8,241.0 336.2,237.1 337.5,233.2 338.7,229.3 339.8,225.3 340.8,221.2 341.7,217.2 342.5,213.1 343.2,209.0 343.7,204.9 344.2,200.8 344.6,196.7 344.8,192.6 345.0,188.4 345.0,184.3 344.9,180.2 344.8,176.0 344.5,171.9 344.1,167.8 343.6,163.7 343.0,159.6 342.3,155.5 341.5,151.4 340.6,147.4 339.6,143.4 338.5,139.4 337.3,135.4 335.9,131.5 334.5,127.6 333.0,123.7 331.4,119.9 329.7,116.2 327.9,112.4 326.0,108.8 324.0,105.1 321.9,101.6 319.7,98.1 317.4,94.6 315.1,91.2 312.6,87.9 310.1,84.6 307.5,81.4 304.8,78.2 302.0,75.2 299.1,72.2 296.2,69.2 293.2,66.4 290.1,63.6 287.0,60.9 283.7,58.3 280.5,55.8 277.1,53.4 273.7,51.0 270.2,48.7 266.7,46.6 263.1,44.5 259.5,42.5 255.8,40.6 252.1,38.8 248.3,37.1 244.5,35.5 240.6,34.0 236.7,32.6 232.8,31.3 228.8,30.1 224.9,29.0 220.8,28.0 216.8,27.1 212.7,26.3 208.6,25.6 204.5,25.0 200.4,24.5 196.3,24.1 192.2,23.9 188.0,23.7 183.9,23.7" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polyline points="183.9,184.7 345.0,184.7" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-28-3987e5)"/>
<polyline points="183.9,184.7 183.9,23.7" stroke="#3987e5" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-28-3987e5)"/>
<polyline points="183.9,184.7 297.8,70.8" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-28-d95926)"/>
<polyline points="183.9,184.7 297.8,298.6" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p1-28-d95926)"/>
<polyline points="264.4,104.2 345.0,184.7 264.4,265.2" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 4"/>
<circle cx="264.4" cy="104.2" r="3.6" fill="currentColor"/>
<circle cx="264.4" cy="265.2" r="3.6" fill="currentColor"/>
<text x="353.0" y="190.7" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">|+⟩</text>
<text x="175.9" y="35.7" fill="#3987e5" font-size="16" font-weight="700" text-anchor="end" opacity="1.00">|−⟩</text>
<text x="307.8" y="72.8" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5">;+⟩</tspan></text>
<text x="236.2" y="158.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00">1/√2</text>
<text x="307.8" y="310.6" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5">;−⟩</tspan></text>
<text x="236.2" y="222.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00">1/√2</text>
</svg>
<figcaption><b>그림 5.</b> 성분이 실수인 ket을 평면에 그린 것. |<i>S<sub>x</sub></i>;±⟩는 |±⟩의 축에서 45° 기울어져 있다. |+⟩에서 두 축에 내린 수선의 발까지의 길이가 새 basis에서의 성분이고, 둘 다 1/√2이다. 이 평면의 각은 공간에서 spin이 향하는 방향과 다르다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Unitary(유니터리): $U^\dagger U=\frac12\begin{pmatrix}1&1\cr1&-1\end{pmatrix}\begin{pmatrix}1&1\cr1&-1\end{pmatrix}=1$이다.
- $S_x$의 대각화: 새 basis에서 operator의 matrix는 (1.169)에 따라 $U^\dagger XU$이다. $S_x$를 넣으면 예상대로 eigenvalue가 대각선에 놓인다.

$$U^\dagger S_xU\doteq\frac\hbar2\cdot\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\frac\hbar2\begin{pmatrix}1&0\\0&-1\end{pmatrix}$$

- Ket의 성분: 새 성분은 (1.167)에 따라 이전 성분에 $U^\dagger$를 곱하여 얻는다. $\lvert+\rangle$의 $(1,\,0)$은 $(1,\,1)/\sqrt2$이 되고, 이는 $S_x$를 재면 $\pm\hbar/2$가 반씩 나온다는 실험 결과와 맞는다.

**부호의 선택**

$\lvert S_x;-\rangle$에 $-1$을 곱해도 같은 state이므로, 둘째 열의 부호를 모두 바꾼 matrix도 답이 된다. 이때의 $U$는 $\frac1{\sqrt2}\begin{pmatrix}1&-1\cr1&1\end{pmatrix}$이고, $y$축 둘레로 90° 돌리는 rotation operator와 같다. 교재 p.37에서 $S_x$와 $S_z$가 $y$축 둘레의 rotation으로 이어진다고 한 것이 이 선택에 해당한다. 위의 답은 determinant가 $-1$이어서 rotation matrix는 아니지만, 두 basis를 잇는 unitary matrix로는 둘 다 맞다.

</details>

---

### Problem 1.32

> **출처** — Sakurai Problem 1.32 (p.61) / 연습문제_chapter1.pdf p.2
{: .note-src}

> The translation operator for a finite (spatial) displacement is given by
>
> $$\mathscr J(\mathbf l)=\exp\left(\frac{-i\mathbf p\cdot\mathbf l}\hbar\right),$$
>
> where $\mathbf p$ is the momentum *operator*.
>
> a. Evaluate
>
> $$[x_i,\,\mathscr J(\mathbf l)].$$
>
> b. Using (a) (or otherwise), demonstrate how the expectation value $\langle\mathbf x\rangle$ changes under translation.
{: .note-stmt}

유한한 (공간) 변위에 대한 translation operator(병진 연산자)는 다음과 같다.

$$\mathscr T(\mathbf l)=\exp\left(\frac{-i\mathbf p\cdot\mathbf l}\hbar\right)$$

여기서 $\mathbf p$는 운동량 *operator*이다. 교재는 이 operator를 $\mathscr J$로 적지만, angular momentum(각운동량) $\mathbf J$와 헷갈리지 않도록 우리말 지문과 풀이에서는 $\mathscr T$로 쓴다.

a. $[x_i,\,\mathscr T(\mathbf l)]$을 구하라.

b. (a)의 결과를 쓰거나 다른 방법으로, translation을 할 때 expectation value $\langle\mathbf x\rangle$가 어떻게 바뀌는지 보여라.

**먼저 읽을 편.** [<span class="nb">1-7편</span>](/g/lphr6svo0euh/ch1-7/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

필요한 것은 위치와 운동량의 commutation relation(교환 관계) $[x_i,\,p_j]=i\hbar\delta_{ij}$이다. 지수함수를 급수로 전개하고 각 항의 commutator(교환자)를 구하면 된다.

**(a) Commutator**

지수를 $A=-i\mathbf p\cdot\mathbf l/\hbar$라고 하자. $x_i$와의 commutator는 operator가 아닌 수가 된다.

$$[x_i,\,A]=-\frac i\hbar\sum_jl_j\,[x_i,\,p_j]=-\frac i\hbar\,(i\hbar\,l_i)=l_i$$

이제 $[x_i,\,A^n]$을 구하자. $n$개의 $A$를 하나씩 지나가며 $[x_i,\,BC]=[x_i,\,B]C+B[x_i,\,C]$를 되풀이하면, $A$ 하나가 $l_i$로 바뀐 항이 $n$개 생긴다. $l_i$는 수이므로 $A$들의 앞으로 꺼낼 수 있고, $n$개의 항은 모두 같다.

$$[x_i,\,A^n]=\sum_{k=0}^{n-1}A^k\,[x_i,\,A]\,A^{n-1-k}=n\,l_i\,A^{n-1}$$

이를 급수에 넣는다.

$$[x_i,\,\mathscr T(\mathbf l)]=\sum_{n=0}^\infty\frac1{n!}[x_i,\,A^n]=l_i\sum_{n=1}^\infty\frac{A^{n-1}}{(n-1)!}=l_i\,e^A$$

$$\bbox[6px, border: 2px solid currentColor]{[x_i,\,\mathscr T(\mathbf l)]=l_i\,\mathscr T(\mathbf l)}$$

**(b) Expectation value**

Translation을 하면 state는 $\lvert\alpha\rangle$에서 $\mathscr T(\mathbf l)\lvert\alpha\rangle$로 바뀐다. 새 state에서 $x_i$의 expectation value를 쓰고, (a)에서 얻은 $x_i\mathscr T=\mathscr Tx_i+l_i\mathscr T$를 이용하여 $\mathscr T$를 왼쪽으로 옮기자. $\mathbf p$가 Hermitian(에르미트)이므로 $\mathscr T$는 unitary이고 $\mathscr T^\dagger\mathscr T=1$이다.

$$\begin{aligned}\langle\alpha|\mathscr T^\dagger(\mathbf l)\,x_i\,\mathscr T(\mathbf l)|\alpha\rangle&=\langle\alpha|\mathscr T^\dagger\mathscr T\,x_i|\alpha\rangle+l_i\,\langle\alpha|\mathscr T^\dagger\mathscr T|\alpha\rangle\\&=\langle x_i\rangle+l_i\end{aligned}$$

마지막 줄에서는 $\langle\alpha\vert\alpha\rangle=1$을 사용했다. 세 성분을 모으면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{\langle\mathbf x\rangle\to\langle\mathbf x\rangle+\mathbf l}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 246" width="100%" role="img" aria-label="그림 6. Translation operator를 작용하기 전(파랑)과 후(주황)의 확률 밀도. 봉우리의 모양은 그대로이고 전체가 l만큼 옮겨지므로 ⟨x⟩도 l만큼 커진다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p1-32-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="16.0,200.0 464.0,200.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p1-32-currentColor)"/>
<polygon points="25.5,199.9 27.3,199.9 29.1,199.9 30.9,199.8 32.7,199.8 34.5,199.8 36.3,199.7 38.0,199.7 39.8,199.7 41.6,199.6 43.4,199.5 45.2,199.5 47.0,199.4 48.8,199.3 50.6,199.2 52.3,199.0 54.1,198.9 55.9,198.7 57.7,198.5 59.5,198.3 61.3,198.1 63.1,197.8 64.9,197.5 66.6,197.2 68.4,196.8 70.2,196.4 72.0,196.0 73.8,195.5 75.6,195.0 77.4,194.4 79.1,193.7 80.9,193.0 82.7,192.2 84.5,191.4 86.3,190.5 88.1,189.5 89.9,188.4 91.7,187.3 93.4,186.0 95.2,184.7 97.0,183.3 98.8,181.8 100.6,180.2 102.4,178.4 104.2,176.6 106.0,174.7 107.7,172.7 109.5,170.6 111.3,168.4 113.1,166.1 114.9,163.6 116.7,161.1 118.5,158.5 120.3,155.7 122.0,152.9 123.8,150.0 125.6,146.9 127.4,143.8 129.2,140.6 131.0,137.3 132.8,133.8 134.6,130.3 136.3,126.7 138.1,123.0 139.9,119.3 141.7,115.4 143.5,111.5 145.3,107.5 147.1,103.4 148.9,99.2 150.6,95.1 152.4,90.8 154.2,86.6 156.0,82.4 157.8,78.2 159.6,74.1 161.4,70.1 163.1,66.3 164.9,62.6 166.7,59.2 168.5,56.0 170.3,53.1 172.1,50.6 173.9,48.5 175.7,46.8 177.4,45.6 179.2,44.8 181.0,44.5 182.8,44.6 184.6,45.3 186.4,46.5 188.2,48.1 190.0,50.2 191.7,52.7 193.5,55.6 195.3,58.8 197.1,62.4 198.9,66.3 200.7,70.4 202.5,74.8 204.3,79.3 206.0,84.0 207.8,88.8 209.6,93.7 211.4,98.6 213.2,103.6 215.0,108.5 216.8,113.4 218.6,118.2 220.3,122.9 222.1,127.6 223.9,132.1 225.7,136.5 227.5,140.7 229.3,144.8 231.1,148.7 232.9,152.5 234.6,156.1 236.4,159.5 238.2,162.7 240.0,165.7 241.8,168.6 243.6,171.3 245.4,173.8 247.1,176.1 248.9,178.3 250.7,180.3 252.5,182.2 254.3,183.9 256.1,185.5 257.9,187.0 259.7,188.4 261.4,189.6 263.2,190.7 265.0,191.7 266.8,192.6 268.6,193.5 270.4,194.2 272.2,194.9 274.0,195.5 275.7,196.0 277.5,196.5 279.3,197.0 281.1,197.3 282.9,197.7 284.7,198.0 286.5,198.3 288.3,198.5 290.0,198.7 291.8,198.9 293.6,199.0 295.4,199.2 297.2,199.3 299.0,199.4 300.8,199.5 302.6,199.6 304.3,199.6 306.1,199.7 307.9,199.7 309.7,199.8 311.5,199.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.20"/>
<polyline points="25.5,199.9 27.3,199.9 29.1,199.9 30.9,199.8 32.7,199.8 34.5,199.8 36.3,199.7 38.0,199.7 39.8,199.7 41.6,199.6 43.4,199.5 45.2,199.5 47.0,199.4 48.8,199.3 50.6,199.2 52.3,199.0 54.1,198.9 55.9,198.7 57.7,198.5 59.5,198.3 61.3,198.1 63.1,197.8 64.9,197.5 66.6,197.2 68.4,196.8 70.2,196.4 72.0,196.0 73.8,195.5 75.6,195.0 77.4,194.4 79.1,193.7 80.9,193.0 82.7,192.2 84.5,191.4 86.3,190.5 88.1,189.5 89.9,188.4 91.7,187.3 93.4,186.0 95.2,184.7 97.0,183.3 98.8,181.8 100.6,180.2 102.4,178.4 104.2,176.6 106.0,174.7 107.7,172.7 109.5,170.6 111.3,168.4 113.1,166.1 114.9,163.6 116.7,161.1 118.5,158.5 120.3,155.7 122.0,152.9 123.8,150.0 125.6,146.9 127.4,143.8 129.2,140.6 131.0,137.3 132.8,133.8 134.6,130.3 136.3,126.7 138.1,123.0 139.9,119.3 141.7,115.4 143.5,111.5 145.3,107.5 147.1,103.4 148.9,99.2 150.6,95.1 152.4,90.8 154.2,86.6 156.0,82.4 157.8,78.2 159.6,74.1 161.4,70.1 163.1,66.3 164.9,62.6 166.7,59.2 168.5,56.0 170.3,53.1 172.1,50.6 173.9,48.5 175.7,46.8 177.4,45.6 179.2,44.8 181.0,44.5 182.8,44.6 184.6,45.3 186.4,46.5 188.2,48.1 190.0,50.2 191.7,52.7 193.5,55.6 195.3,58.8 197.1,62.4 198.9,66.3 200.7,70.4 202.5,74.8 204.3,79.3 206.0,84.0 207.8,88.8 209.6,93.7 211.4,98.6 213.2,103.6 215.0,108.5 216.8,113.4 218.6,118.2 220.3,122.9 222.1,127.6 223.9,132.1 225.7,136.5 227.5,140.7 229.3,144.8 231.1,148.7 232.9,152.5 234.6,156.1 236.4,159.5 238.2,162.7 240.0,165.7 241.8,168.6 243.6,171.3 245.4,173.8 247.1,176.1 248.9,178.3 250.7,180.3 252.5,182.2 254.3,183.9 256.1,185.5 257.9,187.0 259.7,188.4 261.4,189.6 263.2,190.7 265.0,191.7 266.8,192.6 268.6,193.5 270.4,194.2 272.2,194.9 274.0,195.5 275.7,196.0 277.5,196.5 279.3,197.0 281.1,197.3 282.9,197.7 284.7,198.0 286.5,198.3 288.3,198.5 290.0,198.7 291.8,198.9 293.6,199.0 295.4,199.2 297.2,199.3 299.0,199.4 300.8,199.5 302.6,199.6 304.3,199.6 306.1,199.7 307.9,199.7 309.7,199.8 311.5,199.8" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="177.4,200.0 177.4,33.0" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="5 4"/>
<polygon points="173.3,199.9 175.1,199.9 176.9,199.9 178.6,199.8 180.4,199.8 182.2,199.8 184.0,199.7 185.8,199.7 187.6,199.7 189.4,199.6 191.1,199.5 192.9,199.5 194.7,199.4 196.5,199.3 198.3,199.2 200.1,199.0 201.9,198.9 203.7,198.7 205.4,198.5 207.2,198.3 209.0,198.1 210.8,197.8 212.6,197.5 214.4,197.2 216.2,196.8 218.0,196.4 219.7,196.0 221.5,195.5 223.3,195.0 225.1,194.4 226.9,193.7 228.7,193.0 230.5,192.2 232.3,191.4 234.0,190.5 235.8,189.5 237.6,188.4 239.4,187.3 241.2,186.0 243.0,184.7 244.8,183.3 246.6,181.8 248.3,180.2 250.1,178.4 251.9,176.6 253.7,174.7 255.5,172.7 257.3,170.6 259.1,168.4 260.9,166.1 262.6,163.6 264.4,161.1 266.2,158.5 268.0,155.7 269.8,152.9 271.6,150.0 273.4,146.9 275.1,143.8 276.9,140.6 278.7,137.3 280.5,133.8 282.3,130.3 284.1,126.7 285.9,123.0 287.7,119.3 289.4,115.4 291.2,111.5 293.0,107.5 294.8,103.4 296.6,99.2 298.4,95.1 300.2,90.8 302.0,86.6 303.7,82.4 305.5,78.2 307.3,74.1 309.1,70.1 310.9,66.3 312.7,62.6 314.5,59.2 316.3,56.0 318.0,53.1 319.8,50.6 321.6,48.5 323.4,46.8 325.2,45.6 327.0,44.8 328.8,44.5 330.6,44.6 332.3,45.3 334.1,46.5 335.9,48.1 337.7,50.2 339.5,52.7 341.3,55.6 343.1,58.8 344.9,62.4 346.6,66.3 348.4,70.4 350.2,74.8 352.0,79.3 353.8,84.0 355.6,88.8 357.4,93.7 359.1,98.6 360.9,103.6 362.7,108.5 364.5,113.4 366.3,118.2 368.1,122.9 369.9,127.6 371.7,132.1 373.4,136.5 375.2,140.7 377.0,144.8 378.8,148.7 380.6,152.5 382.4,156.1 384.2,159.5 386.0,162.7 387.7,165.7 389.5,168.6 391.3,171.3 393.1,173.8 394.9,176.1 396.7,178.3 398.5,180.3 400.3,182.2 402.0,183.9 403.8,185.5 405.6,187.0 407.4,188.4 409.2,189.6 411.0,190.7 412.8,191.7 414.6,192.6 416.3,193.5 418.1,194.2 419.9,194.9 421.7,195.5 423.5,196.0 425.3,196.5 427.1,197.0 428.9,197.3 430.6,197.7 432.4,198.0 434.2,198.3 436.0,198.5 437.8,198.7 439.6,198.9 441.4,199.0 443.1,199.2 444.9,199.3 446.7,199.4 448.5,199.5 450.3,199.6 452.1,199.6 453.9,199.7 455.7,199.7 457.4,199.8 459.2,199.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.20"/>
<polyline points="173.3,199.9 175.1,199.9 176.9,199.9 178.6,199.8 180.4,199.8 182.2,199.8 184.0,199.7 185.8,199.7 187.6,199.7 189.4,199.6 191.1,199.5 192.9,199.5 194.7,199.4 196.5,199.3 198.3,199.2 200.1,199.0 201.9,198.9 203.7,198.7 205.4,198.5 207.2,198.3 209.0,198.1 210.8,197.8 212.6,197.5 214.4,197.2 216.2,196.8 218.0,196.4 219.7,196.0 221.5,195.5 223.3,195.0 225.1,194.4 226.9,193.7 228.7,193.0 230.5,192.2 232.3,191.4 234.0,190.5 235.8,189.5 237.6,188.4 239.4,187.3 241.2,186.0 243.0,184.7 244.8,183.3 246.6,181.8 248.3,180.2 250.1,178.4 251.9,176.6 253.7,174.7 255.5,172.7 257.3,170.6 259.1,168.4 260.9,166.1 262.6,163.6 264.4,161.1 266.2,158.5 268.0,155.7 269.8,152.9 271.6,150.0 273.4,146.9 275.1,143.8 276.9,140.6 278.7,137.3 280.5,133.8 282.3,130.3 284.1,126.7 285.9,123.0 287.7,119.3 289.4,115.4 291.2,111.5 293.0,107.5 294.8,103.4 296.6,99.2 298.4,95.1 300.2,90.8 302.0,86.6 303.7,82.4 305.5,78.2 307.3,74.1 309.1,70.1 310.9,66.3 312.7,62.6 314.5,59.2 316.3,56.0 318.0,53.1 319.8,50.6 321.6,48.5 323.4,46.8 325.2,45.6 327.0,44.8 328.8,44.5 330.6,44.6 332.3,45.3 334.1,46.5 335.9,48.1 337.7,50.2 339.5,52.7 341.3,55.6 343.1,58.8 344.9,62.4 346.6,66.3 348.4,70.4 350.2,74.8 352.0,79.3 353.8,84.0 355.6,88.8 357.4,93.7 359.1,98.6 360.9,103.6 362.7,108.5 364.5,113.4 366.3,118.2 368.1,122.9 369.9,127.6 371.7,132.1 373.4,136.5 375.2,140.7 377.0,144.8 378.8,148.7 380.6,152.5 382.4,156.1 384.2,159.5 386.0,162.7 387.7,165.7 389.5,168.6 391.3,171.3 393.1,173.8 394.9,176.1 396.7,178.3 398.5,180.3 400.3,182.2 402.0,183.9 403.8,185.5 405.6,187.0 407.4,188.4 409.2,189.6 411.0,190.7 412.8,191.7 414.6,192.6 416.3,193.5 418.1,194.2 419.9,194.9 421.7,195.5 423.5,196.0 425.3,196.5 427.1,197.0 428.9,197.3 430.6,197.7 432.4,198.0 434.2,198.3 436.0,198.5 437.8,198.7 439.6,198.9 441.4,199.0 443.1,199.2 444.9,199.3 446.7,199.4 448.5,199.5 450.3,199.6 452.1,199.6 453.9,199.7 455.7,199.7 457.4,199.8 459.2,199.8" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="325.2,200.0 325.2,33.0" stroke="#d95926" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="5 4"/>
<polyline points="251.3,37.3 178.4,37.3" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" marker-end="url(#ah-gqm-p1-32-currentColor)"/>
<polyline points="251.3,37.3 324.2,37.3" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" marker-end="url(#ah-gqm-p1-32-currentColor)"/>
<text x="251.3" y="29.3" fill="currentColor" font-size="18" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">l</tspan></text>
<text x="173.4" y="224.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">x</tspan><tspan>⟩</tspan></text>
<text x="329.2" y="224.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">x</tspan><tspan>⟩ + </tspan><tspan font-style="italic">l</tspan></text>
<text x="116.1" y="76.2" fill="#3987e5" font-size="16" font-weight="700" text-anchor="end" opacity="1.00">before</text>
<text x="380.6" y="76.2" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00">after</text>
<text x="464.0" y="224.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">x</tspan></text>
</svg>
<figcaption><b>그림 6.</b> Translation operator를 작용하기 전(파랑)과 후(주황)의 확률 밀도. 봉우리의 모양은 그대로이고 전체가 <i>l</i>만큼 옮겨지므로 ⟨<i>x</i>⟩도 <i>l</i>만큼 커진다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 작은 변위: $\mathbf l$이 매우 작은 $d\mathbf x'$이면 (a)의 오른쪽은 1차까지 $dx_i'$이다. 교재의 infinitesimal translation(무한소 병진)에 대한 식 (1.207) $[\mathbf x,\,\mathscr T(d\mathbf x')]=d\mathbf x'$과 같다.
- 위치 eigenket: (a)의 양변을 $\lvert\mathbf x'\rangle$에 작용하면 $x_i\,\mathscr T(\mathbf l)\lvert\mathbf x'\rangle=(x_i'+l_i)\,\mathscr T(\mathbf l)\lvert\mathbf x'\rangle$를 얻는다. 즉 $\mathscr T(\mathbf l)\lvert\mathbf x'\rangle$는 위치가 $\mathbf x'+\mathbf l$인 eigenket이고, 이는 translation operator의 정의와 맞는다.
- 운동량: $\mathbf p$는 $\mathscr T(\mathbf l)$과 commute하므로 $\langle\mathbf p\rangle$는 변하지 않는다. 물체를 옮겨 놓기만 했으므로 그래야 한다.

</details>

---

← 이전 · [<span class="nb">1-8</span> Position space와 momentum space의 wave function](/g/lphr6svo0euh/ch1-8/) ｜ [전체 목차](/g/lphr6svo0euh/) ｜ [<span class="nb">2-1</span> Time evolution과 Schrödinger equation](/g/lphr6svo0euh/ch2-1/) · 다음 →
{: .notice--primary}
