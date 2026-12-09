---
title: "학부생을 위한 양자역학 1 — 0A 복소수 워밍업"
excerpt: "파동함수가 복소함수라서 필요한 것들 — 켤레와 크기, Euler 공식, 위상, 복소 지수의 미분. 막힐 때 찾아보는 글이다."
subject: "양자역학 1"
kind: reference
order: 0.5
---

<!-- 원고 documents/20_QM_0A_초안.md 에서 _tools/ugrad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

## 이 문서를 읽는 법

**앞에서부터 읽는 글이 아니다.** 파동함수(wave function) $\Psi$ 는 복소함수(complex function)라서 양자역학 1장은 첫 쪽부터 복소수를 쓴다. 그때 필요한 것만 모았다. 막히면 해당 절만 펴 보면 된다. 본문에서는 "0A 「Euler 공식」"처럼 절 제목으로 가리킨다.

절 끝의 *어디서 쓰이나*를 보고 지금 필요한 절인지 고르면 된다. 규칙을 확인하는 계산은 '확인 계산'을 누르면 펼쳐진다. 복소수가 낯설면 네 절을 차례로, 익숙하면 「위상(phase)」부터 읽기 바란다. 급할 때는 「한눈에 보기」 표만 봐도 된다.

> **이 문서의 참고 자료**
> - 주교재 Griffiths, *Introduction to Quantum Mechanics* 3판 §1.2 p.4 각주 3 ($\lvert\Psi\rvert^2 = \Psi^\ast\Psi$), §2.1 p.26 각주 3 (Euler 공식)
> - 수학 Boas 3판 Ch.2 복소수 (p.46~) / 더 깊게 → Arfken 7판 §1.8 (p.53)

---

## 복소수의 켤레와 크기 ★★★

> **참고 자료** — Griffiths §1.2 p.4 각주 3 / Boas 3판 Ch.2 §3–5 (p.47~55) / Arfken 7판 §1.8 (p.53~55)

이 절의 목표는 확률밀도(probability density) $\lvert\Psi\rvert^2$ 이 무엇인지 분명히 하고, 켤레를 다루는 규칙을 갖추는 것이다.

### 복소수와 복소평면

허수 단위(imaginary unit) $i$ 는 $i^2 = -1$ 인 수다.

> 두 실수 $a$, $b$ 로 $z = a + ib$ 라고 쓰는 수를 **복소수(complex number)** 라 한다. $a$ 를 실수부(real part), $b$ 를 허수부(imaginary part)라 하고 $\text{Re}\,z = a$, $\text{Im}\,z = b$ 로 쓴다.

허수부는 $ib$ 가 아니라 실수 $b$ 다. 복소수는 평면 위의 점 $(a, b)$ 로 그릴 수 있다. 가로축이 실수축, 세로축이 허수축인 이 평면을 **복소평면(complex plane)** 이라 한다(그림 1).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 1 — 복소평면. 복소수 z = a + ib 는 가로가 실수부 a, 세로가 허수부 b 인 점이다. 켤레 z* = a − ib 는 실수축에 대한 거울상이다. 크기 |z| 는 원점까지의 거리이고, 그 제곱은 z*z 와 같다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-qm-complex-plane-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-qm-complex-plane-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-qm-complex-plane-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="35.0,150.0 350.0,150.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-plane-currentColor)"/>
<polyline points="85.0,281.5 85.0,18.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-plane-currentColor)"/>
<text x="343.4" y="166.6" fill="currentColor" font-size="11" font-weight="400" text-anchor="end" opacity="0.70" dy="0">실수축</text>
<text x="98.2" y="35.1" fill="currentColor" font-size="11" font-weight="400" text-anchor="start" opacity="0.70" dy="0">허수축</text>
<polyline points="265.0,150.0 265.0,64.8" stroke="#199e70" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3"/>
<polyline points="85.0,64.8 265.0,64.8" stroke="#199e70" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 3"/>
<polyline points="265.0,150.0 265.0,235.2" stroke="#d95926" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="2 3"/>
<polyline points="85.0,150.0 265.0,64.8" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-complex-plane-3987e5)"/>
<polyline points="85.0,150.0 265.0,235.2" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="5 4" marker-end="url(#ah-qm-complex-plane-d95926)"/>
<circle cx="265.0" cy="64.8" r="4.0" fill="#3987e5"/>
<circle cx="265.0" cy="235.2" r="4.0" fill="#d95926"/>
<text x="273.0" y="56.6" fill="#3987e5" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>z = </tspan><tspan font-style="italic">a</tspan><tspan> + </tspan><tspan font-style="italic">ib</tspan></text>
<text x="273.0" y="251.5" fill="#d95926" font-size="14" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>z</tspan><tspan dy="-5.9" font-size="10.1">*</tspan><tspan dy="5.9"> = </tspan><tspan font-style="italic">a</tspan><tspan> − </tspan><tspan font-style="italic">ib</tspan></text>
<text x="265.0" y="166.2" fill="#199e70" font-size="13" font-weight="700" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">a</tspan></text>
<text x="77.0" y="68.8" fill="#199e70" font-size="13" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">b</tspan></text>
<text x="163.0" y="96.8" fill="#3987e5" font-size="13" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan>|z|</tspan></text>
<text x="535.0" y="60.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="0.90"><tspan>실수부 </tspan><tspan font-style="italic">a</tspan><tspan>, 허수부 </tspan><tspan font-style="italic">b</tspan><tspan> — 평면 위의 점 (</tspan><tspan font-style="italic">a</tspan><tspan>, </tspan><tspan font-style="italic">b</tspan><tspan>)</tspan></text>
<text x="535.0" y="105.0" fill="#d95926" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>켤레 z</tspan><tspan dy="-5.5" font-size="9.4">*</tspan><tspan dy="5.5"> = 실수축에 대한 거울상</tspan></text>
<text x="535.0" y="150.0" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>크기 |z| = √(</tspan><tspan font-style="italic">a</tspan><tspan>² + </tspan><tspan font-style="italic">b</tspan><tspan>²) = 원점까지의 거리</tspan></text>
<text x="535.0" y="205.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>z</tspan><tspan dy="-6.7" font-size="11.5">*</tspan><tspan dy="6.7">z = </tspan><tspan font-style="italic">a</tspan><tspan>² + </tspan><tspan font-style="italic">b</tspan><tspan>² = |z|²</tspan></text>
<text x="535.0" y="235.0" fill="currentColor" font-size="12.5" font-weight="400" text-anchor="middle" opacity="0.80"><tspan>언제나 0 이상인 실수</tspan></text>
</svg>
<figcaption><b>그림 1</b> — 복소평면. 복소수 <i>z</i> = <i>a</i> + <i>ib</i> 는 가로가 실수부 <i>a</i>, 세로가 허수부 <i>b</i> 인 점이다. 켤레 <i>z</i>* = <i>a</i> − <i>ib</i> 는 실수축에 대한 거울상이다. 크기 |<i>z</i>| 는 원점까지의 거리이고, 그 제곱은 <i>z</i>*<i>z</i> 와 같다.</figcaption>
</figure></div>

계산은 $i$ 를 문자처럼 다루다가 $i^2$ 을 $-1$ 로 바꾸면 된다. 더하기는 실수부끼리, 허수부끼리 더하고, 곱하기는 괄호를 푼다.

$$(a + ib)(c + id) = ac + iad + ibc + i^2bd = (ac - bd) + i(ad + bc)$$

$i \cdot (-i) = -i^2 = 1$ 이므로 $1/i = -i$ 다. Schrödinger 방정식을 $i\hbar$ 로 나눌 때 쓴다(01편 「처음 조건이 Ψ(x, 0) 하나면 되는 이유」).

### 켤레와 크기

$\Psi$ 의 값은 점마다 복소수이므로 $\lvert\Psi\rvert^2$ 이 무엇인지 분명히 해 두자. 필요한 것은 두 가지뿐이다.

> $z = a + ib$ 에서 $i$ 를 $-i$ 로 바꾼 $z^\ast = a - ib$ 를 $z$ 의 **복소켤레(complex conjugate)** 라 한다. 줄여서 켤레라고도 하고, 별표를 붙여 쓴다. $\lvert z\rvert = \sqrt{a^2 + b^2}$ 을 $z$ 의 **크기(절댓값, modulus)** 라 한다.

복소평면에서 켤레는 실수축에 대한 거울상이다(그림 1). 두 번 취하면 제자리다. 크기는 점 $(a, b)$ 에서 원점까지의 거리다. 그 제곱은 $z$ 와 켤레의 곱으로 쓸 수 있다.

$$z^*z = (a - ib)(a + ib) = a^2 + iab - iab - i^2b^2 = a^2 + b^2 = \lvert z\rvert^2$$

가운데 두 항은 부호가 반대라서 지워지고, 마지막 항은 $i^2 = -1$ 때문에 부호가 바뀌어 $+b^2$ 이 된다. 이 두 가지가 핵심이다. 파동함수에 그대로 쓰면

