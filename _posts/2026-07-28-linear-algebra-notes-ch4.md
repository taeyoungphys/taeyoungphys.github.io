---
title: "1학년을 위한 선형대수 노트 — Ch.4 Eigenvalue와 eigenvector"
excerpt: "고유벡터는 “크기만 변하는 벡터”가 아니라 자기 직선 위에 머무는 벡터다. 대각화까지."
date: 2026-07-28 09:28:00 +0900
categories: [notes]
tags: [선형대수, 고유값, 고유벡터, 대각화]
series: "linear-algebra-notes"
order: 4
toc: true
toc_sticky: true
---

## 4.1 정의 ★★★

변환 $A$는 대부분의 벡터를 늘이고 돌리고 뒤집는다. 그런데 어떤 특별한 벡터들은 **돌아가지 않는다.** 원래 있던 직선 위에 그대로 머문 채 길이만 달라진다. 이런 벡터를 찾는 것이 이 장의 목표다.

> $\vec{v} \ne \vec{0}$이고 어떤 스칼라 $\lambda$에 대해
> $$A\vec{v} = \lambda \vec{v}$$
> 가 성립하면, $\vec{v}$를 $A$의 **고유벡터 (eigenvector)**, $\lambda$를 그에 대응하는 **고유값 (eigenvalue)**이라 한다.

정의에서 $\vec{v} \ne \vec{0}$이라는 조건에 주의하자. $\vec{0}$은 어떤 $\lambda$에 대해서도 $A\vec{0} = \lambda\vec{0}$을 만족하므로, 이를 허용하면 정의가 무의미해진다.

**정의를 말로 옮기면**

$A\vec{v} = \lambda\vec{v}$는 "$A$를 가해도 $\vec{v}$가 자기 자신의 스칼라배로 남는다"는 뜻이다. 기하학적으로는 **$\vec{v}$가 span하는 직선 위를 벗어나지 않는다**는 뜻이다.

