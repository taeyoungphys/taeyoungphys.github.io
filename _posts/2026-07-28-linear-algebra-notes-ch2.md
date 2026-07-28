---
title: "1학년을 위한 선형대수 노트 — Ch.2 행렬은 변환이다"
excerpt: "행렬의 열은 기저벡터의 행선지다. 상(image), 핵(kernel), rank 를 그림으로 본다."
date: 2026-07-28 09:14:00 +0900
categories: [notes]
tags: [선형대수, 선형변환, kernel, rank]
series: "linear-algebra-notes"
order: 2
toc: true
toc_sticky: true
---

## 2.1 선형변환 ★★★

행렬을 처음 배울 때 대개 "숫자를 네모나게 배열한 것"으로 배운다. 이 관점으로는 행렬 곱셈 규칙이 왜 그렇게 이상하게 생겼는지 영원히 이해할 수 없다. 관점을 바꾸자.

> **행렬은 변환(transformation)이다.** 벡터를 입력받아 다른 벡터를 출력하는 함수다.

$$A: \vec{v} \longmapsto A\vec{v}$$

그런데 아무 함수나 되는 것은 아니고, 다음 성질을 만족하는 함수만 행렬로 표현된다.

$$A(a\vec{v} + b\vec{w}) = a(A\vec{v}) + b(A\vec{w})$$

이 성질을 **선형성 (linearity)**이라 하고, 이를 만족하는 변환을 **선형변환 (linear transformation)** 또는 **선형연산자 (linear operator)**라 부른다.