$$\bbox[6px, border: 2px solid #ff6b6b]{\lvert\Psi(x,t)\rvert^2 = \Psi^*(x,t)\,\Psi(x,t)}$$

이다. 결과 $a^2 + b^2$ 은 실수이고, 두 제곱의 합이라 **$\lvert\Psi\rvert^2$ 는 절대로 음수가 되지 않는다.** 확률밀도가 되기 위한 최소한의 조건을 만족하는 것이다. $\Psi$ 자체는 음수일 수도, 복소수일 수도 있으므로 $\Psi$ 를 그대로 확률로 쓸 수는 없다.

실수(real number)를 다루던 버릇대로 $\lvert z\rvert^2$ 을 $z^2$ 으로 쓰는 잘못을 흔히 한다. $z^2 = (a^2 - b^2) + 2iab$ 는 허수부가 남고 음수일 수도 있다. 확률밀도는 반드시 켤레와 곱한 $z^\ast z$ 다.

### 켤레를 다루는 규칙

켤레를 취할 때 쓰는 규칙은 몇 개 안 된다. 모두 $z = a + ib$ 로 풀어 써서 확인할 수 있다.

$$(z_1 + z_2)^* = z_1^* + z_2^*, \qquad (z_1z_2)^* = z_1^*z_2^*, \qquad i^* = -i$$

<details markdown="1">
<summary>확인 계산</summary>

합은 실수부끼리, 허수부끼리 더하므로 바로 보인다. 곱은 $z_1 = a + ib$, $z_2 = c + id$ 로 놓고 「복소수와 복소평면」의 곱셈 결과를 쓴다.

$$(z_1z_2)^* = (ac - bd) - i(ad + bc)$$

$$z_1^*z_2^* = (a - ib)(c - id) = ac - iad - ibc + i^2bd = (ac - bd) - i(ad + bc)$$

두 결과가 같다.

</details>

실수는 켤레를 취해도 그대로다. 거꾸로 $z^\ast = z$ 이면 $b = -b$, 곧 $b = 0$ 이다. 그래서 **어떤 양이 실수임을 보이려면 그 켤레가 자기 자신과 같음을 보이면 된다.**

$z + z^\ast = 2a$, $z - z^\ast = 2ib$ 이므로 실수부와 허수부를 켤레로 꺼낼 수 있다.

$$\text{Re}\,z = \frac{z + z^*}{2}, \qquad \text{Im}\,z = \frac{z - z^*}{2i}$$

곱의 켤레 규칙을 쓰면

$$\lvert z_1z_2\rvert^2 = (z_1z_2)^*(z_1z_2) = z_1^*z_2^*z_1z_2 = (z_1^*z_1)(z_2^*z_2) = \lvert z_1\rvert^2\lvert z_2\rvert^2$$

이므로 $\lvert z_1z_2\rvert = \lvert z_1\rvert\lvert z_2\rvert$, 곧 곱의 크기는 크기의 곱이다. 나눗셈은 분모의 켤레를 곱해 분모를 실수로 만든다. $z \ne 0$ 이면 $1/z = z^\ast/(z^\ast z) = z^\ast/\lvert z\rvert^2$ 이다.

마지막으로, 켤레와 미분은 순서를 바꿀 수 있다. 실수 변수 $t$ 에 대한 복소함수의 미분은 실수부와 허수부를 따로 미분한 것으로 정한다. $\Psi$ 는 $x$ 와 $t$ 의 함수라서, $x$ 는 상수로 두고 $t$ 로만 미분하는 것을 $\partial/\partial t$ 로 쓴다(편미분). 실수 함수 $u$, $v$ 로 $\Psi = u + iv$ 라 쓰면

$$\left(\frac{\partial\Psi}{\partial t}\right)^* = \frac{\partial u}{\partial t} - i\frac{\partial v}{\partial t} = \frac{\partial\Psi^*}{\partial t}$$

다. $x$ 미분과 적분도 마찬가지다.

*어디서 쓰이나* — $\lvert\Psi\rvert^2$ 의 통계적 해석(02편 「Born의 답 — 통계적 해석」), Schrödinger 방정식의 켤레(05편 「규격화는 시간이 지나도 유지된다」 3단계), 확률 흐름이 실수라는 것(06편 「확률 흐름」의 $\text{Im}$ 식), 기댓값(expectation value) $\int\Psi^\ast(\cdots)\Psi\,dx$ (07편 「기댓값을 계산하는 처방」).

> **더 공부하려면** — 복소평면과 표기는 Boas 3판 Ch.2 §3–4 (p.47~50), 켤레·절댓값·나눗셈 계산은 §5 (p.51~53). 조금 더 엄밀하게는 Arfken 7판 §1.8 (p.53~55).

---

## Euler 공식 ★★

> **참고 자료** — Griffiths §2.1 p.26 각주 3 / Boas 3판 Ch.2 §8 (p.60), §9 (p.61), §11 (p.67) / Arfken 7판 §1.8 (p.55)

이 절의 목표는 01편 예제 1.A 「평면파로 보는 1차 양자화」의 평면파(plane wave) $e^{i(kx - \omega t)}$, 05편 Problem 1.5 의 $e^{-i\omega t}$ 같은 복소 지수함수를 다루는 법이다. 2장부터는 거의 모든 파동함수에 들어 있다.

### 복소 지수함수의 정의

지수함수는 Taylor 급수로 쓸 수 있다.

$$e^z = 1 + z + \frac{z^2}{2!} + \frac{z^3}{3!} + \frac{z^4}{4!} + \cdots$$

$z$ 가 실수일 때 익숙한 식이지만, 오른쪽은 $z$ 가 복소수여도 아무 문제 없이 계산된다. 그래서 복소수 $z$ 에 대한 $e^z$ 를 이 급수로 정의한다. 실수 $\theta$ 에 대해 $z = i\theta$ 를 넣어 보자. $i$ 의 거듭제곱은 $i, -1, -i, 1$ 이 되풀이된다.

$$e^{i\theta} = 1 + i\theta - \frac{\theta^2}{2!} - i\frac{\theta^3}{3!} + \frac{\theta^4}{4!} + i\frac{\theta^5}{5!} - \cdots$$

$i$ 가 없는 항과 있는 항을 따로 모은다.

$$e^{i\theta} = \left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \cdots\right) + i\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \cdots\right)$$

두 괄호는 각각 $\cos\theta$ 와 $\sin\theta$ 의 Taylor 급수다. 따라서