이 표현에 주의를 기울이자. 흔히 "고유벡터는 방향이 안 변하고 크기만 변하는 벡터"라고 설명하는데, 이 문장은 **부정확하다.** $\lambda < 0$이면 벡터는 정반대로 뒤집힌다. 일상적인 의미의 "방향"은 바뀌는 것이다. 그럼에도 뒤집힌 벡터는 여전히 **같은 직선 위에** 있으므로 고유벡터가 맞다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 250" width="100%" role="img" aria-label="그림 4.2 고유값의 부호가 하는 일. λ &gt; 1 이면 늘어나고, 0 &lt; λ &lt; 1 이면 줄어들고, λ &lt; 0 이면 정반대로 뒤집히지만 여전히 같은 직선 위다. λ = 0 이면 원점으로 뭉개지는데, 이 경우가 바로 2.3절의 ker 다 — 고유값 0 을 갖는다는 것과 핵이 자명하지 않다는 것은 같은 말이다." style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-eigenlambda-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-eigenlambda-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><clipPath id="clip-eigenlambda-1"><rect x="14.0" y="42.0" width="172.0" height="172.0" rx="6"/></clipPath><clipPath id="clip-eigenlambda-2"><rect x="200.0" y="42.0" width="172.0" height="172.0" rx="6"/></clipPath><clipPath id="clip-eigenlambda-3"><rect x="386.0" y="42.0" width="172.0" height="172.0" rx="6"/></clipPath><clipPath id="clip-eigenlambda-4"><rect x="572.0" y="42.0" width="172.0" height="172.0" rx="6"/></clipPath></defs>
<rect x="16.0" y="44.0" width="168.0" height="168.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigenlambda-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="30.0" y1="212.0" x2="30.0" y2="44.0"/><line x1="65.0" y1="212.0" x2="65.0" y2="44.0"/><line x1="135.0" y1="212.0" x2="135.0" y2="44.0"/><line x1="170.0" y1="212.0" x2="170.0" y2="44.0"/><line x1="16.0" y1="198.0" x2="184.0" y2="198.0"/><line x1="16.0" y1="163.0" x2="184.0" y2="163.0"/><line x1="16.0" y1="93.0" x2="184.0" y2="93.0"/><line x1="16.0" y1="58.0" x2="184.0" y2="58.0"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="16.0" y1="128.0" x2="184.0" y2="128.0"/><line x1="100.0" y1="212.0" x2="100.0" y2="44.0"/></g>
<line x1="19.5" y1="168.2" x2="180.5" y2="87.8" stroke="currentColor" stroke-width="1.3" opacity="0.45" stroke-dasharray="5 4"/>
</g>
<line x1="100.0" y1="128.0" x2="156.0" y2="100.0" stroke="#3987e5" stroke-width="2.2" marker-end="url(#ah-eigenlambda-3987e5)"/>
<line x1="100.0" y1="128.0" x2="212.0" y2="72.0" stroke="#199e70" stroke-width="2.6" marker-end="url(#ah-eigenlambda-199e70)"/>
<text x="100.0" y="30.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">λ = 2</text>
<rect x="202.0" y="44.0" width="168.0" height="168.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigenlambda-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="216.0" y1="212.0" x2="216.0" y2="44.0"/><line x1="251.0" y1="212.0" x2="251.0" y2="44.0"/><line x1="321.0" y1="212.0" x2="321.0" y2="44.0"/><line x1="356.0" y1="212.0" x2="356.0" y2="44.0"/><line x1="202.0" y1="198.0" x2="370.0" y2="198.0"/><line x1="202.0" y1="163.0" x2="370.0" y2="163.0"/><line x1="202.0" y1="93.0" x2="370.0" y2="93.0"/><line x1="202.0" y1="58.0" x2="370.0" y2="58.0"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="202.0" y1="128.0" x2="370.0" y2="128.0"/><line x1="286.0" y1="212.0" x2="286.0" y2="44.0"/></g>
<line x1="205.5" y1="168.2" x2="366.5" y2="87.8" stroke="currentColor" stroke-width="1.3" opacity="0.45" stroke-dasharray="5 4"/>
</g>
<line x1="286.0" y1="128.0" x2="342.0" y2="100.0" stroke="#3987e5" stroke-width="2.2" marker-end="url(#ah-eigenlambda-3987e5)"/>
<line x1="286.0" y1="128.0" x2="314.0" y2="114.0" stroke="#199e70" stroke-width="2.6" marker-end="url(#ah-eigenlambda-199e70)"/>
<text x="286.0" y="30.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">λ = ½</text>
<rect x="388.0" y="44.0" width="168.0" height="168.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigenlambda-3)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="402.0" y1="212.0" x2="402.0" y2="44.0"/><line x1="437.0" y1="212.0" x2="437.0" y2="44.0"/><line x1="507.0" y1="212.0" x2="507.0" y2="44.0"/><line x1="542.0" y1="212.0" x2="542.0" y2="44.0"/><line x1="388.0" y1="198.0" x2="556.0" y2="198.0"/><line x1="388.0" y1="163.0" x2="556.0" y2="163.0"/><line x1="388.0" y1="93.0" x2="556.0" y2="93.0"/><line x1="388.0" y1="58.0" x2="556.0" y2="58.0"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="388.0" y1="128.0" x2="556.0" y2="128.0"/><line x1="472.0" y1="212.0" x2="472.0" y2="44.0"/></g>
<line x1="391.5" y1="168.2" x2="552.5" y2="87.8" stroke="currentColor" stroke-width="1.3" opacity="0.45" stroke-dasharray="5 4"/>
</g>
<line x1="472.0" y1="128.0" x2="528.0" y2="100.0" stroke="#3987e5" stroke-width="2.2" marker-end="url(#ah-eigenlambda-3987e5)"/>
<line x1="472.0" y1="128.0" x2="416.0" y2="156.0" stroke="#199e70" stroke-width="2.6" marker-end="url(#ah-eigenlambda-199e70)"/>
<text x="472.0" y="30.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">λ = −1</text>
<rect x="574.0" y="44.0" width="168.0" height="168.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigenlambda-4)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="588.0" y1="212.0" x2="588.0" y2="44.0"/><line x1="623.0" y1="212.0" x2="623.0" y2="44.0"/><line x1="693.0" y1="212.0" x2="693.0" y2="44.0"/><line x1="728.0" y1="212.0" x2="728.0" y2="44.0"/><line x1="574.0" y1="198.0" x2="742.0" y2="198.0"/><line x1="574.0" y1="163.0" x2="742.0" y2="163.0"/><line x1="574.0" y1="93.0" x2="742.0" y2="93.0"/><line x1="574.0" y1="58.0" x2="742.0" y2="58.0"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="574.0" y1="128.0" x2="742.0" y2="128.0"/><line x1="658.0" y1="212.0" x2="658.0" y2="44.0"/></g>
<line x1="577.5" y1="168.2" x2="738.5" y2="87.8" stroke="currentColor" stroke-width="1.3" opacity="0.45" stroke-dasharray="5 4"/>
</g>
<line x1="658.0" y1="128.0" x2="714.0" y2="100.0" stroke="#3987e5" stroke-width="2.2" marker-end="url(#ah-eigenlambda-3987e5)"/>
<circle cx="658.0" cy="128.0" r="6.0" fill="#199e70"/>
<text x="659.8" y="154.2" fill="#199e70" font-size="11" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">원점으로</text>
<text x="658.0" y="30.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">λ = 0</text>
<text x="380.0" y="238.0" fill="currentColor" font-size="12" font-weight="600" text-anchor="middle" opacity="0.80">λ 가 음수여도, 0 이어도 — 벡터는 여전히 같은 직선 위에 있다 (λ = 0 이면 그 벡터가 곧 ker 다)</text>
</svg>
<figcaption>그림 4.2 고유값의 부호가 하는 일. λ &gt; 1 이면 늘어나고, 0 &lt; λ &lt; 1 이면 줄어들고, λ &lt; 0 이면 <b>정반대로 뒤집히지만 여전히 같은 직선 위</b>다. λ = 0 이면 원점으로 뭉개지는데, 이 경우가 바로 2.3절의 ker 다 — 고유값 0 을 갖는다는 것과 핵이 자명하지 않다는 것은 같은 말이다.</figcaption>
</figure></div>