선형성을 말로 풀면 이렇다. **먼저 섞은 다음 변환하나, 각각 변환한 다음 섞으나 결과가 같다.** 이 성질 덕분에 우리는 엄청난 이득을 본다. 기저벡터가 어디로 가는지만 알면 **모든 벡터가 어디로 가는지 알 수 있기 때문이다.**

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 2.2 선형변환은 격자를 통째로 옮긴다. 격자선은 여전히 직선이고, 여전히 평행하며, 간격도 여전히 일정하다 — 원점도 그대로다. 선형성이 그림으로 보면 바로 이것이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gridtrans-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gridtrans-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-gridtrans-1"><rect x="22.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath><clipPath id="clip-gridtrans-2"><rect x="364.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-gridtrans-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="59.8" y1="306.0" x2="59.8" y2="34.0"/><line x1="119.4" y1="306.0" x2="119.4" y2="34.0"/><line x1="238.6" y1="306.0" x2="238.6" y2="34.0"/><line x1="298.2" y1="306.0" x2="298.2" y2="34.0"/><line x1="24.0" y1="289.2" x2="334.0" y2="289.2"/><line x1="24.0" y1="229.6" x2="334.0" y2="229.6"/><line x1="24.0" y1="110.4" x2="334.0" y2="110.4"/><line x1="24.0" y1="50.8" x2="334.0" y2="50.8"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="170.0" x2="334.0" y2="170.0"/><line x1="179.0" y1="306.0" x2="179.0" y2="34.0"/></g>
<polygon points="179.0,170.0 238.6,170.0 238.6,110.4 179.0,110.4" fill="#199e70" fill-opacity="0.28" stroke="#199e70" stroke-width="1.4"/>
</g>
<line x1="179.0" y1="170.0" x2="238.6" y2="170.0" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-gridtrans-3987e5)"/>
<text x="244.6" y="190.3" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₁</text>
<line x1="179.0" y1="170.0" x2="179.0" y2="110.4" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-gridtrans-d95926)"/>
<text x="157.5" y="106.8" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₂</text>
<text x="179.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 전 — 단위정사각형 (넓이 1)</text>
<rect x="366.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-gridtrans-2)">
<line x1="-75.2" y1="766.2" x2="322.3" y2="-28.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-75.2" y1="766.2" x2="719.7" y2="368.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="4.3" y1="726.4" x2="401.8" y2="-68.5" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-35.4" y1="686.7" x2="759.5" y2="289.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="83.8" y1="686.7" x2="481.3" y2="-108.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="4.3" y1="607.2" x2="799.2" y2="209.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="163.3" y1="646.9" x2="560.7" y2="-147.9" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="44.1" y1="527.7" x2="838.9" y2="130.3" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="242.8" y1="607.2" x2="640.2" y2="-187.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="83.8" y1="448.2" x2="878.7" y2="50.8" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="322.3" y1="567.4" x2="719.7" y2="-227.4" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="123.6" y1="368.7" x2="918.4" y2="-28.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="401.8" y1="527.7" x2="799.2" y2="-267.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="163.3" y1="289.2" x2="958.2" y2="-108.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="481.3" y1="487.9" x2="878.7" y2="-306.9" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="203.1" y1="209.7" x2="997.9" y2="-187.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="560.7" y1="448.2" x2="958.2" y2="-346.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="242.8" y1="130.3" x2="1037.7" y2="-267.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="640.2" y1="408.5" x2="1037.7" y2="-386.4" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="282.5" y1="50.8" x2="1077.4" y2="-346.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="719.7" y1="368.7" x2="1117.2" y2="-426.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="322.3" y1="-28.7" x2="1117.2" y2="-426.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<g stroke="currentColor" stroke-width="1.2" opacity="0.30"><line x1="366.0" y1="170.0" x2="676.0" y2="170.0"/><line x1="521.0" y1="306.0" x2="521.0" y2="34.0"/></g>
<polygon points="521.0,170.0 600.5,130.3 640.2,50.8 560.7,90.5" fill="#199e70" fill-opacity="0.28" stroke="#199e70" stroke-width="1.4"/>
</g>
<line x1="521.0" y1="170.0" x2="600.5" y2="130.3" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-gridtrans-3987e5)"/>
<text x="614.4" y="141.4" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₁</text>
<line x1="521.0" y1="170.0" x2="560.7" y2="90.5" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-gridtrans-d95926)"/>
<text x="544.8" y="78.6" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">Ae₂</text>
<text x="521.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">변환 후 — 격자가 통째로 기울었다</text>
</svg>
<figcaption>그림 2.2 선형변환은 격자를 <b>통째로</b> 옮긴다. 격자선은 여전히 직선이고, 여전히 평행하며, 간격도 여전히 일정하다 — 원점도 그대로다. 선형성이 그림으로 보면 바로 이것이다.</figcaption>
</figure></div>

## 2.2 행렬의 열은 기저벡터의 행선지다 ★★★

**이 절의 제목이 이 노트 전체의 중심 문장이다.**

$\mathbb{R}^2$에서 선형변환 $A$가 있다고 하자. 선형성에 의해, 임의의 벡터 $\vec{v} = v_1\hat{e}_1 + v_2\hat{e}_2$에 대해

$$A\vec{v} = v_1 (A\hat{e}_1) + v_2 (A\hat{e}_2)$$

가 성립한다. 즉 $A\hat{e}_1$과 $A\hat{e}_2$, 이 두 개만 알면 끝이다. 그래서 우리는 이 두 벡터를 나란히 적어놓기로 한다.

$$A = \Big[\ A\hat{e}_1 \ \Big|\ A\hat{e}_2 \ \Big]$$