$$\bbox[6px, border: 2px solid #ff6b6b]{e^{i\theta} = \cos\theta + i\sin\theta}$$

이다. 이것이 Euler 공식이다. 복소평면에서 $e^{i\theta}$ 는 반지름 1 인 원 위, 실수축과 각 $\theta$ 를 이루는 점이다(그림 2). 4분의 1 바퀴, 반 바퀴, 한 바퀴 돈 점은 $e^{i\pi/2} = i$, $e^{i\pi} = -1$, $e^{2\pi i} = 1$ 이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 2 — Euler 공식. eiθ 는 복소평면에서 반지름 1 인 원 위, 각도 θ 인 점이다. 실수부가 cos θ, 허수부가 sin θ 다. 켤레 e−iθ 는 실수축에 대한 거울상이고, 크기는 언제나 1 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-qm-euler-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-qm-euler-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-qm-euler-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="45.2,150.0 334.8,150.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-euler-currentColor)"/>
<polyline points="190.0,279.8 190.0,18.1" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-euler-currentColor)"/>
<text x="332.8" y="165.6" fill="currentColor" font-size="11" font-weight="400" text-anchor="end" opacity="0.70" dy="0">실수축</text>
<text x="196.2" y="28.5" fill="currentColor" font-size="11" font-weight="400" text-anchor="start" opacity="0.70" dy="0">허수축</text>
<polyline points="293.4,150.0 293.4,145.9 293.1,141.9 292.7,137.8 292.2,133.8 291.5,129.7 290.6,125.8 289.6,121.8 288.4,117.9 287.1,114.1 285.6,110.3 283.9,106.5 282.2,102.9 280.3,99.3 278.2,95.7 276.0,92.3 273.7,89.0 271.2,85.7 268.7,82.6 266.0,79.5 263.1,76.6 260.2,73.7 257.2,71.0 254.0,68.4 250.8,66.0 247.5,63.7 244.1,61.5 240.5,59.4 237.0,57.5 233.3,55.7 229.6,54.1 225.8,52.6 222.0,51.2 218.1,50.1 214.1,49.0 210.2,48.1 206.2,47.4 202.2,46.9 198.1,46.5 194.1,46.2 190.0,46.2 185.9,46.2 181.9,46.5 177.8,46.9 173.8,47.4 169.8,48.1 165.9,49.0 161.9,50.1 158.0,51.2 154.2,52.6 150.4,54.1 146.7,55.7 143.0,57.5 139.5,59.4 135.9,61.5 132.5,63.7 129.2,66.0 126.0,68.4 122.8,71.0 119.8,73.7 116.9,76.6 114.0,79.5 111.3,82.6 108.8,85.7 106.3,89.0 104.0,92.3 101.8,95.7 99.7,99.3 97.8,102.9 96.1,106.5 94.4,110.3 92.9,114.1 91.6,117.9 90.4,121.8 89.4,125.8 88.5,129.7 87.8,133.8 87.3,137.8 86.9,141.9 86.6,145.9 86.6,150.0 86.6,154.1 86.9,158.1 87.3,162.2 87.8,166.2 88.5,170.3 89.4,174.2 90.4,178.2 91.6,182.1 92.9,185.9 94.4,189.7 96.1,193.5 97.8,197.1 99.7,200.7 101.8,204.3 104.0,207.7 106.3,211.0 108.8,214.3 111.3,217.4 114.0,220.5 116.9,223.4 119.8,226.3 122.8,229.0 126.0,231.6 129.2,234.0 132.5,236.3 135.9,238.5 139.5,240.6 143.0,242.5 146.7,244.3 150.4,245.9 154.2,247.4 158.0,248.8 161.9,249.9 165.9,251.0 169.8,251.9 173.8,252.6 177.8,253.1 181.9,253.5 185.9,253.8 190.0,253.8 194.1,253.8 198.1,253.5 202.2,253.1 206.2,252.6 210.2,251.9 214.1,251.0 218.1,249.9 222.0,248.8 225.8,247.4 229.6,245.9 233.3,244.3 237.0,242.5 240.5,240.6 244.1,238.5 247.5,236.3 250.8,234.0 254.0,231.6 257.2,229.0 260.2,226.3 263.1,223.4 266.0,220.5 268.7,217.4 271.2,214.3 273.7,211.0 276.0,207.7 278.2,204.3 280.3,200.7 282.2,197.1 283.9,193.5 285.6,189.7 287.1,185.9 288.4,182.1 289.6,178.2 290.6,174.2 291.5,170.3 292.2,166.2 292.7,162.2 293.1,158.1 293.4,154.1 293.4,150.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polyline points="258.3,150.0 258.3,72.0" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3"/>
<polyline points="190.0,150.0 258.3,150.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="190.0,150.0 258.3,72.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-euler-3987e5)"/>
<polyline points="190.0,150.0 258.3,228.0" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="5 4" marker-end="url(#ah-qm-euler-d95926)"/>
<circle cx="258.3" cy="72.0" r="4.0" fill="#3987e5"/>
<circle cx="258.3" cy="228.0" r="4.0" fill="#d95926"/>
<text x="264.5" y="63.7" fill="#3987e5" font-size="15" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>e</tspan><tspan dy="-6.3" font-size="10.8" font-style="italic">iθ</tspan></text>
<text x="264.5" y="240.5" fill="#d95926" font-size="14" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>e</tspan><tspan dy="-5.9" font-size="10.1" font-style="italic">−iθ</tspan><tspan dy="5.9"> = (e</tspan><tspan dy="-5.9" font-size="10.1" font-style="italic">iθ</tspan><tspan dy="5.9">)*</tspan></text>
<text x="224.1" y="163.5" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>cos </tspan><tspan font-style="italic">θ</tspan></text>
<text x="263.4" y="111.0" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>sin </tspan><tspan font-style="italic">θ</tspan></text>
<polyline points="219.0,150.0 218.9,148.8 218.9,147.5 218.7,146.3 218.5,145.1 218.3,143.9 218.0,142.7 217.7,141.5 217.3,140.3 216.9,139.1 216.4,138.0 215.9,136.9 215.3,135.8 214.7,134.7 214.0,133.7 213.3,132.7 212.5,131.7 211.7,130.8 210.9,129.9 210.0,129.0 209.1,128.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="227.2" y="137.5" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">θ</tspan></text>
<text x="81.4" y="41.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.75" dy="0">반지름 1</text>
<text x="520.0" y="80.0" fill="currentColor" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>e</tspan><tspan dy="-7.1" font-size="12.2" font-style="italic">iθ</tspan><tspan dy="7.1"> = cos </tspan><tspan font-style="italic">θ</tspan><tspan> + </tspan><tspan font-style="italic">i</tspan><tspan> sin </tspan><tspan font-style="italic">θ</tspan></text>
<text x="520.0" y="130.0" fill="currentColor" font-size="12.5" font-weight="400" text-anchor="middle" opacity="0.85"><tspan>θ 가 늘면 단위원을 반시계 방향으로 돈다</tspan></text>
<text x="520.0" y="175.0" fill="#d95926" font-size="12.5" font-weight="400" text-anchor="middle" opacity="0.95"><tspan>켤레 = 실수축에 대한 거울상</tspan></text>
<text x="520.0" y="220.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>|e</tspan><tspan dy="-5.9" font-size="10.1" font-style="italic">iθ</tspan><tspan dy="5.9">|² = cos²</tspan><tspan font-style="italic">θ</tspan><tspan> + sin²</tspan><tspan font-style="italic">θ</tspan><tspan> = 1</tspan></text>
</svg>
<figcaption><b>그림 2</b> — Euler 공식. e<sup><i>iθ</i></sup> 는 복소평면에서 반지름 1 인 원 위, 각도 <i>θ</i> 인 점이다. 실수부가 cos <i>θ</i>, 허수부가 sin <i>θ</i> 다. 켤레 e<sup>−<i>iθ</i></sup> 는 실수축에 대한 거울상이고, 크기는 언제나 1 이다.</figcaption>
</figure></div>

### 자주 쓰는 성질

$\theta$ 가 실수일 때 Euler 공식에서 바로 나오는 성질들이다.

- **켤레**: $(e^{i\theta})^\ast = \cos\theta - i\sin\theta$ 이고, 이것은 $\cos(-\theta) + i\sin(-\theta) = e^{-i\theta}$ 다. 지수의 $i$ 를 $-i$ 로 바꾸면 된다.
- **곱**: $e^{i\theta}e^{i\phi} = e^{i(\theta + \phi)}$. 지수법칙이 그대로 성립한다(아래 확인 계산). 일반적으로 복소수 $z_1$, $z_2$ 에 대해서도 $e^{z_1}e^{z_2} = e^{z_1 + z_2}$ 이고, 급수 정의에서 증명할 수 있다(「더 공부하려면」 참고).
- **크기**: 켤레와 곱의 성질에서 $\lvert e^{i\theta}\rvert^2 = e^{-i\theta}e^{i\theta} = e^0 = 1$. Euler 공식으로 보면 $\cos^2\theta + \sin^2\theta = 1$ 이다.
- **미분**: $\frac{d}{d\theta}e^{i\theta} = i\,e^{i\theta}$. 01편 예제 1.A 에서 평면파를 미분할 때 쓴다. 근거는 「복소 지수의 미분」에 있다.

<details markdown="1">
<summary>확인 계산 — 곱의 성질과 삼각함수의 덧셈정리</summary>

Euler 공식으로 풀어 곱하고 $i^2 = -1$ 을 쓴다.

$$\begin{aligned}
e^{i\theta}e^{i\phi} &= (\cos\theta + i\sin\theta)(\cos\phi + i\sin\phi) \\
&= (\cos\theta\cos\phi - \sin\theta\sin\phi) + i(\sin\theta\cos\phi + \cos\theta\sin\phi) \\
&= \cos(\theta + \phi) + i\sin(\theta + \phi) = e^{i(\theta + \phi)}
\end{aligned}$$

셋째 줄은 삼각함수의 덧셈정리다. 거꾸로 읽으면, 외우기 힘든 덧셈정리가 지수법칙 한 줄에 들어 있다.

</details>

「켤레를 다루는 규칙」의 $\text{Re}$, $\text{Im}$ 식에 $z = e^{i\theta}$ 를 넣으면 $\cos$ 과 $\sin$ 을 지수함수로 쓸 수 있다.

$$\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}$$

양자역학에서 가장 많이 쓰는 것은 크기가 1이라는 성질이다. 파동함수에 $e^{-i\omega t}$ 같은 인자가 곱해져 있어도 $\lvert\Psi\rvert^2$ 을 계산하면 사라진다.

$$\lvert f(x)\,e^{-i\omega t}\rvert^2 = \big(f(x)\,e^{-i\omega t}\big)^*\big(f(x)\,e^{-i\omega t}\big) = \lvert f(x)\rvert^2\,e^{i\omega t}e^{-i\omega t} = \lvert f(x)\rvert^2$$

*어디서 쓰이나* — 01편 예제 1.A 「평면파로 보는 1차 양자화」의 평면파, 05편 Problem 1.5·06편 Problem 1.14 의 시간 인자, 08편 「평면파를 더해 파속 만들기」, 2장(11편) 정상상태(stationary state).

> **더 공부하려면** — 복소 지수함수를 급수로 정의하는 것과 일반 지수법칙 $e^{z_1}e^{z_2} = e^{z_1 + z_2}$ 는 Boas 3판 Ch.2 §8 (p.60, 식 8.2), Euler 공식은 §9 (p.61), $\cos$·$\sin$ 을 지수함수로 쓰는 것은 §11 (p.67). 급수를 다시 묶어도 되는 이유(절대수렴)는 Arfken 7판 §1.8 (p.55).

---

## 위상(phase) ★★

> **참고 자료** — Griffiths Prob 1.8 (p.18), Prob 2.6 (p.38) / Boas 3판 Ch.2 §4 (p.49~50) / Arfken 7판 §1.8 (p.56~58)

이 절의 목표는 복소수를 크기와 위상으로 쓰고, 파동함수에서 어떤 위상이 물리적 의미를 갖는지 가려내는 것이다.

### 크기와 위상으로 쓰기

복소평면의 점은 원점까지의 거리 $\lvert z\rvert$ 와 실수축에서 잰 각 $\varphi$ 로도 정할 수 있다(그림 3 (가)). $a = \lvert z\rvert\cos\varphi$, $b = \lvert z\rvert\sin\varphi$ 이므로 Euler 공식을 쓰면 $z = \lvert z\rvert(\cos\varphi + i\sin\varphi) = \lvert z\rvert e^{i\varphi}$ 다.

