---
title: "1학년을 위한 선형대수 노트 — Bridge: 왜 복소수인가"
excerpt: "실수 공간에서는 고유값이 없을 수 있고, 위상은 실험으로 확인되는 실체다. 무대를 옮기는 이유."
date: 2026-07-28 09:35:00 +0900
categories: [notes]
tags: [선형대수, 복소수, 위상, 간섭]
series: "linear-algebra-notes"
order: 5
toc: true
toc_sticky: true
---

지금까지는 벡터 공간을 실수 공간인 $\mathbb{R}^2$로 가정하였다. 이제부터는 벡터 공간을 복소수 공간 $\mathbb{C}^n$으로 옮겨보도록 하자. 실수 공간에서 복소수 공간으로 옮기면 유리한 이유가 두 가지가 있다. 이에 대해 알아보자.

## B.1 수학적 이유: 실수 공간에서는 고유값이 없을 수 있다 ★★★

예를 들어 아래와 같이 평면을 $\theta$만큼 돌리는 rotation matrix가 있다고 하자.

$$R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$$

4장에서 배운 대로 characteristic equation을 세우면,

$$\det(R-\lambda\mathbb{1}) = (\cos\theta-\lambda)^2 + \sin^2\theta = \lambda^2 - 2\lambda\cos\theta + 1 = 0$$

이 되고, 근의 공식을 적용하면

$$\lambda = \cos\theta \pm \sqrt{\cos^2\theta - 1} = \cos\theta \pm i\sin\theta = e^{\pm i\theta}$$

를 얻는다. 이때 $\theta$가 $0$이나 $\pi$가 아니면 실수 고유값이 존재하지 않는다는 놀라운 결론을 얻는다.

이를 다시 생각해보면 당연한 결과처럼 보인다. 화살표가 놓여져 있는 평면을 회전시킨다고 하였을 때, 평면을 0도 회전시키거나 180도로 회전시키지 않는 한, 그 방향이 그대로 유지되는 화살표가 존재하지 않기 때문이다.[^b-1] 따라서 실수 공간을 다루는 한 이 행렬은 diagonalization이 불가능하다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 320" width="100%" role="img" aria-label="그림 B.1 회전은 모든 방향을 옮긴다. 파란 화살표(변환 전)와 초록 화살표(변환 후)가 한 번도 같은 점선 위에 놓이지 않는다는 것이 “실수 고유벡터가 없다”는 말의 그림이다. θ 가 0 이나 π 일 때만 예외다. 그런데 복소수까지 허용하면 λ = e±iθ 라는 고유값이 멀쩡히 존재한다 — 무대를 ℂⁿ 으로 옮기는 첫 번째 이유다." style="max-width:620px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-rotnoeigen-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-rotnoeigen-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><clipPath id="clip-rotnoeigen-1"><rect x="22.0" y="36.0" width="576.0" height="266.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="38.0" width="572.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-rotnoeigen-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="90.0" y1="300.0" x2="90.0" y2="38.0"/><line x1="163.3" y1="300.0" x2="163.3" y2="38.0"/><line x1="236.7" y1="300.0" x2="236.7" y2="38.0"/><line x1="383.3" y1="300.0" x2="383.3" y2="38.0"/><line x1="456.7" y1="300.0" x2="456.7" y2="38.0"/><line x1="530.0" y1="300.0" x2="530.0" y2="38.0"/><line x1="24.0" y1="242.3" x2="596.0" y2="242.3"/><line x1="24.0" y1="95.7" x2="596.0" y2="95.7"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="169.0" x2="596.0" y2="169.0"/><line x1="310.0" y1="300.0" x2="310.0" y2="38.0"/></g>
<circle cx="310.0" cy="169.0" r="117.3" fill="none" stroke="currentColor" stroke-width="1.2" opacity="0.35" stroke-dasharray="5 4"/>
</g>
<line x1="119.3" y1="169.0" x2="500.7" y2="169.0" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="427.3" y2="169.0" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="399.9" y2="93.6" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<line x1="214.7" y1="334.1" x2="405.3" y2="3.9" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="368.7" y2="67.4" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="289.6" y2="53.4" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<line x1="405.3" y1="334.1" x2="214.7" y2="3.9" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="251.3" y2="67.4" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="199.7" y2="128.9" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<line x1="500.7" y1="169.0" x2="119.3" y2="169.0" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="192.7" y2="169.0" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="220.1" y2="244.4" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<line x1="405.3" y1="3.9" x2="214.7" y2="334.1" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="251.3" y2="270.6" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="330.4" y2="284.6" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<line x1="214.7" y1="3.9" x2="405.3" y2="334.1" stroke="currentColor" stroke-width="1.1" opacity="0.30" stroke-dasharray="4 4"/>
<line x1="310.0" y1="169.0" x2="368.7" y2="270.6" stroke="#3987e5" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-3987e5)"/>
<line x1="310.0" y1="169.0" x2="420.3" y2="209.1" stroke="#199e70" stroke-width="1.9" marker-end="url(#ah-rotnoeigen-199e70)"/>
<text x="310.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">R(40°) — 어느 화살표도 자기 점선 위에 남지 못한다</text>
</svg>
<figcaption>그림 B.1 회전은 <b>모든</b> 방향을 옮긴다. 파란 화살표(변환 전)와 초록 화살표(변환 후)가 한 번도 같은 점선 위에 놓이지 않는다는 것이 “실수 고유벡터가 없다”는 말의 그림이다. θ 가 0 이나 π 일 때만 예외다. 그런데 복소수까지 허용하면 λ = e<sup>±iθ</sup> 라는 고유값이 멀쩡히 존재한다 — 무대를 ℂⁿ 으로 옮기는 첫 번째 이유다.</figcaption>
</figure></div>

