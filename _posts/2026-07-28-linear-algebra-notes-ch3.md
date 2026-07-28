---
title: "1학년을 위한 선형대수 노트 — Ch.3 Determinant"
excerpt: "det 는 넓이 배율이다. det = 0 이 왜 “역행렬이 없다”와 같은 말인지 그림으로 확인한다."
date: 2026-07-28 09:21:00 +0900
categories: [notes]
tags: [선형대수, determinant, 역행렬]
series: "linear-algebra-notes"
order: 3
toc: true
toc_sticky: true
---

## 3.1 부피 배율로서의 det ★★

행렬이 변환이라면, "이 변환이 공간을 얼마나 늘이거나 줄이는가"를 하나의 수로 재고 싶어진다. 그것이 **행렬식 (determinant)**이다.

$\mathbb{R}^2$에서 $\hat{e}_1, \hat{e}_2$가 만드는 단위정사각형(넓이 1)을 생각하자. 변환 $A$를 가하면 이 정사각형은 $A\hat{e}_1$과 $A\hat{e}_2$가 만드는 평행사변형이 된다.

> $\det A$ = (변환 후 평행사변형의 넓이) ÷ (변환 전 정사각형의 넓이)

즉 **넓이 배율**이다. 3차원이면 부피 배율, $n$차원이면 $n$차원 부피의 배율이 된다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 3.1 det 는 넓이 배율이다. 단위정사각형이 A 의 두 열이 만드는 평행사변형이 되고, 그 넓이가 곧 |det A| 다. 여기서는 2·2 − 1·1 = 3, 즉 넓이가 3배가 되었다. 3차원이면 부피 배율, n 차원이면 n 차원 부피의 배율이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-detarea-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-detarea-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-detarea-1"><rect x="22.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath><clipPath id="clip-detarea-2"><rect x="364.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detarea-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="45.8" y1="306.0" x2="45.8" y2="34.0"/><line x1="154.5" y1="306.0" x2="154.5" y2="34.0"/><line x1="208.9" y1="306.0" x2="208.9" y2="34.0"/><line x1="263.3" y1="306.0" x2="263.3" y2="34.0"/><line x1="317.7" y1="306.0" x2="317.7" y2="34.0"/><line x1="24.0" y1="303.2" x2="334.0" y2="303.2"/><line x1="24.0" y1="194.5" x2="334.0" y2="194.5"/><line x1="24.0" y1="140.1" x2="334.0" y2="140.1"/><line x1="24.0" y1="85.7" x2="334.0" y2="85.7"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="248.9" x2="334.0" y2="248.9"/><line x1="100.1" y1="306.0" x2="100.1" y2="34.0"/></g>
<polygon points="100.1,248.9 154.5,248.9 154.5,194.5 100.1,194.5" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.6"/>
</g>
<line x1="100.1" y1="248.9" x2="154.5" y2="248.9" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detarea-3987e5)"/>
<text x="157.2" y="267.4" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₁</text>
<line x1="100.1" y1="248.9" x2="100.1" y2="194.5" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detarea-d95926)"/>
<text x="81.6" y="190.1" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₂</text>
<text x="127.3" y="226.0" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">넓이 1</text>
<text x="179.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 전</text>
<rect x="366.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detarea-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="387.8" y1="306.0" x2="387.8" y2="34.0"/><line x1="496.5" y1="306.0" x2="496.5" y2="34.0"/><line x1="550.9" y1="306.0" x2="550.9" y2="34.0"/><line x1="605.3" y1="306.0" x2="605.3" y2="34.0"/><line x1="659.7" y1="306.0" x2="659.7" y2="34.0"/><line x1="366.0" y1="303.2" x2="676.0" y2="303.2"/><line x1="366.0" y1="194.5" x2="676.0" y2="194.5"/><line x1="366.0" y1="140.1" x2="676.0" y2="140.1"/><line x1="366.0" y1="85.7" x2="676.0" y2="85.7"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="248.9" x2="676.0" y2="248.9"/><line x1="442.1" y1="306.0" x2="442.1" y2="34.0"/></g>
<polygon points="442.1,248.9 550.9,194.5 605.3,85.7 496.5,140.1" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.6"/>
</g>
<line x1="442.1" y1="248.9" x2="550.9" y2="194.5" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detarea-3987e5)"/>
<text x="572.7" y="208.6" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₁</text>
<line x1="442.1" y1="248.9" x2="496.5" y2="140.1" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detarea-d95926)"/>
<text x="473.7" y="124.9" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₂</text>
<text x="523.7" y="172.7" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">넓이 3</text>
<text x="521.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 후 — det A = 3</text>
</svg>
<figcaption>그림 3.1 det 는 <b>넓이 배율</b>이다. 단위정사각형이 A 의 두 열이 만드는 평행사변형이 되고, 그 넓이가 곧 |det A| 다. 여기서는 2·2 − 1·1 = 3, 즉 넓이가 3배가 되었다. 3차원이면 부피 배율, n 차원이면 n 차원 부피의 배율이다.</figcaption>
</figure></div>