> 0 이 아닌 복소수를 $z = \lvert z\rvert\,e^{i\varphi}$ ($\varphi$ 는 실수)로 쓴 것을 **극형식(polar form)** 이라 하고, 각 $\varphi$ 를 $z$ 의 **위상(phase)** 이라 한다. 편각(argument)이라고도 한다.

$e^{2\pi i} = 1$ 이므로 $\varphi$ 와 $\varphi + 2\pi$ 는 같은 점이다. $z = 0$ 은 원점이라 각을 정할 수 없으므로 위상이 없다. 극형식과 위상은 $z \ne 0$ 일 때만 쓴다.

흔히 위상을 $\arctan(b/a)$ 로 구하는데, 이 식은 $-\pi/2$ 와 $\pi/2$ 사이의 값만 주어 $a < 0$ 이면 틀린다. $z = -1 - i$ 는 $\arctan 1 = \pi/4$ 가 나오지만 셋째 사분면의 점이라 맞는 위상은 $5\pi/4$ 다($2\pi$ 를 빼서 $-3\pi/4$ 라고 써도 같은 점이다). $a = 0$ 이면 $b/a$ 를 계산할 수도 없다. **위상은 그림을 그려 사분면을 확인하고 정한다**(문제 0A-1).

극형식이 편한 까닭은 곱셈에 있다. $z_1$, $z_2$ 가 모두 0 이 아니면 「Euler 공식」의 곱 성질에서

$$z_1z_2 = \lvert z_1\rvert\lvert z_2\rvert\,e^{i(\varphi_1 + \varphi_2)}$$

이다. 곱하면 크기는 곱해지고 위상은 더해진다(그림 3 (나)). 둘 중 하나가 0 이면 곱은 0 이다. 크기가 1 인 $e^{i\alpha}$ 를 곱하는 것은 화살표를 $\alpha$ 만큼 돌리는 것이다. 켤레는 위상의 부호를 바꾼다($z^\ast = \lvert z\rvert e^{-i\varphi}$).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 3 — (가) 복소수는 크기 |z| 와 각도 φ 로도 정해진다. 이 각도가 위상이고, z = |z| eiφ 로 쓴다. (나) 두 복소수를 곱하면 크기는 곱해지고 위상은 더해진다. 그래서 크기가 1 인 eiα 를 곱하는 것은 화살표를 α 만큼 돌리는 것과 같다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-qm-complex-polar-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-qm-complex-polar-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-qm-complex-polar-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-qm-complex-polar-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<rect x="15.0" y="30.0" width="330.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="180.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(가) 크기와 위상</tspan></text>
<polyline points="27.5,238.4 332.5,238.4" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-polar-currentColor)"/>
<polyline points="71.0,280.1 71.0,41.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-polar-currentColor)"/>
<text x="325.9" y="254.1" fill="currentColor" font-size="11" font-weight="400" text-anchor="end" opacity="0.70" dy="0">실수축</text>
<text x="84.2" y="57.6" fill="currentColor" font-size="11" font-weight="400" text-anchor="start" opacity="0.70" dy="0">허수축</text>
<polyline points="240.5,238.4 240.5,107.4" stroke="#199e70" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3"/>
<polyline points="71.0,238.4 240.5,238.4" stroke="#199e70" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="71.0,238.4 240.5,107.4" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-complex-polar-3987e5)"/>
<circle cx="240.5" cy="107.4" r="4.0" fill="#3987e5"/>
<polyline points="123.3,238.4 123.3,237.0 123.3,235.6 123.2,234.2 123.0,232.8 122.8,231.3 122.6,229.9 122.3,228.6 122.0,227.2 121.6,225.8 121.3,224.4 120.8,223.1 120.3,221.7 119.8,220.4 119.3,219.1 118.7,217.8 118.1,216.5 117.4,215.2 116.7,214.0 115.9,212.8 115.2,211.6 114.4,210.4 113.5,209.2 112.6,208.1 111.7,207.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="135.8" y="220.5" fill="currentColor" font-size="14" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">φ</tspan></text>
<text x="143.3" y="158.6" fill="#3987e5" font-size="13" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan>|z|</tspan></text>
<text x="155.8" y="258.7" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>|z| cos </tspan><tspan font-style="italic">φ</tspan></text>
<text x="246.7" y="172.9" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>|z| sin </tspan><tspan font-style="italic">φ</tspan></text>
<text x="228.0" y="93.1" fill="#3987e5" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00" dy="0"><tspan>z = |z| e</tspan><tspan dy="-6.1" font-size="10.4" font-style="italic">iφ</tspan></text>
<rect x="355.0" y="30.0" width="330.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="520.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(나) 곱하면 크기는 곱해지고 위상은 더해진다</tspan></text>
<polyline points="367.5,238.4 672.5,238.4" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-polar-currentColor)"/>
<polyline points="411.0,280.1 411.0,41.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-complex-polar-currentColor)"/>
<polyline points="411.0,238.4 553.8,196.2" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-complex-polar-3987e5)"/>
<polyline points="411.0,238.4 527.6,158.8" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-complex-polar-d95926)"/>
<polyline points="411.0,238.4 515.1,107.7" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-complex-polar-199e70)"/>
<polyline points="458.4,238.4 458.4,237.8 458.3,237.3 458.3,236.7 458.3,236.1 458.3,235.6 458.2,235.0 458.2,234.5 458.1,233.9 458.1,233.3 458.0,232.8 457.9,232.2 457.8,231.6 457.7,231.1 457.6,230.5 457.5,230.0 457.4,229.4 457.3,228.9 457.2,228.3 457.0,227.8 456.9,227.2 456.7,226.7 456.6,226.1 456.4,225.6 456.2,225.0" stroke="#3987e5" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="488.2,238.4 488.2,236.5 488.1,234.6 488.0,232.7 487.8,230.8 487.6,228.9 487.3,227.0 487.0,225.1 486.6,223.3 486.2,221.4 485.7,219.5 485.1,217.7 484.6,215.9 483.9,214.1 483.3,212.3 482.5,210.5 481.7,208.8 480.9,207.0 480.0,205.3 479.1,203.6 478.2,201.9 477.2,200.3 476.1,198.7 475.0,197.1 473.9,195.5" stroke="#d95926" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="529.3,238.4 529.3,234.1 529.0,229.7 528.6,225.4 528.0,221.1 527.2,216.9 526.2,212.6 525.1,208.4 523.8,204.3 522.4,200.1 520.8,196.1 519.0,192.1 517.0,188.2 515.0,184.3 512.7,180.6 510.3,176.9 507.8,173.3 505.1,169.8 502.3,166.4 499.3,163.1 496.2,159.9 493.0,156.9 489.7,153.9 486.3,151.1 482.7,148.4" stroke="#199e70" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="561.3" y="210.5" fill="#3987e5" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>z</tspan><tspan dy="3.9" font-size="10.1">1</tspan></text>
<text x="535.1" y="156.5" fill="#d95926" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>z</tspan><tspan dy="3.9" font-size="10.1">2</tspan></text>
<text x="521.4" y="98.1" fill="#199e70" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>z</tspan><tspan dy="3.9" font-size="10.1">1</tspan><tspan dy="-3.9">z</tspan><tspan dy="3.9" font-size="10.1">2</tspan></text>
<text x="538.1" y="65.7" fill="#199e70" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan>크기 |z</tspan><tspan dy="3.5" font-size="9.0">1</tspan><tspan dy="-3.5">||z</tspan><tspan dy="3.5" font-size="9.0">2</tspan><tspan dy="-3.5">|</tspan></text>
<text x="538.1" y="87.2" fill="#199e70" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan>위상 </tspan><tspan font-style="italic">φ</tspan><tspan dy="3.5" font-size="9.0">1</tspan><tspan dy="-3.5"> + </tspan><tspan font-style="italic">φ</tspan><tspan dy="3.5" font-size="9.0">2</tspan></text>
</svg>
<figcaption><b>그림 3</b> — (가) 복소수는 크기 |<i>z</i>| 와 각도 <i>φ</i> 로도 정해진다. 이 각도가 위상이고, <i>z</i> = |<i>z</i>| e<sup><i>iφ</i></sup> 로 쓴다. (나) 두 복소수를 곱하면 크기는 곱해지고 위상은 더해진다. 그래서 크기가 1 인 e<sup><i>iα</i></sup> 를 곱하는 것은 화살표를 <i>α</i> 만큼 돌리는 것과 같다.</figcaption>
</figure></div>

파동의 "위상"도 같은 말이다. $\cos(kx - \omega t)$ 의 위상 $kx - \omega t$ 는 $e^{i(kx - \omega t)}$ 의 복소평면 위 각이다.

### 파동함수의 위상

파동함수도 $\Psi \ne 0$ 인 점마다 $\Psi(x,t) = \lvert\Psi(x,t)\rvert\,e^{i\varphi(x,t)}$ 로 쓸 수 있다. 확률밀도 $\lvert\Psi\rvert^2$ 에는 크기만 들어 있다. 위상은 두 종류로 나눠 생각해야 한다.

> 파동함수 전체에 곱한, $x$ 와 상관없는 위상 인자 $e^{i\alpha}$ 를 **전체 위상(overall phase)** 이라 한다. 두 파동함수를 더할 때 두 항의 위상 차이를 **상대 위상(relative phase)** 이라 한다.