**이것이 행렬이다.** 행렬이란 기저벡터들이 어디로 가는지를 적어놓은 명부일 뿐이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 320" width="100%" role="img" aria-label="그림 2.1 행렬의 열은 기저벡터의 행선지다. A = (2 1 ; 1 2) 는 “e₁ 은 (2,1) 로, e₂ 는 (1,2) 로 보내라”는 명부일 뿐이다. 선형성 덕분에 이 둘만 알면 모든 벡터의 행선지가 정해진다." style="max-width:560px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-columns-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-columns-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-columns-1"><rect x="22.0" y="32.0" width="516.0" height="266.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="34.0" width="512.0" height="262.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-columns-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="30.4" y1="296.0" x2="30.4" y2="34.0"/><line x1="158.4" y1="296.0" x2="158.4" y2="34.0"/><line x1="222.4" y1="296.0" x2="222.4" y2="34.0"/><line x1="286.4" y1="296.0" x2="286.4" y2="34.0"/><line x1="350.4" y1="296.0" x2="350.4" y2="34.0"/><line x1="414.4" y1="296.0" x2="414.4" y2="34.0"/><line x1="478.4" y1="296.0" x2="478.4" y2="34.0"/><line x1="24.0" y1="174.6" x2="536.0" y2="174.6"/><line x1="24.0" y1="110.6" x2="536.0" y2="110.6"/><line x1="24.0" y1="46.6" x2="536.0" y2="46.6"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="238.6" x2="536.0" y2="238.6"/><line x1="94.4" y1="296.0" x2="94.4" y2="34.0"/></g>
</g>
<line x1="94.4" y1="238.6" x2="158.4" y2="238.6" stroke="#3987e5" stroke-width="1.8" stroke-dasharray="4 4" marker-end="url(#ah-columns-3987e5)"/>
<text x="158.4" y="260.4" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₁</text>
<line x1="94.4" y1="238.6" x2="94.4" y2="174.6" stroke="#d95926" stroke-width="1.8" stroke-dasharray="4 4" marker-end="url(#ah-columns-d95926)"/>
<text x="72.6" y="173.3" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">e₂</text>
<line x1="94.4" y1="238.6" x2="222.4" y2="174.6" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-columns-3987e5)"/>
<text x="318.4" y="175.9" fill="#3987e5" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0">Ae₁ = (2,1) — A의 1열</text>
<line x1="94.4" y1="238.6" x2="158.4" y2="110.6" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-columns-d95926)"/>
<text x="180.8" y="109.3" fill="#d95926" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0">Ae₂ = (1,2) — A의 2열</text>
<path d="M173.4,177.2 A34.0,34.0 0 0 1 216.4,184.7" fill="none" stroke="#3987e5" stroke-width="1.8" marker-end="url(#ah-columns-3987e5)"/>
<path d="M120.5,109.1 A34.0,34.0 0 0 1 158.3,131.0" fill="none" stroke="#d95926" stroke-width="1.8" marker-end="url(#ah-columns-d95926)"/>
</svg>
<figcaption>그림 2.1 <b>행렬의 열은 기저벡터의 행선지다.</b> A = (2 1 ; 1 2) 는 “e₁ 은 (2,1) 로, e₂ 는 (1,2) 로 보내라”는 명부일 뿐이다. 선형성 덕분에 이 둘만 알면 모든 벡터의 행선지가 정해진다.</figcaption>
</figure></div>

**예시.** 다음 행렬을 보자.

$$A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$$

첫 번째 열이 $(2,1)$이므로 $\hat{e}_1 = (1,0)$은 $(2,1)$로 간다. 두 번째 열이 $(1,2)$이므로 $\hat{e}_2 = (0,1)$은 $(1,2)$로 간다. 이제 $\vec{v} = (3,1)$이 어디로 가는지는 계산할 필요도 없이 알 수 있다.

$$A\vec{v} = 3\begin{pmatrix} 2 \\ 1 \end{pmatrix} + 1\begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 7 \\ 5 \end{pmatrix}$$

**행렬 곱셈이 왜 그렇게 생겼는가**

이 관점에서 보면 행렬 곱 $AB$는 그냥 **변환의 합성**이다. "먼저 $B$로 보내고, 그 결과를 다시 $A$로 보낸다." 즉 $(AB)\vec{v} = A(B\vec{v})$이다.

여기서 두 가지가 즉시 따라 나온다.