이 구분이 지금은 사소해 보이겠지만, Part II에서 $\lambda$가 복소수가 되면 결정적으로 중요해진다. 미리 밝혀두면, 그때는 크기가 아예 안 변하고 **위상만** 변하는 경우가 주인공이 된다.

> **정리**
> 고유벡터는 "크기만 변하는 벡터"가 아니라 **"자기가 span하는 직선 위에 머무는 벡터"**다. 이 정의를 외워둘 것.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" width="100%" role="img" aria-label="그림 4.1 A = (2 1 ; 1 2) 는 대부분의 벡터를 직선 밖으로 돌려버린다. 그런데 f₁ = (1,1) 은 3배로 늘어날 뿐 같은 직선 위에 남고(λ = 3), f₂ = (1,−1) 은 아예 꼼짝도 하지 않는다(λ = 1). 고유벡터의 정의는 “크기만 변하는 벡터”가 아니라 “자기가 span 하는 직선 위에 머무는 벡터”다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-eigen-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-eigen-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-eigen-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-eigen-1"><rect x="22.0" y="38.0" width="314.0" height="280.0" rx="6"/></clipPath><clipPath id="clip-eigen-2"><rect x="364.0" y="38.0" width="314.0" height="280.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="40.0" width="310.0" height="276.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigen-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="135.1" y1="316.0" x2="135.1" y2="40.0"/><line x1="193.6" y1="316.0" x2="193.6" y2="40.0"/><line x1="252.1" y1="316.0" x2="252.1" y2="40.0"/><line x1="310.6" y1="316.0" x2="310.6" y2="40.0"/><line x1="24.0" y1="213.1" x2="334.0" y2="213.1"/><line x1="24.0" y1="154.6" x2="334.0" y2="154.6"/><line x1="24.0" y1="96.1" x2="334.0" y2="96.1"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="271.6" x2="334.0" y2="271.6"/><line x1="76.6" y1="316.0" x2="76.6" y2="40.0"/></g>
<line x1="29.8" y1="271.6" x2="328.2" y2="271.6" stroke="currentColor" stroke-width="1.4" opacity="0.45" stroke-dasharray="6 4"/>
</g>
<line x1="76.6" y1="271.6" x2="135.1" y2="271.6" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-eigen-3987e5)"/>
<text x="159.7" y="291.5" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">v = e₁</text>
<line x1="76.6" y1="271.6" x2="193.6" y2="213.1" stroke="#199e70" stroke-width="2.4" marker-end="url(#ah-eigen-199e70)"/>
<text x="234.6" y="201.4" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Av = (2,1)</text>
<path d="M154.6,268.9 A78.0,78.0 0 0 0 147.9,239.9" fill="none" stroke="#199e70" stroke-width="1.8" marker-end="url(#ah-eigen-199e70)"/>
<text x="196.5" y="255.2" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0">직선을 벗어났다</text>
<text x="179.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">보통의 벡터 — 방향이 돌아간다</text>
<rect x="366.0" y="40.0" width="310.0" height="276.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-eigen-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="366.0" y1="316.0" x2="366.0" y2="40.0"/><line x1="413.0" y1="316.0" x2="413.0" y2="40.0"/><line x1="506.9" y1="316.0" x2="506.9" y2="40.0"/><line x1="553.9" y1="316.0" x2="553.9" y2="40.0"/><line x1="600.8" y1="316.0" x2="600.8" y2="40.0"/><line x1="647.8" y1="316.0" x2="647.8" y2="40.0"/><line x1="366.0" y1="274.3" x2="676.0" y2="274.3"/><line x1="366.0" y1="180.3" x2="676.0" y2="180.3"/><line x1="366.0" y1="133.4" x2="676.0" y2="133.4"/><line x1="366.0" y1="86.4" x2="676.0" y2="86.4"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="227.3" x2="676.0" y2="227.3"/><line x1="459.9" y1="316.0" x2="459.9" y2="40.0"/></g>
<line x1="394.2" y1="293.1" x2="638.4" y2="48.8" stroke="currentColor" stroke-width="1.4" opacity="0.45" stroke-dasharray="6 4"/>
<line x1="394.2" y1="161.6" x2="582.1" y2="349.4" stroke="currentColor" stroke-width="1.4" opacity="0.45" stroke-dasharray="6 4"/>
</g>
<line x1="459.9" y1="227.3" x2="506.9" y2="180.3" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-eigen-3987e5)"/>
<text x="490.9" y="172.8" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">f₁</text>
<line x1="459.9" y1="227.3" x2="600.8" y2="86.4" stroke="#199e70" stroke-width="2.4" marker-end="url(#ah-eigen-199e70)"/>
<text x="645.5" y="90.2" fill="#199e70" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0">Af₁ = 3f₁</text>
<line x1="459.9" y1="227.3" x2="506.9" y2="274.3" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-eigen-d95926)"/>
<text x="540.7" y="281.8" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">f₂ = Af₂</text>
<text x="521.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">고유벡터 — 자기 직선 위에 머문다</text>
</svg>
<figcaption>그림 4.1 A = (2 1 ; 1 2) 는 대부분의 벡터를 <b>직선 밖으로</b> 돌려버린다. 그런데 f₁ = (1,1) 은 3배로 늘어날 뿐 같은 직선 위에 남고(λ = 3), f₂ = (1,−1) 은 아예 꼼짝도 하지 않는다(λ = 1). 고유벡터의 정의는 “크기만 변하는 벡터”가 아니라 <b>“자기가 span 하는 직선 위에 머무는 벡터”</b>다.</figcaption>
</figure></div>