전체 위상부터 보자. $\lvert e^{i\alpha}\Psi\rvert^2 = e^{-i\alpha}e^{i\alpha}\Psi^\ast\Psi = \lvert\Psi\rvert^2$ 이다. 기댓값 $\int\Psi^\ast(\cdots)\Psi\,dx$ 도 그대로다(07편 「기댓값을 계산하는 처방」). 1장에서 쓰는 연산자($\hat x$, $\hat p$, $\hat H$)는 모두 $x$ 의 함수를 곱하거나 $x$ 로 미분하는 것으로 만들어지므로, 상수 $e^{i\alpha}$ 는 그대로 남아 앞의 $e^{-i\alpha}$ 와 지워진다. 그래서 어떤 기댓값으로도 둘을 구별할 수 없고, $e^{i\alpha}\Psi$ 와 $\Psi$ 는 같은 물리적 상태다. 일반적인 증명은 3장(21편)에서 한다.

상대 위상은 두 파동함수를 더할 때 나타난다. $\Psi_1 + \Psi_2$ 의 확률밀도를 켤레의 규칙으로 풀면

$$\lvert\Psi_1 + \Psi_2\rvert^2 = \lvert\Psi_1\rvert^2 + \lvert\Psi_2\rvert^2 + \Psi_1^*\Psi_2 + \big(\Psi_1^*\Psi_2\big)^*$$

이다. 마지막 두 항은 서로 켤레라서 더하면 실수부의 두 배다. $\Psi_1^\ast\Psi_2 = \lvert\Psi_1\rvert\lvert\Psi_2\rvert e^{i(\varphi_2 - \varphi_1)}$ 이므로

$$\bbox[6px, border: 2px solid #ff6b6b]{\lvert\Psi_1 + \Psi_2\rvert^2 = \lvert\Psi_1\rvert^2 + \lvert\Psi_2\rvert^2 + 2\lvert\Psi_1\rvert\lvert\Psi_2\rvert\cos(\varphi_2 - \varphi_1)}$$

이다. 셋째 항이 간섭항(interference term)이다. 위상 차이가 0 이면 보강, $\pi$ 면 상쇄다. 한 항에만 위상 인자를 곱하면 확률밀도가 바뀌고, 두 항에 같은 인자를 곱하면 그대로다(그림 4). 02편 Example 1.1 의 간섭무늬도 이 항이 화면 위 위치에 따라 바뀌어 생긴다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 310" width="100%" role="img" aria-label="그림 4 — 전체 위상과 상대 위상. 점선은 돌리기 전, 실선은 돌린 뒤다. (가) 두 항에 같은 eiα 를 곱하면 화살표 셋이 함께 돌아서 합의 길이 |Ψ1 + Ψ2| 가 바뀌지 않는다. (나) 한 항에만 곱하면 두 화살표 사이의 각이 바뀌어 합의 길이가 달라진다. 파동함수의 위상 가운데 간섭항에 나타나는 것은 상대 위상뿐이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-qm-relative-phase-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-qm-relative-phase-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-qm-relative-phase-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-qm-relative-phase-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<rect x="15.0" y="30.0" width="330.0" height="240.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="180.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(가) 둘 다 α 만큼 돌린다 — 전체 위상</tspan></text>
<polyline points="25.0,225.9 335.0,225.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-relative-phase-currentColor)"/>
<polyline points="125.0,260.2 125.0,37.8" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-relative-phase-currentColor)"/>
<polyline points="125.0,225.9 235.0,206.3" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-3987e5)"/>
<polyline points="235.0,206.3 280.0,132.9" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-d95926)"/>
<polyline points="125.0,225.9 280.0,132.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-199e70)"/>
<polyline points="125.0,225.9 177.7,129.3" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-3987e5)"/>
<polyline points="177.7,129.3 146.9,49.1" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-d95926)"/>
<polyline points="125.0,225.9 146.9,49.1" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-199e70)"/>
<text x="166.4" y="187.4" fill="#3987e5" font-size="13" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">1</tspan></text>
<text x="174.3" y="91.2" fill="#d95926" font-size="13" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">2</tspan></text>
<text x="113.9" y="137.3" fill="#199e70" font-size="13" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">1</tspan><tspan dy="-3.8">+Ψ</tspan><tspan dy="3.8" font-size="9.7">2</tspan></text>
<text x="180.0" y="292.0" fill="#199e70" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>|Ψ</tspan><tspan dy="3.6" font-size="9.4">1</tspan><tspan dy="-3.6"> + Ψ</tspan><tspan dy="3.6" font-size="9.4">2</tspan><tspan dy="-3.6">| 는 그대로 — 모양 전체가 돌 뿐</tspan></text>
<rect x="355.0" y="30.0" width="330.0" height="240.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="520.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(나) Ψ</tspan><tspan dy="3.8" font-size="9.7">2</tspan><tspan dy="-3.8"> 만 α 만큼 돌린다 — 상대 위상</tspan></text>
<polyline points="365.0,225.9 675.0,225.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-relative-phase-currentColor)"/>
<polyline points="465.0,260.2 465.0,37.8" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-relative-phase-currentColor)"/>
<polyline points="465.0,225.9 575.0,206.3" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-3987e5)"/>
<polyline points="575.0,206.3 620.0,132.9" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-d95926)"/>
<polyline points="465.0,225.9 620.0,132.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-qm-relative-phase-199e70)"/>
<polyline points="465.0,225.9 575.0,206.3" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-3987e5)"/>
<polyline points="575.0,206.3 544.2,126.1" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-d95926)"/>
<polyline points="465.0,225.9 544.2,126.1" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-relative-phase-199e70)"/>
<text x="520.0" y="204.4" fill="#3987e5" font-size="13" font-weight="700" text-anchor="middle" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">1</tspan></text>
<text x="569.6" y="166.2" fill="#d95926" font-size="13" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">2</tspan></text>
<text x="539.2" y="114.4" fill="#199e70" font-size="13" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan>Ψ</tspan><tspan dy="3.8" font-size="9.7">1</tspan><tspan dy="-3.8">+Ψ</tspan><tspan dy="3.8" font-size="9.7">2</tspan></text>
<text x="520.0" y="292.0" fill="#199e70" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>|Ψ</tspan><tspan dy="3.6" font-size="9.4">1</tspan><tspan dy="-3.6"> + Ψ</tspan><tspan dy="3.6" font-size="9.4">2</tspan><tspan dy="-3.6">| 가 달라진다 — 간섭</tspan></text>
</svg>
<figcaption><b>그림 4</b> — 전체 위상과 상대 위상. 점선은 돌리기 전, 실선은 돌린 뒤다. (가) 두 항에 같은 e<sup><i>iα</i></sup> 를 곱하면 화살표 셋이 함께 돌아서 합의 길이 |Ψ<sub>1</sub> + Ψ<sub>2</sub>| 가 바뀌지 않는다. (나) 한 항에만 곱하면 두 화살표 사이의 각이 바뀌어 합의 길이가 달라진다. 파동함수의 위상 가운데 간섭항에 나타나는 것은 상대 위상뿐이다.</figcaption>
</figure></div>

**중요** — 전체 위상은 물리적 의미가 없고, 상대 위상은 의미가 있다. "위상은 $\lvert\Psi\rvert^2$ 에 안 나오니 무시해도 된다"는 틀렸다. 지울 수 있는 것은 모든 $x$ 에 똑같이 곱한 전체 위상뿐이다. $e^{ikx}$ 처럼 $x$ 에 따라 달라지는 위상은 $\lvert\Psi\rvert^2$ 을 바꾸지 않지만 운동량을 바꾼다(07편 예제 1.C).
{: .notice--danger}

### 예제 — 상대 위상이 무늬를 옮긴다

$k > 0$ 이고 $\alpha$, $\beta$ 가 실수 상수일 때 $f(x) = e^{ikx} + e^{i\alpha}\,e^{-ikx}$ 라 하자. 둘째 항에만 위상 인자를 붙였다.

- (a) $\lvert f(x)\rvert^2$ 을 구하라. $\alpha$ 를 바꾸면 무엇이 달라지는가?
- (b) $g(x) = e^{i\beta}f(x)$ 의 $\lvert g\rvert^2$ 은 어떤가?

<details markdown="1">
<summary>풀이</summary>

**(a)** 두 항의 크기는 모두 1이다. 위상은 첫째 항이 $\varphi_1 = kx$, 둘째 항이 $\varphi_2 = \alpha - kx$ 다. 상대 위상 공식에 넣는다.

$$\lvert f\rvert^2 = 1 + 1 + 2\cos\big((\alpha - kx) - kx\big) = 2 + 2\cos(2kx - \alpha)$$

$\cos$ 은 짝함수라 $\cos(\alpha - 2kx) = \cos(2kx - \alpha)$ 로 썼다. 공식을 쓰지 않고 직접 곱해도 된다.

$$\begin{aligned}
\lvert f\rvert^2 &= \big(e^{-ikx} + e^{-i\alpha}e^{ikx}\big)\big(e^{ikx} + e^{i\alpha}e^{-ikx}\big) \\
&= 1 + e^{i\alpha}e^{-2ikx} + e^{-i\alpha}e^{2ikx} + 1 \\
&= 2 + 2\cos(2kx - \alpha)
\end{aligned}$$

가운데 두 항은 서로 켤레라서, 「Euler 공식」의 $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$ 에 $\theta = 2kx - \alpha$ 를 넣어 묶었다.