첫째, **순서가 중요하다.** 함수 합성이 그렇듯 $AB \ne BA$가 일반적이다. "먼저 회전하고 늘이기"와 "먼저 늘이고 회전하기"는 다른 결과를 준다. 이 비가환성(non-commutativity)이 9장에서 불확정성 원리로 이어진다.

둘째, 곱셈의 정의가 자연스러워진다. $AB$의 $j$번째 열은 "$\hat{e}_j$가 최종적으로 가는 곳", 즉 $A(B\hat{e}_j)$이다. 이것을 성분으로 쓰면 우리가 외웠던 그 공식이 나온다.

## 2.3 변환은 공간을 어디로 보내는가 ★★

행렬이 벡터 하나를 다른 벡터로 보낸다면, 벡터가 모여 있는 **공간 전체**는 어디로 갈까?

$\mathbb{R}^2$의 모든 벡터에 $A$를 적용해서 나온 결과들을 전부 모으자. 이 집합을 **상 (image)** 또는 **열공간 (column space)**이라 하고 $\text{im}(A)$로 쓴다.

$$\text{im}(A) = \{ A\vec{v} : \vec{v} \in \mathbb{R}^2 \} = \text{span}\{\text{$A$의 열들}\}$$

두 번째 등호가 성립하는 이유는 2.2절에서 본 대로 $A\vec{v}$가 항상 $A$의 열들의 선형결합이기 때문이다. 그래서 "열공간"이라는 이름이 붙었다.

여기서 중요한 사실이 나온다. **상은 원래 공간보다 작아질 수 있다.** 예를 들어

$$B = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$$