## 4.2 고유값 구하기 ★★★

정의식을 옮겨 쓰자.

$$A\vec{v} = \lambda\vec{v} \implies (A - \lambda\mathbb{1})\vec{v} = \vec{0}$$

여기서 $\mathbb{1}$은 항등행렬(identity matrix)이다.[^4-1] 이 식은 "$\vec{v}$가 $\ker(A - \lambda\mathbb{1})$에 속한다"는 뜻인데, 우리는 $\vec{v} \ne \vec{0}$인 해를 원한다. 즉 **핵이 자명하지 않아야** 한다. 3.2절의 동치 관계에 의해 이것은 다음과 동등하다.

[^4-1]: 교재에 따라 $I$로도 쓴다. 이 노트에서는 숫자 1과의 혼동을 피하기 위해 $\mathbb{1}$을 쓴다.

$$\boxed{\ \det(A - \lambda\mathbb{1}) = 0\ }$$

이것을 **특성방정식 (characteristic equation)**이라 하고, 좌변의 $\lambda$에 대한 다항식을 **특성다항식 (characteristic polynomial)**이라 한다. 이 방정식을 풀면 고유값이 나오고, 각 고유값을 원래 식에 대입해 풀면 고유벡터가 나온다.

**드디어 det가 쓰이는 지점이 여기다.** 3장에서 배운 것 중 실제로 계속 쓰게 될 것은 이 용도 하나뿐이다.

**예제.** $A = \begin{pmatrix} 2 & 1 \\\\ 1 & 2 \end{pmatrix}$의 고유값과 고유벡터를 구하자. (이 행렬은 Part I 내내 쓰고 있는 그 행렬이다.)