$\lvert f\rvert^2$ 은 0 과 4 사이를 오가는 줄무늬다. 최댓값은 $2kx - \alpha = 2\pi n$ ($n$ 은 정수), 곧 $x = \alpha/(2k) + n\pi/k$ 에 있다. **$\alpha = 0$ 일 때와 비교하면 줄무늬 전체가 $\alpha/(2k)$ 만큼 옮겨 간다.** $\alpha = 0$ 이면 $f = 2\cos kx$ 라 $\lvert f\rvert^2 = 4\cos^2 kx$ 이고, $\alpha = \pi$ 면 $f = e^{ikx} - e^{-ikx} = 2i\sin kx$ 라 $\lvert f\rvert^2 = 4\sin^2 kx$ 다. 밝은 곳과 어두운 곳이 맞바뀐다.

**(b)** $\lvert e^{i\beta}\rvert = 1$ 이고 곱의 크기는 크기의 곱이므로

$$\lvert g\rvert^2 = \lvert e^{i\beta}\rvert^2\,\lvert f\rvert^2 = 2 + 2\cos(2kx - \alpha)$$

로 (a) 와 똑같다. 두 항에 같은 위상을 곱했으니 상대 위상 $\alpha$ 가 그대로이기 때문이다. 전체 위상 $\beta$ 는 어디에도 흔적을 남기지 않는다.

</details>

*어디서 쓰이나* — 05편 「규격화 조건」의 참고 상자(규격화 상수의 위상), 06편 문제 1.E, 07편 Problem 1.8 (퍼텐셜에 상수를 더하면 $x$ 와 상관없는 위상 인자가 붙는다)과 예제 1.C, 12편 Problem 2.6 (상대 위상을 바꾸면 $\langle x\rangle$ 가 달라진다).

> **더 공부하려면** — 극형식과 위상(편각)은 Boas 3판 Ch.2 §4 (p.49~50), 극형식의 곱셈은 §5 (p.51~53). 더 깊게는 Arfken 7판 §1.8 "Polar Representation" (p.56~58).

---

## 복소 지수의 미분 ★★

> **참고 자료** — Boas 3판 Ch.2 §8 (p.60~61) / Arfken 7판 §1.8 (p.55, 급수 정의)

이 절의 목표는 지수함수의 미분 규칙 $\frac{d}{du}e^{cu} = c\,e^{cu}$ 가 $c$ 가 복소수여도 성립함을 보이고, 파동함수를 미분할 때 쓰는 꼴로 정리하는 것이다. 여기서 $u$ 는 $x$ 나 $t$ 같은 실수 변수다.

### 미분 규칙

「켤레를 다루는 규칙」에서 정한 것처럼 복소함수의 미분은 실수부와 허수부를 따로 미분한 것이다. 그래서 합의 미분, 곱의 미분, 연쇄법칙이 실수 함수와 똑같이 성립하고, 이것으로 다음 규칙을 증명할 수 있다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\frac{d}{du}e^{cu} = c\,e^{cu} \qquad (c \text{ 는 복소수 상수, } u \text{ 는 실수 변수})}$$

<details markdown="1">
<summary>확인 계산</summary>

$c = \gamma + i\delta$ ($\gamma$, $\delta$ 는 실수)라 하면 지수법칙으로 $e^{cu} = e^{\gamma u}e^{i\delta u}$ 다. 순허수 지수 부분을 Euler 공식으로 풀어 미분한다.

$$\frac{d}{du}e^{i\delta u} = \frac{d}{du}\big(\cos\delta u + i\sin\delta u\big) = -\delta\sin\delta u + i\delta\cos\delta u$$

$-\sin\delta u = i \cdot i\sin\delta u$ 로 보면 $i\delta$ 를 묶어 낼 수 있다.

$$-\delta\sin\delta u + i\delta\cos\delta u = i\delta\big(\cos\delta u + i\sin\delta u\big) = i\delta\,e^{i\delta u}$$

이제 곱의 미분을 쓴다.

$$\frac{d}{du}\big(e^{\gamma u}e^{i\delta u}\big) = \gamma e^{\gamma u}e^{i\delta u} + e^{\gamma u}\cdot i\delta\,e^{i\delta u} = (\gamma + i\delta)\,e^{cu}$$

급수 $e^{cu} = \sum_n (cu)^n/n!$ 을 항마다 미분해도 된다. $n$ 번째 항의 미분 $c^nu^{n-1}/(n-1)!$ 은 $c$ 곱하기 앞 항이므로, 모두 더하면 $c$ 곱하기 원래 급수다.

</details>

한 번 더 미분하면 $c$ 가 한 번 더 나온다. $c = ik$ 면 $c^2 = -k^2$ 이다.

### 기하학적 의미 — $i$ 를 곱하면 90° 돈다

$i = e^{i\pi/2}$ 이므로 $i$ 를 곱하면 위상이 $\pi/2$ 늘어 화살표가 90° 돈다(그림 5 (가)). 그래서 $\frac{d}{d\theta}e^{i\theta} = i\,e^{i\theta}$ 는 단위원 위의 점이 반지름에 수직인 방향, 곧 원의 접선 방향으로 움직인다는 뜻이다(그림 5 (나)). 점은 원을 벗어나지 않고, $\lvert e^{i\theta}\rvert = 1$ 과 맞는다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 5 — (가) i = eiπ/2 이므로 i 를 곱하면 크기는 그대로이고 위상만 90° 늘어난다. 네 번 곱하면 제자리다. (나) 그래서 eiθ 를 θ 로 미분한 ieiθ 는 반지름에 수직, 곧 원의 접선 방향이다. 점은 단위원을 벗어나지 않고 속력 1 로 돈다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-qm-times-i-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-qm-times-i-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-qm-times-i-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<rect x="15.0" y="30.0" width="330.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="180.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(가) </tspan><tspan font-style="italic">i</tspan><tspan> 를 곱하면 90° 돌아간다</tspan></text>
<polyline points="24.4,165.7 335.6,165.7" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<polyline points="180.0,285.5 180.0,36.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<polyline points="180.0,165.7 277.6,118.9" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-times-i-3987e5)"/>
<text x="285.2" y="123.6" fill="#3987e5" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>z</tspan></text>
<polyline points="180.0,165.7 132.8,68.8" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-times-i-d95926)"/>
<text x="125.3" y="63.2" fill="#d95926" font-size="14" font-weight="700" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">i</tspan><tspan>z</tspan></text>
<polyline points="180.0,165.7 82.4,212.5" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<text x="72.9" y="212.5" fill="currentColor" font-size="14" font-weight="700" text-anchor="end" opacity="0.70" dy="0"><tspan>−z</tspan></text>
<polyline points="180.0,165.7 227.2,262.6" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<text x="236.6" y="273.8" fill="currentColor" font-size="14" font-weight="700" text-anchor="start" opacity="0.70" dy="0"><tspan>−</tspan><tspan font-style="italic">i</tspan><tspan>z</tspan></text>
<polyline points="215.7,148.6 214.5,146.3 213.1,144.1 211.6,142.0 210.0,140.0 208.2,138.1 206.4,136.3 204.4,134.7 202.3,133.2 200.1,131.8 197.8,130.6 195.5,129.5 193.0,128.6 190.6,127.8 188.0,127.2 185.5,126.8 182.9,126.5 180.3,126.4 177.7,126.4 175.2,126.7 172.6,127.1 170.1,127.6 167.6,128.4 165.1,129.2 162.8,130.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<text x="161.1" y="107.7" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.85" dy="0"><tspan>90°</tspan></text>
<text x="29.1" y="276.1" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.85" dy="0"><tspan font-style="italic">i</tspan><tspan> = e</tspan><tspan dy="-5.5" font-size="9.4" font-style="italic">iπ/2</tspan></text>
<rect x="355.0" y="30.0" width="330.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<text x="520.0" y="22.0" fill="currentColor" font-size="13.5" font-weight="700" text-anchor="middle" opacity="0.90"><tspan>(나) </tspan><tspan font-style="italic">θ</tspan><tspan> 로 미분하면 접선 방향</tspan></text>
<polyline points="363.9,176.5 676.1,176.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<polyline points="520.0,284.9 520.0,38.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-qm-times-i-currentColor)"/>
<polyline points="609.2,176.5 609.1,171.9 608.7,167.3 608.1,162.6 607.2,158.1 606.2,153.6 604.8,149.1 603.3,144.7 601.5,140.4 599.5,136.2 597.2,132.1 594.8,128.2 592.2,124.3 589.3,120.7 586.3,117.1 583.1,113.7 579.7,110.5 576.1,107.5 572.4,104.7 568.6,102.1 564.6,99.6 560.5,97.4 556.3,95.4 552.0,93.6 547.6,92.1 543.1,90.8 538.5,89.7 534.0,88.8 529.3,88.2 524.7,87.9 520.0,87.7 515.3,87.9 510.7,88.2 506.0,88.8 501.5,89.7 496.9,90.8 492.4,92.1 488.0,93.6 483.7,95.4 479.5,97.4 475.4,99.6 471.4,102.1 467.6,104.7 463.9,107.5 460.3,110.5 456.9,113.7 453.7,117.1 450.7,120.7 447.8,124.3 445.2,128.2 442.8,132.1 440.5,136.2 438.5,140.4 436.7,144.7 435.2,149.1 433.8,153.6 432.8,158.1 431.9,162.6 431.3,167.3 430.9,171.9 430.8,176.5 430.9,181.2 431.3,185.8 431.9,190.4 432.8,195.0 433.8,199.5 435.2,204.0 436.7,208.4 438.5,212.7 440.5,216.9 442.8,220.9 445.2,224.9 447.8,228.7 450.7,232.4 453.7,236.0 456.9,239.3 460.3,242.5 463.9,245.6 467.6,248.4 471.4,251.0 475.4,253.5 479.5,255.7 483.7,257.7 488.0,259.5 492.4,261.0 496.9,262.3 501.5,263.4 506.0,264.3 510.7,264.9 515.3,265.2 520.0,265.4 524.7,265.2 529.3,264.9 534.0,264.3 538.5,263.4 543.1,262.3 547.6,261.0 552.0,259.5 556.3,257.7 560.5,255.7 564.6,253.5 568.6,251.0 572.4,248.4 576.1,245.6 579.7,242.5 583.1,239.3 586.3,236.0 589.3,232.4 592.2,228.7 594.8,224.9 597.2,220.9 599.5,216.9 601.5,212.7 603.3,208.4 604.8,204.0 606.2,199.5 607.2,195.0 608.1,190.4 608.7,185.8 609.1,181.2 609.2,176.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polyline points="520.0,176.5 593.6,126.4" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-times-i-3987e5)"/>
<circle cx="593.6" cy="126.4" r="4.0" fill="#3987e5"/>
<polyline points="593.6,126.4 543.3,53.1" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-qm-times-i-d95926)"/>
<polyline points="584.8,132.4 578.7,123.6 587.6,117.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="546.8,176.5 546.7,175.9 546.7,175.2 546.7,174.5 546.6,173.9 546.5,173.2 546.5,172.6 546.3,171.9 546.2,171.2 546.1,170.6 545.9,170.0 545.8,169.3 545.6,168.7 545.4,168.0 545.1,167.4 544.9,166.8 544.6,166.2 544.4,165.6 544.1,165.0 543.8,164.4 543.5,163.8 543.2,163.2 542.8,162.6 542.5,162.1 542.1,161.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="555.7" y="165.9" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">θ</tspan></text>
<text x="602.5" y="137.1" fill="#3987e5" font-size="14" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan>e</tspan><tspan dy="-5.9" font-size="10.1" font-style="italic">iθ</tspan></text>
<text x="552.2" y="53.1" fill="#d95926" font-size="13" font-weight="700" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">i</tspan><tspan>e</tspan><tspan dy="-5.7" font-size="9.7" font-style="italic">iθ</tspan><tspan dy="5.7"> = </tspan><tspan>d</tspan><tspan>e</tspan><tspan dy="-5.7" font-size="9.7" font-style="italic">iθ</tspan><tspan dy="5.7">/</tspan><tspan>d</tspan><tspan font-style="italic">θ</tspan></text>
<text x="377.3" y="265.4" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.85" dy="0"><tspan>속도가 반지름에 수직</tspan></text>
<text x="377.3" y="283.1" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.85" dy="0"><tspan>→ 크기 1 을 유지하며 돈다</tspan></text>
</svg>
<figcaption><b>그림 5</b> — (가) <i>i</i> = e<sup><i>iπ</i>/2</sup> 이므로 <i>i</i> 를 곱하면 크기는 그대로이고 위상만 90° 늘어난다. 네 번 곱하면 제자리다. (나) 그래서 e<sup><i>iθ</i></sup> 를 <i>θ</i> 로 미분한 <i>i</i>e<sup><i>iθ</i></sup> 는 반지름에 수직, 곧 원의 접선 방향이다. 점은 단위원을 벗어나지 않고 속력 1 로 돈다.</figcaption>
</figure></div>