의 두 열 $(1,2)$와 $(2,4)$는 서로 상수배 관계이므로 선형종속이다. 따라서 $\text{im}(B)$는 평면 전체가 아니라 **직선 하나**다. 이 변환은 2차원 평면 전체를 1차원 직선으로 **납작하게 눌러버린다.**

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 2.3 왼쪽 A = (2 1 ; 1 2) 는 열 둘이 독립이라 평면을 평면으로 보낸다(rank 2). 오른쪽 B = (1 2 ; 2 4) 는 두 열이 같은 직선 위에 있어서 평면 전체가 직선 하나로 납작하게 눌린다(rank 1). im(B) 는 그 직선이고, 이것이 “열공간”이라는 이름의 뜻이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-rank-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-rank-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-rank-1"><rect x="22.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath><clipPath id="clip-rank-2"><rect x="364.0" y="32.0" width="314.0" height="276.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-rank-1)">
<line x1="-417.2" y1="766.2" x2="-19.7" y2="-28.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-417.2" y1="766.2" x2="377.7" y2="368.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-337.7" y1="726.4" x2="59.8" y2="-68.5" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-377.4" y1="686.7" x2="417.5" y2="289.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-258.2" y1="686.7" x2="139.3" y2="-108.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-337.7" y1="607.2" x2="457.2" y2="209.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-178.7" y1="646.9" x2="218.7" y2="-147.9" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-297.9" y1="527.7" x2="496.9" y2="130.3" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-99.2" y1="607.2" x2="298.2" y2="-187.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-258.2" y1="448.2" x2="536.7" y2="50.8" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-19.7" y1="567.4" x2="377.7" y2="-227.4" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-218.4" y1="368.7" x2="576.4" y2="-28.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="59.8" y1="527.7" x2="457.2" y2="-267.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-178.7" y1="289.2" x2="616.2" y2="-108.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="139.3" y1="487.9" x2="536.7" y2="-306.9" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-138.9" y1="209.7" x2="655.9" y2="-187.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="218.7" y1="448.2" x2="616.2" y2="-346.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-99.2" y1="130.3" x2="695.7" y2="-267.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="298.2" y1="408.5" x2="695.7" y2="-386.4" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-59.5" y1="50.8" x2="735.4" y2="-346.7" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="377.7" y1="368.7" x2="775.2" y2="-426.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<line x1="-19.7" y1="-28.7" x2="775.2" y2="-426.2" stroke="currentColor" stroke-width="1.0" opacity="0.16"/>
<g stroke="currentColor" stroke-width="1.2" opacity="0.30"><line x1="24.0" y1="170.0" x2="334.0" y2="170.0"/><line x1="179.0" y1="306.0" x2="179.0" y2="34.0"/></g>
<polygon points="179.0,170.0 258.5,130.3 298.2,50.8 218.7,90.5" fill="#199e70" fill-opacity="0.26" stroke="#199e70" stroke-width="1.4"/>
</g>
<line x1="179.0" y1="170.0" x2="258.5" y2="130.3" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-rank-3987e5)"/>
<line x1="179.0" y1="170.0" x2="218.7" y2="90.5" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-rank-d95926)"/>
<text x="179.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">rank 2 — 평면이 평면으로</text>
<rect x="366.0" y="34.0" width="310.0" height="272.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-rank-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.10"><line x1="377.5" y1="306.0" x2="377.5" y2="34.0"/><line x1="406.2" y1="306.0" x2="406.2" y2="34.0"/><line x1="434.9" y1="306.0" x2="434.9" y2="34.0"/><line x1="463.6" y1="306.0" x2="463.6" y2="34.0"/><line x1="492.3" y1="306.0" x2="492.3" y2="34.0"/><line x1="549.7" y1="306.0" x2="549.7" y2="34.0"/><line x1="578.4" y1="306.0" x2="578.4" y2="34.0"/><line x1="607.1" y1="306.0" x2="607.1" y2="34.0"/><line x1="635.8" y1="306.0" x2="635.8" y2="34.0"/><line x1="664.5" y1="306.0" x2="664.5" y2="34.0"/><line x1="366.0" y1="284.8" x2="676.0" y2="284.8"/><line x1="366.0" y1="256.1" x2="676.0" y2="256.1"/><line x1="366.0" y1="227.4" x2="676.0" y2="227.4"/><line x1="366.0" y1="198.7" x2="676.0" y2="198.7"/><line x1="366.0" y1="141.3" x2="676.0" y2="141.3"/><line x1="366.0" y1="112.6" x2="676.0" y2="112.6"/><line x1="366.0" y1="83.9" x2="676.0" y2="83.9"/><line x1="366.0" y1="55.2" x2="676.0" y2="55.2"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.30"><line x1="366.0" y1="170.0" x2="676.0" y2="170.0"/><line x1="521.0" y1="306.0" x2="521.0" y2="34.0"/></g>
<line x1="446.4" y1="319.3" x2="595.6" y2="20.7" stroke="#199e70" stroke-width="9.0" opacity="0.28"/>
</g>
<line x1="521.0" y1="170.0" x2="549.7" y2="112.6" stroke="#3987e5" stroke-width="2.4" marker-end="url(#ah-rank-3987e5)"/>
<text x="523.9" y="108.3" fill="#3987e5" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">(1,2)</text>
<line x1="521.0" y1="170.0" x2="578.4" y2="55.2" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-rank-d95926)"/>
<text x="622.9" y="53.8" fill="#d95926" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">(2,4) = 2·(1,2)</text>
<text x="604.2" y="244.6" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">im(B) = 직선 하나</text>
<text x="521.0" y="22.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">rank 1 — 평면이 직선으로 눌린다</text>
</svg>
<figcaption>그림 2.3 왼쪽 A = (2 1 ; 1 2) 는 열 둘이 독립이라 평면을 평면으로 보낸다(rank 2). 오른쪽 B = (1 2 ; 2 4) 는 두 열이 같은 직선 위에 있어서 <b>평면 전체가 직선 하나로 납작하게 눌린다</b>(rank 1). im(B) 는 그 직선이고, 이것이 “열공간”이라는 이름의 뜻이다.</figcaption>
</figure></div>

**핵 (kernel, null space)**

납작하게 눌렸다는 것은 정보가 소실되었다는 뜻이다. 소실된 정보를 재는 도구가 핵이다.