[^b-1]: 180도 회전, 즉 $\theta=\pi$인 경우를 조심하자. 이때 화살표는 정반대로 뒤집히므로 일상적인 의미의 "방향"은 바뀐다. 그러나 4장에서 우리가 내린 정의는 **자기 자신이 span하는 직선 위에 머무는 벡터**였고, 뒤집힌 화살표는 여전히 같은 직선 위에 있다. 실제로 $R(\pi)=-\mathbb{1}$이므로 모든 벡터가 고유값 $\lambda=-1$의 고유벡터이다. 앞으로 "방향이 보존된다"는 표현을 볼 때마다 이 정의를 떠올리기 바란다.

그렇다면 복소수 공간으로 옮기면 어떻게 될까. 대수학의 기본정리(fundamental theorem of algebra)에 따르면 복소수 계수를 갖는 $n$차 다항식은 $\mathbb{C}$ 위에서 항상 $n$개의 근을 갖는다. Characteristic equation은 다름 아닌 다항식이므로, **복소수 공간에서는 모든 행렬이 반드시 고유값을 갖는다.** 방금 본 $R(\theta)$도 $\lambda = e^{\pm i\theta}$라는 어엿한 고유값을 얻었다. 실수 공간에서 "존재하지 않던" 것이 복소수 공간에서는 자연스럽게 존재하게 되는 것이다.

이것이 우리가 무대를 $\mathbb{C}^n$으로 옮기는 첫 번째 이유이다. 고유값과 diagonalization이 우리가 하려는 거의 모든 일의 도구인데, 실수 공간에서는 그 도구가 있을 때도 있고 없을 때도 있다. 복소수 공간에서는 항상 있다.

여기서 하나만 미리 눈여겨보고 넘어가자. 방금 얻은 고유값의 크기를 재보면

$$|\lambda| = |e^{\pm i\theta}| = 1$$

이다. 즉 **회전은 벡터의 길이를 전혀 바꾸지 않는다.** 당연한 이야기처럼 들리지만, 이 성질 — 길이를 보존하는 변환은 고유값의 크기가 1이다 — 이 8장에서 만날 unitary operator의 핵심이다. 양자 게이트가 전부 unitary인 이유도 결국 이것이다.

## B.2 물리적 이유: 위상은 실재한다 ★★★

두 번째 이유는 수학이 아니라 물리에서 온다. 다음 두 상태를 보자.

$$\lvert+\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle+\lvert1\rangle\big), \qquad \lvert-\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle-\lvert1\rangle\big)$$

(아직 $\lvert0\rangle$, $\lvert1\rangle$이라는 기호가 낯설다면 그냥 $\mathbb{R}^2$의 표준기저 $\hat{e}_1$, $\hat{e}_2$라고 생각해도 지금은 무방하다. 5장에서 제대로 정의한다.)

두 상태의 차이는 가운데 부호 하나뿐이다. 이 부호가 과연 의미가 있을까? 두 상태를 그대로 측정해보면 둘 다 $0$과 $1$이 각각 50%씩 나온다. **결과가 완전히 똑같다.** 그렇다면 부호는 아무 의미가 없는 것처럼 보인다.

그런데 측정하기 전에 Hadamard gate $H$를 한 번 걸어보면 이야기가 완전히 달라진다. $\lvert+\rangle$은 확률 1로 $0$을 주고, $\lvert-\rangle$은 확률 1로 $1$을 준다. 아까는 구별이 전혀 안 되던 두 상태가 이번에는 **100% 완벽하게 구별된다.**