$$\det(A - \lambda\mathbb{1}) = \det\begin{pmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{pmatrix} = (2-\lambda)^2 - 1 = 0$$

$$(2-\lambda)^2 = 1 \implies 2 - \lambda = \pm 1 \implies \lambda = 1, \ 3$$

$\lambda = 3$일 때:

$$(A - 3\mathbb{1})\vec{v} = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} = \vec{0} \implies v_1 = v_2$$

따라서 $\vec{v} = (1,1)$ (또는 그 상수배). 정규화하면 $\frac{1}{\sqrt2}(1,1)$이다.

$\lambda = 1$일 때:

$$(A - \mathbb{1})\vec{v} = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} = \vec{0} \implies v_1 = -v_2$$

따라서 $\vec{v} = \frac{1}{\sqrt2}(1,-1)$.

**여기서 눈여겨볼 것.** 나온 두 고유벡터가 1.3절에서 예로 들었던 $\hat{f}_1, \hat{f}_2$와 정확히 같다. 그리고 이 둘은 서로 **수직**이다. 우연이 아니다. $A$가 대칭행렬($A = A^T$)이기 때문인데, 이 사실은 8장에서 spectral theorem이라는 이름으로 다시 만난다.

## 4.3 Diagonalization ★★★

고유벡터를 왜 구하는가? **변환이 가장 단순해 보이는 좌표계를 찾기 위해서다.**

위의 예에서 기저를 $\hat{f}_1 = \frac{1}{\sqrt2}(1,1)$, $\hat{f}_2 = \frac{1}{\sqrt2}(1,-1)$로 바꿔보자. 이 기저에서 $A$가 하는 일은 무엇인가?

$$A\hat{f}_1 = 3\hat{f}_1, \qquad A\hat{f}_2 = 1\cdot\hat{f}_2$$

2.2절에 따르면 행렬의 열은 기저벡터의 행선지이므로, 이 기저에서 $A$의 행렬 표현은

$$\begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$$

**대각행렬이 되었다.** 원래는 $(2,1;1,2)$라는 뒤엉킨 행렬이었는데, 좌표계를 잘 고르니 "첫 번째 축 방향으로 3배, 두 번째 축 방향으로 1배"라는 지극히 단순한 변환으로 드러난 것이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 4.3 대각화란 변환이 가장 단순해 보이는 좌표계를 고르는 일이다. 같은 변환인데, 고유벡터를 축으로 삼으면 “첫 축 방향으로 3배, 둘째 축 방향으로 1배”라는 지극히 단순한 이야기가 된다. 1.3절의 “기저는 좌표계의 선택”에서 가장 좋은 선택을 고른 것이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-diag-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-diag-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-diag-1"><rect x="22.0" y="36.0" width="314.0" height="276.0" rx="6"/></clipPath><clipPath id="clip-diag-2"><rect x="364.0" y="36.0" width="314.0" height="276.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="38.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-diag-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.13"><line x1="24.0" y1="310.0" x2="24.0" y2="38.0"/><line x1="62.8" y1="310.0" x2="62.8" y2="38.0"/><line x1="101.5" y1="310.0" x2="101.5" y2="38.0"/><line x1="140.2" y1="310.0" x2="140.2" y2="38.0"/><line x1="217.8" y1="310.0" x2="217.8" y2="38.0"/><line x1="256.5" y1="310.0" x2="256.5" y2="38.0"/><line x1="295.2" y1="310.0" x2="295.2" y2="38.0"/><line x1="334.0" y1="310.0" x2="334.0" y2="38.0"/><line x1="24.0" y1="303.8" x2="334.0" y2="303.8"/><line x1="24.0" y1="265.1" x2="334.0" y2="265.1"/><line x1="24.0" y1="226.3" x2="334.0" y2="226.3"/><line x1="24.0" y1="148.8" x2="334.0" y2="148.8"/><line x1="24.0" y1="110.1" x2="334.0" y2="110.1"/><line x1="24.0" y1="71.3" x2="334.0" y2="71.3"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.30"><line x1="24.0" y1="187.6" x2="334.0" y2="187.6"/><line x1="179.0" y1="310.0" x2="179.0" y2="38.0"/></g>
<polygon points="179.0,187.6 256.5,148.8 295.2,71.3 217.8,110.1" fill="#199e70" fill-opacity="0.20" stroke="#199e70" stroke-width="1.3"/>
</g>
<line x1="179.0" y1="187.6" x2="256.5" y2="148.8" stroke="#3987e5" stroke-width="2.2" marker-end="url(#ah-diag-3987e5)"/>
<line x1="179.0" y1="187.6" x2="217.8" y2="110.1" stroke="#d95926" stroke-width="2.2" marker-end="url(#ah-diag-d95926)"/>
<text x="182.9" y="289.1" fill="currentColor" font-size="12" font-weight="600" text-anchor="middle" opacity="0.85" dy="0">표준기저에서는 뒤엉킨 행렬 (2 1 ; 1 2)</text>
<text x="179.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">e 좌표계에서 본 A</text>
<rect x="366.0" y="38.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-diag-2)">
<line x1="369.9" y1="338.7" x2="672.1" y2="36.4" stroke="currentColor" stroke-width="1.2" opacity="0.35"/>
<line x1="369.9" y1="36.4" x2="672.1" y2="338.7" stroke="currentColor" stroke-width="1.2" opacity="0.35"/>
<polygon points="521.0,187.6 603.1,105.4 630.7,132.9 548.5,215.1" fill="#199e70" fill-opacity="0.20" stroke="#199e70" stroke-width="1.3"/>
</g>
<line x1="521.0" y1="187.6" x2="603.1" y2="105.4" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-diag-3987e5)"/>
<text x="579.1" y="94.6" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">3f₁</text>
<line x1="521.0" y1="187.6" x2="548.5" y2="215.1" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-diag-d95926)"/>
<text x="569.8" y="220.9" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">1f₂</text>
<text x="524.9" y="289.1" fill="currentColor" font-size="12" font-weight="600" text-anchor="middle" opacity="0.85" dy="0">고유기저에서는 대각행렬 (3 0 ; 0 1)</text>
<text x="521.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">f 좌표계에서 본 같은 A</text>
</svg>
<figcaption>그림 4.3 대각화란 <b>변환이 가장 단순해 보이는 좌표계를 고르는 일</b>이다. 같은 변환인데, 고유벡터를 축으로 삼으면 “첫 축 방향으로 3배, 둘째 축 방향으로 1배”라는 지극히 단순한 이야기가 된다. 1.3절의 “기저는 좌표계의 선택”에서 <b>가장 좋은 선택</b>을 고른 것이다.</figcaption>
</figure></div>