$$\ker(A) = \{ \vec{v} : A\vec{v} = \vec{0} \}$$

즉 **원점으로 뭉개져 버리는 벡터들의 집합**이다. 위의 $B$에 대해 $\vec{v} = (2,-1)$을 넣어보면 $B\vec{v} = (1\cdot 2 + 2\cdot(-1),\ 2\cdot 2 + 4\cdot(-1)) = (0,0)$이므로 $\vec{v} \in \ker(B)$다.

핵에 0이 아닌 벡터가 있다는 것은 **서로 다른 두 벡터가 같은 곳으로 간다**는 뜻이고, 따라서 되돌아올 수 없다는 뜻이다. 즉 역행렬이 없다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 360" width="100%" role="img" aria-label="그림 2.4 ker B 는 원점으로 뭉개져 버리는 방향이다. 굵은 주황 직선 위의 벡터는 전부 0 으로 가고, 그 직선에 평행한 점선 한 줄은 통째로 한 점으로 간다. 그림의 p 와 q 는 서로 다른 벡터인데 상이 같다 — 결과만 보고는 어느 쪽에서 왔는지 알 수 없다. 이것이 “정보가 소실되었다 = 되돌릴 수 없다 = 역행렬이 없다”의 정확한 그림이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-kernel-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-kernel-1"><rect x="22.0" y="44.0" width="314.0" height="294.0" rx="6"/></clipPath><clipPath id="clip-kernel-2"><rect x="364.0" y="44.0" width="314.0" height="294.0" rx="6"/></clipPath></defs>
<rect x="24.0" y="46.0" width="310.0" height="290.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-kernel-1)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="42.2" y1="336.0" x2="42.2" y2="46.0"/><line x1="87.8" y1="336.0" x2="87.8" y2="46.0"/><line x1="133.4" y1="336.0" x2="133.4" y2="46.0"/><line x1="224.6" y1="336.0" x2="224.6" y2="46.0"/><line x1="270.2" y1="336.0" x2="270.2" y2="46.0"/><line x1="315.8" y1="336.0" x2="315.8" y2="46.0"/><line x1="24.0" y1="327.8" x2="334.0" y2="327.8"/><line x1="24.0" y1="282.2" x2="334.0" y2="282.2"/><line x1="24.0" y1="236.6" x2="334.0" y2="236.6"/><line x1="24.0" y1="145.4" x2="334.0" y2="145.4"/><line x1="24.0" y1="99.8" x2="334.0" y2="99.8"/><line x1="24.0" y1="54.2" x2="334.0" y2="54.2"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="24.0" y1="191.0" x2="334.0" y2="191.0"/><line x1="179.0" y1="336.0" x2="179.0" y2="46.0"/></g>
<line x1="28.6" y1="207.0" x2="329.4" y2="357.4" stroke="currentColor" stroke-width="1.3" opacity="0.38" stroke-dasharray="5 4"/>
<line x1="28.6" y1="161.4" x2="329.4" y2="311.8" stroke="currentColor" stroke-width="1.3" opacity="0.38" stroke-dasharray="5 4"/>
<line x1="28.6" y1="70.2" x2="329.4" y2="220.6" stroke="currentColor" stroke-width="1.3" opacity="0.38" stroke-dasharray="5 4"/>
<line x1="28.6" y1="24.6" x2="329.4" y2="175.0" stroke="currentColor" stroke-width="1.3" opacity="0.38" stroke-dasharray="5 4"/>
<line x1="28.6" y1="115.8" x2="329.4" y2="266.2" stroke="#d95926" stroke-width="3.0" opacity="1.00" stroke-dasharray="8 5"/>
</g>
<line x1="179.0" y1="191.0" x2="270.2" y2="236.6" stroke="#d95926" stroke-width="2.4" marker-end="url(#ah-kernel-d95926)"/>
<text x="277.0" y="264.9" fill="#d95926" font-size="13" font-weight="600" text-anchor="end" opacity="1.00" dy="0">(2, −1) ∈ ker B</text>
<circle cx="179.0" cy="191.0" r="4.0" fill="currentColor"/>
<text x="99.2" y="86.1" fill="#d95926" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">ker B</text>
<circle cx="224.6" cy="145.4" r="4.2" fill="#199e70"/>
<text x="224.6" y="132.6" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">p</text>
<circle cx="315.8" cy="191.0" r="4.2" fill="#199e70"/>
<text x="315.8" y="178.2" fill="#199e70" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">q</text>
<text x="179.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">정의역 — 점선 한 줄이 한 점으로 간다</text>
<rect x="366.0" y="46.0" width="310.0" height="290.0" fill="none" stroke="currentColor" stroke-width="1" opacity="0.18" rx="6"/>
<g clip-path="url(#clip-kernel-2)">
<g stroke="currentColor" stroke-width="1" opacity="0.16"><line x1="384.2" y1="336.0" x2="384.2" y2="46.0"/><line x1="429.8" y1="336.0" x2="429.8" y2="46.0"/><line x1="475.4" y1="336.0" x2="475.4" y2="46.0"/><line x1="566.6" y1="336.0" x2="566.6" y2="46.0"/><line x1="612.2" y1="336.0" x2="612.2" y2="46.0"/><line x1="657.8" y1="336.0" x2="657.8" y2="46.0"/><line x1="366.0" y1="327.8" x2="676.0" y2="327.8"/><line x1="366.0" y1="282.2" x2="676.0" y2="282.2"/><line x1="366.0" y1="236.6" x2="676.0" y2="236.6"/><line x1="366.0" y1="145.4" x2="676.0" y2="145.4"/><line x1="366.0" y1="99.8" x2="676.0" y2="99.8"/><line x1="366.0" y1="54.2" x2="676.0" y2="54.2"/></g>
<g stroke="currentColor" stroke-width="1.2" opacity="0.45"><line x1="366.0" y1="191.0" x2="676.0" y2="191.0"/><line x1="521.0" y1="336.0" x2="521.0" y2="46.0"/></g>
<line x1="448.1" y1="336.9" x2="593.9" y2="45.1" stroke="#199e70" stroke-width="9.0" opacity="0.26"/>
</g>
<circle cx="521.0" cy="191.0" r="6.0" fill="#d95926"/>
<text x="546.1" y="219.3" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0">ker B 전체 → 0</text>
<circle cx="589.4" cy="54.2" r="4.6" fill="#199e70"/>
<text x="612.2" y="70.2" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0">Bp = Bq</text>
<text x="423.0" y="268.5" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">im(B)</text>
<text x="521.0" y="26.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">치역 — p 와 q 가 같은 점에 겹친다</text>
</svg>
<figcaption>그림 2.4 <b>ker B 는 원점으로 뭉개져 버리는 방향이다.</b> 굵은 주황 직선 위의 벡터는 전부 0 으로 가고, 그 직선에 평행한 점선 한 줄은 통째로 <b>한 점</b>으로 간다. 그림의 p 와 q 는 서로 다른 벡터인데 상이 같다 — 결과만 보고는 어느 쪽에서 왔는지 알 수 없다. 이것이 “정보가 소실되었다 = 되돌릴 수 없다 = 역행렬이 없다”의 정확한 그림이다.</figcaption>
</figure></div>