즉 계수의 부호는, 더 일반적으로 말하면 **위상(phase)**은, 실험으로 확인할 수 있는 물리적 실체이다. 우리가 상태를 확률로 기술한다고 해보자. 확률은 항상 0 이상의 실수이므로 이 부호 정보를 담을 자리가 없다. 그래서 양자역학은 상태를 확률이 아니라 **probability amplitude**라는 복소수로 기술하고, 실제 확률은 그 절댓값의 제곱 $\|\cdot\|^2$을 취해서 얻는다.

이 구조가 왜 중요한지는 두 경로의 amplitude를 더할 때 드러난다. 각각의 amplitude가 $a$, $b$일 때

$$|a+b|^2 = |a|^2 + |b|^2 + 2\,\mathrm{Re}(a^*b)$$

가 된다. 만약 확률을 그냥 더했다면 앞의 두 항만 나왔을 것이다. 마지막에 붙은 교차항(cross term) $2\,\mathrm{Re}(a^\*b)$이 바로 **간섭(interference)**이며, $a$와 $b$의 상대적인 위상에 따라 이 항은 양수가 되기도 하고 음수가 되기도 한다. 즉 두 경로가 서로를 강화할 수도, 상쇄시킬 수도 있다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 B.2 amplitude 는 복소평면 위의 화살표이고, 두 경로가 합쳐질 때는 확률이 아니라 화살표가 더해진다. 위상이 맞으면 길어지고(보강), 반대면 상쇄되어 사라진다. |a+b|² = |a|² + |b|² + 2Re(a*b) 의 마지막 교차항이 바로 이 그림이며, 양자 알고리즘은 사실상 이 항을 설계하는 기술이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-interfere-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-interfere-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-interfere-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><clipPath id="clip-interfere-1"><rect x="22.0" y="38.0" width="314.0" height="240.0" rx="6"/></clipPath><clipPath id="clip-interfere-2"><rect x="364.0" y="38.0" width="314.0" height="240.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="40.0" width="310.0" height="236.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-interfere-1)">
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="185.1" x2="334.0" y2="185.1"/><line x1="93.8" y1="276.0" x2="93.8" y2="40.0"/></g>
</g>
<line x1="93.8" y1="127.0" x2="186.8" y2="127.0" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-interfere-3987e5)"/>
<text x="140.2" y="110.0" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">a</text>
<line x1="186.8" y1="127.0" x2="279.8" y2="127.0" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-interfere-d95926)"/>
<text x="233.2" y="110.0" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">b</text>
<line x1="279.8" y1="127.0" x2="279.8" y2="220.0" stroke="currentColor" stroke-width="1.1" opacity="0.40" stroke-dasharray="4 4"/>
<line x1="93.8" y1="127.0" x2="93.8" y2="220.0" stroke="currentColor" stroke-width="1.1" opacity="0.40" stroke-dasharray="4 4"/>
<line x1="93.8" y1="220.0" x2="279.8" y2="220.0" stroke="#199e70" stroke-width="2.4" marker-end="url(#ah-interfere-199e70)"/>
<text x="186.8" y="247.9" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">a + b</text>
<text x="179.0" y="28.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">위상이 같다 — 보강 간섭</text>
<rect x="366.0" y="40.0" width="310.0" height="236.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-interfere-2)">
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="185.1" x2="676.0" y2="185.1"/><line x1="435.8" y1="276.0" x2="435.8" y2="40.0"/></g>
</g>
<line x1="435.8" y1="127.0" x2="528.8" y2="127.0" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-interfere-3987e5)"/>
<text x="542.7" y="110.0" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">a</text>
<line x1="528.8" y1="127.0" x2="435.8" y2="127.0" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-interfere-d95926)"/>
<text x="478.4" y="110.0" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">b</text>
<line x1="435.8" y1="127.0" x2="435.8" y2="220.0" stroke="currentColor" stroke-width="1.1" opacity="0.40" stroke-dasharray="4 4"/>
<line x1="435.8" y1="127.0" x2="435.8" y2="220.0" stroke="currentColor" stroke-width="1.1" opacity="0.40" stroke-dasharray="4 4"/>
<circle cx="435.8" cy="220.0" r="6.5" fill="#199e70"/>
<text x="491.6" y="248.7" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">a + b = 0</text>
<text x="521.0" y="28.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">위상이 반대다 — 상쇄 간섭</text>
</svg>
<figcaption>그림 B.2 amplitude 는 복소평면 위의 화살표이고, 두 경로가 합쳐질 때는 <b>확률이 아니라 화살표가 더해진다.</b> 위상이 맞으면 길어지고(보강), 반대면 상쇄되어 사라진다. |a+b|² = |a|² + |b|² + 2Re(a*b) 의 마지막 교차항이 바로 이 그림이며, 양자 알고리즘은 사실상 이 항을 설계하는 기술이다.</figcaption>
</figure></div>