$2\times2$ 행렬에 대한 계산 공식은 다음과 같다.

$$\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

**부호의 의미.** $\det A < 0$이면 넓이가 음수라는 뜻이 아니라, 변환이 **방향(orientation)을 뒤집었다**는 뜻이다. 거울에 비친 것처럼 뒤집힌다. 예를 들어 $x$축 반사 $\begin{pmatrix}1&0\\\\0&-1\end{pmatrix}$의 행렬식은 $-1$이다. 넓이는 그대로($\|{-1}\|=1$)지만 뒤집혔다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 3.2 det 의 부호는 넓이가 아니라 방향(orientation)을 말한다. e₁ 에서 e₂ 로 가는 회전이 반시계로 유지되면 양수, 거울처럼 뒤집혀 시계 방향이 되면 음수다. x축 반사 F 는 넓이는 그대로(|−1| = 1)이지만 뒤집혔으므로 det = −1 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-detsign-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-detsign-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-detsign-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><clipPath id="clip-detsign-1"><rect x="22.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath><clipPath id="clip-detsign-2"><rect x="364.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detsign-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="35.9" y1="306.0" x2="35.9" y2="34.0"/><line x1="95.5" y1="306.0" x2="95.5" y2="34.0"/><line x1="214.8" y1="306.0" x2="214.8" y2="34.0"/><line x1="274.4" y1="306.0" x2="274.4" y2="34.0"/><line x1="334.0" y1="306.0" x2="334.0" y2="34.0"/><line x1="24.0" y1="253.5" x2="334.0" y2="253.5"/><line x1="24.0" y1="134.2" x2="334.0" y2="134.2"/><line x1="24.0" y1="74.6" x2="334.0" y2="74.6"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="193.8" x2="334.0" y2="193.8"/><line x1="155.2" y1="306.0" x2="155.2" y2="34.0"/></g>
<polygon points="155.2,193.8 274.4,134.2 334.0,15.0 214.8,74.6" fill="#199e70" fill-opacity="0.22" stroke="#199e70" stroke-width="1.4"/>
</g>
<line x1="155.2" y1="193.8" x2="274.4" y2="134.2" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detsign-3987e5)"/>
<text x="299.4" y="148.5" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₁</text>
<line x1="155.2" y1="193.8" x2="214.8" y2="74.6" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detsign-d95926)"/>
<text x="188.5" y="59.1" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₂</text>
<path d="M210.4,165.7 A62.0,62.0 0 0 0 183.3,138.6" fill="none" stroke="#199e70" stroke-width="2.0" marker-end="url(#ah-detsign-199e70)"/>
<text x="216.0" y="117.5" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">반시계</text>
<text x="179.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">det A = 3 > 0 — 방향 유지</text>
<rect x="366.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detsign-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="377.9" y1="306.0" x2="377.9" y2="34.0"/><line x1="437.5" y1="306.0" x2="437.5" y2="34.0"/><line x1="556.8" y1="306.0" x2="556.8" y2="34.0"/><line x1="616.4" y1="306.0" x2="616.4" y2="34.0"/><line x1="676.0" y1="306.0" x2="676.0" y2="34.0"/><line x1="366.0" y1="253.5" x2="676.0" y2="253.5"/><line x1="366.0" y1="134.2" x2="676.0" y2="134.2"/><line x1="366.0" y1="74.6" x2="676.0" y2="74.6"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="193.8" x2="676.0" y2="193.8"/><line x1="497.2" y1="306.0" x2="497.2" y2="34.0"/></g>
<polygon points="497.2,193.8 556.8,193.8 556.8,253.5 497.2,253.5" fill="#199e70" fill-opacity="0.22" stroke="#199e70" stroke-width="1.4"/>
</g>
<line x1="497.2" y1="193.8" x2="556.8" y2="193.8" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detsign-3987e5)"/>
<text x="607.4" y="178.3" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Fe₁ = (1,0)</text>
<line x1="497.2" y1="193.8" x2="497.2" y2="253.5" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detsign-d95926)"/>
<text x="500.1" y="274.9" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Fe₂ = (0,−1)</text>
<path d="M549.1,192.0 A52.0,52.0 0 0 1 500.8,245.7" fill="none" stroke="#199e70" stroke-width="2.0" marker-end="url(#ah-detsign-199e70)"/>
<text x="577.6" y="230.8" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">시계</text>
<text x="521.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">det F = −1 < 0 — 방향이 뒤집혔다</text>
</svg>
<figcaption>그림 3.2 det 의 <b>부호</b>는 넓이가 아니라 방향(orientation)을 말한다. e₁ 에서 e₂ 로 가는 회전이 반시계로 유지되면 양수, 거울처럼 뒤집혀 시계 방향이 되면 음수다. x축 반사 F 는 넓이는 그대로(|−1| = 1)이지만 뒤집혔으므로 det = −1 이다.</figcaption>
</figure></div>

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 250" width="100%" role="img" aria-label="그림 3.4 배율은 곱해진다. B 가 넓이를 2배로, 이어서 A 가 3배로 만들면 전체는 6배다. det(AB) = det A · det B 라는 공식이 말하는 것이 이것뿐이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><clipPath id="clip-detmult-1"><rect x="18.0" y="38.0" width="204.0" height="174.0" rx="6"/></clipPath><clipPath id="clip-detmult-2"><rect x="250.0" y="38.0" width="204.0" height="174.0" rx="6"/></clipPath><clipPath id="clip-detmult-3"><rect x="482.0" y="38.0" width="204.0" height="174.0" rx="6"/></clipPath></defs>
<rect x="20.0" y="40.0" width="200.0" height="170.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detmult-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="101.8" y1="210.0" x2="101.8" y2="40.0"/><line x1="147.3" y1="210.0" x2="147.3" y2="40.0"/><line x1="192.7" y1="210.0" x2="192.7" y2="40.0"/><line x1="20.0" y1="150.0" x2="220.0" y2="150.0"/><line x1="20.0" y1="104.5" x2="220.0" y2="104.5"/><line x1="20.0" y1="59.1" x2="220.0" y2="59.1"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="20.0" y1="195.5" x2="220.0" y2="195.5"/><line x1="56.4" y1="210.0" x2="56.4" y2="40.0"/></g>
<polygon points="56.4,195.5 101.8,195.5 101.8,150.0 56.4,150.0" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.5"/>
</g>
<text x="120.0" y="28.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">넓이 1</text>
<rect x="252.0" y="40.0" width="200.0" height="170.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detmult-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="333.8" y1="210.0" x2="333.8" y2="40.0"/><line x1="379.3" y1="210.0" x2="379.3" y2="40.0"/><line x1="424.7" y1="210.0" x2="424.7" y2="40.0"/><line x1="252.0" y1="150.0" x2="452.0" y2="150.0"/><line x1="252.0" y1="104.5" x2="452.0" y2="104.5"/><line x1="252.0" y1="59.1" x2="452.0" y2="59.1"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="252.0" y1="195.5" x2="452.0" y2="195.5"/><line x1="288.4" y1="210.0" x2="288.4" y2="40.0"/></g>
<polygon points="288.4,195.5 379.3,195.5 379.3,150.0 288.4,150.0" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.5"/>
</g>
<text x="352.0" y="28.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">B 적용 — 넓이 2</text>
<rect x="484.0" y="40.0" width="200.0" height="170.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detmult-3)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="565.8" y1="210.0" x2="565.8" y2="40.0"/><line x1="611.3" y1="210.0" x2="611.3" y2="40.0"/><line x1="656.7" y1="210.0" x2="656.7" y2="40.0"/><line x1="484.0" y1="150.0" x2="684.0" y2="150.0"/><line x1="484.0" y1="104.5" x2="684.0" y2="104.5"/><line x1="484.0" y1="59.1" x2="684.0" y2="59.1"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="484.0" y1="195.5" x2="684.0" y2="195.5"/><line x1="520.4" y1="210.0" x2="520.4" y2="40.0"/></g>
<polygon points="520.4,195.5 611.3,195.5 611.3,59.1 520.4,59.1" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.5"/>
</g>
<text x="584.0" y="28.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">A 적용 — 넓이 6</text>
<text x="236.0" y="132.0" fill="currentColor" font-size="17" font-weight="600" text-anchor="middle" opacity="0.70">→</text>
<text x="468.0" y="132.0" fill="currentColor" font-size="17" font-weight="600" text-anchor="middle" opacity="0.70">→</text>
<text x="350.0" y="236.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.85">det(AB) = det A · det B — 3 × 2 = 6</text>
</svg>
<figcaption>그림 3.4 배율은 <b>곱해진다</b>. B 가 넓이를 2배로, 이어서 A 가 3배로 만들면 전체는 6배다. det(AB) = det A · det B 라는 공식이 말하는 것이 이것뿐이다.</figcaption>
</figure></div>