## 2.4 Rank ★★

$\text{im}(A)$의 차원을 $A$의 **계수 (rank)**라 한다. "이 변환이 출력해낼 수 있는 공간이 몇 차원인가"를 재는 수다.

- 위의 $A = \begin{pmatrix} 2&1\\\\1&2\end{pmatrix}$: 두 열이 선형독립 → $\text{rank}(A) = 2$ → 평면이 평면으로 간다
- 위의 $B = \begin{pmatrix} 1&2\\\\2&4\end{pmatrix}$: 두 열이 종속 → $\text{rank}(B) = 1$ → 평면이 직선으로 눌린다

$n \times n$ 행렬에 대해 $\text{rank} = n$이면 **full rank**라 하고, 이때 변환은 가역(invertible)이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 210" width="100%" role="img" aria-label="그림 2.5 rank-nullity 정리. 입력 공간의 차원은 상으로 살아남은 차원과 핵으로 사라진 차원으로 정확히 나뉜다. 눌린 만큼 정확히 잃는다." style="max-width:640px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="60.0" y="46.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="0.85">A = (2 1 ; 1 2)</text>
<rect x="200.0" y="26.0" width="380.0" height="34.0" rx="4" fill="#3987e5" fill-opacity="0.30" stroke="#3987e5" stroke-width="1.4"/>
<text x="390.0" y="48.0" fill="#3987e5" font-size="13" font-weight="700" text-anchor="middle">rank = 2</text>
<text x="596.0" y="46.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="0.85">+ 0</text>
<text x="60.0" y="126.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="0.85">B = (1 2 ; 2 4)</text>
<rect x="200.0" y="106.0" width="190.0" height="34.0" rx="4" fill="#3987e5" fill-opacity="0.30" stroke="#3987e5" stroke-width="1.4"/>
<text x="295.0" y="128.0" fill="#3987e5" font-size="13" font-weight="700" text-anchor="middle">rank = 1</text>
<rect x="390.0" y="106.0" width="190.0" height="34.0" rx="4" fill="#d95926" fill-opacity="0.30" stroke="#d95926" stroke-width="1.4"/>
<text x="485.0" y="128.0" fill="#d95926" font-size="13" font-weight="700" text-anchor="middle">dim ker = 1</text>
<line x1="200" y1="166" x2="580" y2="166" stroke="currentColor" stroke-width="1.2" opacity="0.5"/>
<text x="390.0" y="190.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.80">정의역의 차원 = 2 — 살아남은 만큼(rank) + 뭉개진 만큼(nullity)</text>
</svg>
<figcaption>그림 2.5 rank-nullity 정리. 입력 공간의 차원은 <b>상으로 살아남은 차원</b>과 <b>핵으로 사라진 차원</b>으로 정확히 나뉜다. 눌린 만큼 정확히 잃는다.</figcaption>
</figure></div>