### 파동함수에서 쓰는 꼴

지수가 상수가 아니라 복소값 함수 $g(u) = p(u) + iq(u)$ ($p$, $q$ 는 실수 함수)여도 같은 꼴이 성립한다.

$$\frac{d}{du}e^{g(u)} = g'(u)\,e^{g(u)}$$

<details markdown="1">
<summary>확인 계산</summary>

지수법칙과 Euler 공식으로 $e^{g} = e^{p}e^{iq} = e^{p}(\cos q + i\sin q)$ 라 풀면 실수 함수들의 곱이 된다. 그래서 곱의 미분과 실수 함수의 연쇄법칙을 쓸 수 있다.

$$\begin{aligned}
\frac{d}{du}e^{g} &= p'e^{p}(\cos q + i\sin q) + e^{p}(-q'\sin q + iq'\cos q) \\
&= p'e^{g} + iq'e^{p}(\cos q + i\sin q) = (p' + iq')\,e^{g}
\end{aligned}$$

둘째 줄에서는 「미분 규칙」의 확인 계산처럼 $-q'\sin q = i \cdot iq'\sin q$ 로 보고 $iq'$ 을 묶어 냈다. $p' + iq' = g'$ 이다. $g(u) = cu$ 이면 빨강 박스의 미분 규칙이 된다.

</details>

자주 만나는 경우 둘을 적어 둔다.

**평면파.** $e^{i(kx - \omega t)}$ 를 $x$ 로 미분할 때는 $t$ 를, $t$ 로 미분할 때는 $x$ 를 상수로 둔다(편미분).

$$\frac{\partial}{\partial x}e^{i(kx - \omega t)} = ik\,e^{i(kx - \omega t)}, \qquad \frac{\partial}{\partial t}e^{i(kx - \omega t)} = -i\omega\,e^{i(kx - \omega t)}, \qquad \frac{\partial^2}{\partial x^2}e^{i(kx - \omega t)} = -k^2\,e^{i(kx - \omega t)}$$

평면파는 미분해도 모양이 바뀌지 않고 상수만 곱해진다. 01편 예제 1.A 는 이 계산에 $\hbar$ 를 붙여 de Broglie 관계와 Einstein 관계를 읽어 낸다.

**크기와 위상으로 쓴 함수.** $R(x)$, $\varphi(x)$ 가 실수 함수일 때 곱의 미분과 연쇄법칙에서

$$\frac{d}{dx}\Big(R\,e^{i\varphi}\Big) = \big(R' + iR\varphi'\big)\,e^{i\varphi}$$

다. 크기의 변화 $R'$ 은 실수 쪽에, 위상의 기울기 $\varphi'$ 은 허수 쪽에 나타난다.

미분 규칙을 거꾸로 읽으면 적분 $\int e^{cu}\,du = e^{cu}/c + C$ ($c \ne 0$)다.

### 예제 — 복소 지수의 미분과 적분

$a > 0$ 이고 $k$ 가 실수일 때

- (a) $h(x) = e^{-ax^2}e^{ikx}$ 의 도함수를 구하라. $\lvert h\rvert^2$ 은 $k$ 에 따라 달라지는가?
- (b) $n$ 이 정수일 때 $\int_{-\pi}^{\pi}e^{inx}\,dx$ 를 구하라.

<details markdown="1">
<summary>풀이</summary>

**(a)** 지수법칙으로 $h = e^{g(x)}$, $g(x) = -ax^2 + ikx$ 로 묶는다. $g' = -2ax + ik$ 이므로

$$h'(x) = (-2ax + ik)\,e^{-ax^2}e^{ikx}$$

다. 「크기와 위상으로 쓴 함수」의 식에 $R = e^{-ax^2}$, $\varphi = kx$ 를 넣어도 같다. $R' = -2ax\,R$, $\varphi' = k$ 다.

크기는 $\lvert h\rvert^2 = e^{-2ax^2}\lvert e^{ikx}\rvert^2 = e^{-2ax^2}$ 으로 $k$ 와 상관없다. 그러나 도함수에는 $ik$ 가 남는다. $x$ 에 따라 달라지는 위상은 $\lvert h\rvert^2$ 에는 보이지 않아도 미분에는 보인다. 07편 예제 1.C 가 이 차이로 운동량을 계산한다.

**(b)** $n = 0$ 이면 $e^0 = 1$ 이므로 적분은 구간의 길이 $2\pi$ 다. $n \ne 0$ 이면 적분 공식에 $c = in$ 을 넣는다.

$$\int_{-\pi}^{\pi}e^{inx}\,dx = \left[\frac{e^{inx}}{in}\right]_{-\pi}^{\pi} = \frac{e^{in\pi} - e^{-in\pi}}{in} = \frac{2i\sin n\pi}{in} = \frac{2\sin n\pi}{n} = 0$$

셋째 등호는 「Euler 공식」의 $\sin\theta = (e^{i\theta} - e^{-i\theta})/2i$ 이고, 정수 $n$ 에서 $\sin n\pi = 0$ 이다. 정리하면

$$\int_{-\pi}^{\pi}e^{inx}\,dx = \begin{cases}2\pi & (n = 0)\\ 0 & (n \ne 0)\end{cases}$$

이다. 그림으로 보면 $e^{inx}$ 는 이 구간에서 단위원을 $\lvert n\rvert$ 바퀴 돌고, 한 바퀴 돈 화살표를 모두 더하면 서로 상쇄되어 0 이 된다. 2장(12편, 무한 사각 우물)에서 Fourier 급수의 계수를 구할 때 이 결과를 쓴다.

</details>

*어디서 쓰이나* — 01편 예제 1.A, 05편 Problem 1.5, 06편 문제 1.E, 07편 예제 1.C, 08편 「평면파를 더해 파속 만들기」.