## 3.2 $\det A = 0$의 의미 ★★

가장 중요한 경우다. 넓이 배율이 0이라는 것은 **평행사변형이 납작해져서 넓이가 사라졌다**는 뜻이다. 즉 2.3절에서 본 "공간이 눌리는" 현상이다.

다음은 전부 같은 말이다. 하나만 확인하면 나머지가 전부 따라온다.

$$\begin{aligned}
\det A = 0 \;&\iff\; \text{$A$의 열들이 선형종속} \;\iff\; \ker(A) \ne \{\vec{0}\}\\[0.3em]
&\iff\; \text{rank}(A) < n \;\iff\; A^{-1}\text{이 존재하지 않는다}
\end{aligned}$$

직관적으로 읽으면 이렇다. **공간이 납작하게 눌리면 정보가 소실되고, 소실된 정보는 복원할 수 없다.** 그래서 역행렬이 없다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 360" width="100%" role="img" aria-label="그림 3.3 det = 0 은 “납작해졌다”는 뜻이다. 정사각형이 선분이 되어 넓이가 사라졌고, 동시에 주황 직선(ker B) 전체가 원점 한 점으로 빨려 들어갔다. 그림 2.4 와 같은 사건을 넓이 쪽에서 본 것일 뿐이다 — det A = 0 ⟺ 열이 종속 ⟺ ker ≠ {0} ⟺ rank &lt; n ⟺ 역행렬이 없다. 다섯 문장이 전부 이 한 장의 그림이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-detzero-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-detzero-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-detzero-1"><rect x="22.0" y="44.0" width="314.0" height="294.0" rx="6"/></clipPath><clipPath id="clip-detzero-2"><rect x="364.0" y="44.0" width="314.0" height="294.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="46.0" width="310.0" height="290.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detzero-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="59.8" y1="336.0" x2="59.8" y2="46.0"/><line x1="119.4" y1="336.0" x2="119.4" y2="46.0"/><line x1="238.6" y1="336.0" x2="238.6" y2="46.0"/><line x1="298.2" y1="336.0" x2="298.2" y2="46.0"/><line x1="24.0" y1="328.1" x2="334.0" y2="328.1"/><line x1="24.0" y1="268.5" x2="334.0" y2="268.5"/><line x1="24.0" y1="149.3" x2="334.0" y2="149.3"/><line x1="24.0" y1="89.7" x2="334.0" y2="89.7"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="208.9" x2="334.0" y2="208.9"/><line x1="179.0" y1="336.0" x2="179.0" y2="46.0"/></g>
<polygon points="179.0,208.9 238.6,208.9 238.6,149.3 179.0,149.3" fill="#199e70" fill-opacity="0.30" stroke="#199e70" stroke-width="1.6"/>
<line x1="30.0" y1="134.4" x2="328.0" y2="283.4" stroke="#d95926" stroke-width="2.6" opacity="1.00" stroke-dasharray="8 5"/>
</g>
<line x1="179.0" y1="208.9" x2="238.6" y2="208.9" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detzero-3987e5)"/>
<text x="243.4" y="226.8" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₁</text>
<line x1="179.0" y1="208.9" x2="179.0" y2="149.3" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detzero-d95926)"/>
<text x="161.1" y="143.3" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₂</text>
<text x="98.5" y="148.1" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">ker B</text>
<text x="208.8" y="182.7" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">넓이 1</text>
<text x="179.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 전</text>
<rect x="366.0" y="46.0" width="310.0" height="290.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-detzero-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="366.0" y1="336.0" x2="366.0" y2="46.0"/><line x1="397.0" y1="336.0" x2="397.0" y2="46.0"/><line x1="428.0" y1="336.0" x2="428.0" y2="46.0"/><line x1="459.0" y1="336.0" x2="459.0" y2="46.0"/><line x1="490.0" y1="336.0" x2="490.0" y2="46.0"/><line x1="552.0" y1="336.0" x2="552.0" y2="46.0"/><line x1="583.0" y1="336.0" x2="583.0" y2="46.0"/><line x1="614.0" y1="336.0" x2="614.0" y2="46.0"/><line x1="645.0" y1="336.0" x2="645.0" y2="46.0"/><line x1="676.0" y1="336.0" x2="676.0" y2="46.0"/><line x1="366.0" y1="315.0" x2="676.0" y2="315.0"/><line x1="366.0" y1="284.0" x2="676.0" y2="284.0"/><line x1="366.0" y1="253.0" x2="676.0" y2="253.0"/><line x1="366.0" y1="222.0" x2="676.0" y2="222.0"/><line x1="366.0" y1="160.0" x2="676.0" y2="160.0"/><line x1="366.0" y1="129.0" x2="676.0" y2="129.0"/><line x1="366.0" y1="98.0" x2="676.0" y2="98.0"/><line x1="366.0" y1="67.0" x2="676.0" y2="67.0"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="191.0" x2="676.0" y2="191.0"/><line x1="521.0" y1="336.0" x2="521.0" y2="46.0"/></g>
<line x1="446.6" y1="339.8" x2="595.4" y2="42.2" stroke="#199e70" stroke-width="10.0" opacity="0.30"/>
</g>
<line x1="521.0" y1="191.0" x2="552.0" y2="129.0" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-detzero-3987e5)"/>
<text x="528.8" y="125.9" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Be₁</text>
<line x1="521.0" y1="191.0" x2="583.0" y2="67.0" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-detzero-d95926)"/>
<text x="609.3" y="65.5" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Be₂</text>
<circle cx="521.0" cy="191.0" r="6.0" fill="#d95926"/>
<text x="601.6" y="246.8" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">넓이 0</text>
<text x="521.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 후 — det B = 0, 선분으로 붕괴</text>
</svg>
<figcaption>그림 3.3 <b>det = 0 은 “납작해졌다”는 뜻이다.</b> 정사각형이 선분이 되어 넓이가 사라졌고, 동시에 주황 직선(ker B) 전체가 원점 한 점으로 빨려 들어갔다. 그림 2.4 와 같은 사건을 넓이 쪽에서 본 것일 뿐이다 — det A = 0 ⟺ 열이 종속 ⟺ ker ≠ {0} ⟺ rank &lt; n ⟺ 역행렬이 없다. 다섯 문장이 전부 이 한 장의 그림이다.</figcaption>
</figure></div>