> **정리**
> 선형변환은 공간을 통째로 다른 데로 옮기는 것이 아니라, **어떤 부분공간(subspace) 안으로 눌러 넣는 것**이다. 얼마나 눌렸는지를 재는 것이 rank이고, 눌리면서 소실된 방향이 kernel이다.

## 연습문제 2

**2-1.** 다음 변환에 해당하는 $2\times2$ 행렬을 각각 구하라. (힌트: $\hat{e}_1, \hat{e}_2$가 어디로 가는지만 보라.)
 (a) $x$축에 대한 반사 (b) 반시계 방향 90도 회전 (c) 모든 벡터를 $x$축으로 정사영

**2-2.** 2-1에서 구한 (a)의 반사 행렬을 $F$, (b)의 회전 행렬을 $R$이라 하자. $FR$과 $RF$를 각각 계산하고 비교하라. 두 결과가 다르다는 것을 기하학적으로 어떻게 설명할 수 있는가?

**2-3.** $B = \begin{pmatrix} 1&2\\\\2&4\end{pmatrix}$의 $\ker(B)$를 구하라. 이 집합은 몇 차원인가?

**2-4.** $\text{rank}(A) + \dim\ker(A) = 2$가 위의 $A$와 $B$ 각각에 대해 성립함을 확인하라. (이 관계를 rank-nullity theorem이라 한다.)

---

← 이전 · [Ch.1 벡터공간](/notes/linear-algebra-notes-ch1/) ｜ [전체 목차](/notes/) ｜ [Ch.3 Determinant](/notes/linear-algebra-notes-ch3/) · 다음 →
{: .notice--primary}