일반적으로, 고유벡터들을 열로 갖는 행렬을 $P$라 하면

$$A = PDP^{-1}, \qquad D = \begin{pmatrix} \lambda_1 & & \\ & \ddots & \\ & & \lambda_n\end{pmatrix}$$

로 쓸 수 있다. 이를 **대각화 (diagonalization)**라 한다. $P^{-1}$은 "$\hat{f}$ 좌표계로 옮기기", $D$는 "각 축 방향으로 늘이기", $P$는 "원래 좌표계로 돌아오기"에 해당한다.

> **정리**
> 대각화란 **변환이 가장 단순해 보이는 기저를 찾는 일**이다. 1.3절에서 "기저는 좌표계의 선택"이라 했는데, 대각화는 그 선택 중 가장 좋은 것을 고르는 작업이다.

여기서 자연스러운 질문이 생긴다. **모든 행렬이 대각화 가능한가?** 답은 "아니다"이고, 바로 이 지점에서 우리는 복소수 공간으로 넘어가게 된다. 다음 Bridge 장의 주제다.

## 연습문제 4

**4-1.** $C = \begin{pmatrix} 0&1\\\\1&0\end{pmatrix}$의 고유값과 고유벡터를 구하라. (이 행렬은 Part II에서 $X$라는 이름으로 다시 만난다.)

**4-2.** $Z' = \begin{pmatrix} 1&0\\\\0&-1\end{pmatrix}$의 고유값과 고유벡터를 구하라. 고유값이 음수인 경우 그 고유벡터는 변환 후 어떻게 되는가?

**4-3.** 대각행렬 $\begin{pmatrix} 5&0\\\\0&2\end{pmatrix}$의 고유값과 고유벡터를 구하라. 왜 계산이 이렇게 쉬운가?

**4-4.** $\det A$가 고유값들의 곱과 같음을 4.2절의 예제 $A$에 대해 확인하라.

---

← 이전 · [Ch.3 Determinant](/notes/linear-algebra-notes-ch3/) ｜ [전체 목차](/notes/) ｜ [Bridge: 왜 복소수인가](/notes/linear-algebra-notes-bridge/) · 다음 →
{: .notice--primary}