**이 교차항이 양자 알고리즘의 전부라고 해도 과언이 아니다.** 양자 알고리즘은 결국 원하지 않는 답의 amplitude끼리는 상쇄 간섭하게 만들고, 원하는 답의 amplitude는 보강 간섭하게 만드는 기술이다. 복소수를 버리면 이 항이 사라지고, 남는 것은 고전 확률론뿐이다.

다만 한 가지 조심할 것이 있다. 위상이 언제나 관측되는 것은 아니다. 상태 전체에 같은 위상을 곱한 $e^{i\varphi}\lvert\psi\rangle$은 원래의 $\lvert\psi\rangle$과 **물리적으로 완전히 동일한 상태**이다. 어떤 측정으로도 둘을 구별할 수 없다. 이런 $e^{i\varphi}$를 **global phase**라 부르며, 아무 물리적 의미가 없다. 방금 우리가 본 $\lvert+\rangle$과 $\lvert-\rangle$의 차이는 $\lvert0\rangle$ 성분과 $\lvert1\rangle$ 성분 **사이의** 위상차, 즉 **relative phase**이고, 이것만이 관측 가능하다. 이 구분은 앞으로 계속 등장하니 지금 확실히 해두자.

## B.3 무엇이 살아남고 무엇이 죽는가 ★★★

이제 무대를 옮기기 전에 짐을 정리하자. Part I에서 만든 직관 중 어떤 것은 그대로 가져갈 수 있고, 어떤 것은 두고 가야 하며, 어떤 것은 모양을 바꿔서 가져가야 한다.

| Part I ($\mathbb{R}^2$) | $\mathbb{C}^n$에서는 |
|---|---|
| 벡터는 화살표이다 | ✗ **버린다.** 성분이 복소수라 종이에 그릴 수 없다. 대수적 정의만 남는다 |
| 행렬의 열은 기저벡터의 행선지이다 | ✓ 그대로 |
| 기저는 좌표계의 선택이다 | ✓ 그대로. 오히려 더 중요해진다 |
| Span, linear independence, dimension | ✓ 그대로 |
| $\det$는 부피 배율이다 | △ **기하학적 의미는 버린다.** 고유값을 구하는 계산 도구로만 쓴다 |
| 고유벡터는 자기 직선 위에 머문다 | ✓ 그대로 |
| 고유벡터는 크기만 변한다 | ✗ **틀린 문장이 된다.** $\lambda$가 복소수면 크기가 아니라 위상이 변한다 |
| 내적은 길이와 각도를 준다 | △ $\langle\psi\lvert\phi\rangle$는 복소수이다. 물리적 의미를 갖는 것은 $\lvert\langle\psi\lvert\phi\rangle\rvert^2$ |
| 직교란 수직이라는 뜻이다 | ✓ 유지. 단 "완벽히 구별 가능한 상태"라는 새 의미가 붙는다 |
| Transpose $A^T$ | → **Adjoint** $A^\dagger=(A^T)^\*$로 바뀐다 |
| 대칭행렬 $A=A^T$ | → **Hermitian** $A=A^\dagger$. 관측량이 여기 속한다 |
| 직교행렬 $O^TO=\mathbb{1}$ | → **Unitary** $U^\dagger U=\mathbb{1}$. 양자 게이트가 여기 속한다 |

특히 표의 아래 세 줄을 눈여겨보자. 실수 공간에서 transpose가 하던 일을 복소수 공간에서는 전부 **켤레를 취한 transpose**, 즉 adjoint가 대신한다. 이유는 단순하다. 벡터의 길이를 재려면 $\langle\psi\lvert\psi\rangle$이 0 이상의 실수여야 하는데, 성분이 복소수일 때 이를 보장하려면 한쪽에 켤레를 씌우는 수밖에 없기 때문이다. 실제로 $z^2$은 음수가 될 수 있어도 $z^\*z=\|z\|^2$은 절대 음수가 되지 않는다. 0장에서 확인했던 사실이 여기서 쓰인다. 자세한 것은 6장에서 다룬다.

앞으로 새로운 개념이 나올 때마다 위 표를 다시 펴보기 바란다. 대부분의 경우 여러분은 그 개념을 이미 Part I에서 실수 버전으로 배웠고, 새로 할 일은 적당한 자리에 켤레를 하나 얹는 것뿐이다.

> **정리**
> $\mathbb{R}^2$에서 배운 것 중 **그림**은 버리고 **구조**는 전부 가져간다. 다만 transpose가 나오는 자리마다 켤레를 하나씩 얹는다.

---

← 이전 · [Ch.4 Eigenvalue와 eigenvector](/notes/linear-algebra-notes-ch4/) ｜ [전체 목차](/notes/) ｜ [Ch.5 복소벡터공간과 ket](/notes/linear-algebra-notes-ch5/) · 다음 →
{: .notice--primary}