> **더 공부하려면** — 급수를 항마다 미분해 $(d/dz)e^z = e^z$ 를 확인하는 것은 Boas 3판 Ch.2 §8 (p.60~61). 복소 변수 $z$ 로 미분하는 것(해석함수)은 Boas Ch.14 이고, 이 노트에서는 필요 없다.

---

## 한눈에 보기

급할 때 이 표만 보면 된다.

| 필요한 것 | 식 | 절 |
|---|---|---|
| 곱셈·나눗셈 | $i^2 = -1$, $1/i = -i$, $1/z = z^\ast/\lvert z\rvert^2$ ($z \ne 0$) | 복소수의 켤레와 크기 |
| 켤레·크기 | $z = a + ib$ 이면 $z^\ast = a - ib$, $\lvert z\rvert^2 = z^\ast z = a^2 + b^2 \ge 0$ | 복소수의 켤레와 크기 |
| 확률밀도 | $\lvert\Psi\rvert^2 = \Psi^\ast\Psi$ | 복소수의 켤레와 크기 |
| 켤레의 규칙 | $(z_1z_2)^\ast = z_1^\ast z_2^\ast$, $(\partial\Psi/\partial t)^\ast = \partial\Psi^\ast/\partial t$ | 복소수의 켤레와 크기 |
| Euler 공식 | $e^{i\theta} = \cos\theta + i\sin\theta$, $\lvert e^{i\theta}\rvert = 1$, $(e^{i\theta})^\ast = e^{-i\theta}$ | Euler 공식 |
| 극형식 | $z = \lvert z\rvert e^{i\varphi}$ ($z \ne 0$), 곱하면 크기는 곱하고 위상은 더한다 | 위상(phase) |
| 전체 위상 | $\lvert e^{i\alpha}\Psi\rvert^2 = \lvert\Psi\rvert^2$ — 같은 물리적 상태 | 위상(phase) |
| 상대 위상 | 간섭항 $2\lvert\Psi_1\rvert\lvert\Psi_2\rvert\cos(\varphi_2 - \varphi_1)$ | 위상(phase) |
| 미분 | $\frac{d}{du}e^{cu} = c\,e^{cu}$, 평면파는 $\partial_x \to ik$, $\partial_t \to -i\omega$ | 복소 지수의 미분 |

---

## 연습문제

참조 문서이므로 두 문제만 두었다. **01편에 들어가기 전에 손으로 한 번씩 해 보기를 권한다.** 풀이는 먼저 풀어 본 뒤 열기 바란다.

### 문제 0A-1 켤레로 나누고, 위상은 그림을 보고 정한다

$z = (3 + 4i)/(1 - 2i)$ 라 하자.

- (a) $z$ 를 $a + ib$ 꼴로 쓰고 $\lvert z\rvert$ 를 구하라. 곱의 크기 규칙으로도 확인하라.
- (b) $z$ 를 극형식으로 써라. $\arctan(b/a)$ 를 그대로 쓰면 무엇이 나오고, 왜 틀리는가? $z^\ast$ 와 $1/z$ 도 극형식으로 써라.

<details markdown="1">
<summary>풀이</summary>

**(a)** 분모의 켤레 $1 + 2i$ 를 분자와 분모에 곱한다. 분모는 $(1 - 2i)(1 + 2i) = 1^2 + 2^2 = 5$ 로 실수가 된다.

$$z = \frac{(3 + 4i)(1 + 2i)}{5} = \frac{3 + 6i + 4i + 8i^2}{5} = \frac{(3 - 8) + 10i}{5} = -1 + 2i$$

크기는 원점까지의 거리 $\lvert z\rvert = \sqrt{(-1)^2 + 2^2} = \sqrt5$ 다.

**확인.** $z(1 - 2i) = 3 + 4i$ 이므로 곱의 크기 규칙에서 $\lvert z\rvert\,\lvert 1 - 2i\rvert = \lvert 3 + 4i\rvert$ 다.

$$\lvert z\rvert = \frac{\lvert 3 + 4i\rvert}{\lvert 1 - 2i\rvert} = \frac{\sqrt{9 + 16}}{\sqrt{1 + 4}} = \frac{5}{\sqrt 5} = \sqrt 5$$

두 방법의 답이 같다. 크기만 필요할 때는 나눗셈을 끝까지 하지 않아도 된다.

**(b)** 위상을 $\arctan(b/a) = \arctan(-2)$ 로 구하면 약 $-1.107$ rad 가 나온다. 이 각은 넷째 사분면을 가리킨다. 그런데 그림 3 (가)처럼 점 $(-1, 2)$ 를 찍어 보면 실수축의 왼쪽, 허수축의 위쪽이다. $z = -1 + 2i$ 는 둘째 사분면에 있다. $\arctan$ 은 $-\pi/2$ 와 $\pi/2$ 사이의 값만 주므로 반대편 점 $1 - 2i$ 의 위상을 준 것이다.

맞는 위상은 $\pi$ 를 더해 반대편으로 돌린 각이다.

$$\varphi = \pi + \arctan(-2) = \pi - \arctan 2 \approx 3.1416 - 1.1071 = 2.0344 \text{ rad}$$

확인하면 $\pi/2 < 2.03 < \pi$ 라서 둘째 사분면이고, $\tan\varphi = -\tan(\arctan 2) = -2 = b/a$ 다. 맞다.

$$z = \sqrt5\,e^{i(\pi - \arctan 2)} \approx \sqrt5\,e^{2.03i}$$

켤레는 위상의 부호를 바꾸고, 역수는 $1/z = z^\ast/\lvert z\rvert^2$ 이므로 크기를 뒤집고 위상의 부호를 바꾼다.

$$z^* = \sqrt5\,e^{-i(\pi - \arctan 2)}, \qquad \frac{1}{z} = \frac{1}{\sqrt5}\,e^{-i(\pi - \arctan 2)}$$

직교좌표로 확인하면 $z^\ast = -1 - 2i$, $1/z = (-1 - 2i)/5$ 다. 둘 다 셋째 사분면에 있고, 위상 $-(\pi - \arctan 2) \approx -2.03$ rad 도 셋째 사분면의 각이다.

</details>

### 문제 0A-2 시간에 따라 도는 상대 위상

$\psi_1(x)$, $\psi_2(x)$ 가 실수 함수이고 $c_1$, $c_2$, $\omega_1$, $\omega_2$ 가 양의 실수일 때 $\Psi(x,t) = c_1\psi_1(x)\,e^{-i\omega_1t} + c_2\psi_2(x)\,e^{-i\omega_2t}$ 라 하자.

- (a) $\lvert\Psi\rvert^2$ 을 구하라.
- (b) $\omega_1 = \omega_2$ 이면 $\lvert\Psi\rvert^2$ 이 시간에 따라 변하지 않음을 보여라. $\omega_1 \ne \omega_2$ 이면 어떻게 되는가?

<details markdown="1">
<summary>풀이</summary>

**(a)** 켤레를 곱해 직접 푼다. $\psi$ 와 $c$ 는 실수라서 켤레를 취해도 그대로이고, 시간 인자는 지수의 $i$ 부호만 바뀐다.

$$\begin{aligned}
\lvert\Psi\rvert^2 &= \big(c_1\psi_1e^{i\omega_1t} + c_2\psi_2e^{i\omega_2t}\big)\big(c_1\psi_1e^{-i\omega_1t} + c_2\psi_2e^{-i\omega_2t}\big) \\
&= c_1^2\psi_1^2 + c_2^2\psi_2^2 + c_1c_2\psi_1\psi_2\big(e^{i(\omega_1 - \omega_2)t} + e^{-i(\omega_1 - \omega_2)t}\big) \\
&= c_1^2\psi_1^2 + c_2^2\psi_2^2 + 2c_1c_2\psi_1\psi_2\cos\big((\omega_2 - \omega_1)t\big)
\end{aligned}$$

첫째 줄의 앞 괄호가 $\Psi^\ast$ 다. 둘째 줄의 두 지수는 서로 켤레라서 $2\cos$ 로 묶었다.

**(b)** $\omega_1 = \omega_2 = \omega$ 면 $\cos 0 = 1$ 이라 시간이 사라진다.

$$\lvert\Psi\rvert^2 = (c_1\psi_1 + c_2\psi_2)^2$$

이때 $\Psi = (c_1\psi_1 + c_2\psi_2)\,e^{-i\omega t}$ 로 묶인다. 시간 인자는 $x$ 와 상관없는 전체 위상이라 확률밀도에 흔적을 남기지 않는다.

$\omega_1 \ne \omega_2$ 면 두 항의 상대 위상 $(\omega_1 - \omega_2)t$ 가 시간에 따라 변한다. 간섭항이 각진동수 $\lvert\omega_2 - \omega_1\rvert$ 로 진동하고, 확률밀도가 주기 $2\pi/\lvert\omega_2 - \omega_1\rvert$ 로 출렁인다. 2장(11편)에서 서로 다른 에너지의 정상상태를 더하면 확률밀도가 움직이는 이유가 이것이다.

</details>

---

← 이전 · [QM 00 길잡이](/u/q1tedws01c/qm-00/) ｜ [전체 목차](/u/q1tedws01c/qm/) ｜ [QM 01 Schrödinger 방정식: 연산자에서 세우기](/u/q1tedws01c/qm-01/) · 다음 →
{: .notice--primary}