## 3.3 이 그림의 유효 범위 ★★

여기서 반드시 경고를 하나 해두어야 한다.

**지금까지 설명한 det의 기하학적 의미는 실수 공간에서만 통한다.** Part II로 넘어가면 성분이 복소수가 되는데, 그러면 $\det A$도 복소수가 되어버린다. "넓이가 $2+3i$배가 되었다"는 말은 아무 의미가 없다.

더 중요한 사실은, **양자정보에서 det는 거의 쓰이지 않는다**는 것이다. 이유는 두 가지다.

1. 양자 게이트는 전부 **unitary**인데, unitary는 정의상 길이를 보존하므로 절대 공간을 납작하게 만들지 않는다. 즉 $\det = 0$인 상황이 아예 발생하지 않는다.
2. 표준 교재에서도 det는 다음 절의 characteristic equation을 세울 때 한 번 등장하고 그 뒤로는 거의 나오지 않는다.[^3-1]

[^3-1]: Nielsen & Chuang의 선형대수 정리 절(§2.1)에서도 determinant는 §2.1.5에서 characteristic function $c(\lambda) \equiv \det\|A - \lambda I\|$를 정의할 때만 쓰이고, 부피나 방향에 관한 기하학적 논의는 전혀 등장하지 않는다.

따라서 이렇게 정리하자.

> **det는 "기하학적 개념"이 아니라 "고유값을 구하는 계산 도구"다.**
> 위의 넓이 그림은 $\det = 0$일 때 역행렬이 없다는 사실을 기억하기 위한 보조 장치로만 쓰고, Part II로 넘어갈 때 그림은 두고 간다.

## 연습문제 3

**3-1.** $\det\begin{pmatrix} 2&1\\\\1&2\end{pmatrix}$와 $\det\begin{pmatrix}1&2\\\\2&4\end{pmatrix}$를 계산하라. 결과를 2.3절의 논의와 연결해 설명하라.

**3-2.** 회전행렬 $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\\\ \sin\theta & \cos\theta\end{pmatrix}$의 행렬식을 구하라. 기하학적으로 왜 그 값이 나오는지 설명하라.

**3-3.** $\det(AB) = \det(A)\det(B)$가 "배율은 곱해진다"는 말임을 설명하라.

---

← 이전 · [Ch.2 행렬은 변환이다](/notes/linear-algebra-notes-ch2/) ｜ [전체 목차](/notes/) ｜ [Ch.4 Eigenvalue와 eigenvector](/notes/linear-algebra-notes-ch4/) · 다음 →
{: .notice--primary}
