---
title: "학부생을 위한 전자기학 2 — 0A 벡터 미적분 되짚기"
excerpt: "5~9장이 꺼내 쓰는 벡터 미적분을 한곳에 모았다. 막힐 때 찾아보는 글이다."
subject: "전자기학 2"
kind: reference
order: 1
---

<!-- 원고 documents/08_ED_0A_초안.md 에서 _tools/ugrad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

## 이 문서를 읽는 법

**앞에서부터 읽는 글이 아니다.** 전자기학 2의 5~9장이 실제로 꺼내 쓰는 벡터 미적분만 한곳에 모아 둔 것이다. 본문을 읽다가 막히는 계산이 나오면 그때 해당 절만 펴 보면 된다. 본문에서도 "0A §5 곱 규칙"처럼 가리킨다.

절마다 **어디서 쓰이는지**를 적어 두었다. 지금 당장 필요 없는 절이라면 그 줄만 보고 넘어가도 좋다.

전자기학 1을 떠올리려고 처음부터 읽겠다면, §2 → §3 → §4 → §6 → §8 순서가 가장 짧은 길이다. §5와 §7은 계산이 막혔을 때 돌아오면 된다.

§8과 §9에는 정리와 공식의 **유도를 전부** 적어 두었다. 결과만 필요하면 색 박스만 보고 넘어가도 된다. 유도는 "이 공식을 잊어버렸을 때 다시 만들어 내는 법"이다.

> **이 문서의 참고 자료**
> - 주교재 Griffiths, *Introduction to Electrodynamics* 4판 Ch.1 (p.1~58), 부록 A (p.575)
> - 수학 Boas 3판 Ch.6 벡터 해석 (p.276) / 더 깊게 → Arfken 7판 Ch.3
{: .note-src}

---

## 0A.1 벡터 대수와 분리 벡터 ★★

> **참고 자료** — Griffiths §1.1 (p.1), 분리 벡터는 §1.1.4 (p.8) / Boas Ch.6 §2~3 (p.276)
{: .note-src}

### 내적과 외적

$$\mathbf{A} \cdot \mathbf{B} = AB\cos\theta, \qquad |\mathbf{A} \times \mathbf{B}| = AB\sin\theta$$

내적은 **한 벡터를 다른 벡터 방향으로 사영한 길이**에 그 벡터의 크기를 곱한 것이고, 외적의 크기는 두 벡터가 만드는 **평행사변형의 넓이**다. 외적의 방향은 두 벡터에 모두 수직이고, 오른손 법칙으로 정한다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 1 — 왼쪽: 내적은 사영이다. A 의 끝에서 B 위로 수선을 내리면 B 방향으로 잰 A 의 길이 A cos θ 가 나오고, 여기에 B 를 곱한 것이 A · B 다. 오른쪽: 외적의 크기는 두 벡터가 만드는 평행사변형의 넓이 A · B sin θ 이고, 방향은 A 에서 B 로 오른손 네 손가락을 감았을 때 엄지가 가리키는 쪽이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-dotcross-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-dotcross-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-dotcross-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-dotcross-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<polyline points="43.0,243.1 175.0,243.1" stroke="#3987e5" stroke-width="5.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="175.0,75.9 175.0,232.4" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="4 4"/>
<polyline points="163.4,232.4 163.4,220.8 175.0,220.8" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<polyline points="88.4,232.4 88.4,231.0 88.3,229.7 88.2,228.4 88.1,227.1 87.9,225.8 87.7,224.5 87.4,223.2 87.2,221.9 86.8,220.7 86.5,219.4 86.1,218.1 85.6,216.9 85.2,215.7 84.7,214.4 84.1,213.2 83.6,212.1 83.0,210.9 82.3,209.7 81.6,208.6 80.9,207.5 80.2,206.4 79.4,205.4 78.6,204.3 77.8,203.3 76.9,202.3 76.1,201.3 75.1,200.4 74.2,199.5 73.2,198.6 72.2,197.7" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="99.1" y="212.1" fill="currentColor" font-size="14" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">θ</tspan></text>
<line x1="43.0" y1="232.4" x2="290.5" y2="232.4" stroke="#d95926" stroke-width="2.6" marker-end="url(#ah-dotcross-d95926)"/>
<line x1="43.0" y1="232.4" x2="175.0" y2="75.9" stroke="#3987e5" stroke-width="2.6" marker-end="url(#ah-dotcross-3987e5)"/>
<circle cx="43.0" cy="232.4" r="2.6" fill="currentColor"/>
<text x="294.6" y="222.5" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">B</tspan></text>
<text x="166.8" y="69.3" fill="#3987e5" font-size="16" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-weight="700">A</tspan></text>
<text x="109.0" y="269.4" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">A</tspan><tspan> cos </tspan><tspan font-style="italic">θ</tspan></text>
<text x="249.2" y="33.1" fill="currentColor" font-size="14" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-weight="700">A</tspan><tspan> · </tspan><tspan font-weight="700">B</tspan><tspan> = (</tspan><tspan font-style="italic">A</tspan><tspan> cos </tspan><tspan font-style="italic">θ</tspan><tspan>) </tspan><tspan font-style="italic">B</tspan></text>
<polygon points="397.5,203.7 556.4,255.7 666.6,187.2 507.7,135.1" fill="#199e70" fill-opacity="0.13" stroke="#199e70" stroke-width="1.0"/>
<polyline points="507.7,135.1 437.2,216.7" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="4 4"/>
<polyline points="449.2,220.6 455.5,213.3 443.6,209.3" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="478.4" y="178.9" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">B</tspan><tspan> sin </tspan><tspan font-style="italic">θ</tspan></text>
<polyline points="431.4,213.5 432.0,212.7 432.6,211.9 433.0,211.1 433.5,210.2 433.8,209.4 434.2,208.6 434.4,207.7 434.6,206.8 434.8,206.0 434.9,205.1 435.0,204.2 435.0,203.4 435.0,202.5 434.9,201.6 434.7,200.8 434.5,199.9 434.2,199.1 433.9,198.2 433.6,197.4 433.2,196.5 432.7,195.7 432.2,194.9 431.6,194.1 431.0,193.3 430.4,192.5 429.7,191.8 428.9,191.1 428.1,190.3 427.3,189.6 426.4,189.0" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="427.3,189.6 426.4,189.0" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-dotcross-currentColor)"/>
<text x="446.8" y="200.4" fill="currentColor" font-size="14" font-weight="400" text-anchor="start" opacity="1.00" dy="4"><tspan font-style="italic">θ</tspan></text>
<text x="570.2" y="205.3" fill="#199e70" font-size="13" font-weight="600" text-anchor="middle" opacity="1.00" dy="4"><tspan>넓이 = |</tspan><tspan font-weight="700">A</tspan><tspan> × </tspan><tspan font-weight="700">B</tspan><tspan>|</tspan></text>
<line x1="397.5" y1="203.7" x2="397.5" y2="73.5" stroke="#199e70" stroke-width="2.6" marker-end="url(#ah-dotcross-199e70)"/>
<polyline points="375.0,118.4 375.3,120.3 376.1,122.1 377.2,123.9 378.7,125.6 380.6,127.1 382.8,128.4 385.3,129.5 388.0,130.5 390.9,131.2 393.9,131.6 397.0,131.8 400.0,131.7 403.1,131.3 406.0,130.7 408.8,129.9 411.4,128.8 413.7,127.6 415.6,126.1 417.3,124.5 418.6,122.8 419.5,120.9 419.9,119.0 420.0,117.1 419.6,115.3 418.8,113.4 417.6,111.7 416.0,110.0 414.1,108.5 411.8,107.2 409.3,106.1 406.6,105.2 403.7,104.6 400.7,104.2 397.6,104.0 394.5,104.2 391.5,104.5 388.6,105.2 385.8,106.0 383.3,107.1 381.0,108.4" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="383.3,107.1 381.0,108.4" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-dotcross-199e70)"/>
<text x="406.5" y="73.5" fill="#199e70" font-size="15" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">A</tspan><tspan> × </tspan><tspan font-weight="700">B</tspan></text>
<text x="429.0" y="98.4" fill="#199e70" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0">A → B 로 감는 오른손</text>
<line x1="397.5" y1="203.7" x2="507.7" y2="135.1" stroke="#d95926" stroke-width="2.6" marker-end="url(#ah-dotcross-d95926)"/>
<line x1="397.5" y1="203.7" x2="556.4" y2="255.7" stroke="#3987e5" stroke-width="2.6" marker-end="url(#ah-dotcross-3987e5)"/>
<circle cx="397.5" cy="203.7" r="2.6" fill="currentColor"/>
<text x="563.9" y="264.8" fill="#3987e5" font-size="16" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">A</tspan></text>
<text x="503.9" y="126.1" fill="#d95926" font-size="16" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-weight="700">B</tspan></text>
</svg>
<figcaption><b>그림 1</b> — 왼쪽: 내적은 사영이다. <b>A</b> 의 끝에서 <b>B</b> 위로 수선을 내리면 <b>B</b> 방향으로 잰 <b>A</b> 의 길이 <i>A</i> cos <i>θ</i> 가 나오고, 여기에 <i>B</i> 를 곱한 것이 <b>A</b> · <b>B</b> 다. 오른쪽: 외적의 크기는 두 벡터가 만드는 평행사변형의 넓이 <i>A</i> · <i>B</i> sin <i>θ</i> 이고, 방향은 <b>A</b> 에서 <b>B</b> 로 오른손 네 손가락을 감았을 때 엄지가 가리키는 쪽이다.</figcaption>
</figure></div>

성분으로 쓰면 다음과 같다.

$$\mathbf{A} \cdot \mathbf{B} = A_xB_x + A_yB_y + A_zB_z$$

$$\begin{aligned}
\mathbf{A} \times \mathbf{B} &= \begin{vmatrix} \hat{x} & \hat{y} & \hat{z} \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix} \\
&= (A_yB_z - A_zB_y)\,\hat{x} + (A_zB_x - A_xB_z)\,\hat{y} + (A_xB_y - A_yB_x)\,\hat{z}
\end{aligned}$$

### 스칼라 삼중곱 — 평행육면체의 부피

세 벡터로 만들 수 있는 스칼라가 $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})$ 다. 이것은 **세 벡터가 만드는 평행육면체의 부피**다. 내적과 외적의 기하학적 뜻을 차례로 쓰면 바로 보인다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 400" width="100%" role="img" aria-label="그림 2 — 스칼라 삼중곱은 평행육면체의 부피다. 밑면은 B, C 가 만드는 평행사변형이고 그 넓이가 |B × C| 다. 높이는 A 를 밑면의 법선 B × C 방향으로 사영한 길이 h = A cos α 다. 둘을 곱하면 A · (B × C) 가 된다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-triple-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-triple-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-triple-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker></defs>
<polygon points="124.5,279.9 373.4,324.1 543.0,281.7 294.1,237.5" fill="#d95926" fill-opacity="0.16" stroke="#d95926" stroke-width="1.2"/>
<line x1="294.1" y1="237.5" x2="397.9" y2="51.3" stroke="currentColor" stroke-width="1.2" opacity="0.45" stroke-dasharray="4 4"/>
<line x1="294.1" y1="237.5" x2="543.0" y2="281.7" stroke="currentColor" stroke-width="1.2" opacity="0.45" stroke-dasharray="4 4"/>
<line x1="373.4" y1="324.1" x2="477.1" y2="137.9" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<line x1="543.0" y1="281.7" x2="646.7" y2="95.5" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<line x1="228.3" y1="93.7" x2="477.1" y2="137.9" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<line x1="477.1" y1="137.9" x2="646.7" y2="95.5" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<line x1="646.7" y1="95.5" x2="397.9" y2="51.3" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<line x1="397.9" y1="51.3" x2="228.3" y2="93.7" stroke="currentColor" stroke-width="1.3" opacity="0.60"/>
<polygon points="228.3,93.7 477.1,137.9 646.7,95.5 397.9,51.3" fill="currentColor" fill-opacity="0.04" stroke="none" stroke-width="0.0"/>
<line x1="228.3" y1="93.7" x2="228.3" y2="274.8" stroke="#3987e5" stroke-width="1.6" opacity="1.00" stroke-dasharray="5 4"/>
<polyline points="228.3,258.3 246.1,257.3 246.1,273.9" fill="none" stroke="#3987e5" stroke-width="1.2" opacity="0.8"/>
<line x1="124.5" y1="279.9" x2="124.5" y2="36.6" stroke="#199e70" stroke-width="2.4" marker-end="url(#ah-triple-199e70)"/>
<text x="113.3" y="42.1" fill="#199e70" font-size="15" font-weight="600" text-anchor="end" opacity="1.00" dy="0"><tspan font-weight="700">B</tspan> × <tspan font-weight="700">C</tspan></text>
<polyline points="124.5,215.7 126.2,215.6 127.8,215.6 129.5,215.6 131.2,215.7 132.8,215.7 134.5,215.9 136.2,216.0 137.9,216.2 139.6,216.5 141.3,216.8 142.9,217.1 144.6,217.5 146.2,217.9 147.8,218.3 149.4,218.8 151.0,219.3 152.6,219.8 154.1,220.4 155.6,221.0 157.0,221.6" fill="none" stroke="currentColor" stroke-width="1.3"/>
<text x="146.1" y="198.5" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00" dy="5"><tspan font-style="italic">α</tspan></text>
<line x1="124.5" y1="279.9" x2="373.4" y2="324.1" stroke="#d95926" stroke-width="2.6" marker-end="url(#ah-triple-d95926)"/>
<line x1="124.5" y1="279.9" x2="294.1" y2="237.5" stroke="#d95926" stroke-width="2.6" marker-end="url(#ah-triple-d95926)"/>
<line x1="124.5" y1="279.9" x2="228.3" y2="93.7" stroke="#3987e5" stroke-width="2.8" marker-end="url(#ah-triple-3987e5)"/>
<text x="382.4" y="341.7" fill="#d95926" font-size="17" font-weight="700" text-anchor="middle" opacity="1.00" dy="0">B</text>
<text x="291.9" y="226.4" fill="#d95926" font-size="17" font-weight="700" text-anchor="end" opacity="1.00" dy="0">C</text>
<text x="239.6" y="87.1" fill="#3987e5" font-size="17" font-weight="700" text-anchor="start" opacity="1.00" dy="0">A</text>
<circle cx="124.5" cy="279.9" r="2.6" fill="currentColor"/>
<text x="239.6" y="181.7" fill="#3987e5" font-size="14" font-weight="600" text-anchor="start" opacity="1.00" dy="0">높이 <tspan font-style="italic">h</tspan> = <tspan font-style="italic">A</tspan> cos <tspan font-style="italic">α</tspan></text>
<text x="346.2" y="287.4" fill="#d95926" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">밑넓이 = |<tspan font-weight="700">B</tspan> × <tspan font-weight="700">C</tspan>|</text>
</svg>
<figcaption><b>그림 2</b> — 스칼라 삼중곱은 평행육면체의 부피다. 밑면은 <b>B</b>, <b>C</b> 가 만드는 평행사변형이고 그 넓이가 |<b>B</b> × <b>C</b>| 다. 높이는 <b>A</b> 를 밑면의 법선 <b>B</b> × <b>C</b> 방향으로 사영한 길이 <i>h</i> = <i>A</i> cos <i>α</i> 다. 둘을 곱하면 <b>A</b> · (<b>B</b> × <b>C</b>) 가 된다.</figcaption>
</figure></div>

1. **밑면.** $\mathbf{B}$ 와 $\mathbf{C}$ 가 만드는 평행사변형을 밑면으로 잡는다. 외적의 크기가 평행사변형의 넓이였으므로 밑넓이는 $\lvert\mathbf{B}\times\mathbf{C}\rvert$ 다.
2. **높이.** $\mathbf{B}\times\mathbf{C}$ 는 밑면에 수직이다. $\mathbf{A}$ 와 $\mathbf{B}\times\mathbf{C}$ 사이의 각을 $\alpha$ 라 하면, $\mathbf{A}$ 의 끝이 밑면에서 떨어진 거리는 $\mathbf{A}$ 를 법선 방향으로 사영한 길이 $h = A\cos\alpha$ 다.
3. **부피는 밑넓이 × 높이.**

$$V = \lvert\mathbf{B}\times\mathbf{C}\rvert \, A\cos\alpha = \mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})$$

마지막 등호는 내적의 정의 그대로다. 크기가 $\lvert\mathbf{B}\times\mathbf{C}\rvert$ 인 벡터와 $\mathbf{A}$ 의 내적이고, 둘 사이의 각이 $\alpha$ 이기 때문이다.

**부호가 붙는다.** $\alpha$ 가 $90^\circ$ 를 넘으면, 즉 $\mathbf{A}$ 가 $\mathbf{B}\times\mathbf{C}$ 의 반대쪽에 있으면 $\cos\alpha < 0$ 이라 값이 음수가 된다. 그래서 정확히는 **부호 있는 부피**다. $\mathbf{A}, \mathbf{B}, \mathbf{C}$ 가 $\hat{x}, \hat{y}, \hat{z}$ 처럼 오른손 순서로 놓이면 양수이고, 거울에 비친 배치면 음수다. 부피만 필요하면 절댓값을 취한다.

성분으로는 행렬식이다.

$$\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = \begin{vmatrix} A_x & A_y & A_z \\ B_x & B_y & B_z \\ C_x & C_y & C_z \end{vmatrix}$$

$\mathbf{B}\times\mathbf{C}$ 의 성분식에 $\mathbf{A}$ 를 내적하면, 행렬식 첫 행의 $\hat{x}, \hat{y}, \hat{z}$ 자리에 $A_x, A_y, A_z$ 를 넣은 것과 똑같아진다.

$$\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = A_x(B_yC_z - B_zC_y) + A_y(B_zC_x - B_xC_z) + A_z(B_xC_y - B_yC_x)$$

부피라고 생각하면 성질들이 외울 필요 없이 따라온다.

- **순환시켜도 같다.** $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = \mathbf{B}\cdot(\mathbf{C}\times\mathbf{A}) = \mathbf{C}\cdot(\mathbf{A}\times\mathbf{B})$. 같은 평행육면체의 부피를 다른 면을 밑면으로 잡아 잰 것이다. 행렬식으로는 행을 두 번 맞바꾼 것이라 부호가 그대로다.
- **두 벡터를 맞바꾸면 부호가 바뀐다.** $\mathbf{A}\cdot(\mathbf{C}\times\mathbf{B}) = -\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})$. 오른손 순서가 왼손 순서로 바뀐다. 행렬식의 두 행을 바꾼 것이다.
- **세 벡터가 한 평면에 있으면 0이다.** 평행육면체가 납작하게 눌려 부피가 없다. 특히 $\mathbf{A}\cdot(\mathbf{A}\times\mathbf{B}) = 0$ 인데, 이것은 "$\mathbf{A}\times\mathbf{B}$ 는 $\mathbf{A}$ 에 수직이다"를 다시 말한 것이다.
- **점과 가위표의 자리를 바꿔도 같다.** $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = (\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}$. 순환 성질에서 바로 나온다.

**참고** — "평행육면체의 부피 = 행렬식"은 §9에서 다시 나온다. 곡선좌표에서 미소 부피 $d\tau$ 를 구할 때, 좌표를 조금씩 바꿔서 생기는 세 변이 만드는 평행육면체의 부피를 잰다. 그 행렬식이 바로 **Jacobian** 이다.
{: .notice--info}

### 벡터 삼중곱

**벡터 삼중곱**은 외워 두어야 한다. "BAC-CAB 규칙"이라 부른다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\mathbf{A} \times (\mathbf{B} \times \mathbf{C}) = \mathbf{B}(\mathbf{A} \cdot \mathbf{C}) - \mathbf{C}(\mathbf{A} \cdot \mathbf{B})}$$

**중요** — 외적은 결합법칙이 성립하지 않는다. $\mathbf{A} \times (\mathbf{B} \times \mathbf{C}) \ne (\mathbf{A} \times \mathbf{B}) \times \mathbf{C}$ 다. 괄호 위치를 바꾸면 다른 벡터가 된다.
{: .notice--danger}

*어디서 쓰이나* — Poynting 정리에서 $\nabla \cdot (\mathbf{E} \times \mathbf{B})$ 를 풀 때(8.1.2), 평면 전자기파의 $\mathbf{S} = \frac{1}{\mu_0}(\mathbf{E} \times \mathbf{B})$ 를 계산할 때(9.2.3).

### 분리 벡터

전자기학에서 장(field)을 구하는 식은 거의 모두 같은 질문에 답한다. **어디에** 있는 원천이 **어디에** 만드는 장인가. 위치가 두 개 등장하므로, 이 둘을 분명히 나누는 데서 시작한다.

> **원천점 (source point)** — 장을 만드는 전하나 전류가 있는 점. 위치 벡터를 $\mathbf{r}' = x'\hat{x} + y'\hat{y} + z'\hat{z}$ 로 쓴다.
>
> **장점 (field point)** — 장의 값을 알고 싶은 점. 위치 벡터를 $\mathbf{r} = x\hat{x} + y\hat{y} + z\hat{z}$ 로 쓴다.
>
> **분리 벡터 (separation vector)** — 원천점에서 장점으로 가는 벡터.
>
> $$𝓻 \equiv \mathbf{r} - \mathbf{r}'$$
{: .note-stmt}

"장점"은 장(場)을 재는 점이라는 뜻이다. 관측점이라고 부르는 책도 있다.

성분과 크기, 단위벡터는 다음과 같다.

$$𝓻 = (x - x')\,\hat{x} + (y - y')\,\hat{y} + (z - z')\,\hat{z}$$

$$𝓇 = \lvert 𝓻 \rvert = \sqrt{(x-x')^2 + (y-y')^2 + (z-z')^2}, \qquad \hat{𝓻} = \frac{𝓻}{𝓇} = \frac{\mathbf{r}-\mathbf{r}'}{\lvert\mathbf{r}-\mathbf{r}'\rvert}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" width="100%" role="img" aria-label="그림 3 — 원점에서 원천점과 장점으로 가는 위치 벡터가 r′ 과 r 이고, 원천점에서 장점으로 가는 것이 분리 벡터 𝓻 다. 전하가 퍼져 있으면 원천점이 분포 전체를 훑으며 움직이고(흐린 화살표들), 그동안 장점은 고정되어 있다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-sep-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-sep-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-sep-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker></defs>
<polygon points="411.2,140.0 412.7,135.2 413.6,130.3 413.8,125.4 413.3,120.5 412.0,115.6 410.0,110.9 407.3,106.3 403.9,101.8 399.8,97.7 395.0,93.8 389.7,90.3 383.8,87.1 377.6,84.3 370.9,81.8 364.0,79.8 356.9,78.2 349.8,77.0 342.6,76.1 335.4,75.5 328.4,75.2 321.6,75.2 315.0,75.3 308.6,75.6 302.5,75.9 296.7,76.3 291.0,76.7 285.6,77.1 280.3,77.4 275.1,77.5 270.0,77.6 264.9,77.5 259.7,77.4 254.4,77.1 249.0,76.7 243.3,76.3 237.5,75.9 231.4,75.6 225.0,75.3 218.4,75.2 211.6,75.2 204.6,75.5 197.4,76.1 190.2,77.0 183.1,78.2 176.0,79.8 169.1,81.8 162.4,84.3 156.2,87.1 150.3,90.3 145.0,93.8 140.2,97.7 136.1,101.8 132.7,106.3 130.0,110.9 128.0,115.6 126.7,120.5 126.2,125.4 126.4,130.3 127.3,135.2 128.8,140.0 130.8,144.7 133.3,149.2 136.3,153.6 139.7,157.7 143.3,161.7 147.3,165.5 151.4,169.1 155.6,172.6 160.0,175.9 164.5,179.0 168.9,182.0 173.5,184.9 178.0,187.7 182.6,190.4 187.2,193.0 191.9,195.5 196.7,198.0 201.5,200.3 206.5,202.6 211.6,204.8 216.8,206.8 222.2,208.8 227.7,210.5 233.4,212.1 239.2,213.5 245.2,214.7 251.3,215.6 257.5,216.3 263.7,216.7 270.0,216.8 276.3,216.7 282.5,216.3 288.7,215.6 294.8,214.7 300.8,213.5 306.6,212.1 312.3,210.5 317.8,208.8 323.2,206.8 328.4,204.8 333.5,202.6 338.5,200.3 343.3,198.0 348.1,195.5 352.8,193.0 357.4,190.4 362.0,187.7 366.5,184.9 371.1,182.0 375.5,179.0 380.0,175.9 384.4,172.6 388.6,169.1 392.7,165.5 396.7,161.7 400.3,157.7 403.7,153.6 406.7,149.2 409.2,144.7 411.2,140.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="currentColor" fill-opacity="0.10"/>
<text x="125.0" y="48.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.80" dy="0"><tspan>전하 분포 </tspan><tspan font-style="italic">ρ</tspan><tspan>(</tspan><tspan font-weight="700">r</tspan><tspan>′)</tspan></text>
<polyline points="205.0,105.0 595.0,135.0" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none" marker-end="url(#ah-sep-199e70)"/>
<circle cx="205.0" cy="105.0" r="3.0" fill="#d95926"/>
<polyline points="355.0,90.0 595.0,135.0" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none" marker-end="url(#ah-sep-199e70)"/>
<circle cx="355.0" cy="90.0" r="3.0" fill="#d95926"/>
<polyline points="245.0,185.0 595.0,135.0" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none" marker-end="url(#ah-sep-199e70)"/>
<circle cx="245.0" cy="185.0" r="3.0" fill="#d95926"/>
<polygon points="294.0,171.0 316.0,171.0 316.0,149.0 294.0,149.0" stroke="#d95926" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.35"/>
<text x="300.0" y="198.0" fill="#d95926" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">dτ</tspan><tspan>′</tspan></text>
<polyline points="70.0,290.0 305.0,160.0" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sep-d95926)"/>
<polyline points="70.0,290.0 595.0,135.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sep-3987e5)"/>
<polyline points="305.0,160.0 595.0,135.0" stroke="#199e70" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sep-199e70)"/>
<circle cx="305.0" cy="160.0" r="4.0" fill="#d95926"/>
<circle cx="595.0" cy="135.0" r="4.5" fill="#3987e5"/>
<circle cx="70.0" cy="290.0" r="3.0" fill="currentColor"/>
<text x="58.0" y="298.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="end" opacity="0.75" dy="0">원점</text>
<text x="172.0" y="212.0" fill="#d95926" font-size="17" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-weight="700">r</tspan><tspan>′</tspan></text>
<text x="360.0" y="235.0" fill="#3987e5" font-size="17" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-weight="700">r</tspan></text>
<text x="460.0" y="128.0" fill="#199e70" font-size="22" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-family="GriffithsR, serif" font-weight="400" font-style="normal">𝓻</tspan></text>
<text x="321.0" y="148.0" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0">원천점</text>
<text x="595.0" y="110.0" fill="#3987e5" font-size="13" font-weight="700" text-anchor="middle" opacity="1.00" dy="0">장점</text>
<text x="595.0" y="173.0" fill="#3987e5" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0">(고정)</text>
<text x="600.0" y="40.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-family="GriffithsR, serif" font-weight="400" font-style="normal">𝓻</tspan> = <tspan font-weight="700">r</tspan><tspan> − </tspan><tspan font-weight="700">r</tspan><tspan>′</tspan></text>
</svg>
<figcaption><b>그림 3</b> — 원점에서 원천점과 장점으로 가는 위치 벡터가 <b>r</b>′ 과 <b>r</b> 이고, 원천점에서 장점으로 가는 것이 분리 벡터 <span style="font-family:GriffithsR,serif">𝓻</span> 다. 전하가 퍼져 있으면 원천점이 분포 전체를 훑으며 움직이고(흐린 화살표들), 그동안 장점은 고정되어 있다.</figcaption>
</figure></div>

**방향은 항상 원천 → 장점이다.** 그래서 양전하가 만드는 전기장은 $\hat{𝓻}$ 방향, 곧 원천에서 멀어지는 쪽을 향한다. 점전하 $q$ 의 Coulomb 법칙이 그대로 이 모양이다.

$$\mathbf{E}(\mathbf{r}) = \frac{1}{4\pi\epsilon_0}\frac{q}{𝓇^2}\,\hat{𝓻}$$

**두 위치는 역할이 다르다.** 장점 $\mathbf{r}$ 은 "어디서 보느냐"이고, 원천점 $\mathbf{r}'$ 은 "무엇이 장을 만드느냐"다. 전하가 퍼져 있으면 원천점이 하나가 아니므로 $\mathbf{r}'$ 에 대해 적분한다. 그동안 장점 $\mathbf{r}$ 은 고정되어 있다.

$$\mathbf{E}(\mathbf{r}) = \frac{1}{4\pi\epsilon_0}\int \frac{\rho(\mathbf{r}')}{𝓇^2}\,\hat{𝓻}\,d\tau'$$

적분이 끝나면 $\mathbf{r}'$ 은 사라지고 $\mathbf{r}$ 만 남는다. **장은 장점의 함수다.**

그래서 규칙이 생긴다. **프라임이 붙은 것은 원천, 안 붙은 것은 장점**이다. $\nabla$ 는 따로 말하지 않으면 장점 좌표에 대한 미분 $(\partial/\partial x, \partial/\partial y, \partial/\partial z)$ 이고, 원천 좌표로 미분할 때는 $\nabla'$ 로 쓴다. 이 구분을 놓치면 Biot–Savart 법칙의 계산이 전부 틀어진다.

### 분리 벡터의 기호

이 노트는 Griffiths의 기호를 그대로 쓴다. 손으로 흘려 쓴 듯한 r, **script r** 이다.

| 기호 | 뜻 | 읽는 법 |
|---|---|---|
| $\mathbf{r}$ | 원점 → 장점의 위치 벡터 | 굵은 r |
| $r$ | 원점에서 장점까지의 거리 $\lvert\mathbf{r}\rvert$ | r |
| $𝓻$ | 원천점 → 장점의 분리 벡터 $\mathbf{r} - \mathbf{r}'$ | 굵은 script r |
| $𝓇$ | 원천점과 장점 사이의 거리 $\lvert\mathbf{r} - \mathbf{r}'\rvert$ | script r |
| $\hat{𝓻}$ | 원천점에서 장점을 향하는 단위벡터 | script r hat |

**왜 따로 기호를 두는가.** $\mathbf{r} - \mathbf{r}'$ 를 매번 풀어 쓰면 식이 금방 길어진다. 분모에 $\lvert\mathbf{r} - \mathbf{r}'\rvert^3$ 같은 것이 쌓이면 식의 구조가 보이지 않는다. 한 글자로 줄이면 $\hat{𝓻}/𝓇^2$ 만 보고도 "역제곱 법칙"이 눈에 들어온다.

**왜 하필 r을 닮았는가.** 원천점이 원점에 있으면($\mathbf{r}' = 0$) $𝓻$ 는 정확히 $\mathbf{r}$ 이 된다. 즉 $𝓻$ 는 **"원점 대신 원천점에서 잰 위치 벡터"**다. 기호가 그 뜻을 그대로 담고 있다. 굵기도 같은 규칙을 따른다. 굵은 $𝓻$ 는 벡터, 가는 $𝓇$ 은 그 크기다.

**다른 책에서는.** 이 기호는 Griffiths 특유의 것이다. Jackson은 위치를 $\mathbf{x}$ 로 쓰고 $\mathbf{x} - \mathbf{x}'$ 를 그대로 둔다. $\mathbf{R}$ 로 쓰는 책도 있다. 기호가 달라도 뜻은 같다.

**참고** — 손으로 쓸 때는 필기체 r 처럼 쓰면 된다. 벡터임을 나타낼 때는 위에 화살표를 얹는다. 시험 답안에서 $r$ 과 섞이지 않게만 하면 된다.
{: .notice--info}

### 분리 벡터의 미분

뒤에서 계속 쓰는 결과 두 개가 있다. 유도는 §2의 예제 $\nabla r = \hat{r}$ 와 같은 계산이다. **원천 좌표 $x', y', z'$ 는 상수로 취급한다.** $\nabla$ 는 장점 좌표로만 미분하기 때문이다.

**먼저 $\nabla 𝓇$.** $𝓇$ 을 $x$ 로 편미분한다. 안쪽 함수 $(x-x')^2$ 의 미분이 $2(x-x')$ 이다.

$$\begin{aligned}
\frac{\partial 𝓇}{\partial x} &= \frac{\partial}{\partial x}\Big[(x-x')^2 + (y-y')^2 + (z-z')^2\Big]^{1/2} \\
&= \frac{1}{2}\Big[\cdots\Big]^{-1/2}\cdot 2(x-x') = \frac{x - x'}{𝓇}
\end{aligned}$$

$y, z$ 도 같은 꼴이므로

$$\nabla 𝓇 = \frac{(x-x')\,\hat{x} + (y-y')\,\hat{y} + (z-z')\,\hat{z}}{𝓇} = \frac{𝓻}{𝓇} = \hat{𝓻}$$

원천점에서 멀어지는 방향으로 갈 때 거리가 가장 빨리 늘어나고, 그 증가율은 1이다. 당연한 결과다.

**(1) $\nabla(1/𝓇)$.** $𝓇$ 의 함수 $f(𝓇)$ 를 미분할 때는 연쇄법칙을 쓴다. $\partial f/\partial x = f'(𝓇)\,\partial 𝓇/\partial x$ 이고, $y, z$ 도 같으므로 $\nabla f(𝓇) = f'(𝓇)\,\nabla 𝓇$ 다. $f = 1/𝓇$ 이면 $f' = -1/𝓇^2$ 이다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\left(\frac{1}{𝓇}\right) = -\frac{1}{𝓇^2}\,\nabla 𝓇 = -\frac{\hat{𝓻}}{𝓇^2}}$$

성분으로 직접 해도 같다. $\partial(1/𝓇)/\partial x = -\frac{1}{𝓇^2}\cdot\frac{x-x'}{𝓇} = -\frac{x-x'}{𝓇^3}$ 이므로 세 성분을 모으면 $-𝓻/𝓇^3 = -\hat{𝓻}/𝓇^2$ 다.

뜻도 맞다. $1/𝓇$ 은 원천에서 멀어질수록 작아지므로, 가장 빨리 커지는 방향은 원천을 향하는 쪽 $-\hat{𝓻}$ 이다.

**(2) $\nabla\times(\hat{𝓻}/𝓇^2) = 0$.** 두 가지 방법이 있다.

*방법 1 — gradient의 curl.* (1)에 의해 $\hat{𝓻}/𝓇^2 = -\nabla(1/𝓇)$ 다. 그런데 어떤 스칼라든 gradient의 curl은 항상 0이다(§6). 따라서

$$\nabla\times\left(\frac{\hat{𝓻}}{𝓇^2}\right) = -\nabla\times\nabla\left(\frac{1}{𝓇}\right) = 0$$

*방법 2 — 성분으로 직접.* $\hat{𝓻}/𝓇^2 = 𝓻/𝓇^3$ 이다. 먼저 필요한 미분 하나를 준비한다.

$$\frac{\partial}{\partial x}\left(𝓇^{-3}\right) = -3𝓇^{-4}\,\frac{\partial 𝓇}{\partial x} = -\frac{3(x-x')}{𝓇^5}$$

curl의 $z$ 성분은 $\partial v_y/\partial x - \partial v_x/\partial y$ 다. $v_y = (y-y')/𝓇^3$ 에서 $(y-y')$ 는 $x$ 와 무관하고, $v_x = (x-x')/𝓇^3$ 에서 $(x-x')$ 는 $y$ 와 무관하다.

$$\begin{aligned}
\left[\nabla\times\frac{𝓻}{𝓇^3}\right]_z &= (y-y')\,\frac{\partial}{\partial x}\left(𝓇^{-3}\right) - (x-x')\,\frac{\partial}{\partial y}\left(𝓇^{-3}\right) \\
&= -\frac{3(y-y')(x-x')}{𝓇^5} + \frac{3(x-x')(y-y')}{𝓇^5} = 0
\end{aligned}$$

$x, y$ 성분도 문자만 돌려 쓰면 똑같이 0이다. 단, 이 계산은 $𝓇 \ne 0$ 인 곳, 즉 원천점이 아닌 곳에서만 성립한다.

**참고** — 원천 좌표로 미분하면 부호만 바뀐다. $𝓻 = \mathbf{r} - \mathbf{r}'$ 에서 $x'$ 는 $-$ 부호로 들어가므로 $\partial 𝓇/\partial x' = -(x-x')/𝓇$ 이고, 따라서 $\nabla'(1/𝓇) = +\hat{𝓻}/𝓇^2$ 다. 5.3.2절에서 Biot–Savart 법칙으로부터 $\nabla\times\mathbf{B}$ 를 구할 때 $\nabla$ 를 $-\nabla'$ 로 바꿔 끼우는 데 쓴다.
{: .notice--info}

세 번째인 $\nabla \cdot (\hat{𝓻}/𝓇^2)$ 는 델타 함수가 필요하다. §10에서 다룬다.

*어디서 쓰이나* — Biot–Savart 법칙(5.2), $\nabla \cdot \mathbf{B} = 0$ 의 증명(5.3.2), 벡터 퍼텐셜의 다중극 전개(5.4.3).

---

## 0A.2 gradient — 가장 가파른 방향 ★★★

> **참고 자료** — Griffiths §1.2.2 (p.13) / Boas Ch.6 §6 (p.290)
{: .note-src}

스칼라 함수 $T(x,y,z)$ 에 대해

$$\nabla T = \frac{\partial T}{\partial x}\hat{x} + \frac{\partial T}{\partial y}\hat{y} + \frac{\partial T}{\partial z}\hat{z}$$

로 정의한다. 이게 무슨 뜻인지는 전미분을 보면 드러난다. 점을 $d\mathbf{l} = dx\,\hat{x} + dy\,\hat{y} + dz\,\hat{z}$ 만큼 옮겼을 때 $T$ 가 변하는 양은

$$\begin{aligned}
dT &= \frac{\partial T}{\partial x}dx + \frac{\partial T}{\partial y}dy + \frac{\partial T}{\partial z}dz \\
&= \left(\frac{\partial T}{\partial x}\hat{x} + \frac{\partial T}{\partial y}\hat{y} + \frac{\partial T}{\partial z}\hat{z}\right)\cdot\left(dx\,\hat{x} + dy\,\hat{y} + dz\,\hat{z}\right) \\
&= (\nabla T) \cdot d\mathbf{l}
\end{aligned}$$

둘째 줄은 첫 줄을 두 벡터의 내적으로 다시 쓴 것뿐이다. $\hat{x}\cdot\hat{x} = 1$, $\hat{x}\cdot\hat{y} = 0$ 이므로 괄호 둘을 내적하면 같은 방향 성분끼리만 곱해져 첫 줄로 돌아간다. 이렇게 쓰고 보면 앞 괄호는 $T$ 에만 달린 벡터이고, 뒤 괄호는 움직인 변위 $d\mathbf{l}$ 이다. 앞 괄호에 붙인 이름이 $\nabla T$ 다.

$\lvert d\mathbf{l}\rvert$ 을 고정하고 방향만 바꿔 가며 $dT$ 를 보자. $dT = \lvert\nabla T\rvert\,\lvert d\mathbf{l}\rvert\cos\theta$ 가 최대가 되는 것은 $d\mathbf{l}$ 이 $\nabla T$ 와 **같은 방향일 때**($\theta = 0$)다.

> $\nabla T$ 는 $T$ 가 **가장 빠르게 증가하는 방향**을 가리킨다. 그 크기 $\lvert\nabla T\rvert$ 는 그 방향으로 갔을 때의 증가율이다.

따라오는 성질이 하나 있다. 등위면($T$ 가 일정한 면) 위에서 움직이면 $dT = 0$ 이므로 $(\nabla T) \cdot d\mathbf{l} = 0$ 이다. 즉 **$\nabla T$ 는 등위면에 수직이다.**

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" width="100%" role="img" aria-label="그림 4 — 언덕 T(x, y) 의 등고선과 여러 점에서의 ∇T. 화살표는 모두 봉우리 쪽(T 가 커지는 쪽)을 향하고 등고선에 수직이다. 등고선 간격이 좁은 곳일수록 같은 거리에서 T 가 많이 변하므로 화살표가 길다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-grad-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker></defs>
<polygon points="413.1,170.0 412.9,168.0 412.6,166.1 411.9,164.1 411.1,162.2 410.0,160.3 408.6,158.4 407.1,156.6 405.3,154.8 403.2,153.1 401.0,151.5 398.6,149.9 396.0,148.5 393.2,147.1 390.2,145.7 387.1,144.5 383.8,143.4 380.4,142.4 376.9,141.5 373.2,140.7 369.5,140.1 365.7,139.5 361.8,139.1 357.9,138.8 354.0,138.6 350.0,138.5 346.0,138.6 342.1,138.8 338.2,139.1 334.3,139.5 330.5,140.1 326.8,140.7 323.1,141.5 319.6,142.4 316.2,143.4 312.9,144.5 309.8,145.7 306.8,147.1 304.0,148.5 301.4,149.9 299.0,151.5 296.8,153.1 294.7,154.8 292.9,156.6 291.4,158.4 290.0,160.3 288.9,162.2 288.1,164.1 287.4,166.1 287.1,168.0 286.9,170.0 287.1,172.0 287.4,173.9 288.1,175.9 288.9,177.8 290.0,179.7 291.4,181.6 292.9,183.4 294.7,185.2 296.8,186.9 299.0,188.5 301.4,190.1 304.0,191.5 306.8,192.9 309.8,194.3 312.9,195.5 316.2,196.6 319.6,197.6 323.1,198.5 326.8,199.3 330.5,199.9 334.3,200.5 338.2,200.9 342.1,201.2 346.0,201.4 350.0,201.5 354.0,201.4 357.9,201.2 361.8,200.9 365.7,200.5 369.5,199.9 373.2,199.3 376.9,198.5 380.4,197.6 383.8,196.6 387.1,195.5 390.2,194.3 393.2,192.9 396.0,191.5 398.6,190.1 401.0,188.5 403.2,186.9 405.3,185.2 407.1,183.4 408.6,181.6 410.0,179.7 411.1,177.8 411.9,175.9 412.6,173.9 412.9,172.0 413.1,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polygon points="454.2,170.0 454.0,166.7 453.4,163.5 452.4,160.3 450.9,157.1 449.1,153.9 446.9,150.9 444.3,147.9 441.3,144.9 438.0,142.1 434.3,139.4 430.3,136.8 426.0,134.4 421.3,132.1 416.4,129.9 411.3,127.9 405.8,126.1 400.2,124.4 394.4,122.9 388.4,121.6 382.2,120.5 375.9,119.6 369.5,118.9 363.1,118.4 356.5,118.1 350.0,118.0 343.5,118.1 336.9,118.4 330.5,118.9 324.1,119.6 317.8,120.5 311.6,121.6 305.6,122.9 299.8,124.4 294.2,126.1 288.7,127.9 283.6,129.9 278.7,132.1 274.0,134.4 269.7,136.8 265.7,139.4 262.0,142.1 258.7,144.9 255.7,147.9 253.1,150.9 250.9,153.9 249.1,157.1 247.6,160.3 246.6,163.5 246.0,166.7 245.8,170.0 246.0,173.3 246.6,176.5 247.6,179.7 249.1,182.9 250.9,186.1 253.1,189.1 255.7,192.1 258.7,195.1 262.0,197.9 265.7,200.6 269.7,203.2 274.0,205.6 278.7,207.9 283.6,210.1 288.7,212.1 294.2,213.9 299.8,215.6 305.6,217.1 311.6,218.4 317.8,219.5 324.1,220.4 330.5,221.1 336.9,221.6 343.5,221.9 350.0,222.0 356.5,221.9 363.1,221.6 369.5,221.1 375.9,220.4 382.2,219.5 388.4,218.4 394.4,217.1 400.2,215.6 405.8,213.9 411.3,212.1 416.4,210.1 421.3,207.9 426.0,205.6 430.3,203.2 434.3,200.6 438.0,197.9 441.3,195.1 444.3,192.1 446.9,189.1 449.1,186.1 450.9,182.9 452.4,179.7 453.4,176.5 454.0,173.3 454.2,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polygon points="488.9,170.0 488.6,165.6 487.8,161.3 486.4,157.0 484.5,152.8 482.1,148.6 479.1,144.5 475.6,140.5 471.7,136.6 467.2,132.9 462.3,129.3 457.0,125.8 451.2,122.6 445.1,119.5 438.5,116.6 431.6,113.9 424.4,111.5 416.9,109.3 409.1,107.3 401.1,105.6 392.9,104.1 384.5,102.9 376.0,101.9 367.4,101.2 358.7,100.8 350.0,100.7 341.3,100.8 332.6,101.2 324.0,101.9 315.5,102.9 307.1,104.1 298.9,105.6 290.9,107.3 283.1,109.3 275.6,111.5 268.4,113.9 261.5,116.6 254.9,119.5 248.8,122.6 243.0,125.8 237.7,129.3 232.8,132.9 228.3,136.6 224.4,140.5 220.9,144.5 217.9,148.6 215.5,152.8 213.6,157.0 212.2,161.3 211.4,165.6 211.1,170.0 211.4,174.4 212.2,178.7 213.6,183.0 215.5,187.2 217.9,191.4 220.9,195.5 224.4,199.5 228.3,203.4 232.8,207.1 237.7,210.7 243.0,214.2 248.8,217.4 254.9,220.5 261.5,223.4 268.4,226.1 275.6,228.5 283.1,230.7 290.9,232.7 298.9,234.4 307.1,235.9 315.5,237.1 324.0,238.1 332.6,238.8 341.3,239.2 350.0,239.3 358.7,239.2 367.4,238.8 376.0,238.1 384.5,237.1 392.9,235.9 401.1,234.4 409.1,232.7 416.9,230.7 424.4,228.5 431.6,226.1 438.5,223.4 445.1,220.5 451.2,217.4 457.0,214.2 462.3,210.7 467.2,207.1 471.7,203.4 475.6,199.5 479.1,195.5 482.1,191.4 484.5,187.2 486.4,183.0 487.8,178.7 488.6,174.4 488.9,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polygon points="523.6,170.0 523.3,164.6 522.2,159.1 520.5,153.8 518.2,148.5 515.1,143.2 511.4,138.1 507.1,133.1 502.1,128.3 496.6,123.6 490.5,119.1 483.8,114.8 476.6,110.7 468.8,106.8 460.7,103.2 452.0,99.9 443.0,96.8 433.6,94.1 423.9,91.6 413.9,89.4 403.6,87.6 393.2,86.1 382.5,84.9 371.8,84.0 360.9,83.5 350.0,83.3 339.1,83.5 328.2,84.0 317.5,84.9 306.8,86.1 296.4,87.6 286.1,89.4 276.1,91.6 266.4,94.1 257.0,96.8 248.0,99.9 239.3,103.2 231.2,106.8 223.4,110.7 216.2,114.8 209.5,119.1 203.4,123.6 197.9,128.3 192.9,133.1 188.6,138.1 184.9,143.2 181.8,148.5 179.5,153.8 177.8,159.1 176.7,164.6 176.4,170.0 176.7,175.4 177.8,180.9 179.5,186.2 181.8,191.5 184.9,196.8 188.6,201.9 192.9,206.9 197.9,211.7 203.4,216.4 209.5,220.9 216.2,225.2 223.4,229.3 231.2,233.2 239.3,236.8 248.0,240.1 257.0,243.2 266.4,245.9 276.1,248.4 286.1,250.6 296.4,252.4 306.8,253.9 317.5,255.1 328.2,256.0 339.1,256.5 350.0,256.7 360.9,256.5 371.8,256.0 382.5,255.1 393.2,253.9 403.6,252.4 413.9,250.6 423.9,248.4 433.6,245.9 443.0,243.2 452.0,240.1 460.7,236.8 468.8,233.2 476.6,229.3 483.8,225.2 490.5,220.9 496.6,216.4 502.1,211.7 507.1,206.9 511.4,201.9 515.1,196.8 518.2,191.5 520.5,186.2 522.2,180.9 523.3,175.4 523.6,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polygon points="563.2,170.0 562.8,163.3 561.5,156.7 559.4,150.1 556.5,143.5 552.7,137.1 548.2,130.8 542.9,124.7 536.8,118.7 530.0,113.0 522.5,107.5 514.3,102.2 505.4,97.2 495.9,92.4 485.9,88.0 475.3,83.9 464.2,80.2 452.7,76.8 440.8,73.7 428.5,71.1 415.9,68.8 403.0,66.9 389.9,65.5 376.7,64.4 363.4,63.8 350.0,63.6 336.6,63.8 323.3,64.4 310.1,65.5 297.0,66.9 284.1,68.8 271.5,71.1 259.2,73.7 247.3,76.8 235.8,80.2 224.7,83.9 214.1,88.0 204.1,92.4 194.6,97.2 185.7,102.2 177.5,107.5 170.0,113.0 163.2,118.7 157.1,124.7 151.8,130.8 147.3,137.1 143.5,143.5 140.6,150.1 138.5,156.7 137.2,163.3 136.8,170.0 137.2,176.7 138.5,183.3 140.6,189.9 143.5,196.5 147.3,202.9 151.8,209.2 157.1,215.3 163.2,221.3 170.0,227.0 177.5,232.5 185.7,237.8 194.6,242.8 204.1,247.6 214.1,252.0 224.7,256.1 235.8,259.8 247.3,263.2 259.2,266.3 271.5,268.9 284.1,271.2 297.0,273.1 310.1,274.5 323.3,275.6 336.6,276.2 350.0,276.4 363.4,276.2 376.7,275.6 389.9,274.5 403.0,273.1 415.9,271.2 428.5,268.9 440.8,266.3 452.7,263.2 464.2,259.8 475.3,256.1 485.9,252.0 495.9,247.6 505.4,242.8 514.3,237.8 522.5,232.5 530.0,227.0 536.8,221.3 542.9,215.3 548.2,209.2 552.7,202.9 556.5,196.5 559.4,189.9 561.5,183.3 562.8,176.7 563.2,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polygon points="617.6,170.0 617.1,161.6 615.5,153.3 612.9,145.0 609.2,136.8 604.5,128.7 598.8,120.8 592.1,113.1 584.5,105.7 575.9,98.4 566.5,91.5 556.2,84.9 545.1,78.6 533.2,72.6 520.6,67.1 507.3,61.9 493.4,57.2 478.9,53.0 463.9,49.1 448.5,45.8 432.7,43.0 416.5,40.6 400.1,38.8 383.5,37.5 366.8,36.7 350.0,36.4 333.2,36.7 316.5,37.5 299.9,38.8 283.5,40.6 267.3,43.0 251.5,45.8 236.1,49.1 221.1,53.0 206.6,57.2 192.7,61.9 179.4,67.1 166.8,72.6 154.9,78.6 143.8,84.9 133.5,91.5 124.1,98.4 115.5,105.7 107.9,113.1 101.2,120.8 95.5,128.7 90.8,136.8 87.1,145.0 84.5,153.3 82.9,161.6 82.4,170.0 82.9,178.4 84.5,186.7 87.1,195.0 90.8,203.2 95.5,211.3 101.2,219.2 107.9,226.9 115.5,234.3 124.1,241.6 133.5,248.5 143.8,255.1 154.9,261.4 166.8,267.4 179.4,272.9 192.7,278.1 206.6,282.8 221.1,287.0 236.1,290.9 251.5,294.2 267.3,297.0 283.5,299.4 299.9,301.2 316.5,302.5 333.2,303.3 350.0,303.6 366.8,303.3 383.5,302.5 400.1,301.2 416.5,299.4 432.7,297.0 448.5,294.2 463.9,290.9 478.9,287.0 493.4,282.8 507.3,278.1 520.6,272.9 533.2,267.4 545.1,261.4 556.2,255.1 566.5,248.5 575.9,241.6 584.5,234.3 592.1,226.9 598.8,219.2 604.5,211.3 609.2,203.2 612.9,195.0 615.5,186.7 617.1,178.4 617.6,170.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<circle cx="350.0" cy="170.0" r="3.0" fill="currentColor"/>
<text x="350.0" y="189.4" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.75" dy="0">봉우리</text>
<polyline points="617.6,170.0 605.6,170.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="581.7,103.2 571.3,115.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="483.8,54.3 477.8,75.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="350.0,36.4 350.0,60.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="216.2,54.3 222.2,75.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="118.3,103.2 128.7,115.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="82.4,170.0 94.4,170.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="118.3,236.8 128.7,224.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="216.2,285.7 222.2,264.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="350.0,303.6 350.0,279.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="483.8,285.7 477.8,264.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="581.7,236.8 571.3,224.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="484.1,152.1 460.0,165.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="448.2,121.0 430.5,156.3" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="385.9,103.1 379.5,151.3" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="314.1,103.1 320.5,151.3" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="251.8,121.0 269.5,156.3" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="215.9,152.1 240.0,165.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="215.9,187.9 240.0,175.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="251.8,219.0 269.5,183.7" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="314.1,236.9 320.5,188.7" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="385.9,236.9 379.5,188.7" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="448.2,219.0 430.5,183.7" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="484.1,187.9 460.0,175.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-grad-3987e5)"/>
<polyline points="472.6,51.1 469.4,62.3 480.6,65.5" stroke="#3987e5" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="680.3" y="32.3" fill="currentColor" font-size="12" font-weight="400" text-anchor="end" opacity="0.85" dy="0">위아래: 등고선이 촘촘하다 → 화살표가 길다</text>
<text x="680.3" y="317.4" fill="currentColor" font-size="12" font-weight="400" text-anchor="end" opacity="0.85" dy="0">좌우: 등고선이 듬성하다 → 화살표가 짧다</text>
<text x="19.7" y="32.3" fill="#3987e5" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>화살표 = ∇</tspan><tspan font-style="italic">T</tspan></text>
</svg>
<figcaption><b>그림 4</b> — 언덕 <i>T</i>(<i>x</i>, <i>y</i>) 의 등고선과 여러 점에서의 ∇<i>T</i>. 화살표는 모두 봉우리 쪽(<i>T</i> 가 커지는 쪽)을 향하고 등고선에 수직이다. 등고선 간격이 좁은 곳일수록 같은 거리에서 <i>T</i> 가 많이 변하므로 화살표가 길다.</figcaption>
</figure></div>

**중요** — $\nabla T$ 가 0인 점은 평평한 곳이다. 극대·극소·안장점이 모두 여기 해당한다. "$\nabla T = 0$ 이면 극값"이 아니다.
{: .notice--danger}

### 예제 — $\nabla r = \hat{r}$

$r = \sqrt{x^2+y^2+z^2}$ 의 gradient를 구해 보자. 뒤에서 계속 쓰게 될 결과다.

$$\frac{\partial r}{\partial x} = \frac{\partial}{\partial x}\sqrt{x^2+y^2+z^2} = \frac{1}{2}\frac{2x}{\sqrt{x^2+y^2+z^2}} = \frac{x}{r}$$

$y, z$ 도 같은 꼴이므로

$$\nabla r = \frac{x\hat{x} + y\hat{y} + z\hat{z}}{r} = \frac{\mathbf{r}}{r} = \hat{r}$$

말이 되는 결과다. 원점으로부터의 거리가 가장 빠르게 증가하는 방향은 원점에서 멀어지는 방향이고, 그 증가율은 1이다.

---

## 0A.3 divergence — 퍼져 나가는 정도 ★★★

> **참고 자료** — Griffiths §1.2.4 (p.17) / Boas Ch.6 §10 (p.314)
{: .note-src}

$$\nabla \cdot \mathbf{v} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z}$$

이름 그대로 **벡터장이 그 점에서 얼마나 퍼져 나가는지**를 재는 양이다. 한 점을 둘러싼 아주 작은 상자를 생각하고, 그 상자 표면으로 나가는 양에서 들어오는 양을 뺀 뒤 부피로 나눈 것 — 그게 발산이다.

> $\nabla \cdot \mathbf{v}$ 는 그 점에서 **단위 부피당 바깥으로 나가는 유량**이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 262" width="100%" role="img" aria-label="그림 5 — 세 벡터장과 그 안에 놓은 작은 상자(점선). 초록 화살표는 상자 면을 뚫고 나가는 양, 주황 화살표는 들어오는 양이다. (a) 사방으로 나가기만 하므로 발산이 양수, (b) 들어오기만 하므로 음수, (c) 왼쪽으로 들어온 만큼 오른쪽으로 나가므로 0 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-div-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-div-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-div-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="57.1,187.5 37.0,207.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="57.1,156.2 37.0,166.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="57.1,125.0 37.0,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="57.1,93.8 37.0,83.7" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="57.1,62.5 37.0,42.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="88.6,187.5 78.5,207.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="88.6,62.5 78.5,42.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="120.0,187.5 120.0,207.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="120.0,62.5 120.0,42.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="151.4,187.5 161.5,207.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="151.4,62.5 161.5,42.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="182.9,187.5 203.0,207.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="182.9,156.2 203.0,166.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="182.9,125.0 203.0,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="182.9,93.8 203.0,83.7" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="182.9,62.5 203.0,42.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polygon points="103.0,141.9 137.0,141.9 137.0,108.1 103.0,108.1" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.08" stroke-dasharray="4 3"/>
<polyline points="137.0,125.0 154.6,125.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-199e70)"/>
<polyline points="103.0,125.0 85.4,125.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-199e70)"/>
<polyline points="120.0,108.1 120.0,90.6" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-199e70)"/>
<polyline points="120.0,141.9 120.0,159.4" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-199e70)"/>
<text x="120.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) 퍼져 나간다</text>
<text x="120.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇·</tspan><tspan font-weight="700">v</tspan><tspan> &gt; 0</tspan></text>
<polyline points="287.1,187.5 307.3,167.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="287.1,156.2 307.3,146.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="287.1,125.0 307.3,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="287.1,93.8 307.3,103.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="287.1,62.5 307.3,82.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="318.6,187.5 328.6,167.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="318.6,62.5 328.6,82.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="350.0,187.5 350.0,167.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="350.0,62.5 350.0,82.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="381.4,187.5 371.4,167.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="381.4,62.5 371.4,82.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="412.9,187.5 392.7,167.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="412.9,156.2 392.7,146.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="412.9,125.0 392.7,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="412.9,93.8 392.7,103.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="412.9,62.5 392.7,82.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polygon points="333.0,141.9 367.0,141.9 367.0,108.1 333.0,108.1" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.08" stroke-dasharray="4 3"/>
<polyline points="384.6,125.0 367.0,125.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-d95926)"/>
<polyline points="315.4,125.0 333.0,125.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-d95926)"/>
<polyline points="350.0,90.6 350.0,108.1" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-d95926)"/>
<polyline points="350.0,159.4 350.0,141.9" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-d95926)"/>
<text x="350.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 모여든다</text>
<text x="350.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇·</tspan><tspan font-weight="700">v</tspan><tspan> &lt; 0</tspan></text>
<polyline points="503.0,187.5 531.3,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="503.0,156.2 531.3,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="503.0,125.0 531.3,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="503.0,93.8 531.3,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="503.0,62.5 531.3,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="534.4,187.5 562.7,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="534.4,62.5 562.7,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="565.9,187.5 594.1,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="565.9,62.5 594.1,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="597.3,187.5 625.6,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="597.3,62.5 625.6,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="628.7,187.5 657.0,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="628.7,156.2 657.0,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="628.7,125.0 657.0,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="628.7,93.8 657.0,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polyline points="628.7,62.5 657.0,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-div-currentColor)"/>
<polygon points="563.0,141.9 597.0,141.9 597.0,108.1 563.0,108.1" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.08" stroke-dasharray="4 3"/>
<polyline points="545.4,125.0 563.0,125.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-d95926)"/>
<polyline points="597.0,125.0 614.6,125.0" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-div-199e70)"/>
<text x="580.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(c) 고르게 흐른다</text>
<text x="580.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇·</tspan><tspan font-weight="700">v</tspan><tspan> = 0</tspan></text>
</svg>
<figcaption><b>그림 5</b> — 세 벡터장과 그 안에 놓은 작은 상자(점선). 초록 화살표는 상자 면을 뚫고 나가는 양, 주황 화살표는 들어오는 양이다. (a) 사방으로 나가기만 하므로 발산이 양수, (b) 들어오기만 하므로 음수, (c) 왼쪽으로 들어온 만큼 오른쪽으로 나가므로 0 이다.</figcaption>
</figure></div>

### 예제 — $\mathbf{v} = \mathbf{r}$

$\mathbf{v} = \mathbf{r} = x\hat{x} + y\hat{y} + z\hat{z}$ 이면

$$\nabla \cdot \mathbf{v} = \frac{\partial x}{\partial x} + \frac{\partial y}{\partial y} + \frac{\partial z}{\partial z} = 3$$

어느 점에서 보든 사방으로 뻗어 나가는 장이므로 발산이 양수인 것이 맞다.

*어디서 쓰이나* — $\nabla \cdot \mathbf{B} = 0$ (5.3.2), 전하 보존의 연속방정식(8.1.1), Poynting 정리(8.1.2).

---

## 0A.4 curl — 도는 정도 ★★★

> **참고 자료** — Griffiths §1.2.5 (p.18) / Boas Ch.6 §11 (p.324)
{: .note-src}

$$\nabla \times \mathbf{v} = \begin{vmatrix} \hat{x} & \hat{y} & \hat{z} \\ \partial_x & \partial_y & \partial_z \\ v_x & v_y & v_z \end{vmatrix}$$

한 점 둘레에 아주 작은 고리를 놓고 그 고리를 따라 $\mathbf{v}$ 를 선적분한 뒤 고리의 넓이로 나눈 것이 curl이다. 고리의 방향을 바꿔 가며 이 값이 **최대가 되는 방향**이 $\nabla \times \mathbf{v}$ 의 방향이고, 그때의 값이 크기다.

> $\nabla \times \mathbf{v}$ 는 그 점에서 **단위 넓이당 순환(circulation)** 이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 262" width="100%" role="img" aria-label="그림 6 — 작은 고리(파랑)를 따라 v 를 선적분한다. (a) 소용돌이에서는 고리를 도는 내내 v 가 같은 쪽을 향하므로 순환이 쌓인다. (b) 고른 흐름에서는 아래 변에서 얻은 만큼을 위 변에서 잃어 알짜 순환이 0 이다. (c) 전단류는 흐름이 곧게 가는데도 위 변의 기여(긴 주황)가 아래 변(짧은 초록)보다 커서 알짜 순환(시계 방향)이 남는다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-curl-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-curl-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-curl-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-curl-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="57.1,187.5 76.0,206.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="57.1,156.2 66.6,175.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="57.1,125.0 57.1,143.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="57.1,93.8 47.7,112.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="57.1,62.5 38.3,81.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="88.6,187.5 107.4,196.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="88.6,62.5 69.7,71.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="120.0,187.5 138.9,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="120.0,62.5 101.1,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="151.4,187.5 170.3,178.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="151.4,62.5 132.6,53.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="182.9,187.5 201.7,168.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="182.9,156.2 192.3,137.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="182.9,125.0 182.9,106.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="182.9,93.8 173.4,75.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="182.9,62.5 164.0,43.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="157.7,125.0 157.7,113.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="82.3,125.0 82.3,136.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="120.0,87.5 108.7,87.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="120.0,162.5 131.3,162.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="138.9,125.0 138.8,123.0 138.4,121.1 137.9,119.2 137.2,117.4 136.3,115.6 135.3,114.0 134.0,112.5 132.6,111.1 131.1,109.8 129.4,108.8 127.7,107.9 125.8,107.2 123.9,106.7 122.0,106.4 120.0,106.2 118.0,106.4 116.1,106.7 114.2,107.2 112.3,107.9 110.6,108.8 108.9,109.8 107.4,111.1 106.0,112.5 104.7,114.0 103.7,115.6 102.8,117.4 102.1,119.2 101.6,121.1 101.2,123.0 101.1,125.0 101.2,127.0 101.6,128.9 102.1,130.8 102.8,132.6 103.7,134.4 104.7,136.0 106.0,137.5 107.4,138.9 108.9,140.2 110.6,141.2 112.3,142.1 114.2,142.8 116.1,143.3 118.0,143.6 120.0,143.8 122.0,143.6 123.9,143.3 125.8,142.8 127.7,142.1 129.4,141.2 131.1,140.2 132.6,138.9 134.0,137.5 135.3,136.0 136.3,134.4 137.2,132.6 137.9,130.8 138.4,128.9 138.8,127.0 138.9,125.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="122.0,106.4 120.0,106.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-3987e5)"/>
<polyline points="102.8,132.6 103.7,134.4" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-3987e5)"/>
<polyline points="135.3,136.0 136.3,134.4" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-3987e5)"/>
<text x="120.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) 소용돌이</text>
<text x="120.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇×</tspan><tspan font-weight="700">v</tspan><tspan> ≠ 0</tspan></text>
<polyline points="273.3,187.5 301.0,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="273.3,156.2 301.0,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="273.3,125.0 301.0,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="273.3,93.8 301.0,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="273.3,62.5 301.0,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="304.7,187.5 332.4,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="304.7,62.5 332.4,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="336.2,187.5 363.8,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="336.2,62.5 363.8,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="367.6,187.5 395.3,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="367.6,62.5 395.3,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="399.0,187.5 426.7,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="399.0,156.2 426.7,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="399.0,125.0 426.7,125.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="399.0,93.8 426.7,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="399.0,62.5 426.7,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polygon points="328.0,146.9 372.0,146.9 372.0,103.1 328.0,103.1" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3"/>
<polyline points="336.2,146.9 363.8,146.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-199e70)"/>
<polyline points="336.2,103.1 363.8,103.1" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-199e70)"/>
<text x="350.0" y="167.5" fill="#199e70" font-size="11" font-weight="400" text-anchor="middle" opacity="1.00" dy="0">아래 변 +</text>
<text x="350.0" y="93.8" fill="#199e70" font-size="11" font-weight="400" text-anchor="middle" opacity="1.00" dy="0">위 변 −</text>
<text x="350.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 고른 흐름</text>
<text x="350.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇×</tspan><tspan font-weight="700">v</tspan><tspan> = 0</tspan></text>
<polyline points="513.4,187.5 520.9,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="576.2,187.5 583.8,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="639.1,187.5 646.6,187.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="510.2,156.2 524.1,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="573.1,156.2 586.9,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="635.9,156.2 649.8,156.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="503.9,93.8 530.3,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="566.8,93.8 593.2,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="629.7,93.8 656.1,93.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="500.8,62.5 533.5,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="563.7,62.5 596.3,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polyline points="626.5,62.5 659.2,62.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-curl-currentColor)"/>
<polygon points="558.0,146.9 602.0,146.9 602.0,103.1 558.0,103.1" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3"/>
<polyline points="562.7,103.1 597.3,103.1" stroke="#d95926" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-d95926)"/>
<polyline points="573.4,146.9 586.6,146.9" stroke="#199e70" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-199e70)"/>
<polyline points="574.7,115.8 575.8,115.2 577.1,114.8 578.3,114.5 579.6,114.4 580.9,114.4 582.2,114.6 583.5,115.0 584.7,115.5 585.8,116.1 586.9,116.9 587.8,117.8 588.6,118.8 589.3,119.8 589.9,121.0 590.3,122.3 590.6,123.5 590.7,124.8 590.6,126.1 590.4,127.4 590.0,128.6 589.5,129.8 588.9,130.9 588.1,132.0 587.2,132.9 586.1,133.7 585.0,134.4 583.8,134.9 582.6,135.3 581.3,135.5 580.0,135.6 578.7,135.5 577.4,135.3 576.2,134.9 575.0,134.4 573.9,133.7 572.8,132.9 571.9,132.0 571.1,130.9 570.5,129.8 570.0,128.6" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="570.5,129.8 570.0,128.6" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curl-3987e5)"/>
<text x="661.7" y="112.5" fill="#d95926" font-size="11" font-weight="400" text-anchor="end" opacity="1.00" dy="0">빠르다</text>
<text x="661.7" y="163.8" fill="#199e70" font-size="11" font-weight="400" text-anchor="end" opacity="1.00" dy="0">느리다</text>
<text x="580.0" y="23.7" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(c) 전단류</text>
<text x="580.0" y="232.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan>∇×</tspan><tspan font-weight="700">v</tspan><tspan> ≠ 0</tspan></text>
</svg>
<figcaption><b>그림 6</b> — 작은 고리(파랑)를 따라 <b>v</b> 를 선적분한다. (a) 소용돌이에서는 고리를 도는 내내 <b>v</b> 가 같은 쪽을 향하므로 순환이 쌓인다. (b) 고른 흐름에서는 아래 변에서 얻은 만큼을 위 변에서 잃어 알짜 순환이 0 이다. (c) 전단류는 흐름이 곧게 가는데도 위 변의 기여(긴 주황)가 아래 변(짧은 초록)보다 커서 알짜 순환(시계 방향)이 남는다.</figcaption>
</figure></div>

**중요** — "물체가 제자리에서 빙글 돌면 curl이 있다"는 설명은 **부정확하다.** 그림 6(c)의 전단류에서는 물 입자가 궤도를 그리며 돌지 않는데도 curl이 0이 아니다. curl은 회전의 겉모습이 아니라 **고리를 따라간 순환**을 잰다.
{: .notice--danger}

### 예제 — $\mathbf{v} = -y\hat{x} + x\hat{y}$

$$\nabla \times \mathbf{v} = \left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right)\hat{z} = (1 - (-1))\hat{z} = 2\hat{z}$$

원점을 중심으로 반시계로 도는 장이므로 curl이 $+\hat{z}$ 방향인 것이 맞다.

*어디서 쓰이나* — Ampère 법칙(5.3.3), Faraday 법칙(7.2.1), Maxwell 방정식 전체.

---

## 0A.5 곱 규칙 ★★★

> **참고 자료** — Griffiths §1.2.6 (p.20)
{: .note-src}

여섯 개가 있다. 전부 외울 필요는 없다. **실제로 쓰는 것은 셋**이다.

$$\nabla(fg) = f\nabla g + g\nabla f \tag{1}$$

$$\nabla(\mathbf{A}\cdot\mathbf{B}) = \mathbf{A}\times(\nabla\times\mathbf{B}) + \mathbf{B}\times(\nabla\times\mathbf{A}) + (\mathbf{A}\cdot\nabla)\mathbf{B} + (\mathbf{B}\cdot\nabla)\mathbf{A} \tag{2}$$

$$\nabla\cdot(f\mathbf{A}) = f(\nabla\cdot\mathbf{A}) + \mathbf{A}\cdot(\nabla f) \tag{3}$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\cdot(\mathbf{A}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{A}) - \mathbf{A}\cdot(\nabla\times\mathbf{B})} \tag{4}$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\times(f\mathbf{A}) = f(\nabla\times\mathbf{A}) - \mathbf{A}\times(\nabla f)} \tag{5}$$

$$\nabla\times(\mathbf{A}\times\mathbf{B}) = (\mathbf{B}\cdot\nabla)\mathbf{A} - (\mathbf{A}\cdot\nabla)\mathbf{B} + \mathbf{A}(\nabla\cdot\mathbf{B}) - \mathbf{B}(\nabla\cdot\mathbf{A}) \tag{6}$$

| 규칙 | 어디서 쓰이나 |
|---|---|
| **(4)** | **Poynting 정리 유도(8.1.2)** — $\nabla\cdot(\mathbf{E}\times\mathbf{B})$ 를 풀어 쓰는 바로 그 단계 |
| **(5)** | **속박 전류 $\mathbf{J}_b = \nabla\times\mathbf{M}$ 유도(6.2.1)**, 벡터 퍼텐셜 계산 |
| (3) | 부분적분(§8), 에너지 계산(7.2.4) |
| (1) (2) (6) | 가끔. 필요할 때 찾아 쓰면 된다 |

**중요** — $\nabla$ 는 벡터가 아니라 **연산자**다. $\nabla \cdot \mathbf{v}$ 는 스칼라 함수이고 $\mathbf{v} \cdot \nabla$ 는 또 다른 연산자다. 둘은 전혀 다르다. 곱 규칙을 틀리는 거의 모든 경우가 이 혼동에서 나온다.
{: .notice--danger}

**참고** — (4)의 부호가 왜 하나는 $+$ 이고 하나는 $-$ 인지 헷갈린다면, 스칼라 삼중곱의 순환 성질 $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = \mathbf{B}\cdot(\mathbf{C}\times\mathbf{A})$ 에서 $\nabla$ 를 $\mathbf{A}$ 자리와 $\mathbf{B}$ 자리에 차례로 넣어 본다고 생각하면 외우기 쉽다.
{: .notice--info}

---

## 0A.6 2계 미분 ★★★

> **참고 자료** — Griffiths §1.2.7 (p.22)
{: .note-src}

$\nabla$ 를 두 번 적용하면 다섯 가지 조합이 나오는데, **그중 둘은 항상 0이고 하나는 다른 둘로 쪼개진다.** 전자기학 2에서 쓰는 것은 정확히 이 세 개다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\times(\nabla T) = 0}$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\cdot(\nabla\times\mathbf{v}) = 0}$$

$$\bbox[6px, border: 2px solid #4da3ff]{\nabla\times(\nabla\times\mathbf{v}) = \nabla(\nabla\cdot\mathbf{v}) - \nabla^2\mathbf{v}}$$

나머지 둘은 $\nabla\cdot(\nabla T) = \nabla^2 T$ (Laplacian)과 $\nabla(\nabla\cdot\mathbf{v})$ 인데, 뒤엣것은 따로 이름이 없고 거의 나오지 않는다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 400" width="100%" role="img" aria-label="그림 7 — ∇ 를 두 번 쓰는 다섯 가지 조합. ✕ 표시한 두 경로는 무엇에서 출발하든 0 이 된다. ∇×(∇×v) 는 다른 두 조합 ∇(∇·v) 와 −∇2v 의 합으로 갈라진다(파랑)." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-second-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-second-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker></defs>
<text x="70.0" y="22.0" fill="currentColor" font-size="12" font-weight="600" text-anchor="middle" opacity="0.70">스칼라에서 출발</text>
<text x="70.0" y="210.0" fill="currentColor" font-size="12" font-weight="600" text-anchor="middle" opacity="0.70">벡터에서 출발</text>
<rect x="30.0" y="67.0" width="80.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="70.0" y="89.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan font-style="italic">T</tspan></text>
<text x="70.0" y="106.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">스칼라</text>
<rect x="195.0" y="67.0" width="90.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="240.0" y="89.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇</tspan><tspan font-style="italic">T</tspan></text>
<text x="240.0" y="106.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<rect x="365.0" y="22.0" width="170.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="450.0" y="44.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·(∇</tspan><tspan font-style="italic">T</tspan><tspan>) = ∇</tspan><tspan dy="-6.3" font-size="10.8">2</tspan><tspan dy="6.3" font-style="italic">T</tspan></text>
<text x="450.0" y="61.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">스칼라 — Laplacian</text>
<rect x="365.0" y="112.0" width="170.0" height="46.0" rx="8" fill="#d95926" fill-opacity="0.08" stroke="#d95926" stroke-width="1.4"/>
<text x="450.0" y="134.0" fill="#d95926" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×(∇</tspan><tspan font-style="italic">T</tspan><tspan>) = 0</tspan></text>
<text x="450.0" y="151.0" fill="#d95926" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">항상 0</text>
<rect x="30.0" y="262.0" width="80.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="70.0" y="284.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan font-weight="700">v</tspan></text>
<text x="70.0" y="301.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<rect x="195.0" y="207.0" width="90.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="240.0" y="229.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·</tspan><tspan font-weight="700">v</tspan></text>
<text x="240.0" y="246.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">스칼라</text>
<rect x="195.0" y="322.0" width="90.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="240.0" y="344.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×</tspan><tspan font-weight="700">v</tspan></text>
<text x="240.0" y="361.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<rect x="365.0" y="262.0" width="170.0" height="46.0" rx="8" fill="#d95926" fill-opacity="0.08" stroke="#d95926" stroke-width="1.4"/>
<text x="450.0" y="284.0" fill="#d95926" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·(∇×</tspan><tspan font-weight="700">v</tspan><tspan>) = 0</tspan></text>
<text x="450.0" y="301.0" fill="#d95926" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">항상 0</text>
<rect x="365.0" y="339.0" width="170.0" height="46.0" rx="8" fill="#3987e5" fill-opacity="0.08" stroke="#3987e5" stroke-width="1.4"/>
<text x="450.0" y="361.0" fill="#3987e5" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×(∇×</tspan><tspan font-weight="700">v</tspan><tspan>)</tspan></text>
<text x="450.0" y="378.0" fill="#3987e5" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<rect x="565.0" y="217.0" width="120.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="625.0" y="239.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇(∇·</tspan><tspan font-weight="700">v</tspan><tspan>)</tspan></text>
<text x="625.0" y="256.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<rect x="565.0" y="339.0" width="120.0" height="46.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4"/>
<text x="625.0" y="361.0" fill="currentColor" font-size="15" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>−∇</tspan><tspan dy="-6.3" font-size="10.8">2</tspan><tspan dy="6.3" font-weight="700">v</tspan></text>
<text x="625.0" y="378.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75">벡터</text>
<path d="M110.0,90.0 L193.0,90.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="151.5" y="83.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇</tspan></text>
<path d="M285.0,82.0 L363.0,52.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="318.0" y="59.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·</tspan></text>
<path d="M285.0,98.0 L363.0,128.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="316.0" y="129.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×</tspan></text>
<path d="M328.4,111.6 l10,10 M338.4,111.6 l-10,10" stroke="#d95926" stroke-width="2.4"/>
<path d="M110.0,275.0 L193.0,238.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="143.5" y="248.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·</tspan></text>
<path d="M110.0,295.0 L193.0,337.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="141.5" y="330.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×</tspan></text>
<path d="M285.0,231.0 L563.0,239.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="318.4" y="224.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇</tspan></text>
<path d="M285.0,338.0 L363.0,293.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="316.0" y="307.5" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇·</tspan></text>
<path d="M328.4,305.1 l10,10 M338.4,305.1 l-10,10" stroke="#d95926" stroke-width="2.4"/>
<path d="M285.0,352.0 L363.0,360.0" fill="none" stroke="currentColor" stroke-width="1.6" opacity="1.00" marker-end="url(#ah-second-currentColor)"/>
<text x="324.0" y="374.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∇×</tspan></text>
<path d="M535,355 C552,340 560,262 563,250" fill="none" stroke="#3987e5" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-second-3987e5)"/>
<path d="M535,362 L563,362" fill="none" stroke="#3987e5" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-second-3987e5)"/>
<text x="625.0" y="297.0" fill="#3987e5" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00">둘의 합으로</text>
<text x="625.0" y="313.0" fill="#3987e5" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00">갈라진다</text>
</svg>
<figcaption><b>그림 7</b> — ∇ 를 두 번 쓰는 다섯 가지 조합. ✕ 표시한 두 경로는 무엇에서 출발하든 0 이 된다. ∇×(∇×<b>v</b>) 는 다른 두 조합 ∇(∇·<b>v</b>) 와 −∇<sup>2</sup><b>v</b> 의 합으로 갈라진다(파랑).</figcaption>
</figure></div>

### 앞의 두 개가 왜 중요한가

전자기학 2의 두 기둥이 여기서 나온다.

| 출발 | 2계 항등식 | 결론 |
|---|---|---|
| 정전기학에서 $\nabla\times\mathbf{E} = 0$ | $\nabla\times(\nabla T) = 0$ | $\mathbf{E} = -\nabla V$ 로 쓸 수 있다 |
| 자기정역학에서 $\nabla\cdot\mathbf{B} = 0$ | $\nabla\cdot(\nabla\times\mathbf{v}) = 0$ | $\mathbf{B} = \nabla\times\mathbf{A}$ 로 쓸 수 있다 |

**"curl이 0이면 어떤 스칼라의 gradient로, divergence가 0이면 어떤 벡터의 curl로 쓸 수 있다"** — 이 문장 하나가 5.4절(벡터 퍼텐셜) 전체의 출발점이다. 왜 그렇게 써도 되는지는 §8(Green 정리에서 gradient 정리로)과 §11에서 다시 본다.

### 세 번째는 파동방정식의 갈림길이다

진공에서 Maxwell 방정식 두 개를 쓰면

$$\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}, \qquad \nabla\times\mathbf{B} = \mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t}$$

첫 식에 curl을 한 번 더 취한다. 좌변에 바로 세 번째 항등식이 등장한다.

$$\nabla\times(\nabla\times\mathbf{E}) = \nabla(\underbrace{\nabla\cdot\mathbf{E}}_{=\,0}) - \nabla^2\mathbf{E} = -\nabla^2\mathbf{E}$$

우변은 둘째 식을 넣으면 $-\mu_0\epsilon_0\,\partial^2\mathbf{E}/\partial t^2$ 가 되어, 파동방정식이 나온다. 9.2.1절에서 이 계산을 다시 자세히 한다. **지금은 "저 항등식이 거기서 쓰인다"만 기억하면 된다.**

*어디서 쓰이나* — 벡터 퍼텐셜(5.4.1), 전자기파의 파동방정식(9.2.1), 도체 속 파동(9.4.1).

---

## 0A.7 선적분·면적분·부피적분 ★★

> **참고 자료** — Griffiths §1.3.1 (p.24) / Boas Ch.5 (p.241), Ch.6 §8 (p.299)
{: .note-src}

$$\int_a^b \mathbf{v}\cdot d\mathbf{l}, \qquad \int_S \mathbf{v}\cdot d\mathbf{a}, \qquad \int_V T\,d\tau$$

계산 자체는 매개변수를 잡아 보통의 적분으로 바꾸는 일이다. 전자기학에서 실수가 나오는 지점은 계산이 아니라 **방향 규약**이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 270" width="100%" role="img" aria-label="그림 8 — 적분 요소와 방향. (a) 곡선 위의 dl 은 정한 진행 방향을 따른다. (b) 닫힌 면에서 da 는 항상 바깥쪽이다. 열린 면에서는 테두리를 도는 방향(주황)으로 오른손 네 손가락을 감았을 때 엄지가 가리키는 쪽이 da 다. (c) 미소 부피 dτ 는 방향이 없는 스칼라다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-orient-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-orient-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-orient-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="22.8,175.5 24.7,176.7 26.5,177.8 28.4,178.8 30.3,179.7 32.1,180.5 34.0,181.1 35.9,181.7 37.7,182.1 39.6,182.4 41.5,182.5 43.3,182.5 45.2,182.4 47.1,182.2 48.9,181.8 50.8,181.3 52.7,180.7 54.5,179.9 56.4,179.0 58.3,178.0 60.1,176.8 62.0,175.6 63.9,174.2 65.7,172.7 67.6,171.1 69.5,169.4 71.4,167.6 73.2,165.6 75.1,163.7 77.0,161.6 78.8,159.4 80.7,157.2 82.6,154.9 84.4,152.5 86.3,150.1 88.2,147.7 90.0,145.2 91.9,142.7 93.8,140.1 95.6,137.6 97.5,135.0 99.4,132.4 101.2,129.9 103.1,127.3 105.0,124.8 106.8,122.3 108.7,119.9 110.6,117.5 112.4,115.1 114.3,112.8 116.2,110.6 118.0,108.4 119.9,106.3 121.8,104.4 123.6,102.4 125.5,100.6 127.4,98.9 129.3,97.3 131.1,95.8 133.0,94.4 134.9,93.2 136.7,92.0 138.6,91.0 140.5,90.1 142.3,89.3 144.2,88.7 146.1,88.2 147.9,87.8 149.8,87.6 151.7,87.5 153.5,87.5 155.4,87.6 157.3,87.9 159.1,88.3 161.0,88.9 162.9,89.5 164.7,90.3 166.6,91.2 168.5,92.2 170.3,93.3 172.2,94.5" stroke="currentColor" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="56.4,179.0 82.7,164.6" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-3987e5)"/>
<polyline points="97.5,135.0 115.2,110.7" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-3987e5)"/>
<polyline points="138.6,91.0 165.6,78.1" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-3987e5)"/>
<circle cx="22.8" cy="175.5" r="3.5" fill="currentColor"/>
<circle cx="172.2" cy="94.5" r="3.5" fill="currentColor"/>
<text x="22.8" y="197.1" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">a</tspan></text>
<text x="172.2" y="81.5" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">b</tspan></text>
<text x="104.6" y="109.8" fill="#3987e5" font-size="14" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">l</tspan></text>
<text x="97.5" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) 선 요소</text>
<text x="97.5" y="252.0" fill="currentColor" font-size="11.5" font-weight="400" text-anchor="middle" opacity="0.80">정한 방향(a → b)을 따라간다</text>
<polygon points="327.2,135.0 327.0,130.9 326.5,126.8 325.7,122.8 324.6,118.8 323.2,115.0 321.5,111.3 319.5,107.7 317.2,104.3 314.7,101.1 311.9,98.0 308.9,95.3 305.7,92.7 302.3,90.4 298.7,88.4 295.0,86.7 291.1,85.3 287.2,84.2 283.2,83.4 279.1,82.9 275.0,82.7 270.9,82.9 266.8,83.4 262.8,84.2 258.9,85.3 255.0,86.7 251.3,88.4 247.7,90.4 244.3,92.7 241.1,95.3 238.1,98.0 235.3,101.1 232.8,104.3 230.5,107.7 228.5,111.3 226.8,115.0 225.4,118.8 224.3,122.8 223.5,126.8 223.0,130.9 222.8,135.0 223.0,139.1 223.5,143.2 224.3,147.2 225.4,151.2 226.8,155.0 228.5,158.7 230.5,162.3 232.8,165.7 235.3,168.9 238.1,172.0 241.1,174.7 244.3,177.3 247.7,179.6 251.3,181.6 255.0,183.3 258.9,184.7 262.8,185.8 266.8,186.6 270.9,187.1 275.0,187.3 279.1,187.1 283.2,186.6 287.2,185.8 291.1,184.7 295.0,183.3 298.7,181.6 302.3,179.6 305.7,177.3 308.9,174.7 311.9,172.0 314.7,168.9 317.2,165.7 319.5,162.3 321.5,158.7 323.2,155.0 324.6,151.2 325.7,147.2 326.5,143.2 327.0,139.1 327.2,135.0" stroke="#199e70" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.10"/>
<polyline points="222.8,135.0 223.0,136.2 223.5,137.4 224.3,138.6 225.4,139.7 226.8,140.9 228.5,142.0 230.5,143.0 232.8,144.0 235.3,145.0 238.1,145.8 241.1,146.7 244.3,147.4 247.7,148.1 251.3,148.7 255.0,149.2 258.9,149.6 262.8,149.9 266.8,150.1 270.9,150.3 275.0,150.3 279.1,150.3 283.2,150.1 287.2,149.9 291.1,149.6 295.0,149.2 298.7,148.7 302.3,148.1 305.7,147.4 308.9,146.7 311.9,145.8 314.7,145.0 317.2,144.0 319.5,143.0 321.5,142.0 323.2,140.9 324.6,139.7 325.7,138.6 326.5,137.4 327.0,136.2 327.2,135.0" stroke="#199e70" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<polyline points="327.2,135.0 327.0,133.8 326.5,132.6 325.7,131.4 324.6,130.3 323.2,129.1 321.5,128.0 319.5,127.0 317.2,126.0 314.7,125.0 311.9,124.2 308.9,123.3 305.7,122.6 302.3,121.9 298.7,121.3 295.0,120.8 291.1,120.4 287.2,120.1 283.2,119.9 279.1,119.7 275.0,119.7 270.9,119.7 266.8,119.9 262.8,120.1 258.9,120.4 255.0,120.8 251.3,121.3 247.7,121.9 244.3,122.6 241.1,123.3 238.1,124.2 235.3,125.0 232.8,126.0 230.5,127.0 228.5,128.0 226.8,129.1 225.4,130.3 224.3,131.4 223.5,132.6 223.0,133.8 222.8,135.0" stroke="#199e70" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="3 3"/>
<polyline points="324.0,117.1 348.2,108.3" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<polyline points="275.0,82.7 275.0,56.9" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<polyline points="226.0,117.1 201.8,108.3" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<polyline points="238.1,172.0 219.9,190.2" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<polyline points="311.9,172.0 330.1,190.2" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<text x="275.0" y="138.5" fill="#199e70" font-size="11" font-weight="600" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan><tspan> 바깥쪽</tspan></text>
<text x="275.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 닫힌 면</text>
<text x="275.0" y="252.0" fill="currentColor" font-size="11.5" font-weight="400" text-anchor="middle" opacity="0.80">항상 바깥쪽이 양</text>
<polygon points="503.5,178.1 503.3,174.3 502.7,170.4 501.8,166.6 500.5,162.9 498.8,159.3 496.8,155.8 494.5,152.4 491.8,149.2 488.9,146.1 485.6,143.3 482.1,140.7 478.3,138.3 474.4,136.1 470.2,134.2 465.8,132.6 461.3,131.3 456.7,130.2 452.0,129.5 447.3,129.0 442.5,128.9 437.7,129.0 433.0,129.5 428.3,130.2 423.7,131.3 419.2,132.6 414.8,134.2 410.6,136.1 406.7,138.3 402.9,140.7 399.4,143.3 396.1,146.1 393.2,149.2 390.5,152.4 388.2,155.8 386.2,159.3 384.5,162.9 383.2,166.6 382.3,170.4 381.7,174.3 381.5,178.1 381.5,178.1 381.6,179.4 381.9,180.7 382.3,182.0 382.9,183.3 383.6,184.6 384.5,185.8 385.6,187.0 386.8,188.2 388.2,189.4 389.7,190.5 391.4,191.7 393.2,192.7 395.1,193.8 397.2,194.8 399.4,195.7 401.7,196.6 404.1,197.4 406.7,198.2 409.3,199.0 412.0,199.6 414.8,200.3 417.7,200.8 420.6,201.3 423.7,201.8 426.7,202.1 429.8,202.4 433.0,202.7 436.1,202.8 439.3,202.9 442.5,203.0 445.7,202.9 448.9,202.8 452.0,202.7 455.2,202.4 458.3,202.1 461.3,201.8 464.4,201.3 467.3,200.8 470.2,200.3 473.0,199.6 475.7,199.0 478.3,198.2 480.9,197.4 483.3,196.6 485.6,195.7 487.8,194.8 489.9,193.8 491.8,192.7 493.6,191.7 495.3,190.5 496.8,189.4 498.2,188.2 499.4,187.0 500.5,185.8 501.4,184.6 502.1,183.3 502.7,182.0 503.1,180.7 503.4,179.4 503.5,178.1" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.14"/>
<polyline points="503.5,178.1 503.3,174.3 502.7,170.4 501.8,166.6 500.5,162.9 498.8,159.3 496.8,155.8 494.5,152.4 491.8,149.2 488.9,146.1 485.6,143.3 482.1,140.7 478.3,138.3 474.4,136.1 470.2,134.2 465.8,132.6 461.3,131.3 456.7,130.2 452.0,129.5 447.3,129.0 442.5,128.9 437.7,129.0 433.0,129.5 428.3,130.2 423.7,131.3 419.2,132.6 414.8,134.2 410.6,136.1 406.7,138.3 402.9,140.7 399.4,143.3 396.1,146.1 393.2,149.2 390.5,152.4 388.2,155.8 386.2,159.3 384.5,162.9 383.2,166.6 382.3,170.4 381.7,174.3 381.5,178.1" stroke="#d95926" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="497.8,188.6 499.6,186.8 501.1,185.0 502.3,183.1 503.0,181.2 503.4,179.2 503.4,177.3 503.1,175.3 502.4,173.4 501.3,171.5 499.8,169.6 498.0,167.8 495.8,166.1 493.3,164.4 490.6,162.8 487.5,161.3 484.1,160.0 480.5,158.7 476.6,157.5 472.5,156.5 468.3,155.6 463.9,154.8 459.3,154.2 454.7,153.8 449.9,153.5 445.2,153.3 440.4,153.3 435.6,153.4 430.9,153.7 426.2,154.2 421.6,154.8 417.2,155.5 412.9,156.4 408.8,157.4 405.0,158.5 401.3,159.8 397.9,161.2 394.8,162.7 391.9,164.2 389.4,165.9 387.2,167.6 385.4,169.4 383.9,171.3 382.7,173.2 382.0,175.1 381.6,177.0 381.6,179.0 381.9,180.9 382.6,182.9 383.7,184.8 385.2,186.6 387.0,188.4 389.2,190.2 391.7,191.8 394.4,193.4 397.5,194.9 400.9,196.3 404.5,197.6 408.4,198.7 412.5,199.8 416.7,200.6 421.1,201.4 425.7,202.0 430.3,202.5 435.1,202.8 439.8,203.0 444.6,203.0 449.4,202.8 454.1,202.5 458.8,202.1 463.4,201.5 467.8,200.7 472.1,199.9 476.2,198.8 480.0,197.7 483.7,196.4 487.1,195.1 490.2,193.6 493.1,192.0 495.6,190.4 497.8,188.6" stroke="#d95926" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="3 3"/>
<polyline points="381.5,178.1 381.6,179.4 381.9,180.7 382.3,182.0 382.9,183.3 383.6,184.6 384.5,185.8 385.6,187.0 386.8,188.2 388.2,189.4 389.7,190.5 391.4,191.7 393.2,192.7 395.1,193.8 397.2,194.8 399.4,195.7 401.7,196.6 404.1,197.4 406.7,198.2 409.3,199.0 412.0,199.6 414.8,200.3 417.7,200.8 420.6,201.3 423.7,201.8 426.7,202.1 429.8,202.4 433.0,202.7 436.1,202.8 439.3,202.9 442.5,203.0 445.7,202.9 448.9,202.8 452.0,202.7 455.2,202.4 458.3,202.1 461.3,201.8 464.4,201.3 467.3,200.8 470.2,200.3 473.0,199.6 475.7,199.0 478.3,198.2 480.9,197.4 483.3,196.6 485.6,195.7 487.8,194.8 489.9,193.8 491.8,192.7 493.6,191.7 495.3,190.5 496.8,189.4 498.2,188.2 499.4,187.0 500.5,185.8 501.4,184.6 502.1,183.3 502.7,182.0 503.1,180.7 503.4,179.4 503.5,178.1" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="455.2,202.4 458.3,202.1" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-d95926)"/>
<polyline points="442.5,128.9 442.5,69.8" stroke="#199e70" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<polyline points="426.8,98.8 426.7,99.7 427.0,100.6 427.6,101.4 428.4,102.3 429.6,103.0 431.0,103.7 432.6,104.3 434.4,104.8 436.3,105.3 438.4,105.5 440.6,105.7 442.8,105.8 445.0,105.7 447.1,105.5 449.2,105.2 451.1,104.7 452.9,104.2 454.4,103.6 455.7,102.8 456.8,102.0 457.6,101.2 458.1,100.3 458.3,99.4 458.2,98.5 457.7,97.7 457.0,96.8 456.0,96.0 454.8,95.3 453.3,94.6 451.6,94.1 449.7,93.6 447.6,93.3 445.5,93.0 443.3,92.9 441.1,92.9 438.9,93.1 436.8,93.3 434.8,93.7 433.0,94.2 431.3,94.8" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="433.0,94.2 431.3,94.8" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-orient-199e70)"/>
<text x="449.7" y="68.3" fill="#199e70" font-size="14" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan></text>
<text x="501.4" y="211.6" fill="#d95926" font-size="11" font-weight="400" text-anchor="middle" opacity="1.00" dy="0">테두리 방향</text>
<text x="442.5" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 열린 면</text>
<text x="442.5" y="252.0" fill="currentColor" font-size="11.5" font-weight="400" text-anchor="middle" opacity="0.80">테두리 방향에 오른손을 맞춘다</text>
<polygon points="575.0,121.3 640.0,135.2 670.0,116.0 605.0,102.1" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polygon points="575.0,183.2 640.0,197.1 640.0,135.2 575.0,121.3" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.16"/>
<polygon points="640.0,197.1 670.0,177.9 670.0,116.0 640.0,135.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.22"/>
<polyline points="605.0,164.0 575.0,183.2" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="605.0,164.0 670.0,177.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="605.0,164.0 605.0,102.1" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="575.0,183.2 640.0,197.1" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="640.0,197.1 670.0,177.9" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="575.0,183.2 575.0,121.3" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="640.0,197.1 640.0,135.2" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="670.0,177.9 670.0,116.0" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="575.0,121.3 640.0,135.2" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="640.0,135.2 670.0,116.0" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="670.0,116.0 605.0,102.1" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="605.0,102.1 575.0,121.3" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="607.5" y="208.7" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">dx</tspan></text>
<text x="664.0" y="196.4" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">dy</tspan></text>
<text x="567.5" y="152.3" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">dz</tspan></text>
<text x="612.5" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(c) 부피 요소</text>
<text x="612.5" y="252.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.85"><tspan font-style="italic">dτ</tspan><tspan> = </tspan><tspan font-style="italic">dx dy dz</tspan></text>
</svg>
<figcaption><b>그림 8</b> — 적분 요소와 방향. (a) 곡선 위의 <i>d</i><b>l</b> 은 정한 진행 방향을 따른다. (b) 닫힌 면에서 <i>d</i><b>a</b> 는 항상 바깥쪽이다. 열린 면에서는 테두리를 도는 방향(주황)으로 오른손 네 손가락을 감았을 때 엄지가 가리키는 쪽이 <i>d</i><b>a</b> 다. (c) 미소 부피 <i>dτ</i> 는 방향이 없는 스칼라다.</figcaption>
</figure></div>

**중요** — $d\mathbf{a}$ 의 방향은 다음 두 규칙으로 정한다. **닫힌 면**에서는 항상 바깥쪽이다. **열린 면**에서는 테두리를 도는 방향을 먼저 정하고, 오른손 네 손가락을 그 방향으로 감았을 때 엄지가 가리키는 쪽이다. Stokes 정리를 쓸 때 부호가 틀리는 원인이 대개 여기다.
{: .notice--danger}

---

## 0A.8 세 가지 기본 정리 ★★★

> **참고 자료** — Griffiths §1.3.2~1.3.5 (p.29~34) / Boas Ch.6 §9 Green 정리 (p.309), §10 (p.314), §11 (p.324) / 더 깊게 → Arfken 7판 §3.8 (p.164)
{: .note-src}

gradient 정리, 발산 정리, Stokes 정리는 따로 외울 세 개가 아니다. **전부 미적분학의 기본정리 하나에서 나온다.** 이 절에서는 그 길을 실제로 따라간다. 길은 이렇다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 584" width="100%" role="img" aria-label="그림 9 — 미적분학의 기본정리 하나가 Green 정리를 거쳐 세 갈래로 뻗는다. 칸마다 칠한 부분이 영역이고, 굵은 선과 점이 그 경계다. Green 정리를 법선 성분으로 읽어 한 차원 올리면 발산 정리, 접선 성분으로 읽어 곡면 위로 옮기면 Stokes 정리다. gradient 정리는 기본정리에서 바로 나오고, Green 정리는 닫힌 경로와 역방향(curl 이 0 이면 gradient 로 쓸 수 있다)을 맡는다(점선)." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-flow-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-flow-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-flow-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-flow-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<rect x="180.0" y="8.0" width="340.0" height="92.0" rx="8" fill="currentColor" fill-opacity="0.04" stroke="currentColor" stroke-width="1.6"/>
<circle cx="196.0" cy="24.0" r="10" fill="none" stroke="currentColor" stroke-width="1.4"/>
<text x="196.0" y="28.5" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle" opacity="1.00">0</text>
<line x1="212" y1="60" x2="286" y2="60" stroke="currentColor" stroke-width="2.4"/>
<circle cx="212" cy="60" r="3.8" fill="currentColor"/>
<text x="212.0" y="80.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="212.0" y="48.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.75">−</text>
<circle cx="286" cy="60" r="3.8" fill="currentColor"/>
<text x="286.0" y="80.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">b</tspan></text>
<text x="286.0" y="48.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.75">+</text>
<text x="304.0" y="36.0" fill="currentColor" font-size="14" font-weight="700" text-anchor="start" opacity="1.00">미적분학의 제2 기본정리</text>
<text x="304.0" y="62.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00"><tspan>∫</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">a</tspan><tspan dy="-9.1" dx="-5.0" font-size="9.4" font-style="italic">b</tspan><tspan dy="5.5"> </tspan><tspan font-style="italic">F</tspan><tspan>′(</tspan><tspan font-style="italic">x</tspan><tspan>) </tspan><tspan font-style="italic">dx</tspan><tspan> = </tspan><tspan font-style="italic">F</tspan><tspan>(</tspan><tspan font-style="italic">b</tspan><tspan>) − </tspan><tspan font-style="italic">F</tspan><tspan>(</tspan><tspan font-style="italic">a</tspan><tspan>)</tspan></text>
<text x="304.0" y="86.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.72">구간 → 양 끝점</text>
<rect x="130.0" y="150.0" width="440.0" height="152.0" rx="8" fill="#3987e5" fill-opacity="0.05" stroke="#3987e5" stroke-width="1.6"/>
<circle cx="146.0" cy="166.0" r="10" fill="none" stroke="#3987e5" stroke-width="1.4"/>
<text x="146.0" y="170.5" fill="#3987e5" font-size="12" font-weight="700" text-anchor="middle" opacity="1.00">1</text>
<path d="M158,202 C153,172 193,162 213,174 C238,187 235,217 213,228 C188,240 163,230 158,202 Z" fill="#3987e5" fill-opacity="0.16" stroke="#3987e5" stroke-width="1.8"/>
<path d="M204.4,211.0 A13.0,13.0 0 1 0 187.6,211.0" fill="none" stroke="#3987e5" stroke-width="1.6" marker-end="url(#ah-flow-3987e5)"/>
<text x="241.0" y="190.0" fill="#3987e5" font-size="12" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">C</tspan></text>
<text x="255.0" y="178.0" fill="#3987e5" font-size="15" font-weight="700" text-anchor="start" opacity="1.00">Green 정리</text>
<text x="255.0" y="204.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00"><tspan>∮ (</tspan><tspan font-style="italic">P dx</tspan><tspan> + </tspan><tspan font-style="italic">Q dy</tspan><tspan>) = ∬ (∂</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">x</tspan><tspan dy="-3.6" font-style="italic">Q</tspan><tspan> − ∂</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">y</tspan><tspan dy="-3.6" font-style="italic">P</tspan><tspan>) </tspan><tspan font-style="italic">dx dy</tspan></text>
<text x="255.0" y="228.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.72">평면 영역 → 테두리 곡선</text>
<rect x="142.0" y="246.0" width="204.0" height="46.0" rx="6" fill="#199e70" fill-opacity="0.08" stroke="#199e70" stroke-width="1.2"/>
<text x="244.0" y="264.0" fill="#199e70" font-size="11.5" font-weight="700" text-anchor="middle" opacity="1.00">법선형 — 뚫고 나가는 양</text>
<text x="244.0" y="284.0" fill="currentColor" font-size="12.5" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>∮ </tspan><tspan font-weight="700">F</tspan><tspan>·</tspan><tspan font-weight="700">n̂</tspan><tspan> </tspan><tspan font-style="italic">dl</tspan><tspan> = ∬ (∇·</tspan><tspan font-weight="700">F</tspan><tspan>) </tspan><tspan font-style="italic">dx dy</tspan></text>
<rect x="354.0" y="246.0" width="204.0" height="46.0" rx="6" fill="#d95926" fill-opacity="0.08" stroke="#d95926" stroke-width="1.2"/>
<text x="456.0" y="264.0" fill="#d95926" font-size="11.5" font-weight="700" text-anchor="middle" opacity="1.00">접선형 — 테두리를 도는 양</text>
<text x="456.0" y="284.0" fill="currentColor" font-size="12.5" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>∮ </tspan><tspan font-weight="700">F</tspan><tspan>·</tspan><tspan font-style="italic">d</tspan><tspan font-weight="700">l</tspan><tspan> = ∬ (∇×</tspan><tspan font-weight="700">F</tspan><tspan>)·ẑ </tspan><tspan font-style="italic">dx dy</tspan></text>
<rect x="10.0" y="380.0" width="210.0" height="155.0" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.6"/>
<circle cx="26.0" cy="396.0" r="10" fill="none" stroke="currentColor" stroke-width="1.4"/>
<text x="26.0" y="400.5" fill="currentColor" font-size="12" font-weight="700" text-anchor="middle" opacity="1.00">2</text>
<text x="115.0" y="404.0" fill="currentColor" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00">gradient 정리</text>
<text x="115.0" y="500.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>∫</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">a</tspan><tspan dy="-9.1" dx="-5.0" font-size="9.4" font-style="italic">b</tspan><tspan dy="5.5"> ∇</tspan><tspan font-style="italic">T</tspan><tspan>·</tspan><tspan font-style="italic">d</tspan><tspan font-weight="700">l</tspan><tspan> = </tspan><tspan font-style="italic">T</tspan><tspan>(</tspan><tspan font-style="italic">b</tspan><tspan>) − </tspan><tspan font-style="italic">T</tspan><tspan>(</tspan><tspan font-style="italic">a</tspan><tspan>)</tspan></text>
<text x="115.0" y="524.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.72">곡선 → 양 끝점</text>
<rect x="245.0" y="380.0" width="210.0" height="155.0" rx="8" fill="#199e70" fill-opacity="0.05" stroke="#199e70" stroke-width="1.6"/>
<circle cx="261.0" cy="396.0" r="10" fill="none" stroke="#199e70" stroke-width="1.4"/>
<text x="261.0" y="400.5" fill="#199e70" font-size="12" font-weight="700" text-anchor="middle" opacity="1.00">3</text>
<text x="350.0" y="404.0" fill="#199e70" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00">발산 정리</text>
<text x="350.0" y="500.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>∫</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">V</tspan><tspan dy="-3.6"> (∇·</tspan><tspan font-weight="700">F</tspan><tspan>) </tspan><tspan font-style="italic">dτ</tspan><tspan> = ∮</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">S</tspan><tspan dy="-3.6"> </tspan><tspan font-weight="700">F</tspan><tspan>·</tspan><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan></text>
<text x="350.0" y="524.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.72">부피 → 닫힌 면</text>
<rect x="480.0" y="380.0" width="210.0" height="155.0" rx="8" fill="#d95926" fill-opacity="0.05" stroke="#d95926" stroke-width="1.6"/>
<circle cx="496.0" cy="396.0" r="10" fill="none" stroke="#d95926" stroke-width="1.4"/>
<text x="496.0" y="400.5" fill="#d95926" font-size="12" font-weight="700" text-anchor="middle" opacity="1.00">4</text>
<text x="585.0" y="404.0" fill="#d95926" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00">Stokes 정리</text>
<text x="585.0" y="500.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>∫</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">S</tspan><tspan dy="-3.6"> (∇×</tspan><tspan font-weight="700">F</tspan><tspan>)·</tspan><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan><tspan> = ∮</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">P</tspan><tspan dy="-3.6"> </tspan><tspan font-weight="700">F</tspan><tspan>·</tspan><tspan font-style="italic">d</tspan><tspan font-weight="700">l</tspan></text>
<text x="585.0" y="524.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.72">곡면 → 테두리 곡선</text>
<path d="M68,458 C95,418 135,478 162,432" fill="none" stroke="currentColor" stroke-width="2.4"/>
<circle cx="68" cy="458" r="3.8" fill="currentColor"/>
<circle cx="162" cy="432" r="3.8" fill="currentColor"/>
<text x="60.0" y="474.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">a</tspan></text>
<text x="172.0" y="430.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">b</tspan></text>
<ellipse cx="350" cy="442" rx="30" ry="21" fill="#199e70" fill-opacity="0.16" stroke="#199e70" stroke-width="1.8"/>
<line x1="380.0" y1="442.0" x2="395.0" y2="442.0" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<line x1="365.0" y1="423.8" x2="372.5" y2="413.4" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<line x1="335.0" y1="423.8" x2="327.5" y2="413.4" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<line x1="320.0" y1="442.0" x2="305.0" y2="442.0" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<line x1="335.0" y1="460.2" x2="327.5" y2="470.6" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<line x1="365.0" y1="460.2" x2="372.5" y2="470.6" stroke="#199e70" stroke-width="1.5" marker-end="url(#ah-flow-199e70)"/>
<text x="350.0" y="447.0" fill="#199e70" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">V</tspan></text>
<path d="M547,456 C549,414 621,414 623,456 A38,10 0 0 1 547,456 Z" fill="#d95926" fill-opacity="0.16" stroke="none"/>
<path d="M547,456 C549,414 621,414 623,456" fill="none" stroke="#d95926" stroke-width="1.8"/>
<path d="M547,456 A38,10 0 0 1 623,456" fill="none" stroke="#d95926" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.55"/>
<path d="M547,456 A38,10 0 0 0 623,456" fill="none" stroke="#d95926" stroke-width="1.8"/>
<path d="M560,463.6 A38,10 0 0 0 611,463.2" fill="none" stroke="#d95926" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-flow-d95926)"/>
<text x="585.0" y="445.0" fill="#d95926" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan></text>
<text x="628.0" y="470.0" fill="#d95926" font-size="12" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">P</tspan></text>
<path d="M350,100 L350,147" fill="none" stroke="currentColor" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-flow-currentColor)"/>
<text x="362.0" y="130.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.85"><tspan font-style="italic">x</tspan><tspan> 방향, </tspan><tspan font-style="italic">y</tspan><tspan> 방향으로 한 번씩</tspan></text>
<path d="M180,54 C110,54 60,84 60,150 L60,377" fill="none" stroke="currentColor" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-flow-currentColor)"/>
<text x="80.0" y="118.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.85">곡선 위로</text>
<text x="80.0" y="134.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.85">그대로</text>
<path d="M130,212 C110,212 106,226 106,246 L106,377" fill="none" stroke="#3987e5" stroke-width="1.8" opacity="1.00" stroke-dasharray="5 4" marker-end="url(#ah-flow-3987e5)"/>
<text x="114.0" y="334.0" fill="#3987e5" font-size="12" font-weight="400" text-anchor="start" opacity="1.00">닫힌 경로,</text>
<text x="114.0" y="350.0" fill="#3987e5" font-size="12" font-weight="400" text-anchor="start" opacity="1.00">역방향</text>
<path d="M244,292 C244,336 350,336 350,377" fill="none" stroke="#199e70" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-flow-199e70)"/>
<text x="360.0" y="360.0" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00">3차원으로</text>
<path d="M456,292 C456,336 585,336 585,377" fill="none" stroke="#d95926" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-flow-d95926)"/>
<text x="595.0" y="360.0" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00">곡면 위로</text>
<text x="350.0" y="570.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" opacity="0.85">다섯 정리가 모두 같은 말을 한다 — 미분을 영역에서 적분하면 경계에서의 값만 남는다</text>
</svg>
<figcaption><b>그림 9</b> — 미적분학의 기본정리 하나가 Green 정리를 거쳐 세 갈래로 뻗는다. 칸마다 칠한 부분이 영역이고, 굵은 선과 점이 그 경계다. Green 정리를 법선 성분으로 읽어 한 차원 올리면 발산 정리, 접선 성분으로 읽어 곡면 위로 옮기면 Stokes 정리다. gradient 정리는 기본정리에서 바로 나오고, Green 정리는 닫힌 경로와 역방향(curl 이 0 이면 gradient 로 쓸 수 있다)을 맡는다(점선).</figcaption>
</figure></div>

### 출발점 — 미적분학의 제2 기본정리

$F'(x) = f(x)$ 이면

$$\int_a^b f(x)\,dx = \int_a^b \frac{dF}{dx}\,dx = F(b) - F(a)$$

말로 하면 **"도함수를 구간에서 적분하면 양 끝 값의 차이만 남는다."** 구간 안쪽에서 무슨 일이 있었는지는 전혀 상관이 없다.

여기서 두 가지를 눈여겨보자. 이 절의 모든 정리가 같은 구조를 갖는다.

- 좌변은 **영역**(구간 $[a, b]$)에서의 적분이고, 우변은 그 영역의 **경계**(점 $a$ 와 $b$)에서의 값이다.
- 경계에는 **방향이 붙는다.** 끝점 $b$ 는 $+$, 시작점 $a$ 는 $-$ 로 들어간다.

### Green 정리 — 평면에서의 기본정리

$xy$ 평면의 영역 $D$ 와 그 테두리 곡선 $C$ 가 있다. $C$ 는 **반시계 방향**으로, 즉 영역을 늘 왼쪽에 두고 돈다. 두 함수 $P(x,y)$, $Q(x,y)$ 에 대해

$$\bbox[6px, border: 2px solid #4da3ff]{\oint_C \big(P\,dx + Q\,dy\big) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dx\,dy}$$

이것이 **Green 정리**다. 좌변은 테두리를 따라간 선적분, 우변은 영역 전체의 이중적분이다. 1차원의 "영역 → 양 끝점"이 2차원의 "영역 → 테두리 곡선"으로 바뀌었다.

증명은 두 조각으로 나눈다. $P$ 쪽과 $Q$ 쪽을 따로 보인 뒤 더한다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 10 — (a) 아래 곡선과 위 곡선 사이의 영역. 테두리를 반시계로 돌면 C1 은 오른쪽으로, C3 은 왼쪽으로 지나가고, 세로변 C2, C4 에서는 dx = 0 이다. 칠한 띠는 x 를 고정하고 y 로 적분하는 한 줄이다. (b) 영역을 자르면 자른 선을 두 조각이 반대 방향으로 한 번씩 지나가 선적분이 지워진다. (c) 반시계로 돌 때 접선 dl 을 시계 방향으로 90° 돌리면 바깥 법선이 된다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-green-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-green-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-green-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-green-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<polygon points="60.9,184.8 63.7,184.1 66.5,183.4 69.3,182.8 72.1,182.2 74.9,181.7 77.7,181.3 80.5,180.9 83.2,180.6 86.0,180.4 88.8,180.2 91.6,180.1 94.4,180.1 97.2,180.1 100.0,180.3 102.8,180.5 105.6,180.7 108.4,181.0 111.2,181.4 114.0,181.9 116.8,182.4 119.6,183.0 122.4,183.6 125.2,184.3 128.0,185.1 130.8,185.9 133.5,186.7 136.3,187.6 139.1,188.5 141.9,189.4 144.7,190.4 147.5,191.4 150.3,192.4 153.1,193.5 155.9,194.5 158.7,195.6 161.5,196.6 164.3,197.6 167.1,198.7 169.9,199.7 172.7,200.7 175.5,201.7 178.3,202.6 181.1,203.5 183.8,204.4 186.6,205.2 189.4,206.0 192.2,206.8 195.0,207.4 197.8,208.1 200.6,208.6 203.4,209.2 206.2,209.6 209.0,210.0 211.8,210.3 214.6,210.6 217.4,210.8 220.2,210.9 223.0,210.9 225.8,210.9 228.6,210.8 228.6,76.9 225.8,78.1 223.0,79.3 220.2,80.4 217.4,81.4 214.6,82.4 211.8,83.4 209.0,84.3 206.2,85.1 203.4,85.9 200.6,86.6 197.8,87.2 195.0,87.8 192.2,88.3 189.4,88.7 186.6,89.1 183.8,89.4 181.1,89.7 178.3,89.8 175.5,90.0 172.7,90.0 169.9,90.0 167.1,89.9 164.3,89.8 161.5,89.6 158.7,89.3 155.9,89.0 153.1,88.7 150.3,88.3 147.5,87.8 144.7,87.3 141.9,86.7 139.1,86.1 136.3,85.5 133.5,84.8 130.8,84.1 128.0,83.4 125.2,82.6 122.4,81.9 119.6,81.1 116.8,80.2 114.0,79.4 111.2,78.6 108.4,77.7 105.6,76.9 102.8,76.1 100.0,75.2 97.2,74.4 94.4,73.6 91.6,72.8 88.8,72.1 86.0,71.3 83.2,70.6 80.5,69.9 77.7,69.3 74.9,68.7 72.1,68.1 69.3,67.6 66.5,67.1 63.7,66.6 60.9,66.3" stroke="#3987e5" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polygon points="137.7,188.0 147.5,191.4 147.5,87.8 137.7,85.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.35"/>
<polyline points="15.5,248.0 253.0,248.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-green-currentColor)"/>
<polyline points="60.9,248.0 60.9,184.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 3"/>
<text x="60.9" y="270.4" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">a</tspan></text>
<polyline points="228.6,248.0 228.6,210.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 3"/>
<text x="228.6" y="270.4" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">b</tspan></text>
<text x="253.0" y="270.4" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="0.70" dy="0"><tspan font-style="italic">x</tspan></text>
<polyline points="60.9,184.8 63.7,184.1 66.5,183.4 69.3,182.8 72.1,182.2 74.9,181.7 77.7,181.3 80.5,180.9 83.2,180.6 86.0,180.4 88.8,180.2 91.6,180.1 94.4,180.1 97.2,180.1 100.0,180.3 102.8,180.5 105.6,180.7 108.4,181.0 111.2,181.4 114.0,181.9 116.8,182.4 119.6,183.0 122.4,183.6 125.2,184.3 128.0,185.1 130.8,185.9 133.5,186.7 136.3,187.6 139.1,188.5 141.9,189.4 144.7,190.4 147.5,191.4 150.3,192.4 153.1,193.5 155.9,194.5 158.7,195.6 161.5,196.6 164.3,197.6 167.1,198.7 169.9,199.7 172.7,200.7 175.5,201.7 178.3,202.6 181.1,203.5 183.8,204.4 186.6,205.2 189.4,206.0 192.2,206.8 195.0,207.4 197.8,208.1 200.6,208.6 203.4,209.2 206.2,209.6 209.0,210.0 211.8,210.3 214.6,210.6 217.4,210.8 220.2,210.9 223.0,210.9 225.8,210.9 228.6,210.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="228.6,76.9 225.8,78.1 223.0,79.3 220.2,80.4 217.4,81.4 214.6,82.4 211.8,83.4 209.0,84.3 206.2,85.1 203.4,85.9 200.6,86.6 197.8,87.2 195.0,87.8 192.2,88.3 189.4,88.7 186.6,89.1 183.8,89.4 181.1,89.7 178.3,89.8 175.5,90.0 172.7,90.0 169.9,90.0 167.1,89.9 164.3,89.8 161.5,89.6 158.7,89.3 155.9,89.0 153.1,88.7 150.3,88.3 147.5,87.8 144.7,87.3 141.9,86.7 139.1,86.1 136.3,85.5 133.5,84.8 130.8,84.1 128.0,83.4 125.2,82.6 122.4,81.9 119.6,81.1 116.8,80.2 114.0,79.4 111.2,78.6 108.4,77.7 105.6,76.9 102.8,76.1 100.0,75.2 97.2,74.4 94.4,73.6 91.6,72.8 88.8,72.1 86.0,71.3 83.2,70.6 80.5,69.9 77.7,69.3 74.9,68.7 72.1,68.1 69.3,67.6 66.5,67.1 63.7,66.6 60.9,66.3" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="60.9,66.3 60.9,184.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="228.6,210.8 228.6,76.9" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="119.6,183.0 122.4,183.6" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="119.6,81.1 116.8,80.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="228.6,196.8 228.6,143.9" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="60.9,80.3 60.9,125.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<text x="190.1" y="227.2" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">C</tspan><tspan dy="3.6" font-size="9.4">1</tspan></text>
<text x="235.5" y="143.9" fill="#3987e5" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">C</tspan><tspan dy="3.6" font-size="9.4">2</tspan></text>
<text x="92.3" y="59.0" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">C</tspan><tspan dy="3.6" font-size="9.4">3</tspan></text>
<text x="55.3" y="125.5" fill="#3987e5" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">C</tspan><tspan dy="3.6" font-size="9.4">4</tspan></text>
<text x="204.1" y="64.7" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">y</tspan><tspan> = </tspan><tspan font-style="italic">g</tspan><tspan dy="3.4" font-size="8.6">2</tspan><tspan dy="-3.4">(</tspan><tspan font-style="italic">x</tspan><tspan>)</tspan></text>
<text x="99.3" y="230.5" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">y</tspan><tspan> = </tspan><tspan font-style="italic">g</tspan><tspan dy="3.4" font-size="8.6">1</tspan><tspan dy="-3.4">(</tspan><tspan font-style="italic">x</tspan><tspan>)</tspan></text>
<text x="142.6" y="70.4" fill="#d95926" font-size="11" font-weight="700" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">x</tspan><tspan> 고정</tspan></text>
<text x="134.2" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) y 방향으로 단순한 영역</text>
<polygon points="462.5,157.0 462.2,152.1 461.5,147.3 460.4,142.6 459.0,138.1 457.3,133.6 455.3,129.4 453.0,125.4 450.5,121.6 447.9,118.0 445.1,114.6 442.2,111.4 439.3,108.5 436.3,105.7 433.3,103.0 430.4,100.6 427.4,98.2 424.5,95.9 421.7,93.6 418.9,91.4 416.2,89.2 413.4,86.9 410.8,84.6 408.1,82.3 405.4,80.0 402.6,77.6 399.9,75.2 397.0,72.7 394.1,70.3 391.0,67.9 387.8,65.6 384.5,63.5 381.1,61.4 377.5,59.6 373.8,58.0 370.0,56.6 366.2,55.6 362.2,54.9 358.2,54.6 354.2,54.6 350.2,55.1 346.3,56.0 342.5,57.3 338.7,59.1 335.2,61.2 331.8,63.8 328.6,66.7 325.7,69.9 323.0,73.4 320.6,77.1 318.4,81.1 316.6,85.2 314.9,89.4 313.6,93.6 312.4,97.9 311.5,102.2 310.7,106.4 310.1,110.6 309.6,114.6 309.2,118.6 308.8,122.4 308.4,126.1 308.0,129.7 307.6,133.2 307.0,136.6 306.4,139.9 305.6,143.3 304.7,146.6 303.7,150.0 302.6,153.4 301.4,157.0 300.1,160.7 298.8,164.5 297.4,168.5 296.1,172.8 294.8,177.2 293.6,181.7 292.6,186.5 291.8,191.5 291.2,196.5 290.9,201.7 290.9,207.0 291.3,212.2 292.0,217.5 293.1,222.6 294.6,227.6 296.5,232.4 298.8,236.9 301.5,241.1 304.5,245.0 307.9,248.5 311.6,251.5 315.5,254.0 319.6,256.0 323.9,257.5 328.4,258.5 332.9,259.0 337.4,259.0 341.9,258.5 346.4,257.6 350.7,256.3 354.9,254.6 359.0,252.7 362.9,250.5 366.6,248.1 370.0,245.6 373.3,243.0 376.4,240.4 379.4,237.9 382.2,235.4 384.8,233.0 387.4,230.7 389.9,228.6 392.4,226.7 394.8,225.0 397.3,223.4 399.9,222.0 402.5,220.7 405.2,219.5 408.1,218.4 411.0,217.3 414.1,216.2 417.4,215.1 420.7,213.8 424.1,212.4 427.6,210.9 431.1,209.1 434.7,207.1 438.2,204.8 441.6,202.2 444.9,199.3 448.0,196.1 450.9,192.6 453.5,188.8 455.9,184.8 457.9,180.5 459.6,176.1 460.9,171.4 461.8,166.7 462.4,161.9 462.5,157.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polyline points="442.2,111.4 439.3,108.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="328.6,66.7 325.7,69.9" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="290.9,207.0 291.3,212.2" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="399.9,222.0 402.5,220.7" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="373.6,243.0 373.6,56.6" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="5 4"/>
<polyline points="363.0,181.5 363.0,118.5" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-d95926)"/>
<polyline points="384.1,118.5 384.1,181.5" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-d95926)"/>
<text x="331.5" y="150.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.80" dy="0">왼쪽 조각</text>
<text x="419.1" y="150.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.80" dy="0">오른쪽 조각</text>
<text x="373.6" y="277.4" fill="#d95926" font-size="11" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">자른 선은 반대 방향으로 두 번 → 지워진다</text>
<text x="370.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 잘라서 붙이기</text>
<polygon points="601.7,260.2 603.5,256.2 605.1,252.2 606.7,248.1 608.1,243.9 609.3,239.7 610.4,235.5 611.4,231.3 612.3,227.0 613.0,222.7 613.6,218.3 614.0,214.0 614.3,209.6 614.5,205.3 614.5,200.9 614.4,196.5 614.1,192.2 613.7,187.8 613.2,183.5 612.5,179.2 611.7,174.9 610.7,170.6 609.6,166.4 608.4,162.2 607.1,158.1 605.6,154.0 604.0,149.9 602.2,145.9 600.3,141.9 598.3,138.1 596.2,134.2 594.0,130.5 591.6,126.8 589.1,123.2 586.5,119.7 583.8,116.3 581.0,112.9 578.1,109.7 575.1,106.5 572.0,103.5 568.7,100.5 565.4,97.7 562.0,94.9 558.6,92.3 555.0,89.8 551.3,87.4 547.6,85.1 543.8,82.9 540.0,80.9 536.0,79.0 532.1,77.2 528.0,75.5 523.9,74.0 519.8,72.6 515.6,71.3 511.4,70.2 507.2,69.2 502.9,68.3 498.6,67.6 494.2,67.0 489.9,66.5 485.0,66.5 485.0,262.0 601.7,262.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polyline points="601.7,260.2 603.5,256.2 605.1,252.2 606.7,248.1 608.1,243.9 609.3,239.7 610.4,235.5 611.4,231.3 612.3,227.0 613.0,222.7 613.6,218.3 614.0,214.0 614.3,209.6 614.5,205.3 614.5,200.9 614.4,196.5 614.1,192.2 613.7,187.8 613.2,183.5 612.5,179.2 611.7,174.9 610.7,170.6 609.6,166.4 608.4,162.2 607.1,158.1 605.6,154.0 604.0,149.9 602.2,145.9 600.3,141.9 598.3,138.1 596.2,134.2 594.0,130.5 591.6,126.8 589.1,123.2 586.5,119.7 583.8,116.3 581.0,112.9 578.1,109.7 575.1,106.5 572.0,103.5 568.7,100.5 565.4,97.7 562.0,94.9 558.6,92.3 555.0,89.8 551.3,87.4 547.6,85.1 543.8,82.9 540.0,80.9 536.0,79.0 532.1,77.2 528.0,75.5 523.9,74.0 519.8,72.6 515.6,71.3 511.4,70.2 507.2,69.2 502.9,68.3 498.6,67.6 494.2,67.0 489.9,66.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="528.0,75.5 523.9,74.0" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="596.2,134.2 563.0,76.7" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-3987e5)"/>
<polyline points="596.2,134.2 653.8,101.0" stroke="#199e70" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-green-199e70)"/>
<polyline points="591.3,125.8 599.8,120.9 604.7,129.4" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<circle cx="596.2" cy="134.2" r="3.0" fill="currentColor"/>
<text x="559.5" y="66.2" fill="#3987e5" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">l</tspan><tspan> = (</tspan><tspan font-style="italic">dx</tspan><tspan>, </tspan><tspan font-style="italic">dy</tspan><tspan>)</tspan></text>
<text x="649.5" y="127.6" fill="#199e70" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-weight="700">n̂</tspan><tspan> </tspan><tspan font-style="italic">dl</tspan></text>
<text x="649.5" y="145.1" fill="#199e70" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan>= (</tspan><tspan font-style="italic">dy</tspan><tspan>, −</tspan><tspan font-style="italic">dx</tspan><tspan>)</tspan></text>
<text x="530.5" y="213.0" fill="#3987e5" font-size="15" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">D</tspan></text>
<text x="593.5" y="277.4" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.80" dy="0">영역은 늘 왼쪽, 바깥은 오른쪽</text>
<text x="590.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(c) 접선과 바깥 법선</text>
</svg>
<figcaption><b>그림 10</b> — (a) 아래 곡선과 위 곡선 사이의 영역. 테두리를 반시계로 돌면 <i>C</i><sub>1</sub> 은 오른쪽으로, <i>C</i><sub>3</sub> 은 왼쪽으로 지나가고, 세로변 <i>C</i><sub>2</sub>, <i>C</i><sub>4</sub> 에서는 <i>dx</i> = 0 이다. 칠한 띠는 <i>x</i> 를 고정하고 <i>y</i> 로 적분하는 한 줄이다. (b) 영역을 자르면 자른 선을 두 조각이 반대 방향으로 한 번씩 지나가 선적분이 지워진다. (c) 반시계로 돌 때 접선 <i>d</i><b>l</b> 을 시계 방향으로 90° 돌리면 바깥 법선이 된다.</figcaption>
</figure></div>

**1단계 — $P$ 쪽.** 영역이 $y$ 방향으로 단순하다고 하자. 즉 $a \le x \le b$ 이고, 각 $x$ 에서 $y$ 는 아래 곡선 $g_1(x)$ 부터 위 곡선 $g_2(x)$ 까지다.

우변의 이중적분은 $y$ 부터 적분한다. **$x$ 를 고정하면 $y$ 에 대한 적분은 정확히 미적분학의 기본정리다.**

$$\iint_D \frac{\partial P}{\partial y}\,dx\,dy = \int_a^b\left[\int_{g_1(x)}^{g_2(x)}\frac{\partial P}{\partial y}\,dy\right]dx = \int_a^b\Big[P\big(x, g_2(x)\big) - P\big(x, g_1(x)\big)\Big]dx$$

좌변의 선적분 $\oint P\,dx$ 는 테두리 네 조각으로 나눠 계산한다.

| 조각 | 위치 | 방향 | $\int P\,dx$ |
|---|---|---|---|
| $C_1$ | 아래 곡선 $y = g_1(x)$ | $x$: $a \to b$ | $\int_a^b P(x, g_1(x))\,dx$ |
| $C_2$ | 오른쪽 세로변 $x = b$ | 위로 | $0$ ($x$ 가 변하지 않으니 $dx = 0$) |
| $C_3$ | 위 곡선 $y = g_2(x)$ | $x$: $b \to a$ | $\int_b^a P(x, g_2(x))\,dx = -\int_a^b P(x, g_2(x))\,dx$ |
| $C_4$ | 왼쪽 세로변 $x = a$ | 아래로 | $0$ |

반시계로 돌기 때문에 위 곡선은 오른쪽에서 왼쪽으로 지나간다. 그래서 $C_3$ 에 $-$ 부호가 붙는다. 다 더하면

$$\oint_C P\,dx = \int_a^b\Big[P\big(x, g_1(x)\big) - P\big(x, g_2(x)\big)\Big]dx = -\iint_D \frac{\partial P}{\partial y}\,dx\,dy$$

**2단계 — $Q$ 쪽.** 이번에는 영역을 $x$ 방향으로 단순하게 본다. $c \le y \le d$ 이고, 각 $y$ 에서 $x$ 는 왼쪽 곡선 $h_1(y)$ 부터 오른쪽 곡선 $h_2(y)$ 까지다. 똑같이 $x$ 부터 적분하면

$$\iint_D \frac{\partial Q}{\partial x}\,dx\,dy = \int_c^d\Big[Q\big(h_2(y), y\big) - Q\big(h_1(y), y\big)\Big]dy$$

선적분 $\oint Q\,dy$ 에서는 가로변이 $dy = 0$ 이라 빠진다. 반시계로 돌면 오른쪽 곡선은 **위로**($y$: $c \to d$), 왼쪽 곡선은 **아래로**($y$: $d \to c$) 지나간다. 그래서

$$\oint_C Q\,dy = \int_c^d Q\big(h_2(y), y\big)\,dy - \int_c^d Q\big(h_1(y), y\big)\,dy = +\iint_D \frac{\partial Q}{\partial x}\,dx\,dy$$

1단계는 $-$, 2단계는 $+$ 다. **부호 차이는 도는 방향에서 온다.** 반시계로 돌면 위쪽 변은 $-x$ 방향이지만 오른쪽 변은 $+y$ 방향이다. 원이나 직사각형처럼 두 방향으로 모두 단순한 영역이면 두 결과를 더해 Green 정리가 된다.

**영역이 복잡하면 잘라서 붙인다.** 영역을 여러 조각으로 자르면 각 조각마다 Green 정리가 성립한다. 조각들을 다시 더할 때, 자른 선은 이웃한 두 조각이 **서로 반대 방향으로** 한 번씩 지나가므로 선적분이 지워진다. 바깥 테두리만 남는다.

**중요** — "안쪽 경계의 기여는 서로 지워지고 바깥 테두리만 남는다." 이 생각이 발산 정리와 Stokes 정리에서 그대로 다시 쓰인다.
{: .notice--danger}

#### Green 정리의 두 얼굴

우변의 피적분 함수를 다시 보자. $\mathbf{F} = P\,\hat{x} + Q\,\hat{y}$ 라 두면 $\partial Q/\partial x - \partial P/\partial y$ 는 $\nabla\times\mathbf{F}$ 의 $z$ 성분이다(§4의 행렬식에서 $F_z = 0$ 이고 $z$ 의존성이 없을 때). 좌변의 $P\,dx + Q\,dy$ 는 $\mathbf{F}\cdot d\mathbf{l}$ 이다. 그래서 Green 정리는 이렇게도 쓸 수 있다.

$$\oint_C \mathbf{F}\cdot d\mathbf{l} = \iint_D (\nabla\times\mathbf{F})\cdot\hat{z}\;dx\,dy \qquad \text{(접선형)}$$

§4에서 curl을 "단위 넓이당 순환"이라 했다. 그것을 영역 전체에 대해 더하면 테두리를 한 바퀴 도는 순환이 된다는 말이다.

같은 정리에서 **법선형**도 나온다. 테두리를 반시계로 돌 때 접선 변위가 $d\mathbf{l} = (dx, dy)$ 이면, 이것을 시계 방향으로 $90^\circ$ 돌린 $(dy, -dx)$ 가 바깥을 향하는 법선이다. 영역이 왼쪽에 있으니 바깥은 오른쪽이기 때문이다. 즉 $\hat{\mathbf{n}}\,dl = dy\,\hat{x} - dx\,\hat{y}$ 다. 이제 $\mathbf{F} = F_x\hat{x} + F_y\hat{y}$ 가 테두리를 뚫고 나가는 양을 계산하면

$$\oint_C \mathbf{F}\cdot\hat{\mathbf{n}}\,dl = \oint_C \big(-F_y\,dx + F_x\,dy\big)$$

Green 정리에서 $P = -F_y$, $Q = F_x$ 로 놓은 것과 같다.

$$\oint_C \mathbf{F}\cdot\hat{\mathbf{n}}\,dl = \iint_D\left(\frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y}\right)dx\,dy = \iint_D (\nabla\cdot\mathbf{F})\,dx\,dy \qquad \text{(법선형)}$$

**2차원 발산 정리**다. 하나의 Green 정리가 접선 성분으로 읽으면 curl의 정리, 법선 성분으로 읽으면 divergence의 정리가 된다. 아래의 Stokes 정리와 발산 정리는 각각 이 두 얼굴을 3차원으로 옮긴 것이다.

### Green 정리에서 gradient 정리로

$$\bbox[6px, border: 2px solid #4da3ff]{\int_a^b (\nabla T)\cdot d\mathbf{l} = T(b) - T(a)}$$

솔직히 말하면 **이 정리는 Green 정리까지 갈 필요가 없다.** 곡선은 1차원이라 미적분학의 기본정리를 곡선 위에 그대로 옮기면 끝난다. 곡선을 매개변수 $t$ 로 $\mathbf{r}(t)$ ($t_a \le t \le t_b$) 라 쓰자. §2의 $dT = \nabla T\cdot d\mathbf{l}$ 에서 $d\mathbf{l} = (d\mathbf{r}/dt)\,dt$ 이므로

$$\frac{d}{dt}T\big(\mathbf{r}(t)\big) = \nabla T\cdot\frac{d\mathbf{r}}{dt}$$

이것을 $t_a$ 부터 $t_b$ 까지 적분하면 좌변은 미적분학의 기본정리로 $T(b) - T(a)$ 가 되고, 우변은 $\int (\nabla T)\cdot d\mathbf{l}$ 이 된다. 끝이다.

**Green 정리가 보태 주는 것은 닫힌 경로 쪽이다.** 출발점과 도착점이 같은 닫힌 경로라면 gradient 정리는 $\oint\nabla T\cdot d\mathbf{l} = 0$ 이라고 말한다. Green 정리로도 같은 결과가 나온다. $P = \partial T/\partial x$, $Q = \partial T/\partial y$ 로 놓으면

$$\oint_C \nabla T\cdot d\mathbf{l} = \iint_D\left(\frac{\partial^2 T}{\partial x\,\partial y} - \frac{\partial^2 T}{\partial y\,\partial x}\right)dx\,dy = 0$$

편미분 순서를 바꿔도 같기 때문이다. 이것이 §6의 $\nabla\times(\nabla T) = 0$ 의 적분판이다.

중요한 것은 **반대 방향**이다. 어떤 장 $\mathbf{F}$ 가 영역 전체에서 $\nabla\times\mathbf{F} = 0$ 이면, Green 정리에 의해 그 안의 모든 닫힌 경로에서 $\oint\mathbf{F}\cdot d\mathbf{l} = 0$ 이다. 그러면 두 점 사이의 선적분은 경로에 상관없이 같다. 두 경로를 이어 붙이면 닫힌 경로가 되기 때문이다. 그래서 한 점 $\mathbf{r}_0$ 을 정해 두고

$$T(\mathbf{r}) \equiv \int_{\mathbf{r}_0}^{\mathbf{r}}\mathbf{F}\cdot d\mathbf{l}$$

로 정의하면 이 값이 경로와 상관없이 잘 정해진다. 끝점을 $d\mathbf{l}$ 만큼 옮기면 $T$ 는 $dT = \mathbf{F}\cdot d\mathbf{l}$ 만큼 변한다. §2의 $dT = \nabla T\cdot d\mathbf{l}$ 과 비교하면 $\mathbf{F} = \nabla T$ 다. **"curl이 0이면 어떤 스칼라의 gradient로 쓸 수 있다"**(§6)의 근거가 바로 이것이다. 정전기학의 $\mathbf{E} = -\nabla V$ 가 여기서 나온다. 3차원의 닫힌 경로에서는 같은 논리에 Green 정리 대신 아래의 Stokes 정리를 쓴다.

**참고** — 단, 영역에 구멍이 없어야 한다. $\mathbf{F} = (-y\,\hat{x} + x\,\hat{y})/(x^2+y^2)$ 는 원점만 빼면 어디서나 curl이 0이지만, 원점을 감는 원을 따라 돌면 $\oint\mathbf{F}\cdot d\mathbf{l} = 2\pi$ 다. 원점이라는 구멍을 감싸는 경로에는 Green 정리를 쓸 수 없기 때문이다. 이 장은 무한 직선 도선이 만드는 자기장과 같은 꼴이다. 도선 밖에서 curl은 0인데, 도선을 감고 돌면 순환이 $\mu_0 I$ 다(5.3.3).
{: .notice--info}

### Green 정리에서 발산 정리로

$$\bbox[6px, border: 2px solid #ff6b6b]{\int_V (\nabla\cdot\mathbf{F})\,d\tau = \oint_S \mathbf{F}\cdot d\mathbf{a}} \quad \text{(발산 정리)}$$

$S$ 는 부피 $V$ 를 감싸는 닫힌 면이고, $d\mathbf{a}$ 는 바깥을 향한다. Green 정리의 법선형을 한 차원 올린 모양이다. 증명도 Green 정리 1단계를 **한 차원 올려 그대로** 반복한다.

$\nabla\cdot\mathbf{F} = \partial F_x/\partial x + \partial F_y/\partial y + \partial F_z/\partial z$ 이므로, 세 항을 하나씩 보이면 된다. $z$ 항부터 하자.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 450" width="100%" role="img" aria-label="그림 11 — z 방향으로 단순한 부피. 윗면의 작은 조각과 아랫면의 작은 조각은 바닥에 같은 그림자 dx dy 를 드리운다. da 의 z 성분은 그 그림자의 넓이이므로 윗면에서는 +dx dy, 아랫면에서는 바깥 법선이 아래를 향해 −dx dy 다. 옆면은 법선이 수평이라 z 성분이 0 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-divthm-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-divthm-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-divthm-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="433.6,350.0 436.3,348.1 438.6,346.1 440.5,344.0 442.0,341.9 443.1,339.7 443.8,337.5 444.1,335.2 444.0,332.9 443.4,330.5 442.5,328.1 441.2,325.7 439.4,323.3 437.3,320.8 434.8,318.4 431.9,316.0 428.6,313.5 424.9,311.1 420.9,308.7 416.6,306.4 411.9,304.1 406.9,301.8 401.6,299.6 396.0,297.4 390.1,295.3 384.0,293.3 377.6,291.3 371.0,289.4 364.2,287.6 357.2,285.9 350.0,284.3 342.7,282.8 335.2,281.4 327.6,280.1 320.0,278.9 312.3,277.8 304.5,276.8 296.7,275.9 288.9,275.2 281.1,274.6 273.3,274.1 265.7,273.7 258.1,273.5 250.5,273.4 243.2,273.4 235.9,273.6 228.8,273.9 221.9,274.3 215.2,274.8 208.7,275.4 202.5,276.2 196.5,277.1 190.8,278.1 185.3,279.2 180.2,280.5 175.4,281.8 170.9,283.3 166.7,284.8 162.9,286.5 159.5,288.2 156.4,290.0 153.7,291.9 151.4,293.9 149.5,296.0 148.0,298.1 146.9,300.3 146.2,302.5 145.9,304.8 146.0,307.1 146.6,309.5 147.5,311.9 148.8,314.3 150.6,316.7 152.7,319.2 155.2,321.6 158.1,324.0 161.4,326.5 165.1,328.9 169.1,331.3 173.4,333.6 178.1,335.9 183.1,338.2 188.4,340.4 194.0,342.6 199.9,344.7 206.0,346.7 212.4,348.7 219.0,350.6 225.8,352.4 232.8,354.1 240.0,355.7 247.3,357.2 254.8,358.6 262.4,359.9 270.0,361.1 277.7,362.2 285.5,363.2 293.3,364.1 301.1,364.8 308.9,365.4 316.7,365.9 324.3,366.3 331.9,366.5 339.5,366.6 346.8,366.6 354.1,366.4 361.2,366.1 368.1,365.7 374.8,365.2 381.3,364.6 387.5,363.8 393.5,362.9 399.2,361.9 404.7,360.8 409.8,359.5 414.6,358.2 419.1,356.7 423.3,355.2 427.1,353.5 430.5,351.8 433.6,350.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="currentColor" fill-opacity="0.07" stroke-dasharray="4 3"/>
<polygon points="237.5,301.1 265.3,307.1 281.3,296.7 253.5,290.7" stroke="#199e70" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.35"/>
<polyline points="444.1,223.3 444.0,221.8 443.6,220.4 443.0,219.0 442.2,217.7 441.2,216.4 440.0,215.2 438.5,214.0 436.8,212.8 434.9,211.7 432.7,210.6 430.4,209.6 427.8,208.6 425.1,207.6 422.1,206.6 419.0,205.7 415.6,204.9 412.1,204.0 408.4,203.2 404.5,202.4 400.4,201.6 396.2,200.9 391.8,200.2 387.3,199.5 382.6,198.9 377.8,198.2 372.9,197.6 367.8,197.1 362.7,196.5 357.4,196.0 352.0,195.5 346.6,195.0 341.1,194.6 335.5,194.1 329.8,193.8 324.1,193.4 318.3,193.1 312.5,192.8 306.7,192.5 300.9,192.3 295.0,192.1 289.1,192.0 283.3,191.9 277.5,191.8 271.7,191.8 265.9,191.9 260.2,191.9 254.5,192.1 248.9,192.3 243.4,192.6 237.9,192.9 232.6,193.3 227.3,193.7 222.2,194.2 217.1,194.8 212.2,195.5 207.4,196.2 202.7,197.0 198.2,197.9 193.8,198.8 189.6,199.8 185.5,200.9 181.6,202.1 177.9,203.3 174.4,204.7 171.0,206.1 167.9,207.5 164.9,209.1 162.2,210.7 159.6,212.4 157.3,214.1 155.1,215.9 153.2,217.8 151.5,219.7 150.0,221.7 148.8,223.7 147.8,225.8 147.0,227.9 146.4,230.1 146.0,232.3 145.9,234.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="4 3"/>
<polygon points="237.5,226.1 265.3,230.6 281.3,217.3 253.5,212.8" stroke="#d95926" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.25" stroke-dasharray="3 2"/>
<polyline points="237.5,98.8 237.5,301.1" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="2 3"/>
<polyline points="265.3,99.5 265.3,307.1" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="2 3"/>
<polyline points="281.3,85.6 281.3,296.7" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="2 3"/>
<polyline points="253.5,84.9 253.5,290.7" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="2 3"/>
<polygon points="145.9,234.5 146.0,236.8 146.4,239.0 147.0,241.3 147.8,243.6 148.8,245.9 150.0,248.1 151.5,250.4 153.2,252.7 155.1,254.9 157.3,257.1 159.6,259.3 162.2,261.4 164.9,263.5 167.9,265.5 171.0,267.5 174.4,269.4 177.9,271.2 181.6,273.0 185.5,274.7 189.6,276.3 193.8,277.8 198.2,279.2 202.7,280.5 207.4,281.8 212.2,282.9 217.1,283.9 222.2,284.8 227.3,285.6 232.6,286.3 238.0,286.9 243.4,287.3 248.9,287.7 254.5,287.9 260.2,288.0 265.9,288.1 271.7,287.9 277.5,287.7 283.3,287.4 289.1,286.9 295.0,286.4 300.9,285.7 306.7,285.0 312.5,284.1 318.3,283.2 324.1,282.1 329.8,281.0 335.5,279.8 341.1,278.5 346.6,277.1 352.1,275.7 357.4,274.2 362.7,272.6 367.8,271.0 372.9,269.3 377.8,267.6 382.6,265.9 387.3,264.1 391.8,262.2 396.2,260.4 400.4,258.5 404.5,256.7 408.4,254.8 412.1,252.9 415.6,251.0 419.0,249.1 422.1,247.2 425.1,245.3 427.8,243.5 430.4,241.6 432.7,239.8 434.9,238.0 436.8,236.2 438.5,234.5 440.0,232.8 441.2,231.1 442.2,229.5 443.0,227.8 443.6,226.3 444.0,224.8 444.1,223.3 444.1,149.5 444.0,152.4 443.6,155.2 443.0,157.8 442.2,160.4 441.2,162.9 440.0,165.3 438.5,167.5 436.8,169.7 434.9,171.7 432.7,173.6 430.4,175.4 427.8,177.0 425.1,178.5 422.1,179.9 419.0,181.1 415.6,182.2 412.1,183.2 408.4,184.0 404.5,184.7 400.4,185.3 396.2,185.7 391.8,186.0 387.3,186.1 382.6,186.1 377.8,186.0 372.9,185.7 367.8,185.4 362.7,184.9 357.4,184.2 352.1,183.5 346.6,182.7 341.1,181.8 335.5,180.8 329.8,179.7 324.1,178.5 318.3,177.3 312.5,176.1 306.7,174.8 300.9,173.4 295.0,172.1 289.1,170.7 283.3,169.3 277.5,167.9 271.7,166.5 265.9,165.2 260.2,163.8 254.5,162.5 248.9,161.3 243.4,160.0 238.0,158.9 232.6,157.7 227.3,156.6 222.2,155.6 217.1,154.6 212.2,153.6 207.4,152.7 202.7,151.8 198.2,151.0 193.8,150.1 189.6,149.3 185.5,148.5 181.6,147.8 177.9,147.0 174.4,146.2 171.0,145.4 167.9,144.6 164.9,143.7 162.2,142.9 159.6,142.0 157.3,141.1 155.1,140.1 153.2,139.1 151.5,138.0 150.0,136.9 148.8,135.8 147.8,134.6 147.0,133.3 146.4,132.0 146.0,130.6 145.9,129.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.07"/>
<polygon points="433.6,172.9 436.3,170.3 438.6,167.4 440.5,164.4 442.0,161.1 443.1,157.7 443.8,154.1 444.1,150.3 444.0,146.4 443.4,142.4 442.5,138.2 441.2,133.9 439.4,129.5 437.3,125.1 434.8,120.6 431.9,116.0 428.6,111.5 424.9,107.0 420.9,102.6 416.6,98.2 411.9,94.0 406.9,89.9 401.6,85.9 396.0,82.2 390.1,78.6 384.0,75.4 377.6,72.4 371.0,69.7 364.2,67.3 357.2,65.2 350.0,63.5 342.7,62.1 335.2,61.0 327.6,60.3 320.0,59.9 312.3,59.9 304.5,60.1 296.7,60.7 288.9,61.5 281.1,62.6 273.3,64.0 265.7,65.6 258.1,67.3 250.5,69.3 243.2,71.4 235.9,73.7 228.8,76.0 221.9,78.5 215.2,81.0 208.7,83.6 202.5,86.3 196.5,89.0 190.8,91.7 185.3,94.4 180.2,97.1 175.4,99.8 170.9,102.5 166.7,105.2 162.9,107.8 159.5,110.4 156.4,112.9 153.7,115.4 151.4,117.8 149.5,120.2 148.0,122.4 146.9,124.6 146.2,126.7 145.9,128.7 146.0,130.7 146.6,132.5 147.5,134.2 148.8,135.8 150.6,137.4 152.7,138.8 155.2,140.1 158.1,141.4 161.4,142.6 165.1,143.8 169.1,144.9 173.4,146.0 178.1,147.0 183.1,148.0 188.4,149.1 194.0,150.2 199.9,151.3 206.0,152.4 212.4,153.7 219.0,155.0 225.8,156.3 232.8,157.8 240.0,159.3 247.3,160.9 254.8,162.6 262.4,164.3 270.0,166.1 277.7,168.0 285.5,169.8 293.3,171.7 301.1,173.5 308.9,175.3 316.7,177.0 324.3,178.6 331.9,180.1 339.5,181.5 346.8,182.7 354.1,183.8 361.2,184.7 368.1,185.4 374.8,185.8 381.3,186.1 387.5,186.1 393.5,185.9 399.2,185.4 404.7,184.7 409.8,183.7 414.6,182.5 419.1,181.1 423.3,179.4 427.1,177.4 430.5,175.3 433.6,172.9" stroke="#199e70" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.13"/>
<polyline points="145.9,234.5 146.0,236.8 146.4,239.0 147.0,241.3 147.8,243.6 148.8,245.9 150.0,248.1 151.5,250.4 153.2,252.7 155.1,254.9 157.3,257.1 159.6,259.3 162.2,261.4 164.9,263.5 167.9,265.5 171.0,267.5 174.4,269.4 177.9,271.2 181.6,273.0 185.5,274.7 189.6,276.3 193.8,277.8 198.2,279.2 202.7,280.5 207.4,281.8 212.2,282.9 217.1,283.9 222.2,284.8 227.3,285.6 232.6,286.3 238.0,286.9 243.4,287.3 248.9,287.7 254.5,287.9 260.2,288.0 265.9,288.1 271.7,287.9 277.5,287.7 283.3,287.4 289.1,286.9 295.0,286.4 300.9,285.7 306.7,285.0 312.5,284.1 318.3,283.2 324.1,282.1 329.8,281.0 335.5,279.8 341.1,278.5 346.6,277.1 352.1,275.7 357.4,274.2 362.7,272.6 367.8,271.0 372.9,269.3 377.8,267.6 382.6,265.9 387.3,264.1 391.8,262.2 396.2,260.4 400.4,258.5 404.5,256.7 408.4,254.8 412.1,252.9 415.6,251.0 419.0,249.1 422.1,247.2 425.1,245.3 427.8,243.5 430.4,241.6 432.7,239.8 434.9,238.0 436.8,236.2 438.5,234.5 440.0,232.8 441.2,231.1 442.2,229.5 443.0,227.8 443.6,226.3 444.0,224.8 444.1,223.3" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none"/>
<polyline points="444.1,223.3 444.1,149.5" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none"/>
<polyline points="145.9,234.5 145.9,129.2" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none"/>
<polygon points="237.5,98.8 265.3,99.5 281.3,85.6 253.5,84.9" stroke="#199e70" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.45"/>
<polyline points="259.4,91.9 243.6,24.3" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-divthm-199e70)"/>
<text x="251.6" y="22.3" fill="#199e70" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan><tspan> — 바깥 법선이 위로</tspan></text>
<polyline points="259.4,221.8 264.5,271.2" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-divthm-d95926)"/>
<polygon points="431.6,222.1 444.0,211.1 444.0,181.4 431.6,192.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.25"/>
<polyline points="437.8,201.8 497.8,211.2" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-divthm-currentColor)"/>
<text x="507.8" y="216.2" fill="currentColor" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0">옆면 — 법선이 수평</text>
<text x="456.5" y="105.6" fill="#199e70" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan>윗면 </tspan><tspan font-style="italic">z</tspan><tspan> = </tspan><tspan font-style="italic">f</tspan><tspan dy="3.6" font-size="9.4">2</tspan><tspan dy="-3.6">(</tspan><tspan font-style="italic">x</tspan><tspan>, </tspan><tspan font-style="italic">y</tspan><tspan>)</tspan></text>
<text x="134.9" y="233.0" fill="#d95926" font-size="13" font-weight="600" text-anchor="end" opacity="1.00" dy="0"><tspan>아랫면 </tspan><tspan font-style="italic">z</tspan><tspan> = </tspan><tspan font-style="italic">f</tspan><tspan dy="3.6" font-size="9.4">1</tspan><tspan dy="-3.6">(</tspan><tspan font-style="italic">x</tspan><tspan>, </tspan><tspan font-style="italic">y</tspan><tspan>)</tspan></text>
<text x="250.5" y="261.2" fill="#d95926" font-size="12" font-weight="600" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan><tspan> — 아래로</tspan></text>
<text x="273.3" y="319.1" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">dx dy</tspan></text>
<text x="175.9" y="368.3" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="0.80" dy="0"><tspan>그림자 </tspan><tspan font-style="italic">D</tspan></text>
</svg>
<figcaption><b>그림 11</b> — <i>z</i> 방향으로 단순한 부피. 윗면의 작은 조각과 아랫면의 작은 조각은 바닥에 같은 그림자 <i>dx dy</i> 를 드리운다. <i>d</i><b>a</b> 의 <i>z</i> 성분은 그 그림자의 넓이이므로 윗면에서는 +<i>dx dy</i>, 아랫면에서는 바깥 법선이 아래를 향해 −<i>dx dy</i> 다. 옆면은 법선이 수평이라 <i>z</i> 성분이 0 이다.</figcaption>
</figure></div>

부피가 $z$ 방향으로 단순하다고 하자. 즉 $xy$ 평면에 비친 그림자 $D$ 위의 각 점 $(x, y)$ 에서 $z$ 가 아랫면 $f_1(x,y)$ 부터 윗면 $f_2(x,y)$ 까지다.

**부피 쪽.** $z$ 부터 적분한다. $(x,y)$ 를 고정하면 다시 미적분학의 기본정리다.

$$\int_V \frac{\partial F_z}{\partial z}\,d\tau = \iint_D\left[\int_{f_1}^{f_2}\frac{\partial F_z}{\partial z}\,dz\right]dx\,dy = \iint_D\Big[F_z\big(x,y,f_2\big) - F_z\big(x,y,f_1\big)\Big]dx\,dy$$

**면 쪽.** $\oint F_z\,\hat{z}\cdot d\mathbf{a}$ 를 면 세 부분으로 나눈다. 여기서 쓰는 사실은 하나다. **$d\mathbf{a}$ 의 $z$ 성분은 그 면 조각을 $xy$ 평면에 비춘 그림자의 넓이다.** 넓이 $da$ 인 평평한 조각이 기울어져 있으면, 그림자는 기운 각의 코사인만큼 줄어든다. 그 코사인이 바로 법선의 $z$ 성분이다.

- **윗면**: 바깥 법선이 위를 향하므로 $\hat{z}\cdot d\mathbf{a} = +dx\,dy$
- **아랫면**: 바깥 법선이 아래를 향하므로 $\hat{z}\cdot d\mathbf{a} = -dx\,dy$
- **옆면**: 법선이 수평이므로 $\hat{z}\cdot d\mathbf{a} = 0$

$$\oint_S F_z\,\hat{z}\cdot d\mathbf{a} = \iint_D F_z\big(x,y,f_2\big)\,dx\,dy - \iint_D F_z\big(x,y,f_1\big)\,dx\,dy$$

부피 쪽과 정확히 같다. Green 정리 1단계의 "위 곡선 − 아래 곡선, 세로변은 기여 0"이 "윗면 − 아랫면, 옆면은 기여 0"으로 바뀌었을 뿐이다.

$x$ 항과 $y$ 항도 부피를 $x$ 방향, $y$ 방향으로 단순하게 보고 똑같이 하면 된다. 셋을 더하면 발산 정리다. 부피가 복잡하면 잘게 자른다. 이웃한 두 조각이 맞닿은 면에서는 바깥 법선이 서로 반대라 유량이 지워지고, 바깥 껍질만 남는다.

### Green 정리에서 Stokes 정리로

$$\bbox[6px, border: 2px solid #ff6b6b]{\int_S (\nabla\times\mathbf{F})\cdot d\mathbf{a} = \oint_P \mathbf{F}\cdot d\mathbf{l}} \quad \text{(Stokes 정리)}$$

$S$ 는 테두리가 $P$ 인 열린 곡면이고, $d\mathbf{a}$ 와 $P$ 의 방향은 오른손 규칙으로 짝지어진다(§7).

**곡면이 평평하면 이미 끝났다.** $S$ 가 $xy$ 평면 위에 놓여 있으면 $d\mathbf{a} = \hat{z}\,dx\,dy$ 이고, Stokes 정리는 Green 정리의 접선형 그 자체다.

**곡면이 휘어 있으면, 직관적으로는** 곡면을 아주 작은 조각들로 나눈다. 조각 하나하나는 거의 평평하므로 각 조각에 Green 정리를 쓸 수 있다. 조각 테두리의 순환은 $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\Delta a$ 다. 이것을 모든 조각에 대해 더하면, 이웃한 조각이 공유하는 변은 서로 반대 방향으로 지나가 지워지고 바깥 테두리 $P$ 만 남는다. Green 정리의 "잘라서 붙이기"를 곡면 위에서 한 것이다.

**정확하게는** 곡면을 평평한 영역으로 펴서 Green 정리를 쓴다. 곡면 위의 점을 두 매개변수 $(u, v)$ 로 나타내자. $\mathbf{r} = \mathbf{r}(u, v)$ 이고, $(u, v)$ 는 $uv$ 평면의 영역 $D$ 를 움직인다. $D$ 의 테두리를 반시계로 돌면 그 상이 곡면의 테두리 $P$ 를 돈다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="100%" role="img" aria-label="그림 12 — 왼쪽 uv 평면의 영역 D 가 r(u, v) 로 휘어진 곡면 S 가 되고, D 의 반시계 테두리는 S 의 테두리 P 가 된다. 작은 직사각형 du dv 는 곡면 위의 작은 평행사변형이 되는데, 두 변이 ru du 와 rv dv 이므로 넓이 벡터는 (ru × rv) du dv 다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-stokes-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-stokes-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-stokes-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker><marker id="ah-stokes-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><clipPath id="clip-stokes-1"><polygon points="602.5,179.9 605.2,177.4 607.5,174.7 609.3,172.1 610.7,169.3 611.5,166.6 611.9,163.8 611.8,161.0 611.3,158.3 610.4,155.7 609.2,153.1 607.7,150.6 606.0,148.2 604.1,145.9 601.9,143.7 599.7,141.6 597.4,139.6 595.0,137.7 592.5,136.0 590.0,134.3 587.4,132.6 584.8,131.1 582.1,129.6 579.4,128.2 576.5,126.9 573.5,125.6 570.4,124.4 567.0,123.2 563.5,122.1 559.7,121.1 555.7,120.2 551.3,119.3 546.8,118.5 541.9,117.7 536.8,117.1 531.4,116.6 525.9,116.1 520.1,115.8 514.2,115.6 508.3,115.5 502.2,115.5 496.2,115.7 490.2,116.0 484.4,116.4 478.6,116.9 473.1,117.6 467.7,118.4 462.6,119.3 457.8,120.3 453.2,121.5 448.9,122.7 444.9,124.1 441.1,125.5 437.6,127.0 434.3,128.6 431.1,130.2 428.2,132.0 425.3,133.7 422.6,135.6 419.9,137.6 417.3,139.6 414.8,141.7 412.3,144.0 409.9,146.3 407.5,148.8 405.2,151.3 403.0,154.0 400.9,156.8 398.9,159.8 397.2,162.8 395.8,165.9 394.6,169.1 393.8,172.4 393.3,175.7 393.2,178.9 393.6,182.2 394.5,185.3 395.8,188.3 397.7,191.2 400.0,193.9 402.8,196.4 406.1,198.6 409.7,200.6 413.8,202.3 418.2,203.7 422.9,204.8 427.9,205.6 433.1,206.2 438.4,206.6 443.8,206.7 449.3,206.6 454.9,206.4 460.4,206.0 465.9,205.5 471.3,205.0 476.7,204.4 482.0,203.8 487.2,203.2 492.4,202.6 497.6,202.0 502.7,201.5 507.9,201.0 513.0,200.6 518.2,200.1 523.5,199.7 528.8,199.3 534.2,198.8 539.6,198.3 545.1,197.7 550.6,197.1 556.1,196.3 561.6,195.4 567.0,194.4 572.3,193.2 577.5,191.8 582.4,190.2 587.1,188.5 591.5,186.6 595.6,184.5 599.2,182.2 602.5,179.9"/></clipPath></defs>
<polyline points="40.3,272.1 252.4,272.1" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-stokes-currentColor)"/>
<polyline points="40.3,272.1 40.3,22.1" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-stokes-currentColor)"/>
<text x="252.4" y="294.8" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">u</tspan></text>
<text x="28.9" y="29.7" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">v</tspan></text>
<polygon points="224.1,158.5 223.9,154.0 223.4,149.5 222.5,145.2 221.3,140.9 219.8,136.7 218.0,132.7 216.0,128.9 213.7,125.3 211.3,121.9 208.7,118.7 206.0,115.7 203.1,112.9 200.3,110.2 197.3,107.8 194.4,105.4 191.4,103.2 188.4,101.1 185.4,99.0 182.5,97.0 179.5,95.1 176.5,93.2 173.4,91.3 170.3,89.5 167.2,87.7 163.9,86.0 160.6,84.3 157.2,82.8 153.7,81.3 150.1,80.0 146.4,78.9 142.5,78.1 138.7,77.4 134.7,77.1 130.7,77.0 126.7,77.3 122.7,77.9 118.7,78.9 114.9,80.3 111.1,82.0 107.5,84.1 104.1,86.5 100.8,89.2 97.8,92.3 95.1,95.5 92.6,99.1 90.4,102.8 88.4,106.6 86.7,110.6 85.2,114.6 84.0,118.7 83.0,122.8 82.2,126.9 81.6,131.0 81.1,135.1 80.8,139.1 80.5,143.0 80.3,146.9 80.2,150.8 80.2,154.7 80.2,158.5 80.2,162.3 80.2,166.2 80.3,170.0 80.5,174.0 80.8,177.9 81.1,181.9 81.6,186.0 82.2,190.0 83.0,194.1 84.0,198.3 85.2,202.4 86.7,206.4 88.4,210.4 90.4,214.2 92.6,217.9 95.1,221.4 97.8,224.7 100.8,227.7 104.1,230.5 107.5,232.9 111.1,235.0 114.9,236.7 118.7,238.0 122.7,239.0 126.7,239.7 130.7,240.0 134.7,239.9 138.7,239.6 142.5,238.9 146.4,238.0 150.1,236.9 153.7,235.6 157.2,234.2 160.6,232.6 163.9,231.0 167.2,229.2 170.3,227.5 173.4,225.6 176.5,223.8 179.5,221.9 182.5,219.9 185.4,217.9 188.4,215.9 191.4,213.8 194.4,211.6 197.3,209.2 200.3,206.7 203.1,204.1 206.0,201.3 208.7,198.3 211.3,195.0 213.7,191.6 216.0,188.0 218.0,184.2 219.8,180.2 221.3,176.1 222.5,171.8 223.4,167.4 223.9,163.0 224.1,158.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polyline points="182.5,97.0 179.5,95.1" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polyline points="80.2,154.7 80.2,158.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polyline points="176.5,223.8 179.5,221.9" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polygon points="135.0,177.4 163.8,177.4 163.8,148.6 135.0,148.6" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.18"/>
<polyline points="135.0,177.4 163.8,177.4" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="135.0,177.4 135.0,148.6" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="149.4" y="196.4" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">du</tspan></text>
<text x="128.9" y="163.0" fill="#d95926" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="4"><tspan font-style="italic">dv</tspan></text>
<text x="210.8" y="71.4" fill="#3987e5" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">D</tspan></text>
<text x="138.8" y="24.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">uv 평면</text>
<path d="M268,165 L326,165" fill="none" stroke="currentColor" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-stokes-currentColor)"/>
<text x="297.0" y="155.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-weight="700">r</tspan><tspan>(</tspan><tspan font-style="italic">u</tspan><tspan>, </tspan><tspan font-style="italic">v</tspan><tspan>)</tspan></text>
<polygon points="602.5,179.9 605.2,177.4 607.5,174.7 609.3,172.1 610.7,169.3 611.5,166.6 611.9,163.8 611.8,161.0 611.3,158.3 610.4,155.7 609.2,153.1 607.7,150.6 606.0,148.2 604.1,145.9 601.9,143.7 599.7,141.6 597.4,139.6 595.0,137.7 592.5,136.0 590.0,134.3 587.4,132.6 584.8,131.1 582.1,129.6 579.4,128.2 576.5,126.9 573.5,125.6 570.4,124.4 567.0,123.2 563.5,122.1 559.7,121.1 555.7,120.2 551.3,119.3 546.8,118.5 541.9,117.7 536.8,117.1 531.4,116.6 525.9,116.1 520.1,115.8 514.2,115.6 508.3,115.5 502.2,115.5 496.2,115.7 490.2,116.0 484.4,116.4 478.6,116.9 473.1,117.6 467.7,118.4 462.6,119.3 457.8,120.3 453.2,121.5 448.9,122.7 444.9,124.1 441.1,125.5 437.6,127.0 434.3,128.6 431.1,130.2 428.2,132.0 425.3,133.7 422.6,135.6 419.9,137.6 417.3,139.6 414.8,141.7 412.3,144.0 409.9,146.3 407.5,148.8 405.2,151.3 403.0,154.0 400.9,156.8 398.9,159.8 397.2,162.8 395.8,165.9 394.6,169.1 393.8,172.4 393.3,175.7 393.2,178.9 393.6,182.2 394.5,185.3 395.8,188.3 397.7,191.2 400.0,193.9 402.8,196.4 406.1,198.6 409.7,200.6 413.8,202.3 418.2,203.7 422.9,204.8 427.9,205.6 433.1,206.2 438.4,206.6 443.8,206.7 449.3,206.6 454.9,206.4 460.4,206.0 465.9,205.5 471.3,205.0 476.7,204.4 482.0,203.8 487.2,203.2 492.4,202.6 497.6,202.0 502.7,201.5 507.9,201.0 513.0,200.6 518.2,200.1 523.5,199.7 528.8,199.3 534.2,198.8 539.6,198.3 545.1,197.7 550.6,197.1 556.1,196.3 561.6,195.4 567.0,194.4 572.3,193.2 577.5,191.8 582.4,190.2 587.1,188.5 591.5,186.6 595.6,184.5 599.2,182.2 602.5,179.9" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.12"/>
<g clip-path="url(#clip-stokes-1)">
<polyline points="329.5,229.6 332.8,223.7 336.1,218.0 339.4,212.5 342.7,207.1 346.0,201.9 349.3,196.9 352.6,192.0 355.8,187.3 359.1,182.7 362.4,178.3 365.7,174.1 369.0,170.0 372.3,166.1 375.6,162.4 378.9,158.8 382.2,155.4 385.5,152.2 388.7,149.1 392.0,146.2 395.3,143.4 398.6,140.8 401.9,138.4 405.2,136.1 408.5,134.0 411.8,132.1 415.1,130.3 418.4,128.7 421.7,127.2 424.9,125.9 428.2,124.8 431.5,123.9 434.8,123.1 438.1,122.4 441.4,121.9 444.7,121.6 448.0,121.5 451.3,121.5 454.6,121.7 457.9,122.0 461.1,122.5" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="329.5,229.6 334.9,228.5 340.2,227.5 345.6,226.6 351.0,225.8 356.3,225.2 361.7,224.6 367.0,224.2 372.4,223.8 377.7,223.6 383.1,223.5 388.5,223.5 393.8,223.6 399.2,223.8 404.5,224.1 409.9,224.5 415.3,225.0 420.6,225.7 426.0,226.4 431.3,227.3 436.7,228.2 442.0,229.3 447.4,230.5 452.8,231.8 458.1,233.2 463.5,234.7 468.8,236.3 474.2,238.0 479.6,239.8 484.9,241.8 490.3,243.8 495.6,246.0 501.0,248.2 506.3,250.6 511.7,253.1 517.1,255.6 522.4,258.3 527.8,261.1 533.1,264.0 538.5,267.1 543.9,270.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="347.4,226.3 350.7,220.5 354.0,214.8 357.3,209.3 360.5,203.9 363.8,198.7 367.1,193.6 370.4,188.8 373.7,184.0 377.0,179.5 380.3,175.1 383.6,170.9 386.9,166.8 390.2,162.9 393.4,159.2 396.7,155.6 400.0,152.2 403.3,149.0 406.6,145.9 409.9,142.9 413.2,140.2 416.5,137.6 419.8,135.2 423.1,132.9 426.4,130.8 429.6,128.9 432.9,127.1 436.2,125.5 439.5,124.0 442.8,122.7 446.1,121.6 449.4,120.6 452.7,119.8 456.0,119.2 459.3,118.7 462.6,118.4 465.8,118.3 469.1,118.3 472.4,118.5 475.7,118.8 479.0,119.3" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="340.5,210.7 345.8,209.6 351.2,208.6 356.6,207.7 361.9,206.9 367.3,206.3 372.6,205.7 378.0,205.3 383.4,205.0 388.7,204.7 394.1,204.6 399.4,204.6 404.8,204.7 410.1,204.9 415.5,205.2 420.9,205.6 426.2,206.2 431.6,206.8 436.9,207.5 442.3,208.4 447.7,209.3 453.0,210.4 458.4,211.6 463.7,212.9 469.1,214.3 474.4,215.8 479.8,217.4 485.2,219.1 490.5,220.9 495.9,222.9 501.2,224.9 506.6,227.1 512.0,229.3 517.3,231.7 522.7,234.2 528.0,236.7 533.4,239.4 538.8,242.2 544.1,245.1 549.5,248.2 554.8,251.3" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="365.2,224.3 368.5,218.5 371.8,212.8 375.1,207.2 378.4,201.9 381.7,196.7 385.0,191.6 388.3,186.7 391.6,182.0 394.9,177.5 398.1,173.1 401.4,168.9 404.7,164.8 408.0,160.9 411.3,157.2 414.6,153.6 417.9,150.2 421.2,146.9 424.5,143.8 427.8,140.9 431.1,138.2 434.3,135.6 437.6,133.1 440.9,130.9 444.2,128.8 447.5,126.8 450.8,125.0 454.1,123.4 457.4,122.0 460.7,120.7 464.0,119.6 467.2,118.6 470.5,117.8 473.8,117.2 477.1,116.7 480.4,116.4 483.7,116.2 487.0,116.3 490.3,116.4 493.6,116.8 496.9,117.3" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="351.5,193.6 356.8,192.5 362.2,191.5 367.5,190.6 372.9,189.9 378.2,189.2 383.6,188.7 389.0,188.2 394.3,187.9 399.7,187.6 405.0,187.5 410.4,187.5 415.8,187.6 421.1,187.8 426.5,188.1 431.8,188.5 437.2,189.1 442.5,189.7 447.9,190.5 453.3,191.3 458.6,192.3 464.0,193.3 469.3,194.5 474.7,195.8 480.1,197.2 485.4,198.7 490.8,200.3 496.1,202.0 501.5,203.9 506.9,205.8 512.2,207.8 517.6,210.0 522.9,212.2 528.3,214.6 533.6,217.1 539.0,219.7 544.4,222.4 549.7,225.2 555.1,228.1 560.4,231.1 565.8,234.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="383.1,223.5 386.4,217.6 389.7,211.9 393.0,206.4 396.3,201.0 399.6,195.8 402.8,190.8 406.1,185.9 409.4,181.2 412.7,176.7 416.0,172.3 419.3,168.0 422.6,164.0 425.9,160.1 429.2,156.3 432.5,152.8 435.8,149.4 439.0,146.1 442.3,143.0 445.6,140.1 448.9,137.3 452.2,134.8 455.5,132.3 458.8,130.1 462.1,127.9 465.4,126.0 468.7,124.2 471.9,122.6 475.2,121.2 478.5,119.9 481.8,118.7 485.1,117.8 488.4,117.0 491.7,116.3 495.0,115.9 498.3,115.6 501.6,115.4 504.9,115.4 508.1,115.6 511.4,116.0 514.7,116.5" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="362.4,178.3 367.8,177.2 373.1,176.3 378.5,175.4 383.9,174.6 389.2,173.9 394.6,173.4 399.9,172.9 405.3,172.6 410.6,172.4 416.0,172.3 421.4,172.2 426.7,172.3 432.1,172.5 437.4,172.9 442.8,173.3 448.2,173.8 453.5,174.4 458.9,175.2 464.2,176.0 469.6,177.0 475.0,178.1 480.3,179.3 485.7,180.5 491.0,181.9 496.4,183.4 501.7,185.0 507.1,186.8 512.5,188.6 517.8,190.5 523.2,192.6 528.5,194.7 533.9,197.0 539.3,199.3 544.6,201.8 550.0,204.4 555.3,207.1 560.7,209.9 566.0,212.8 571.4,215.8 576.8,218.9" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="401.0,223.9 404.3,218.0 407.5,212.3 410.8,206.8 414.1,201.4 417.4,196.2 420.7,191.2 424.0,186.3 427.3,181.6 430.6,177.0 433.9,172.6 437.2,168.4 440.5,164.4 443.7,160.5 447.0,156.7 450.3,153.1 453.6,149.7 456.9,146.5 460.2,143.4 463.5,140.5 466.8,137.7 470.1,135.1 473.4,132.7 476.6,130.4 479.9,128.3 483.2,126.4 486.5,124.6 489.8,123.0 493.1,121.5 496.4,120.3 499.7,119.1 503.0,118.2 506.3,117.4 509.6,116.7 512.8,116.3 516.1,115.9 519.4,115.8 522.7,115.8 526.0,116.0 529.3,116.3 532.6,116.8" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="373.4,164.9 378.8,163.8 384.1,162.8 389.5,161.9 394.8,161.2 400.2,160.5 405.5,159.9 410.9,159.5 416.3,159.2 421.6,158.9 427.0,158.8 432.3,158.8 437.7,158.9 443.1,159.1 448.4,159.4 453.8,159.8 459.1,160.4 464.5,161.0 469.8,161.7 475.2,162.6 480.6,163.6 485.9,164.6 491.3,165.8 496.6,167.1 502.0,168.5 507.4,170.0 512.7,171.6 518.1,173.3 523.4,175.1 528.8,177.1 534.1,179.1 539.5,181.3 544.9,183.5 550.2,185.9 555.6,188.4 560.9,191.0 566.3,193.6 571.7,196.4 577.0,199.4 582.4,202.4 587.7,205.5" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="418.8,225.5 422.1,219.6 425.4,213.9 428.7,208.4 432.0,203.0 435.3,197.8 438.6,192.8 441.9,187.9 445.2,183.2 448.4,178.6 451.7,174.2 455.0,170.0 458.3,165.9 461.6,162.0 464.9,158.3 468.2,154.7 471.5,151.3 474.8,148.1 478.1,145.0 481.3,142.1 484.6,139.3 487.9,136.7 491.2,134.3 494.5,132.0 497.8,129.9 501.1,128.0 504.4,126.2 507.7,124.6 511.0,123.1 514.3,121.8 517.5,120.7 520.8,119.7 524.1,118.9 527.4,118.3 530.7,117.8 534.0,117.5 537.3,117.4 540.6,117.4 543.9,117.6 547.2,117.9 550.5,118.4" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="384.4,153.2 389.7,152.1 395.1,151.2 400.4,150.3 405.8,149.5 411.2,148.9 416.5,148.3 421.9,147.9 427.2,147.5 432.6,147.3 437.9,147.2 443.3,147.2 448.7,147.3 454.0,147.5 459.4,147.8 464.7,148.2 470.1,148.7 475.5,149.4 480.8,150.1 486.2,151.0 491.5,151.9 496.9,153.0 502.2,154.2 507.6,155.4 513.0,156.8 518.3,158.3 523.7,160.0 529.0,161.7 534.4,163.5 539.8,165.4 545.1,167.5 550.5,169.6 555.8,171.9 561.2,174.3 566.6,176.7 571.9,179.3 577.3,182.0 582.6,184.8 588.0,187.7 593.3,190.7 598.7,193.9" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="436.7,228.2 440.0,222.4 443.3,216.7 446.6,211.2 449.9,205.8 453.1,200.6 456.4,195.5 459.7,190.7 463.0,185.9 466.3,181.4 469.6,177.0 472.9,172.8 476.2,168.7 479.5,164.8 482.8,161.1 486.0,157.5 489.3,154.1 492.6,150.9 495.9,147.8 499.2,144.8 502.5,142.1 505.8,139.5 509.1,137.1 512.4,134.8 515.7,132.7 519.0,130.8 522.2,129.0 525.5,127.4 528.8,125.9 532.1,124.6 535.4,123.5 538.7,122.5 542.0,121.7 545.3,121.1 548.6,120.6 551.9,120.3 555.2,120.2 558.4,120.2 561.7,120.4 565.0,120.7 568.3,121.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="395.3,143.4 400.7,142.3 406.0,141.3 411.4,140.5 416.8,139.7 422.1,139.0 427.5,138.5 432.8,138.0 438.2,137.7 443.6,137.5 448.9,137.3 454.3,137.3 459.6,137.4 465.0,137.6 470.3,137.9 475.7,138.4 481.1,138.9 486.4,139.5 491.8,140.3 497.1,141.1 502.5,142.1 507.9,143.2 513.2,144.3 518.6,145.6 523.9,147.0 529.3,148.5 534.7,150.1 540.0,151.8 545.4,153.7 550.7,155.6 556.1,157.7 561.4,159.8 566.8,162.1 572.2,164.4 577.5,166.9 582.9,169.5 588.2,172.2 593.6,175.0 599.0,177.9 604.3,180.9 609.7,184.0" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="454.5,232.2 457.8,226.4 461.1,220.7 464.4,215.1 467.7,209.8 471.0,204.6 474.3,199.5 477.6,194.6 480.9,189.9 484.2,185.4 487.5,181.0 490.7,176.8 494.0,172.7 497.3,168.8 500.6,165.1 503.9,161.5 507.2,158.1 510.5,154.8 513.8,151.8 517.1,148.8 520.4,146.1 523.7,143.5 526.9,141.1 530.2,138.8 533.5,136.7 536.8,134.7 540.1,133.0 543.4,131.3 546.7,129.9 550.0,128.6 553.3,127.5 556.6,126.5 559.8,125.7 563.1,125.1 566.4,124.6 569.7,124.3 573.0,124.1 576.3,124.2 579.6,124.3 582.9,124.7 586.2,125.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="406.3,135.4 411.7,134.3 417.0,133.3 422.4,132.4 427.7,131.7 433.1,131.0 438.4,130.5 443.8,130.0 449.2,129.7 454.5,129.5 459.9,129.3 465.2,129.3 470.6,129.4 476.0,129.6 481.3,129.9 486.7,130.4 492.0,130.9 497.4,131.5 502.8,132.3 508.1,133.1 513.5,134.1 518.8,135.1 524.2,136.3 529.5,137.6 534.9,139.0 540.3,140.5 545.6,142.1 551.0,143.8 556.3,145.7 561.7,147.6 567.1,149.6 572.4,151.8 577.8,154.1 583.1,156.4 588.5,158.9 593.8,161.5 599.2,164.2 604.6,167.0 609.9,169.9 615.3,172.9 620.6,176.0" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="472.4,237.4 475.7,231.6 479.0,225.9 482.3,220.3 485.6,215.0 488.9,209.8 492.2,204.7 495.4,199.8 498.7,195.1 502.0,190.6 505.3,186.2 508.6,182.0 511.9,177.9 515.2,174.0 518.5,170.3 521.8,166.7 525.1,163.3 528.4,160.0 531.6,156.9 534.9,154.0 538.2,151.3 541.5,148.7 544.8,146.2 548.1,144.0 551.4,141.9 554.7,139.9 558.0,138.1 561.3,136.5 564.5,135.1 567.8,133.8 571.1,132.7 574.4,131.7 577.7,130.9 581.0,130.3 584.3,129.8 587.6,129.5 590.9,129.3 594.2,129.4 597.5,129.5 600.7,129.9 604.0,130.4" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="417.3,129.2 422.6,128.1 428.0,127.1 433.3,126.2 438.7,125.5 444.1,124.8 449.4,124.3 454.8,123.8 460.1,123.5 465.5,123.3 470.9,123.1 476.2,123.1 481.6,123.2 486.9,123.4 492.3,123.7 497.6,124.2 503.0,124.7 508.4,125.3 513.7,126.1 519.1,126.9 524.4,127.9 529.8,128.9 535.2,130.1 540.5,131.4 545.9,132.8 551.2,134.3 556.6,135.9 561.9,137.6 567.3,139.5 572.7,141.4 578.0,143.4 583.4,145.6 588.7,147.9 594.1,150.2 599.5,152.7 604.8,155.3 610.2,158.0 615.5,160.8 620.9,163.7 626.2,166.7 631.6,169.8" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="490.3,243.8 493.6,237.9 496.9,232.2 500.1,226.7 503.4,221.4 506.7,216.1 510.0,211.1 513.3,206.2 516.6,201.5 519.9,197.0 523.2,192.6 526.5,188.3 529.8,184.3 533.1,180.4 536.3,176.6 539.6,173.1 542.9,169.7 546.2,166.4 549.5,163.3 552.8,160.4 556.1,157.7 559.4,155.1 562.7,152.6 566.0,150.4 569.2,148.3 572.5,146.3 575.8,144.5 579.1,142.9 582.4,141.5 585.7,140.2 589.0,139.1 592.3,138.1 595.6,137.3 598.9,136.7 602.2,136.2 605.4,135.9 608.7,135.7 612.0,135.7 615.3,135.9 618.6,136.3 621.9,136.8" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="428.2,124.8 433.6,123.7 439.0,122.7 444.3,121.9 449.7,121.1 455.0,120.4 460.4,119.9 465.7,119.4 471.1,119.1 476.5,118.9 481.8,118.7 487.2,118.7 492.5,118.8 497.9,119.0 503.3,119.3 508.6,119.8 514.0,120.3 519.3,120.9 524.7,121.7 530.0,122.5 535.4,123.5 540.8,124.6 546.1,125.7 551.5,127.0 556.8,128.4 562.2,129.9 567.6,131.5 572.9,133.2 578.3,135.1 583.6,137.0 589.0,139.1 594.4,141.2 599.7,143.5 605.1,145.8 610.4,148.3 615.8,150.9 621.1,153.6 626.5,156.4 631.9,159.3 637.2,162.3 642.6,165.4" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="508.1,251.4 511.4,245.5 514.7,239.8 518.0,234.3 521.3,228.9 524.6,223.7 527.9,218.7 531.2,213.8 534.5,209.1 537.8,204.5 541.0,200.2 544.3,195.9 547.6,191.9 550.9,188.0 554.2,184.2 557.5,180.7 560.8,177.3 564.1,174.0 567.4,170.9 570.7,168.0 573.9,165.2 577.2,162.6 580.5,160.2 583.8,158.0 587.1,155.8 590.4,153.9 593.7,152.1 597.0,150.5 600.3,149.1 603.6,147.8 606.9,146.6 610.1,145.7 613.4,144.9 616.7,144.2 620.0,143.8 623.3,143.5 626.6,143.3 629.9,143.3 633.2,143.5 636.5,143.9 639.8,144.4" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="439.2,122.2 444.6,121.2 449.9,120.2 455.3,119.3 460.6,118.5 466.0,117.9 471.4,117.3 476.7,116.9 482.1,116.5 487.4,116.3 492.8,116.2 498.1,116.2 503.5,116.3 508.9,116.5 514.2,116.8 519.6,117.2 524.9,117.7 530.3,118.4 535.7,119.1 541.0,120.0 546.4,120.9 551.7,122.0 557.1,123.2 562.5,124.4 567.8,125.8 573.2,127.3 578.5,129.0 583.9,130.7 589.2,132.5 594.6,134.4 600.0,136.5 605.3,138.6 610.7,140.9 616.0,143.3 621.4,145.7 626.8,148.3 632.1,151.0 637.5,153.8 642.8,156.7 648.2,159.7 653.5,162.9" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="526.0,260.2 529.3,254.3 532.6,248.6 535.9,243.1 539.2,237.7 542.4,232.5 545.7,227.5 549.0,222.6 552.3,217.9 555.6,213.3 558.9,209.0 562.2,204.7 565.5,200.7 568.8,196.8 572.1,193.0 575.4,189.5 578.6,186.0 581.9,182.8 585.2,179.7 588.5,176.8 591.8,174.0 595.1,171.4 598.4,169.0 601.7,166.7 605.0,164.6 608.3,162.7 611.6,160.9 614.8,159.3 618.1,157.9 621.4,156.6 624.7,155.4 628.0,154.5 631.3,153.7 634.6,153.0 637.9,152.6 641.2,152.3 644.5,152.1 647.7,152.1 651.0,152.3 654.3,152.6 657.6,153.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="450.2,121.5 455.5,120.4 460.9,119.4 466.2,118.5 471.6,117.8 477.0,117.1 482.3,116.5 487.7,116.1 493.0,115.8 498.4,115.5 503.8,115.4 509.1,115.4 514.5,115.5 519.8,115.7 525.2,116.0 530.6,116.4 535.9,117.0 541.3,117.6 546.6,118.3 552.0,119.2 557.3,120.2 562.7,121.2 568.1,122.4 573.4,123.7 578.8,125.1 584.1,126.6 589.5,128.2 594.9,129.9 600.2,131.7 605.6,133.7 610.9,135.7 616.3,137.9 621.6,140.1 627.0,142.5 632.4,145.0 637.7,147.6 643.1,150.2 648.4,153.0 653.8,156.0 659.2,159.0 664.5,162.1" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="543.9,270.2 547.1,264.3 550.4,258.6 553.7,253.1 557.0,247.7 560.3,242.5 563.6,237.5 566.9,232.6 570.2,227.9 573.5,223.3 576.8,218.9 580.1,214.7 583.3,210.7 586.6,206.8 589.9,203.0 593.2,199.5 596.5,196.0 599.8,192.8 603.1,189.7 606.4,186.8 609.7,184.0 613.0,181.4 616.3,179.0 619.5,176.7 622.8,174.6 626.1,172.7 629.4,170.9 632.7,169.3 636.0,167.8 639.3,166.6 642.6,165.4 645.9,164.5 649.2,163.7 652.4,163.0 655.7,162.6 659.0,162.3 662.3,162.1 665.6,162.1 668.9,162.3 672.2,162.6 675.5,163.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="461.1,122.5 466.5,121.4 471.9,120.5 477.2,119.6 482.6,118.8 487.9,118.1 493.3,117.6 498.7,117.1 504.0,116.8 509.4,116.6 514.7,116.5 520.1,116.5 525.4,116.5 530.8,116.8 536.2,117.1 541.5,117.5 546.9,118.0 552.2,118.6 557.6,119.4 563.0,120.2 568.3,121.2 573.7,122.3 579.0,123.5 584.4,124.7 589.7,126.1 595.1,127.6 600.5,129.2 605.8,131.0 611.2,132.8 616.5,134.7 621.9,136.8 627.3,138.9 632.6,141.2 638.0,143.5 643.3,146.0 648.7,148.6 654.0,151.3 659.4,154.1 664.8,157.0 670.1,160.0 675.5,163.2" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
</g>
<polyline points="602.5,179.9 605.2,177.4 607.5,174.7 609.3,172.1 610.7,169.3 611.5,166.6 611.9,163.8 611.8,161.0 611.3,158.3 610.4,155.7 609.2,153.1 607.7,150.6 606.0,148.2 604.1,145.9 601.9,143.7 599.7,141.6 597.4,139.6 595.0,137.7 592.5,136.0 590.0,134.3 587.4,132.6 584.8,131.1 582.1,129.6 579.4,128.2 576.5,126.9 573.5,125.6 570.4,124.4 567.0,123.2 563.5,122.1 559.7,121.1 555.7,120.2 551.3,119.3 546.8,118.5 541.9,117.7 536.8,117.1 531.4,116.6 525.9,116.1 520.1,115.8 514.2,115.6 508.3,115.5 502.2,115.5 496.2,115.7 490.2,116.0 484.4,116.4 478.6,116.9 473.1,117.6 467.7,118.4 462.6,119.3 457.8,120.3 453.2,121.5 448.9,122.7 444.9,124.1 441.1,125.5 437.6,127.0 434.3,128.6 431.1,130.2 428.2,132.0 425.3,133.7 422.6,135.6 419.9,137.6 417.3,139.6 414.8,141.7 412.3,144.0 409.9,146.3 407.5,148.8 405.2,151.3 403.0,154.0 400.9,156.8 398.9,159.8 397.2,162.8 395.8,165.9 394.6,169.1 393.8,172.4 393.3,175.7 393.2,178.9 393.6,182.2 394.5,185.3 395.8,188.3 397.7,191.2 400.0,193.9 402.8,196.4 406.1,198.6 409.7,200.6 413.8,202.3 418.2,203.7 422.9,204.8 427.9,205.6 433.1,206.2 438.4,206.6 443.8,206.7 449.3,206.6 454.9,206.4 460.4,206.0 465.9,205.5 471.3,205.0 476.7,204.4 482.0,203.8 487.2,203.2 492.4,202.6 497.6,202.0 502.7,201.5 507.9,201.0 513.0,200.6 518.2,200.1 523.5,199.7 528.8,199.3 534.2,198.8 539.6,198.3 545.1,197.7 550.6,197.1 556.1,196.3 561.6,195.4 567.0,194.4 572.3,193.2 577.5,191.8 582.4,190.2 587.1,188.5 591.5,186.6 595.6,184.5 599.2,182.2 602.5,179.9" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="590.0,134.3 587.4,132.6" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polyline points="419.9,137.6 417.3,139.6" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polyline points="497.6,202.0 502.7,201.5" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polygon points="475.2,151.2 523.9,157.8 549.3,132.4 500.5,125.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.20"/>
<polyline points="475.2,151.2 463.3,90.1" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-199e70)"/>
<polyline points="475.2,151.2 523.9,157.8" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-3987e5)"/>
<polyline points="475.2,151.2 500.5,125.8" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-stokes-d95926)"/>
<text x="528.4" y="172.8" fill="#3987e5" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">r</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">u</tspan><tspan dy="-3.6"> </tspan><tspan font-style="italic">du</tspan></text>
<text x="499.0" y="116.8" fill="#d95926" font-size="13" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-weight="700">r</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">v</tspan><tspan dy="-3.6"> </tspan><tspan font-style="italic">dv</tspan></text>
<text x="469.3" y="86.3" fill="#199e70" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">r</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">u</tspan><tspan dy="-3.6"> × </tspan><tspan font-weight="700">r</tspan><tspan dy="3.6" font-size="9.4" font-style="italic">v</tspan></text>
<text x="653.4" y="147.5" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">S</tspan></text>
<text x="476.7" y="220.9" fill="#3987e5" font-size="15" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">P</tspan></text>
<text x="510.0" y="24.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">곡면 S</text>
</svg>
<figcaption><b>그림 12</b> — 왼쪽 <i>uv</i> 평면의 영역 <i>D</i> 가 <b>r</b>(<i>u</i>, <i>v</i>) 로 휘어진 곡면 <i>S</i> 가 되고, <i>D</i> 의 반시계 테두리는 <i>S</i> 의 테두리 <i>P</i> 가 된다. 작은 직사각형 <i>du dv</i> 는 곡면 위의 작은 평행사변형이 되는데, 두 변이 <b>r</b><sub><i>u</i></sub> <i>du</i> 와 <b>r</b><sub><i>v</i></sub> <i>dv</i> 이므로 넓이 벡터는 (<b>r</b><sub><i>u</i></sub> × <b>r</b><sub><i>v</i></sub>) <i>du dv</i> 다.</figcaption>
</figure></div>

약어를 하나 쓴다. $\mathbf{r}_u \equiv \partial\mathbf{r}/\partial u$, $\mathbf{r}_v \equiv \partial\mathbf{r}/\partial v$. $u$ 만 $du$ 바꾸면 곡면 위에서 $\mathbf{r}_u\,du$ 만큼, $v$ 만 $dv$ 바꾸면 $\mathbf{r}_v\,dv$ 만큼 움직인다. 그래서

- 테두리 위의 변위: $d\mathbf{l} = \mathbf{r}_u\,du + \mathbf{r}_v\,dv$
- 면적 요소: $\mathbf{r}_u\,du$ 와 $\mathbf{r}_v\,dv$ 가 만드는 평행사변형이다. §1에서 외적의 크기가 평행사변형의 넓이였으므로 $d\mathbf{a} = (\mathbf{r}_u\times\mathbf{r}_v)\,du\,dv$

**좌변을 $uv$ 평면의 선적분으로 바꾼다.**

$$\oint_P \mathbf{F}\cdot d\mathbf{l} = \oint_{\partial D}\Big[\underbrace{(\mathbf{F}\cdot\mathbf{r}_u)}_{P}\,du + \underbrace{(\mathbf{F}\cdot\mathbf{r}_v)}_{Q}\,dv\Big]$$

$uv$ 평면에서의 $\oint(P\,du + Q\,dv)$ 꼴이므로 **Green 정리**를 쓴다.

$$= \iint_D\left[\frac{\partial}{\partial u}(\mathbf{F}\cdot\mathbf{r}_v) - \frac{\partial}{\partial v}(\mathbf{F}\cdot\mathbf{r}_u)\right]du\,dv$$

**곱의 미분을 한다.**

$$\frac{\partial}{\partial u}(\mathbf{F}\cdot\mathbf{r}_v) = \frac{\partial\mathbf{F}}{\partial u}\cdot\mathbf{r}_v + \mathbf{F}\cdot\mathbf{r}_{vu}, \qquad \frac{\partial}{\partial v}(\mathbf{F}\cdot\mathbf{r}_u) = \frac{\partial\mathbf{F}}{\partial v}\cdot\mathbf{r}_u + \mathbf{F}\cdot\mathbf{r}_{uv}$$

편미분 순서는 바꿔도 같으므로 $\mathbf r_{uv} = \mathbf r_{vu}$ 이고, 둘째 항끼리 지워진다.

$$\oint_P \mathbf{F}\cdot d\mathbf{l} = \iint_D\left[\frac{\partial\mathbf{F}}{\partial u}\cdot\mathbf{r}_v - \frac{\partial\mathbf{F}}{\partial v}\cdot\mathbf{r}_u\right]du\,dv$$

**연쇄법칙으로 $u, v$ 미분을 $x, y, z$ 미분으로 바꾼다.** 이제부터 $x_1 = x$, $x_2 = y$, $x_3 = z$ 로 쓰고 $\partial_i = \partial/\partial x_i$ 라 하자. $\mathbf{F}$ 는 $x, y, z$ 를 거쳐서만 $u$ 에 의존하므로 $\partial F_j/\partial u = \sum_i (\partial x_i/\partial u)\,\partial_i F_j$ 다. 줄여서 $\mathbf{a} \equiv \mathbf{r}_u$, $\mathbf{b} \equiv \mathbf{r}_v$ 라 쓰면 $\partial x_i/\partial u = a_i$, $\partial x_i/\partial v = b_i$ 이고

$$\frac{\partial\mathbf{F}}{\partial u}\cdot\mathbf{r}_v - \frac{\partial\mathbf{F}}{\partial v}\cdot\mathbf{r}_u = \sum_{i,j} a_i\,b_j\,\partial_i F_j - \sum_{i,j} b_j\,a_i\,\partial_j F_i = \sum_{i,j} a_i b_j\big(\partial_i F_j - \partial_j F_i\big)$$

$i = j$ 인 항은 괄호가 0이다. 남은 항을 짝지어 보자. $(i, j) = (x, y)$ 와 $(y, x)$ 두 항을 묶으면

$$a_x b_y(\partial_x F_y - \partial_y F_x) + a_y b_x(\partial_y F_x - \partial_x F_y) = \underbrace{(a_x b_y - a_y b_x)}_{(\mathbf{a}\times\mathbf{b})_z}\underbrace{(\partial_x F_y - \partial_y F_x)}_{(\nabla\times\mathbf{F})_z}$$

두 괄호가 각각 §1의 외적 성분식, §4의 curl 성분식과 정확히 같다. $(y, z)$ 짝은 $x$ 성분끼리의 곱, $(z, x)$ 짝은 $y$ 성분끼리의 곱이 된다. 셋을 더하면 내적이다.

$$\sum_{i,j} a_i b_j\big(\partial_i F_j - \partial_j F_i\big) = (\mathbf{r}_u\times\mathbf{r}_v)\cdot(\nabla\times\mathbf{F})$$

**결과.**

$$\oint_P \mathbf{F}\cdot d\mathbf{l} = \iint_D (\nabla\times\mathbf{F})\cdot(\mathbf{r}_u\times\mathbf{r}_v)\,du\,dv = \int_S (\nabla\times\mathbf{F})\cdot d\mathbf{a}$$

Stokes 정리다. 쓰인 도구를 세어 보면 외적은 평행사변형의 넓이(§1), 연쇄법칙(§2), 그리고 Green 정리 — 이 문서 앞부분에서 만든 것이 전부다.

### 정리하면

| 정리 | 영역 | 경계 | 어디서 나오나 |
|---|---|---|---|
| 미적분학의 제2 기본정리 | 구간 | 양 끝점 | 출발점 |
| Green 정리 | 평면 영역 | 테두리 곡선 | 기본정리를 $x$, $y$ 방향으로 |
| gradient 정리 | 곡선 | 양 끝점 | 기본정리를 곡선 위로 |
| 발산 정리 | 부피 | 그 부피를 감싸는 닫힌 면 | Green 정리의 법선형을 3차원으로 |
| Stokes 정리 | 곡면 | 그 면의 테두리 | Green 정리의 접선형을 곡면 위로 |

다섯 정리가 모두 같은 말을 한다. **"미분을 영역에서 적분하면 그 영역의 경계에서의 값만 남는다."**

**중요** — Stokes 정리에서 좌변은 **면**에 대한 적분인데 우변은 **테두리**에만 의존한다. 따라서 테두리가 같으면 어떤 면을 잡아도 결과가 같다. Ampère 법칙에서 Amperian loop에 걸치는 면을 마음대로 고를 수 있는 것이 바로 이 때문이고, Maxwell이 변위 전류를 찾아낸 것도 이 자유도에서 모순이 생겼기 때문이다(7.3.2).
{: .notice--danger}

### 부분적분 — 벡터판

곱 규칙 (3)에 발산 정리를 적용하면 1차원 부분적분의 3차원판이 나온다.

$$\int_V f(\nabla\cdot\mathbf{A})\,d\tau = -\int_V \mathbf{A}\cdot(\nabla f)\,d\tau + \oint_S f\mathbf{A}\cdot d\mathbf{a}$$

**장이 무한원에서 충분히 빨리 0이 되면 표면항이 사라진다.** 그러면 $\nabla$ 를 한쪽에서 다른 쪽으로 넘기는 일이 공짜가 된다.

*어디서 쓰이나* — 자기장 에너지를 $W = \frac{1}{2}\int \mathbf{A}\cdot\mathbf{J}\,d\tau$ 에서 $\frac{1}{2\mu_0}\int B^2 d\tau$ 로 바꾸는 계산(7.2.4)이 정확히 이 수법이다.

---

## 0A.9 곡선좌표 — 원통좌표와 구면좌표 ★★★

> **참고 자료** — Griffiths §1.4 (p.38), 부록 A 곡선좌표의 벡터 미적분 (p.575) / Boas Ch.5 §4 Jacobian (p.258), Ch.10 §8~9 곡선좌표 (p.521, 525) / 더 깊게 → Arfken 7판 §3.10 (p.182)
{: .note-src}

대칭성이 있는 문제에서는 직교좌표를 쓰면 손해다. 전자기학 2에서는 구면(쌍극자, 구) 또는 원통(도선, 솔레노이드, 동축 케이블, 도파관)이 거의 전부다.

이 절의 목표는 원통좌표와 구면좌표의 grad, div, curl 공식을 **외우지 않고 만들어 내는 것**이다. 길은 이렇다. 아무 좌표계에서나 통하는 이야기(Jacobian)에서 출발해, 직교하는 좌표계로 좁히면(scale factor) 공식 세 개로 정리된다. 거기에 좌표계마다 다른 숫자 세 개만 넣으면 된다.

**중요** — 구면·원통좌표의 단위벡터는 **위치에 따라 방향이 바뀐다.** $\hat{x},\hat{y},\hat{z}$ 와 달리 $\hat{r}$ 은 점마다 다른 벡터다. 그래서 $\partial\hat{r}/\partial\theta \ne 0$ 이고, 미분할 때 단위벡터도 함께 미분해야 한다. 적분에서도 $\int \hat{r}\,d\tau$ 를 $\hat{r}\int d\tau$ 로 빼낼 수 없다. **가장 자주 나오는 실수다.**
{: .notice--danger}

### 일반 좌표와 Jacobian

아무 좌표 $(u_1, u_2, u_3)$ 를 생각하자. 공간의 각 점은 이 세 수로 정해지고, 그 점의 직교좌표가 세 수의 함수로 주어진다.

$$x = x(u_1, u_2, u_3), \quad y = y(u_1, u_2, u_3), \quad z = z(u_1, u_2, u_3), \qquad \text{즉 } \mathbf{r} = \mathbf{r}(u_1, u_2, u_3)$$

$u_1$ 만 $du_1$ 바꾸면 점은 $(\partial\mathbf{r}/\partial u_1)\,du_1$ 만큼 움직인다. 세 좌표를 모두 조금씩 바꾸면

$$d\mathbf{l} = \frac{\partial\mathbf{r}}{\partial u_1}du_1 + \frac{\partial\mathbf{r}}{\partial u_2}du_2 + \frac{\partial\mathbf{r}}{\partial u_3}du_3$$

**미소 부피는 평행육면체다.** 좌표 칸 하나 $[u_1, u_1 + du_1]\times[u_2, u_2+du_2]\times[u_3, u_3+du_3]$ 는 실제 공간에서 세 변 $(\partial\mathbf{r}/\partial u_i)\,du_i$ 가 만드는 작은 평행육면체가 된다. 그 부피는 §1의 스칼라 삼중곱이다.

$$d\tau = \left\lvert\frac{\partial\mathbf{r}}{\partial u_1}\cdot\left(\frac{\partial\mathbf{r}}{\partial u_2}\times\frac{\partial\mathbf{r}}{\partial u_3}\right)\right\rvert du_1\,du_2\,du_3 = \lvert J\rvert\,du_1\,du_2\,du_3$$

$$J \equiv \frac{\partial(x, y, z)}{\partial(u_1, u_2, u_3)} = \begin{vmatrix} \dfrac{\partial x}{\partial u_1} & \dfrac{\partial x}{\partial u_2} & \dfrac{\partial x}{\partial u_3} \\[2mm] \dfrac{\partial y}{\partial u_1} & \dfrac{\partial y}{\partial u_2} & \dfrac{\partial y}{\partial u_3} \\[2mm] \dfrac{\partial z}{\partial u_1} & \dfrac{\partial z}{\partial u_2} & \dfrac{\partial z}{\partial u_3} \end{vmatrix}$$

이 행렬식을 **Jacobian (야코비안)** 이라 한다. 각 열이 벡터 $\partial\mathbf{r}/\partial u_i$ 의 성분이다. §1에서 본 삼중곱의 행렬식과는 행과 열이 바뀌었을 뿐인데, 행렬식은 전치해도 값이 같다.

> $\lvert J\rvert$ 은 **부피 확대율**이다. 좌표 공간의 작은 칸 $du_1\,du_2\,du_3$ 가 실제 공간에서 몇 배의 부피가 되는지를 말한다.

1차원 치환적분 $dx = (dx/du)\,du$ 를 떠올리면 된다. $dx/du$ 가 길이 확대율이었다. 3차원에서는 그것이 $3\times 3$ 행렬식이 된다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 13 — (a) 일반 좌표에서는 좌표선 세 개가 비스듬히 만나고, 미소 부피는 세 벡터 (∂r/∂ui) dui 가 만드는 평행육면체다. (b) 직교 좌표에서는 상자가 직육면체가 되고 세 변이 hi dui 다. u1 면(주황)으로 들어오고 u1 + du1 면(초록)으로 나가는 유량의 차이가 발산의 한 항이 된다. (c) u1 이 일정한 면 위의 작은 고리. ① → ② → ③ → ④ 로 돌면 오른손 규칙으로 법선이 û1 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-curvi-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-curvi-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-curvi-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<polyline points="48.0,210.7 51.5,212.0 55.1,213.1 58.7,214.1 62.4,214.9 66.0,215.7 69.7,216.3 73.4,216.8 77.2,217.2 81.0,217.5 84.8,217.7 88.7,217.7 92.5,217.7 96.4,217.5 100.4,217.2 104.3,216.8 108.3,216.3 112.3,215.6 116.4,214.9 120.5,214.0 124.6,213.0 128.7,211.9 132.9,210.6 137.1,209.3 141.3,207.8 145.6,206.2 149.9,204.6 154.2,202.7 158.5,200.8 162.9,198.8 167.3,196.6 171.7,194.3 176.2,191.9 180.7,189.4 185.2,186.8 189.7,184.0 194.3,181.2 198.9,178.2 203.6,175.1 208.2,171.9 212.9,168.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<text x="212.9" y="162.0" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.1" font-size="7.9">1</tspan><tspan dy="-3.1"> 선</tspan></text>
<polyline points="54.2,227.6 56.9,226.7 59.6,225.8 62.5,224.8 65.4,223.7 68.3,222.6 71.4,221.4 74.5,220.1 77.7,218.7 80.9,217.3 84.3,215.9 87.7,214.3 91.2,212.7 94.7,211.1 98.4,209.4 102.1,207.6 105.8,205.7 109.7,203.8 113.6,201.8 117.6,199.7 121.7,197.6 125.8,195.5 130.0,193.2 134.3,190.9 138.7,188.5 143.1,186.1 147.6,183.6 152.2,181.0 156.9,178.4 161.6,175.7 166.4,172.9 171.3,170.1 176.2,167.2 181.3,164.2 186.4,161.2 191.5,158.1 196.8,155.0 202.1,151.7 207.5,148.5 213.0,145.1 218.5,141.7" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<text x="218.5" y="135.1" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.1" font-size="7.9">2</tspan><tspan dy="-3.1"> 선</tspan></text>
<polyline points="69.4,252.5 70.4,248.4 71.5,244.3 72.6,240.3 73.8,236.4 75.1,232.4 76.4,228.6 77.8,224.7 79.2,220.9 80.7,217.1 82.3,213.3 83.9,209.6 85.6,205.9 87.4,202.3 89.2,198.7 91.1,195.1 93.0,191.6 95.0,188.1 97.1,184.6 99.2,181.2 101.4,177.8 103.7,174.4 106.0,171.1 108.4,167.8 110.8,164.5 113.3,161.3 115.9,158.1 118.5,155.0 121.2,151.9 124.0,148.8 126.8,145.8 129.7,142.7 132.6,139.8 135.6,136.8 138.7,133.9 141.8,131.1 145.0,128.3 148.3,125.5 151.6,122.7 155.0,120.0 158.4,117.3" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<text x="158.4" y="110.7" fill="currentColor" font-size="11" font-weight="400" text-anchor="middle" opacity="0.75" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.1" font-size="7.9">3</tspan><tspan dy="-3.1"> 선</tspan></text>
<polygon points="107.8,150.4 175.3,154.7 233.8,129.3 166.3,125.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.05"/>
<polygon points="80.6,217.5 148.1,221.8 175.3,154.7 107.8,150.4" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.07"/>
<polygon points="148.1,221.8 206.6,196.4 233.8,129.3 175.3,154.7" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polyline points="139.1,192.1 206.6,196.4" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="139.1,192.1 166.3,125.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="148.1,221.8 206.6,196.4" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="148.1,221.8 175.3,154.7" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="206.6,196.4 233.8,129.3" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="107.8,150.4 175.3,154.7" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="175.3,154.7 233.8,129.3" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="233.8,129.3 166.3,125.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="166.3,125.0 107.8,150.4" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="80.6,217.5 148.1,221.8" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<polyline points="80.6,217.5 139.1,192.1" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-d95926)"/>
<polyline points="80.6,217.5 107.8,150.4" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-199e70)"/>
<circle cx="80.6" cy="217.5" r="3.0" fill="currentColor"/>
<text x="120.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) 일반 좌표 — 비스듬한 상자</text>
<text x="120.0" y="290.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.85"><tspan>세 변 = (∂</tspan><tspan font-weight="700">r</tspan><tspan>/∂</tspan><tspan font-style="italic">u</tspan><tspan dy="3.4" font-size="8.6" font-style="italic">i</tspan><tspan dy="-3.4">) </tspan><tspan font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6" font-style="italic">i</tspan></text>
<polygon points="315.6,152.6 388.1,165.8 423.6,142.9 351.1,129.7" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.05"/>
<polygon points="315.6,217.5 388.1,230.7 388.1,165.8 315.6,152.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.07"/>
<polygon points="388.1,230.7 423.6,207.9 423.6,142.9 388.1,165.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polyline points="351.1,194.7 423.6,207.9" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="351.1,194.7 351.1,129.7" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="388.1,230.7 423.6,207.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="388.1,230.7 388.1,165.8" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="423.6,207.9 423.6,142.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="315.6,152.6 388.1,165.8" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="388.1,165.8 423.6,142.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="423.6,142.9 351.1,129.7" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="351.1,129.7 315.6,152.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="315.6,217.5 388.1,230.7" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<polyline points="315.6,217.5 351.1,194.7" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-d95926)"/>
<polyline points="315.6,217.5 315.6,152.6" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-199e70)"/>
<polygon points="388.1,230.7 423.6,207.9 423.6,142.9 388.1,165.8" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.25"/>
<polygon points="315.6,217.5 351.1,194.7 351.1,129.7 315.6,152.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.18"/>
<polyline points="289.8,165.7 333.3,173.6" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-d95926)"/>
<polyline points="405.8,186.8 449.4,194.7" stroke="#199e70" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-199e70)"/>
<text x="351.8" y="239.9" fill="#3987e5" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">h</tspan><tspan dy="3.4" font-size="8.6">1</tspan><tspan dy="-3.4" font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6">1</tspan></text>
<text x="412.4" y="225.9" fill="#d95926" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">h</tspan><tspan dy="3.4" font-size="8.6">2</tspan><tspan dy="-3.4" font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6">2</tspan></text>
<text x="310.3" y="198.0" fill="#199e70" font-size="12" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">h</tspan><tspan dy="3.4" font-size="8.6">3</tspan><tspan dy="-3.4" font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6">3</tspan></text>
<text x="355.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 직교 좌표 — 직육면체</text>
<text x="355.0" y="290.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.85">유량: 주황 면 → 초록 면</text>
<polygon points="535.0,210.0 645.0,210.0 645.0,100.0 535.0,100.0" stroke="#3987e5" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.08"/>
<polyline points="535.0,210.0 645.0,210.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="535.0,210.0 596.6,210.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<text x="590.0" y="196.7" fill="#3987e5" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00" dy="5">①</text>
<polyline points="645.0,210.0 645.0,100.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="645.0,210.0 645.0,148.4" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<text x="630.3" y="155.0" fill="#3987e5" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00" dy="5">②</text>
<polyline points="645.0,100.0 535.0,100.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="645.0,100.0 583.4,100.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<text x="590.0" y="118.7" fill="#3987e5" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00" dy="5">③</text>
<polyline points="535.0,100.0 535.0,210.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="535.0,100.0 535.0,161.6" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-3987e5)"/>
<text x="549.7" y="155.0" fill="#3987e5" font-size="14" font-weight="700" text-anchor="middle" opacity="1.00" dy="5">④</text>
<text x="590.0" y="230.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.80" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.4" font-size="8.6">3</tspan></text>
<text x="590.0" y="90.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.80" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.4" font-size="8.6">3</tspan><tspan dy="-3.4"> + </tspan><tspan font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6">3</tspan></text>
<text x="529.7" y="155.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="end" opacity="0.80" dy="4"><tspan font-style="italic">u</tspan><tspan dy="3.4" font-size="8.6">2</tspan></text>
<text x="650.3" y="138.3" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.80" dy="0"><tspan font-style="italic">u</tspan><tspan dy="3.4" font-size="8.6">2</tspan><tspan dy="-3.4"> +</tspan></text>
<text x="650.3" y="158.3" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.80" dy="0"><tspan font-style="italic">du</tspan><tspan dy="3.4" font-size="8.6">2</tspan></text>
<circle cx="590.0" cy="155.0" r="7" fill="none" stroke="#3987e5" stroke-width="1.5"/><circle cx="590.0" cy="155.0" r="2.2" fill="#3987e5"/>
<text x="590.0" y="177.0" fill="#3987e5" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-weight="700">û</tspan><tspan dy="3.6" font-size="9.4">1</tspan></text>
<polyline points="488.3,266.7 531.7,266.7" stroke="#d95926" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-d95926)"/>
<polyline points="488.3,266.7 488.3,223.3" stroke="#199e70" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-curvi-199e70)"/>
<text x="535.0" y="271.3" fill="#d95926" font-size="12" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">û</tspan><tspan dy="3.4" font-size="8.6">2</tspan></text>
<text x="488.3" y="216.7" fill="#199e70" font-size="12" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-weight="700">û</tspan><tspan dy="3.4" font-size="8.6">3</tspan></text>
<text x="585.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(c) u₁ = 일정한 면의 고리</text>
<text x="585.0" y="290.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.85"><tspan font-weight="700">û</tspan><tspan dy="3.4" font-size="8.6">1</tspan><tspan dy="-3.4"> 은 지면에서 나오는 방향</tspan></text>
</svg>
<figcaption><b>그림 13</b> — (a) 일반 좌표에서는 좌표선 세 개가 비스듬히 만나고, 미소 부피는 세 벡터 (∂<b>r</b>/∂<i>u<sub>i</sub></i>) <i>du<sub>i</sub></i> 가 만드는 평행육면체다. (b) 직교 좌표에서는 상자가 직육면체가 되고 세 변이 <i>h<sub>i</sub> du<sub>i</sub></i> 다. <i>u</i><sub>1</sub> 면(주황)으로 들어오고 <i>u</i><sub>1</sub> + <i>du</i><sub>1</sub> 면(초록)으로 나가는 유량의 차이가 발산의 한 항이 된다. (c) <i>u</i><sub>1</sub> 이 일정한 면 위의 작은 고리. ① → ② → ③ → ④ 로 돌면 오른손 규칙으로 법선이 <b>û</b><sub>1</sub> 이다.</figcaption>
</figure></div>

### 직교 좌표계와 scale factor

쓸 만한 좌표계는 대부분 세 벡터 $\partial\mathbf{r}/\partial u_i$ 가 **서로 수직**이다. 이런 좌표계를 **직교 곡선좌표 (orthogonal curvilinear coordinates)** 라 한다. 그러면 각 벡터를 크기와 방향으로 나눠 두는 것이 편하다.

> $$h_i \equiv \left\lvert\frac{\partial\mathbf{r}}{\partial u_i}\right\rvert, \qquad \hat{u}_i \equiv \frac{1}{h_i}\frac{\partial\mathbf{r}}{\partial u_i}$$
>
> $h_i$ 를 **scale factor (척도 인자)** 라 한다. $u_i$ 를 $du_i$ 만큼 바꿨을 때 실제로 움직인 거리가 $h_i\,du_i$ 다.
{: .note-stmt}

$\hat{u}_1, \hat{u}_2, \hat{u}_3$ 는 서로 수직인 단위벡터이고, $\hat{u}_1\times\hat{u}_2 = \hat{u}_3$ 이 되도록 번호를 붙인다(오른손 순서). 그러면 모든 것이 $h_i$ 로 쓰인다.

$$\bbox[6px, border: 2px solid #4da3ff]{d\mathbf{l} = h_1du_1\,\hat{u}_1 + h_2du_2\,\hat{u}_2 + h_3du_3\,\hat{u}_3, \qquad d\tau = h_1h_2h_3\,du_1\,du_2\,du_3}$$

면적 요소는 $u_1$ 이 일정한 면에서 $d\mathbf{a} = h_2h_3\,du_2\,du_3\,\hat{u}_1$ 이고, 나머지 두 면도 번호를 돌려 쓰면 된다.

$d\tau$ 는 따로 계산할 필요가 없다. 세 변이 서로 수직이면 평행육면체가 직육면체가 되어, 삼중곱이 그냥 세 변 길이의 곱이 된다. Jacobian이 $h_1h_2h_3$ 인 것이다.

**좌표계마다 다른 것은 scale factor 세 개뿐이다.** 그래서 순서는 이렇다. 먼저 세 좌표계의 $h_i$ 를 구하고, grad·div·curl을 $h_i$ 로 한 번에 유도한 뒤, $h_i$ 를 넣는다.

#### 세 좌표계의 scale factor

**직교좌표** $(x, y, z)$. $\mathbf{r} = x\,\hat{x} + y\,\hat{y} + z\,\hat{z}$ 이므로 $\partial\mathbf{r}/\partial x = \hat{x}$ 등이다.

$$h_x = h_y = h_z = 1$$

**원통좌표** $(s, \phi, z)$. $s$ 는 $z$ 축까지의 거리, $\phi$ 는 $x$ 축에서 잰 방위각이다.

$$x = s\cos\phi, \quad y = s\sin\phi, \quad z = z$$

세 방향으로 미분한다.

$$\frac{\partial\mathbf{r}}{\partial s} = \cos\phi\,\hat{x} + \sin\phi\,\hat{y}, \qquad \frac{\partial\mathbf{r}}{\partial\phi} = -s\sin\phi\,\hat{x} + s\cos\phi\,\hat{y}, \qquad \frac{\partial\mathbf{r}}{\partial z} = \hat{z}$$

크기는 각각 $\sqrt{\cos^2\phi + \sin^2\phi} = 1$, $\sqrt{s^2\sin^2\phi + s^2\cos^2\phi} = s$, $1$ 이다.

$$h_s = 1, \qquad h_\phi = s, \qquad h_z = 1$$

$$\hat{s} = \cos\phi\,\hat{x} + \sin\phi\,\hat{y}, \qquad \hat{\phi} = -\sin\phi\,\hat{x} + \cos\phi\,\hat{y}, \qquad \hat{z} = \hat{z}$$

직교하는지 확인한다. $\hat{s}\cdot\hat{\phi} = -\cos\phi\sin\phi + \sin\phi\cos\phi = 0$ 이고, 둘 다 $z$ 성분이 없으니 $\hat{z}$ 와도 수직이다. 오른손 순서도 맞다. $\hat{s}\times\hat{\phi} = (\cos^2\phi + \sin^2\phi)\,\hat{z} = \hat{z}$.

$$d\mathbf{l} = ds\,\hat{s} + s\,d\phi\,\hat{\phi} + dz\,\hat{z}, \qquad d\tau = s\,ds\,d\phi\,dz$$

Jacobian을 직접 계산해도 같다.

$$J = \begin{vmatrix} \cos\phi & -s\sin\phi & 0 \\ \sin\phi & s\cos\phi & 0 \\ 0 & 0 & 1 \end{vmatrix} = s\cos^2\phi + s\sin^2\phi = s$$

**구면좌표** $(r, \theta, \phi)$. $r$ 은 원점까지의 거리, $\theta$ 는 $z$ 축에서 잰 극각, $\phi$ 는 방위각이다.

$$x = r\sin\theta\cos\phi, \quad y = r\sin\theta\sin\phi, \quad z = r\cos\theta$$

$$\begin{aligned}
\frac{\partial\mathbf{r}}{\partial r} &= \sin\theta\cos\phi\,\hat{x} + \sin\theta\sin\phi\,\hat{y} + \cos\theta\,\hat{z} \\
\frac{\partial\mathbf{r}}{\partial\theta} &= r\cos\theta\cos\phi\,\hat{x} + r\cos\theta\sin\phi\,\hat{y} - r\sin\theta\,\hat{z} \\
\frac{\partial\mathbf{r}}{\partial\phi} &= -r\sin\theta\sin\phi\,\hat{x} + r\sin\theta\cos\phi\,\hat{y}
\end{aligned}$$

크기의 제곱을 구한다. $\cos^2\phi + \sin^2\phi = 1$ 을 먼저 쓰면 간단해진다.

$$\begin{aligned}
\left\lvert\frac{\partial\mathbf{r}}{\partial r}\right\rvert^2 &= \sin^2\theta + \cos^2\theta = 1 \\
\left\lvert\frac{\partial\mathbf{r}}{\partial\theta}\right\rvert^2 &= r^2\cos^2\theta + r^2\sin^2\theta = r^2 \\
\left\lvert\frac{\partial\mathbf{r}}{\partial\phi}\right\rvert^2 &= r^2\sin^2\theta
\end{aligned}$$

$$h_r = 1, \qquad h_\theta = r, \qquad h_\phi = r\sin\theta$$

직교하는지 확인한다.

$$\begin{aligned}
\frac{\partial\mathbf{r}}{\partial r}\cdot\frac{\partial\mathbf{r}}{\partial\theta} &= r\sin\theta\cos\theta(\cos^2\phi + \sin^2\phi) - r\sin\theta\cos\theta = 0 \\
\frac{\partial\mathbf{r}}{\partial r}\cdot\frac{\partial\mathbf{r}}{\partial\phi} &= -r\sin^2\theta\cos\phi\sin\phi + r\sin^2\theta\sin\phi\cos\phi = 0 \\
\frac{\partial\mathbf{r}}{\partial\theta}\cdot\frac{\partial\mathbf{r}}{\partial\phi} &= -r^2\sin\theta\cos\theta\cos\phi\sin\phi + r^2\sin\theta\cos\theta\sin\phi\cos\phi = 0
\end{aligned}$$

$\hat{r}\times\hat{\theta}$ 를 성분으로 계산하면 $-\sin\phi\,\hat{x} + \cos\phi\,\hat{y} = \hat{\phi}$ 가 나와 오른손 순서도 맞다.

$$d\mathbf{l} = dr\,\hat{r} + r\,d\theta\,\hat{\theta} + r\sin\theta\,d\phi\,\hat{\phi}, \qquad d\tau = r^2\sin\theta\,dr\,d\theta\,d\phi$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 360" width="100%" role="img" aria-label="그림 14 — 왼쪽: 구면좌표. 점 P 에서의 세 단위벡터 \(\hat{r}\), \(\hat{\theta}\), \(\hat{\phi}\) 와 미소 부피(굵은 세 변). θ 가 dθ 변하면 반지름 r 인 원을 따라 r dθ 를 가고, φ 가 dφ 변하면 반지름 r sin θ 인 위도선(점선 원)을 따라 r sin θ dφ 를 간다. 오른쪽: 원통좌표. φ 방향 변은 반지름 s 인 원 위에 있어 s dφ 다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-sphcyl-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-sphcyl-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-sphcyl-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-sphcyl-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<polyline points="141.8,243.8 260.1,269.4" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="265.2" y="264.3" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">x</tspan></text>
<polyline points="141.8,243.8 224.6,207.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="229.7" y="202.1" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">y</tspan></text>
<polyline points="141.8,243.8 141.8,82.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="146.8" y="77.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">z</tspan></text>
<polyline points="226.8,185.0 230.7,183.1 234.3,181.2 237.3,179.1 239.9,177.1 242.0,174.9 243.7,172.7 244.8,170.5 245.4,168.3 245.6,166.0 245.2,163.8 244.3,161.6 242.9,159.4 241.0,157.2 238.7,155.1 235.8,153.0 232.6,151.1 228.8,149.1 224.7,147.3 220.1,145.6 215.2,143.9 209.9,142.4 204.2,141.0 198.3,139.7 192.1,138.5 185.6,137.5 179.0,136.7 172.1,135.9 165.1,135.3 158.0,134.9 150.8,134.6 143.6,134.5 136.3,134.6 129.1,134.8 121.9,135.1 114.9,135.6 107.9,136.3 101.2,137.1 94.6,138.0 88.3,139.1 82.2,140.3 76.4,141.7 70.9,143.1 65.8,144.7 61.1,146.4 56.7,148.2 52.8,150.1 49.2,152.0 46.2,154.1 43.6,156.2 41.5,158.3 39.8,160.5 38.7,162.7 38.1,164.9 37.9,167.2 38.3,169.4 39.2,171.6 40.6,173.8 42.5,176.0 44.8,178.1 47.7,180.2 50.9,182.2 54.7,184.1 58.8,185.9 63.4,187.7 68.3,189.3 73.6,190.8 79.3,192.2 85.2,193.5 91.4,194.7 97.9,195.7 104.5,196.6 111.4,197.3 118.4,197.9 125.5,198.3 132.7,198.6 139.9,198.7 147.2,198.6 154.4,198.4 161.6,198.1 168.6,197.6 175.6,196.9 182.3,196.1 188.9,195.2 195.2,194.1 201.3,192.9 207.1,191.5 212.6,190.1 217.7,188.5 222.4,186.8 226.8,185.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="4 3"/>
<polyline points="141.8,166.6 245.4,164.9" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="4 3"/>
<text x="193.6" y="157.3" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.90" dy="0"><tspan font-style="italic">r</tspan><tspan> sin </tspan><tspan font-style="italic">θ</tspan></text>
<polyline points="245.4,164.9 245.4,242.1" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 3"/>
<polyline points="141.8,243.8 245.4,242.1" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="3 3"/>
<polyline points="141.8,243.8 245.4,164.9" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="198.9" y="189.7" fill="currentColor" font-size="14" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">r</tspan></text>
<polyline points="141.8,203.3 143.0,203.3 144.3,203.4 145.6,203.4 146.9,203.5 148.1,203.7 149.4,203.9 150.7,204.1 151.9,204.3 153.2,204.6 154.4,205.0 155.6,205.3 156.8,205.7 158.0,206.2 159.2,206.6 160.4,207.1 161.5,207.7 162.6,208.2 163.7,208.8 164.8,209.5 165.9,210.1 166.9,210.8 168.0,211.5 169.0,212.3 169.9,213.1 170.9,213.9 171.8,214.7 172.7,215.6 173.6,216.5 174.4,217.4 175.2,218.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="163.4" y="188.1" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">θ</tspan></text>
<polyline points="180.0,252.0 180.6,251.8 181.2,251.5 181.7,251.2 182.3,251.0 182.8,250.7 183.3,250.4 183.7,250.1 184.2,249.8 184.6,249.5 185.0,249.2 185.4,248.9 185.7,248.6 186.1,248.3 186.4,248.0 186.7,247.7 187.0,247.4 187.2,247.1 187.4,246.8 187.7,246.5 187.8,246.2 188.0,245.9 188.1,245.5 188.3,245.2 188.3,244.9 188.4,244.6 188.5,244.3 188.5,244.0 188.5,243.6 188.5,243.3 188.4,243.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="204.7" y="257.7" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">φ</tspan></text>
<polygon points="245.4,164.9 262.8,151.7 275.4,166.8 258.0,180.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polygon points="245.4,164.9 262.8,151.7 261.8,145.4 244.4,158.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polygon points="245.4,164.9 258.0,180.0 256.9,173.7 244.4,158.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polyline points="262.8,151.7 275.4,166.8" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="262.8,151.7 261.8,145.4" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="258.0,180.0 275.4,166.8" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="258.0,180.0 256.9,173.7" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="244.4,158.6 261.8,145.4" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="244.4,158.6 256.9,173.7" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="275.4,166.8 274.3,160.5" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="261.8,145.4 274.3,160.5" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="256.9,173.7 274.3,160.5" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="245.4,164.9 302.3,121.7" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-3987e5)"/>
<text x="308.2" y="118.3" fill="#3987e5" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">r̂</tspan></text>
<polyline points="245.4,164.9 289.8,218.4" stroke="#d95926" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-d95926)"/>
<text x="295.8" y="215.0" fill="#d95926" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">θ</tspan><tspan dy="-5.7" dx="-7.8" font-size="10.8">ˆ</tspan></text>
<polyline points="245.4,164.9 241.6,142.6" stroke="#199e70" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-199e70)"/>
<text x="247.6" y="139.2" fill="#199e70" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">φ</tspan><tspan dy="-5.7" dx="-7.8" font-size="10.8">ˆ</tspan></text>
<circle cx="245.4" cy="164.9" r="3.0" fill="currentColor"/>
<text x="14.3" y="307.5" fill="currentColor" font-size="12" font-weight="600" text-anchor="start" opacity="0.85" dy="0">미소 부피의 세 변</text>
<text x="14.3" y="324.5" fill="#3987e5" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">dr</tspan></text>
<text x="52.5" y="324.5" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">r dθ</tspan></text>
<text x="106.1" y="324.5" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">r</tspan><tspan> sin </tspan><tspan font-style="italic">θ dφ</tspan></text>
<text x="180.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">구면좌표 (r, θ, φ)</text>
<polyline points="487.6,243.8 606.0,269.4" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="611.1" y="264.3" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">x</tspan></text>
<polyline points="487.6,243.8 570.5,207.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="575.6" y="202.1" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">y</tspan></text>
<polyline points="487.6,243.8 487.6,82.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-sphcyl-currentColor)"/>
<text x="492.7" y="77.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="0.75" dy="0"><tspan font-style="italic">z</tspan></text>
<polyline points="578.1,162.3 582.4,160.3 586.1,158.2 589.4,156.0 592.1,153.8 594.4,151.5 596.1,149.2 597.3,146.9 598.0,144.5 598.1,142.1 597.7,139.7 596.8,137.4 595.3,135.0 593.3,132.7 590.8,130.5 587.8,128.3 584.3,126.1 580.3,124.1 575.9,122.2 571.0,120.3 565.8,118.6 560.1,116.9 554.1,115.4 547.8,114.1 541.2,112.8 534.3,111.8 527.2,110.8 519.9,110.0 512.4,109.4 504.9,109.0 497.2,108.7 489.5,108.6 481.8,108.6 474.1,108.8 466.5,109.2 459.0,109.7 451.6,110.4 444.4,111.3 437.4,112.3 430.6,113.4 424.2,114.7 418.0,116.2 412.2,117.7 406.7,119.4 401.7,121.2 397.0,123.1 392.8,125.1 389.1,127.2 385.8,129.4 383.0,131.6 380.8,133.9 379.0,136.2 377.8,138.5 377.2,140.9 377.0,143.3 377.4,145.7 378.4,148.0 379.8,150.4 381.8,152.7 384.4,154.9 387.4,157.1 390.9,159.3 394.8,161.3 399.3,163.3 404.1,165.1 409.4,166.8 415.0,168.5 421.0,170.0 427.4,171.3 434.0,172.6 440.8,173.6 448.0,174.6 455.3,175.4 462.7,176.0 470.3,176.4 477.9,176.7 485.6,176.8 493.4,176.8 501.1,176.6 508.7,176.2 516.2,175.7 523.6,175.0 530.8,174.1 537.8,173.1 544.5,172.0 551.0,170.7 557.2,169.2 563.0,167.7 568.4,166.0 573.5,164.2 578.1,162.3" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="4 3"/>
<polyline points="487.6,142.7 598.0,140.9" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="542.8" y="133.3" fill="currentColor" font-size="14" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">s</tspan></text>
<polyline points="598.0,140.9 598.0,242.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="3 3"/>
<text x="603.9" y="191.4" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">z</tspan></text>
<polyline points="487.6,243.8 598.0,242.0" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" stroke-dasharray="3 3"/>
<polyline points="525.9,252.0 526.5,251.8 527.0,251.5 527.6,251.2 528.1,251.0 528.6,250.7 529.1,250.4 529.6,250.1 530.0,249.8 530.4,249.5 530.8,249.2 531.2,248.9 531.6,248.6 531.9,248.3 532.2,248.0 532.5,247.7 532.8,247.4 533.1,247.1 533.3,246.8 533.5,246.5 533.7,246.2 533.9,245.9 534.0,245.5 534.1,245.2 534.2,244.9 534.3,244.6 534.3,244.3 534.4,244.0 534.4,243.6 534.3,243.3 534.3,243.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="550.6" y="257.7" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00" dy="0"><tspan font-style="italic">φ</tspan></text>
<polygon points="598.0,140.9 620.1,140.6 619.0,134.3 596.9,134.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polygon points="598.0,140.9 620.1,140.6 620.1,121.2 598.0,121.5" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polygon points="598.0,140.9 596.9,134.6 596.9,115.2 598.0,121.5" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.10"/>
<polyline points="620.1,140.6 619.0,134.3" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="620.1,140.6 620.1,121.2" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="596.9,134.6 619.0,134.3" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="596.9,134.6 596.9,115.2" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="598.0,121.5 620.1,121.2" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="598.0,121.5 596.9,115.2" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="619.0,134.3 619.0,114.9" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="620.1,121.2 619.0,114.9" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="596.9,115.2 619.0,114.9" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="598.0,140.9 670.2,139.7" stroke="#3987e5" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-3987e5)"/>
<text x="676.1" y="136.3" fill="#3987e5" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">ŝ</tspan></text>
<polyline points="598.0,140.9 594.2,118.6" stroke="#199e70" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-199e70)"/>
<text x="600.2" y="115.2" fill="#199e70" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">φ</tspan><tspan dy="-5.7" dx="-7.8" font-size="10.8">ˆ</tspan></text>
<polyline points="598.0,140.9 598.0,72.2" stroke="#d95926" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-sphcyl-d95926)"/>
<text x="603.9" y="68.8" fill="#d95926" font-size="15" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-weight="700">ẑ</tspan></text>
<circle cx="598.0" cy="140.9" r="3.0" fill="currentColor"/>
<text x="364.3" y="307.5" fill="currentColor" font-size="12" font-weight="600" text-anchor="start" opacity="0.85" dy="0">미소 부피의 세 변</text>
<text x="364.3" y="324.5" fill="#3987e5" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">ds</tspan></text>
<text x="402.5" y="324.5" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">s dφ</tspan></text>
<text x="451.9" y="324.5" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">dz</tspan></text>
<text x="525.9" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">원통좌표 (s, φ, z)</text>
</svg>
<figcaption><b>그림 14</b> — 왼쪽: 구면좌표. 점 P 에서의 세 단위벡터 \(\hat{r}\), \(\hat{\theta}\), \(\hat{\phi}\) 와 미소 부피(굵은 세 변). <i>θ</i> 가 <i>dθ</i> 변하면 반지름 <i>r</i> 인 원을 따라 <i>r dθ</i> 를 가고, <i>φ</i> 가 <i>dφ</i> 변하면 반지름 <i>r</i> sin <i>θ</i> 인 위도선(점선 원)을 따라 <i>r</i> sin <i>θ dφ</i> 를 간다. 오른쪽: 원통좌표. <i>φ</i> 방향 변은 반지름 <i>s</i> 인 원 위에 있어 <i>s dφ</i> 다.</figcaption>
</figure></div>

**참고** — scale factor는 외울 것이 아니라 **길이에서 나온 것**이다. $\theta$ 가 $d\theta$ 만큼 변할 때 실제로 움직인 거리는 $d\theta$ 가 아니라 반지름 $r$ 인 원의 호 $r\,d\theta$ 다. $\phi$ 가 $d\phi$ 만큼 변하면 반지름이 $r\sin\theta$ 인 원(위도선)을 따라 움직이므로 $r\sin\theta\,d\phi$ 다. 그림 하나만 기억하면 $h_i$ 는 언제든 다시 읽어 낼 수 있다.
{: .notice--info}

### grad, div, curl 의 일반 공식

이제 $h_i$ 만 써서 세 연산을 유도한다. 핵심은 **좌표에 의존하지 않는 정의**에서 출발하는 것이다. 직교좌표의 성분식은 직교좌표에서만 맞는다. 반면 아래 세 정의는 어떤 좌표계에서도 같은 뜻이다.

| 연산 | 좌표와 무관한 정의 | 근거 |
|---|---|---|
| $\nabla T$ | $dT = \nabla T\cdot d\mathbf{l}$ 을 만족하는 벡터 | §2 |
| $\nabla\cdot\mathbf{A}$ | 단위 부피당 바깥으로 나가는 유량 | §3, 발산 정리(§8) |
| $\nabla\times\mathbf{A}$ | 단위 넓이당 순환 | §4, Stokes 정리(§8) |

#### (1) gradient

$T$ 를 $(u_1, u_2, u_3)$ 의 함수로 보면 전미분은

$$dT = \frac{\partial T}{\partial u_1}du_1 + \frac{\partial T}{\partial u_2}du_2 + \frac{\partial T}{\partial u_3}du_3$$

한편 구하려는 벡터를 $\nabla T = G_1\hat{u}_1 + G_2\hat{u}_2 + G_3\hat{u}_3$ 이라 두자. $\hat{u}_i$ 는 서로 수직인 단위벡터이므로

$$\nabla T\cdot d\mathbf{l} = G_1h_1du_1 + G_2h_2du_2 + G_3h_3du_3$$

두 식이 모든 $du_i$ 에 대해 같아야 하므로 $G_ih_i = \partial T/\partial u_i$ 다.

$$\bbox[6px, border: 2px solid #4da3ff]{\nabla T = \frac{1}{h_1}\frac{\partial T}{\partial u_1}\,\hat{u}_1 + \frac{1}{h_2}\frac{\partial T}{\partial u_2}\,\hat{u}_2 + \frac{1}{h_3}\frac{\partial T}{\partial u_3}\,\hat{u}_3}$$

뜻은 단순하다. 미분은 "변화량 ÷ 실제로 움직인 거리"이고, 실제 거리가 $h_i\,du_i$ 라서 $1/h_i$ 가 붙는다.

#### (2) divergence

발산 정리를 아주 작은 부피 $\Delta\tau$ 에 쓰면 $\int(\nabla\cdot\mathbf{A})\,d\tau \approx (\nabla\cdot\mathbf{A})\,\Delta\tau$ 이므로

$$\nabla\cdot\mathbf{A} = \lim_{\Delta\tau\to 0}\frac{1}{\Delta\tau}\oint\mathbf{A}\cdot d\mathbf{a}$$

이 정의를 그림 13(b)의 작은 직육면체에 적용한다. 상자는 좌표면 $u_1$ 과 $u_1 + du_1$, $u_2$ 와 $u_2 + du_2$, $u_3$ 와 $u_3 + du_3$ 로 둘러싸여 있다. $\mathbf{A} = A_1\hat{u}_1 + A_2\hat{u}_2 + A_3\hat{u}_3$ 이라 하자.

$u_1$ 이 일정한 마주 보는 두 면을 먼저 본다. 면의 넓이는 $h_2h_3\,du_2\,du_3$ 이고, 이 면을 뚫는 것은 $A_1$ 성분뿐이다.

- $u_1 + du_1$ 쪽 면: 바깥 법선이 $+\hat u_1$. 유량은 $\big(A_1h_2h_3\big)\big\rvert_{u_1+du_1}\,du_2\,du_3$
- $u_1$ 쪽 면: 바깥 법선이 $-\hat u_1$. 유량은 $-\big(A_1h_2h_3\big)\big\rvert_{u_1}\,du_2\,du_3$

둘을 더하면 미분의 정의가 나온다.

$$\Big[\big(A_1h_2h_3\big)\big\rvert_{u_1+du_1} - \big(A_1h_2h_3\big)\big\rvert_{u_1}\Big]du_2\,du_3 = \frac{\partial}{\partial u_1}\big(h_2h_3A_1\big)\,du_1\,du_2\,du_3$$

**넓이 $h_2h_3$ 도 $u_1$ 에 따라 변하므로 미분 안에 들어간다.** 구면좌표에서 바깥쪽 면이 안쪽 면보다 넓은 것이 바로 이것이다. 같은 $A_r$ 이라도 바깥 면으로 더 많이 나간다.

나머지 두 쌍도 번호만 돌리면 된다. 세 쌍을 더해 부피 $h_1h_2h_3\,du_1\,du_2\,du_3$ 으로 나누면

$$\bbox[6px, border: 2px solid #4da3ff]{\nabla\cdot\mathbf{A} = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\big(h_2h_3A_1\big) + \frac{\partial}{\partial u_2}\big(h_3h_1A_2\big) + \frac{\partial}{\partial u_3}\big(h_1h_2A_3\big)\right]}$$

**중요** — $\nabla = \sum_i \hat{u}_i\,\frac{1}{h_i}\frac{\partial}{\partial u_i}$ 를 만들어 $\mathbf{A}$ 에 그냥 내적하면 **틀린다.** $\hat{u}_i$ 도 위치에 따라 변하는데 그 미분을 빠뜨리기 때문이다. 유량으로 세면 단위벡터를 미분할 일이 아예 생기지 않는다.
{: .notice--danger}

#### (3) curl

Stokes 정리를 아주 작은 고리에 쓰면, 넓이 $\Delta a$ 이고 법선이 $\hat{\mathbf{n}}$ 인 고리에 대해

$$(\nabla\times\mathbf{A})\cdot\hat{\mathbf{n}} = \lim_{\Delta a\to 0}\frac{1}{\Delta a}\oint\mathbf{A}\cdot d\mathbf{l}$$

$\hat{u}_1$ 성분을 구하려면 $u_1$ 이 일정한 면 위에 작은 직사각형 고리를 놓는다(그림 13(c)). 두 변은 $\hat{u}_2$ 방향으로 $h_2\,du_2$, $\hat{u}_3$ 방향으로 $h_3\,du_3$ 다. $\hat{u}_2\times\hat{u}_3 = \hat{u}_1$ 이므로 $u_2$ 방향 → $u_3$ 방향 순서로 돌면 오른손 규칙에 맞다. 네 변을 차례로 지나가면

| 변 | 위치 | 방향 | $\int\mathbf{A}\cdot d\mathbf{l}$ |
|---|---|---|---|
| ① | $u_3$ 쪽 | $+\hat{u}_2$ | $+\big(h_2A_2\big)\big\rvert_{u_3}\,du_2$ |
| ② | $u_2 + du_2$ 쪽 | $+\hat{u}_3$ | $+\big(h_3A_3\big)\big\rvert_{u_2+du_2}\,du_3$ |
| ③ | $u_3 + du_3$ 쪽 | $-\hat{u}_2$ | $-\big(h_2A_2\big)\big\rvert_{u_3+du_3}\,du_2$ |
| ④ | $u_2$ 쪽 | $-\hat{u}_3$ | $-\big(h_3A_3\big)\big\rvert_{u_2}\,du_3$ |

②와 ④를 묶고, ①과 ③을 묶는다.

$$\oint\mathbf{A}\cdot d\mathbf{l} = \left[\frac{\partial}{\partial u_2}\big(h_3A_3\big) - \frac{\partial}{\partial u_3}\big(h_2A_2\big)\right]du_2\,du_3$$

넓이 $h_2h_3\,du_2\,du_3$ 로 나누면 $\hat{u}_1$ 성분이 나온다. 나머지 두 성분은 번호를 $1 \to 2 \to 3 \to 1$ 로 돌려 쓴다.

$$\begin{aligned}
(\nabla\times\mathbf{A})_1 &= \frac{1}{h_2h_3}\left[\frac{\partial}{\partial u_2}\big(h_3A_3\big) - \frac{\partial}{\partial u_3}\big(h_2A_2\big)\right] \\
(\nabla\times\mathbf{A})_2 &= \frac{1}{h_3h_1}\left[\frac{\partial}{\partial u_3}\big(h_1A_1\big) - \frac{\partial}{\partial u_1}\big(h_3A_3\big)\right] \\
(\nabla\times\mathbf{A})_3 &= \frac{1}{h_1h_2}\left[\frac{\partial}{\partial u_1}\big(h_2A_2\big) - \frac{\partial}{\partial u_2}\big(h_1A_1\big)\right]
\end{aligned}$$

행렬식 하나로 묶으면 외우기 쉽다. 첫 행을 따라 전개해 보면 위의 세 줄이 그대로 나온다.

$$\bbox[6px, border: 2px solid #4da3ff]{\nabla\times\mathbf{A} = \frac{1}{h_1h_2h_3}\begin{vmatrix} h_1\hat{u}_1 & h_2\hat{u}_2 & h_3\hat{u}_3 \\ \dfrac{\partial}{\partial u_1} & \dfrac{\partial}{\partial u_2} & \dfrac{\partial}{\partial u_3} \\ h_1A_1 & h_2A_2 & h_3A_3 \end{vmatrix}}$$

#### (4) Laplacian

$\nabla^2 T = \nabla\cdot(\nabla T)$ 이므로 divergence 공식에 $A_i = \frac{1}{h_i}\frac{\partial T}{\partial u_i}$ 를 넣으면 된다.

$$\nabla^2 T = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2h_3}{h_1}\frac{\partial T}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_3h_1}{h_2}\frac{\partial T}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1h_2}{h_3}\frac{\partial T}{\partial u_3}\right)\right]$$

### 세 좌표계에서

일반 공식에 각 좌표계의 $h_i$ 를 넣는다. 미분하는 변수와 무관한 인자는 미분 밖으로 꺼낸다. 이 단계만 조심하면 된다.

#### 직교좌표 — $h = (1, 1, 1)$

모든 $h_i$ 가 1이므로 일반 공식이 곧바로 §2~4의 정의가 된다. 일반 공식이 제대로 만들어졌다는 확인이다.

$$\nabla T = \frac{\partial T}{\partial x}\hat{x} + \frac{\partial T}{\partial y}\hat{y} + \frac{\partial T}{\partial z}\hat{z}, \qquad \nabla\cdot\mathbf{v} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z}$$

$$\nabla\times\mathbf{v} = \left(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z}\right)\hat{x} + \left(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}\right)\hat{y} + \left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right)\hat{z}$$

$$\nabla^2 T = \frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} + \frac{\partial^2 T}{\partial z^2}$$

#### 원통좌표 — $(u_1, u_2, u_3) = (s, \phi, z)$, $h = (1, s, 1)$

필요한 곱부터 적어 둔다. $h_1h_2h_3 = s$, $h_2h_3 = s$, $h_3h_1 = 1$, $h_1h_2 = s$.

**gradient.** $1/h_i$ 를 그대로 넣는다.

$$\nabla T = \frac{\partial T}{\partial s}\hat{s} + \frac{1}{s}\frac{\partial T}{\partial\phi}\hat{\phi} + \frac{\partial T}{\partial z}\hat{z}$$

**divergence.**

$$\nabla\cdot\mathbf{v} = \frac{1}{s}\left[\frac{\partial}{\partial s}\big(s\,v_s\big) + \frac{\partial}{\partial\phi}\big(v_\phi\big) + \frac{\partial}{\partial z}\big(s\,v_z\big)\right]$$

셋째 항에서 $s$ 는 $z$ 와 무관하므로 미분 밖으로 나와 앞의 $1/s$ 와 지워진다.

$$\nabla\cdot\mathbf{v} = \frac{1}{s}\frac{\partial}{\partial s}\big(s\,v_s\big) + \frac{1}{s}\frac{\partial v_\phi}{\partial\phi} + \frac{\partial v_z}{\partial z}$$

**curl.** 성분별로 넣는다.

$$\begin{aligned}
(\nabla\times\mathbf{v})_s &= \frac{1}{h_\phi h_z}\left[\frac{\partial}{\partial\phi}\big(h_zv_z\big) - \frac{\partial}{\partial z}\big(h_\phi v_\phi\big)\right] = \frac{1}{s}\left[\frac{\partial v_z}{\partial\phi} - \frac{\partial}{\partial z}\big(s\,v_\phi\big)\right] \\
&= \frac{1}{s}\frac{\partial v_z}{\partial\phi} - \frac{\partial v_\phi}{\partial z} \\[2mm]
(\nabla\times\mathbf{v})_\phi &= \frac{1}{h_zh_s}\left[\frac{\partial}{\partial z}\big(h_sv_s\big) - \frac{\partial}{\partial s}\big(h_zv_z\big)\right] = \frac{\partial v_s}{\partial z} - \frac{\partial v_z}{\partial s} \\
(\nabla\times\mathbf{v})_z &= \frac{1}{h_sh_\phi}\left[\frac{\partial}{\partial s}\big(h_\phi v_\phi\big) - \frac{\partial}{\partial\phi}\big(h_sv_s\big)\right] = \frac{1}{s}\left[\frac{\partial}{\partial s}\big(s\,v_\phi\big) - \frac{\partial v_s}{\partial\phi}\right]
\end{aligned}$$

$s$ 성분의 마지막 단계에서 $s$ 는 $z$ 와 무관하므로 $\frac{\partial}{\partial z}(s\,v_\phi) = s\,\frac{\partial v_\phi}{\partial z}$ 다.

**Laplacian.** $h_2h_3/h_1 = s$, $h_3h_1/h_2 = 1/s$, $h_1h_2/h_3 = s$ 를 넣는다.

$$\begin{aligned}
\nabla^2 T &= \frac{1}{s}\left[\frac{\partial}{\partial s}\left(s\frac{\partial T}{\partial s}\right) + \frac{\partial}{\partial\phi}\left(\frac{1}{s}\frac{\partial T}{\partial\phi}\right) + \frac{\partial}{\partial z}\left(s\frac{\partial T}{\partial z}\right)\right] \\
&= \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial T}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 T}{\partial\phi^2} + \frac{\partial^2 T}{\partial z^2}
\end{aligned}$$

#### 구면좌표 — $(u_1, u_2, u_3) = (r, \theta, \phi)$, $h = (1, r, r\sin\theta)$

필요한 곱: $h_1h_2h_3 = r^2\sin\theta$, $h_2h_3 = r^2\sin\theta$, $h_3h_1 = r\sin\theta$, $h_1h_2 = r$.

**gradient.**

$$\nabla T = \frac{\partial T}{\partial r}\hat{r} + \frac{1}{r}\frac{\partial T}{\partial\theta}\hat{\theta} + \frac{1}{r\sin\theta}\frac{\partial T}{\partial\phi}\hat{\phi}$$

**divergence.**

$$\nabla\cdot\mathbf{v} = \frac{1}{r^2\sin\theta}\left[\frac{\partial}{\partial r}\big(r^2\sin\theta\,v_r\big) + \frac{\partial}{\partial\theta}\big(r\sin\theta\,v_\theta\big) + \frac{\partial}{\partial\phi}\big(r\,v_\phi\big)\right]$$

각 항에서 미분과 무관한 인자를 꺼낸다. 첫째 항의 $\sin\theta$ 는 $r$ 과 무관하고, 둘째 항의 $r$ 은 $\theta$ 와 무관하고, 셋째 항의 $r$ 은 $\phi$ 와 무관하다.

$$\nabla\cdot\mathbf{v} = \frac{1}{r^2}\frac{\partial}{\partial r}\big(r^2v_r\big) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\big(\sin\theta\,v_\theta\big) + \frac{1}{r\sin\theta}\frac{\partial v_\phi}{\partial\phi}$$

**curl.**

$$\begin{aligned}
(\nabla\times\mathbf{v})_r &= \frac{1}{h_\theta h_\phi}\left[\frac{\partial}{\partial\theta}\big(h_\phi v_\phi\big) - \frac{\partial}{\partial\phi}\big(h_\theta v_\theta\big)\right] \\
&= \frac{1}{r^2\sin\theta}\left[\frac{\partial}{\partial\theta}\big(r\sin\theta\,v_\phi\big) - \frac{\partial}{\partial\phi}\big(r\,v_\theta\big)\right] \\
&= \frac{1}{r\sin\theta}\left[\frac{\partial}{\partial\theta}\big(\sin\theta\,v_\phi\big) - \frac{\partial v_\theta}{\partial\phi}\right] \\[2mm]
(\nabla\times\mathbf{v})_\theta &= \frac{1}{h_\phi h_r}\left[\frac{\partial}{\partial\phi}\big(h_rv_r\big) - \frac{\partial}{\partial r}\big(h_\phi v_\phi\big)\right] = \frac{1}{r\sin\theta}\left[\frac{\partial v_r}{\partial\phi} - \frac{\partial}{\partial r}\big(r\sin\theta\,v_\phi\big)\right] \\
&= \frac{1}{r}\left[\frac{1}{\sin\theta}\frac{\partial v_r}{\partial\phi} - \frac{\partial}{\partial r}\big(r\,v_\phi\big)\right] \\[2mm]
(\nabla\times\mathbf{v})_\phi &= \frac{1}{h_rh_\theta}\left[\frac{\partial}{\partial r}\big(h_\theta v_\theta\big) - \frac{\partial}{\partial\theta}\big(h_rv_r\big)\right] = \frac{1}{r}\left[\frac{\partial}{\partial r}\big(r\,v_\theta\big) - \frac{\partial v_r}{\partial\theta}\right]
\end{aligned}$$

$r$ 성분에서는 $r$ 이 $\theta$, $\phi$ 와 무관해 하나씩 꺼내 $1/r^2$ 중 하나와 지웠고, $\theta$ 성분에서는 $\sin\theta$ 가 $r$ 과 무관해 꺼내서 앞의 $1/\sin\theta$ 와 지웠다.

**Laplacian.** $h_2h_3/h_1 = r^2\sin\theta$, $h_3h_1/h_2 = \sin\theta$, $h_1h_2/h_3 = 1/\sin\theta$ 를 넣는다.

$$\nabla^2 T = \frac{1}{r^2\sin\theta}\left[\frac{\partial}{\partial r}\left(r^2\sin\theta\frac{\partial T}{\partial r}\right) + \frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial T}{\partial\theta}\right) + \frac{\partial}{\partial\phi}\left(\frac{1}{\sin\theta}\frac{\partial T}{\partial\phi}\right)\right]$$

$$\nabla^2 T = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial T}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 T}{\partial\phi^2}$$

이것들이 Griffiths 앞표지 안쪽에 있는 공식 전부다. **외우지 말고, 필요할 때 $h_i$ 세 개로 다시 만들자.**

### 예제 — 구의 부피

$$V = \int d\tau = \int_0^R\!\!\int_0^\pi\!\!\int_0^{2\pi} r^2\sin\theta\,d\phi\,d\theta\,dr = \left(\frac{R^3}{3}\right)(2)(2\pi) = \frac{4}{3}\pi R^3$$

부피 요소의 $r^2\sin\theta$ 가 구면좌표의 Jacobian $h_rh_\theta h_\phi$ 다. $\theta$ 적분에서 $\int_0^\pi \sin\theta\,d\theta = 2$ 이고 $\phi$ 적분이 $2\pi$ 를 준다.

---

## 0A.10 Dirac 델타 함수 ★★★

> **참고 자료** — Griffiths §1.5 (p.45) / Boas Ch.8 §11 (p.449) / 더 깊게 → Arfken 7판 §1.11 (p.75)
{: .note-src}

점전하처럼 **한 점에 모두 모여 있는 양**을 밀도로 쓰려면 보통 함수로는 안 된다. 그 자리에서 무한대이고 다른 곳에서는 0인데 적분하면 유한해야 하기 때문이다. 이런 대상을 다루는 규칙을 세우고, 그 규칙으로 §1에서 미뤄 둔 $\nabla\cdot(\hat{𝓻}/𝓇^2)$ 를 계산하는 것이 이 절의 목표다.

### 1차원

> 다음 두 조건을 만족하는 대상을 **Dirac delta function(디랙 델타 함수)** $\delta(x)$ 라 한다.
>
> $$\delta(x) = \begin{cases} 0, & x \ne 0 \\ \infty, & x = 0 \end{cases}, \qquad \int_{-\infty}^{\infty}\delta(x)\,dx = 1$$
{: .note-stmt}

적분한 값 1에는 단위가 없다. 그래서 $\delta(x)$ 의 단위는 $dx$ 의 단위의 역수다. $x$ 가 길이이면 $\delta(x)$ 의 단위는 $\text{m}^{-1}$ 이다.

**중요** — $\delta(x)$ 는 **함수가 아니다.** 적분 기호 안에 들어갔을 때만 뜻을 갖는다. "$\delta(0)$ 의 값은 얼마인가" 같은 질문은 성립하지 않는다. 항상 **적분 속에서** 다뤄야 한다.
{: .notice--danger}

### 함수열의 극한으로 보기

$\delta(x)$ 를 머릿속에 그리는 가장 좋은 방법은 **넓이가 1인 봉우리를 점점 좁혀 가는 것**이다. 가장 단순한 예는 폭 $\epsilon$, 높이 $1/\epsilon$ 인 직사각형이다. 넓이는 $\epsilon\times(1/\epsilon) = 1$ 로 $\epsilon$ 과 상관없고, $\epsilon \to 0$ 이면 높이만 무한대로 간다.

봉우리가 매끄러운 쪽이 다루기 편하면 가우시안을 쓴다.

$$\delta_\sigma(x) = \frac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/2\sigma^2}$$

넓이가 정말 1인지 확인하자. $u = x/(\sigma\sqrt{2})$ 로 치환하면 $dx = \sigma\sqrt{2}\,du$ 이므로

$$\int_{-\infty}^{\infty}\delta_\sigma(x)\,dx = \frac{\sigma\sqrt{2}}{\sigma\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{-u^2}\,du = \frac{I}{\sqrt{\pi}}, \qquad I \equiv \int_{-\infty}^{\infty}e^{-u^2}\,du$$

$e^{-u^2}$ 의 원시함수는 초등함수로 쓸 수 없어서 $I$ 는 그대로는 풀리지 않는다. 대신 **제곱해서 평면 위의 적분으로 바꾸면** §9의 극좌표 넓이요소 $s\,ds\,d\phi$ 로 바로 풀린다.

$$\begin{aligned}
I^2 &= \int_{-\infty}^{\infty}e^{-x^2}dx\int_{-\infty}^{\infty}e^{-y^2}dy = \iint e^{-(x^2+y^2)}\,dx\,dy \\
&= \int_0^{2\pi}\!\!\int_0^{\infty}e^{-s^2}\,s\,ds\,d\phi = 2\pi\cdot\frac{1}{2} = \pi
\end{aligned}$$

$s$ 적분은 $t = s^2$ 으로 치환한다. $dt = 2s\,ds$ 이므로 $\frac{1}{2}\int_0^\infty e^{-t}\,dt = \frac{1}{2}$ 이다. 따라서 $I = \sqrt{\pi}$ 이고 넓이는 정확히 1이다.

**$\sigma$ 가 얼마이든 넓이는 1이다.** 높이 $1/(\sigma\sqrt{2\pi})$ 만 $\sigma \to 0$ 에서 무한대로 간다. 그 극한이 $\delta(x)$ 다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 280" width="100%" role="img" aria-label="그림 15 — 폭 σ 를 줄일수록 높이 1/(σ√2π) 가 커지는 가우시안. 넓이는 모두 1 로 같다. σ → 0 의 극한이 δ(x) 다 — 한 점에만 몰려 있고 넓이가 1 이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-delta-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="13.7,228.5 446.3,228.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-delta-currentColor)"/>
<text x="442.7" y="251.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="end" opacity="0.70" dy="0"><tspan font-style="italic">x</tspan></text>
<polygon points="17.3,227.8 19.1,227.7 20.9,227.7 22.6,227.6 24.4,227.6 26.2,227.5 28.0,227.4 29.7,227.4 31.5,227.3 33.3,227.2 35.1,227.1 36.8,227.1 38.6,227.0 40.4,226.9 42.1,226.8 43.9,226.7 45.7,226.5 47.5,226.4 49.2,226.3 51.0,226.2 52.8,226.0 54.5,225.9 56.3,225.7 58.1,225.6 59.9,225.4 61.6,225.2 63.4,225.0 65.2,224.9 67.0,224.7 68.7,224.4 70.5,224.2 72.3,224.0 74.0,223.8 75.8,223.5 77.6,223.3 79.4,223.0 81.1,222.7 82.9,222.4 84.7,222.1 86.4,221.8 88.2,221.5 90.0,221.2 91.8,220.8 93.5,220.5 95.3,220.1 97.1,219.8 98.9,219.4 100.6,219.0 102.4,218.6 104.2,218.1 105.9,217.7 107.7,217.3 109.5,216.8 111.3,216.3 113.0,215.9 114.8,215.4 116.6,214.9 118.3,214.3 120.1,213.8 121.9,213.3 123.7,212.7 125.4,212.2 127.2,211.6 129.0,211.0 130.8,210.5 132.5,209.9 134.3,209.3 136.1,208.7 137.8,208.0 139.6,207.4 141.4,206.8 143.2,206.2 144.9,205.5 146.7,204.9 148.5,204.2 150.3,203.6 152.0,202.9 153.8,202.3 155.6,201.6 157.3,200.9 159.1,200.3 160.9,199.6 162.7,199.0 164.4,198.3 166.2,197.7 168.0,197.0 169.7,196.4 171.5,195.7 173.3,195.1 175.1,194.5 176.8,193.9 178.6,193.3 180.4,192.7 182.2,192.1 183.9,191.6 185.7,191.0 187.5,190.5 189.2,189.9 191.0,189.4 192.8,188.9 194.6,188.5 196.3,188.0 198.1,187.6 199.9,187.1 201.6,186.7 203.4,186.4 205.2,186.0 207.0,185.7 208.7,185.4 210.5,185.1 212.3,184.8 214.0,184.6 215.8,184.3 217.6,184.1 219.4,184.0 221.1,183.8 222.9,183.7 224.7,183.6 226.5,183.6 228.2,183.5 230.0,183.5 231.8,183.5 233.5,183.6 235.3,183.6 237.1,183.7 238.9,183.8 240.6,184.0 242.4,184.1 244.2,184.3 245.9,184.6 247.7,184.8 249.5,185.1 251.3,185.4 253.0,185.7 254.8,186.0 256.6,186.4 258.4,186.7 260.1,187.1 261.9,187.6 263.7,188.0 265.4,188.5 267.2,188.9 269.0,189.4 270.8,189.9 272.5,190.5 274.3,191.0 276.1,191.6 277.9,192.1 279.6,192.7 281.4,193.3 283.2,193.9 284.9,194.5 286.7,195.1 288.5,195.7 290.3,196.4 292.0,197.0 293.8,197.7 295.6,198.3 297.3,199.0 299.1,199.6 300.9,200.3 302.7,200.9 304.4,201.6 306.2,202.3 308.0,202.9 309.8,203.6 311.5,204.2 313.3,204.9 315.1,205.5 316.8,206.2 318.6,206.8 320.4,207.4 322.2,208.0 323.9,208.7 325.7,209.3 327.5,209.9 329.2,210.5 331.0,211.0 332.8,211.6 334.6,212.2 336.3,212.7 338.1,213.3 339.9,213.8 341.6,214.3 343.4,214.9 345.2,215.4 347.0,215.9 348.7,216.3 350.5,216.8 352.3,217.3 354.1,217.7 355.8,218.1 357.6,218.6 359.4,219.0 361.1,219.4 362.9,219.8 364.7,220.1 366.5,220.5 368.2,220.8 370.0,221.2 371.8,221.5 373.5,221.8 375.3,222.1 377.1,222.4 378.9,222.7 380.6,223.0 382.4,223.3 384.2,223.5 386.0,223.8 387.7,224.0 389.5,224.2 391.3,224.4 393.0,224.7 394.8,224.9 396.6,225.0 398.4,225.2 400.1,225.4 401.9,225.6 403.7,225.7 405.5,225.9 407.2,226.0 409.0,226.2 410.8,226.3 412.5,226.4 414.3,226.5 416.1,226.7 417.9,226.8 419.6,226.9 421.4,227.0 423.2,227.1 424.9,227.1 426.7,227.2 428.5,227.3 430.3,227.4 432.0,227.4 433.8,227.5 435.6,227.6 437.4,227.6 439.1,227.7 440.9,227.7 442.7,227.8 442.7,228.5 17.3,228.5" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.10"/>
<polyline points="17.3,227.8 19.1,227.7 20.9,227.7 22.6,227.6 24.4,227.6 26.2,227.5 28.0,227.4 29.7,227.4 31.5,227.3 33.3,227.2 35.1,227.1 36.8,227.1 38.6,227.0 40.4,226.9 42.1,226.8 43.9,226.7 45.7,226.5 47.5,226.4 49.2,226.3 51.0,226.2 52.8,226.0 54.5,225.9 56.3,225.7 58.1,225.6 59.9,225.4 61.6,225.2 63.4,225.0 65.2,224.9 67.0,224.7 68.7,224.4 70.5,224.2 72.3,224.0 74.0,223.8 75.8,223.5 77.6,223.3 79.4,223.0 81.1,222.7 82.9,222.4 84.7,222.1 86.4,221.8 88.2,221.5 90.0,221.2 91.8,220.8 93.5,220.5 95.3,220.1 97.1,219.8 98.9,219.4 100.6,219.0 102.4,218.6 104.2,218.1 105.9,217.7 107.7,217.3 109.5,216.8 111.3,216.3 113.0,215.9 114.8,215.4 116.6,214.9 118.3,214.3 120.1,213.8 121.9,213.3 123.7,212.7 125.4,212.2 127.2,211.6 129.0,211.0 130.8,210.5 132.5,209.9 134.3,209.3 136.1,208.7 137.8,208.0 139.6,207.4 141.4,206.8 143.2,206.2 144.9,205.5 146.7,204.9 148.5,204.2 150.3,203.6 152.0,202.9 153.8,202.3 155.6,201.6 157.3,200.9 159.1,200.3 160.9,199.6 162.7,199.0 164.4,198.3 166.2,197.7 168.0,197.0 169.7,196.4 171.5,195.7 173.3,195.1 175.1,194.5 176.8,193.9 178.6,193.3 180.4,192.7 182.2,192.1 183.9,191.6 185.7,191.0 187.5,190.5 189.2,189.9 191.0,189.4 192.8,188.9 194.6,188.5 196.3,188.0 198.1,187.6 199.9,187.1 201.6,186.7 203.4,186.4 205.2,186.0 207.0,185.7 208.7,185.4 210.5,185.1 212.3,184.8 214.0,184.6 215.8,184.3 217.6,184.1 219.4,184.0 221.1,183.8 222.9,183.7 224.7,183.6 226.5,183.6 228.2,183.5 230.0,183.5 231.8,183.5 233.5,183.6 235.3,183.6 237.1,183.7 238.9,183.8 240.6,184.0 242.4,184.1 244.2,184.3 245.9,184.6 247.7,184.8 249.5,185.1 251.3,185.4 253.0,185.7 254.8,186.0 256.6,186.4 258.4,186.7 260.1,187.1 261.9,187.6 263.7,188.0 265.4,188.5 267.2,188.9 269.0,189.4 270.8,189.9 272.5,190.5 274.3,191.0 276.1,191.6 277.9,192.1 279.6,192.7 281.4,193.3 283.2,193.9 284.9,194.5 286.7,195.1 288.5,195.7 290.3,196.4 292.0,197.0 293.8,197.7 295.6,198.3 297.3,199.0 299.1,199.6 300.9,200.3 302.7,200.9 304.4,201.6 306.2,202.3 308.0,202.9 309.8,203.6 311.5,204.2 313.3,204.9 315.1,205.5 316.8,206.2 318.6,206.8 320.4,207.4 322.2,208.0 323.9,208.7 325.7,209.3 327.5,209.9 329.2,210.5 331.0,211.0 332.8,211.6 334.6,212.2 336.3,212.7 338.1,213.3 339.9,213.8 341.6,214.3 343.4,214.9 345.2,215.4 347.0,215.9 348.7,216.3 350.5,216.8 352.3,217.3 354.1,217.7 355.8,218.1 357.6,218.6 359.4,219.0 361.1,219.4 362.9,219.8 364.7,220.1 366.5,220.5 368.2,220.8 370.0,221.2 371.8,221.5 373.5,221.8 375.3,222.1 377.1,222.4 378.9,222.7 380.6,223.0 382.4,223.3 384.2,223.5 386.0,223.8 387.7,224.0 389.5,224.2 391.3,224.4 393.0,224.7 394.8,224.9 396.6,225.0 398.4,225.2 400.1,225.4 401.9,225.6 403.7,225.7 405.5,225.9 407.2,226.0 409.0,226.2 410.8,226.3 412.5,226.4 414.3,226.5 416.1,226.7 417.9,226.8 419.6,226.9 421.4,227.0 423.2,227.1 424.9,227.1 426.7,227.2 428.5,227.3 430.3,227.4 432.0,227.4 433.8,227.5 435.6,227.6 437.4,227.6 439.1,227.7 440.9,227.7 442.7,227.8" stroke="#3987e5" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="279.1" y="187.1" fill="#3987e5" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">σ</tspan><tspan> = 1</tspan></text>
<polygon points="17.3,228.5 19.1,228.5 20.9,228.5 22.6,228.5 24.4,228.5 26.2,228.5 28.0,228.5 29.7,228.5 31.5,228.5 33.3,228.5 35.1,228.5 36.8,228.5 38.6,228.5 40.4,228.5 42.1,228.5 43.9,228.5 45.7,228.5 47.5,228.5 49.2,228.5 51.0,228.5 52.8,228.4 54.5,228.4 56.3,228.4 58.1,228.4 59.9,228.4 61.6,228.4 63.4,228.4 65.2,228.4 67.0,228.4 68.7,228.4 70.5,228.4 72.3,228.4 74.0,228.4 75.8,228.4 77.6,228.4 79.4,228.4 81.1,228.4 82.9,228.4 84.7,228.4 86.4,228.4 88.2,228.4 90.0,228.4 91.8,228.4 93.5,228.4 95.3,228.3 97.1,228.3 98.9,228.3 100.6,228.3 102.4,228.2 104.2,228.2 105.9,228.2 107.7,228.1 109.5,228.0 111.3,228.0 113.0,227.9 114.8,227.8 116.6,227.7 118.3,227.6 120.1,227.4 121.9,227.3 123.7,227.1 125.4,226.9 127.2,226.7 129.0,226.4 130.8,226.1 132.5,225.8 134.3,225.5 136.1,225.1 137.8,224.6 139.6,224.1 141.4,223.6 143.2,223.0 144.9,222.4 146.7,221.6 148.5,220.9 150.3,220.0 152.0,219.1 153.8,218.1 155.6,217.0 157.3,215.8 159.1,214.6 160.9,213.2 162.7,211.8 164.4,210.3 166.2,208.7 168.0,207.0 169.7,205.2 171.5,203.3 173.3,201.3 175.1,199.2 176.8,197.0 178.6,194.8 180.4,192.5 182.2,190.1 183.9,187.6 185.7,185.1 187.5,182.6 189.2,180.0 191.0,177.4 192.8,174.7 194.6,172.1 196.3,169.5 198.1,166.9 199.9,164.3 201.6,161.8 203.4,159.3 205.2,156.9 207.0,154.7 208.7,152.5 210.5,150.4 212.3,148.5 214.0,146.7 215.8,145.0 217.6,143.5 219.4,142.3 221.1,141.1 222.9,140.2 224.7,139.5 226.5,139.0 228.2,138.7 230.0,138.5 231.8,138.7 233.5,139.0 235.3,139.5 237.1,140.2 238.9,141.1 240.6,142.3 242.4,143.5 244.2,145.0 245.9,146.7 247.7,148.5 249.5,150.4 251.3,152.5 253.0,154.7 254.8,156.9 256.6,159.3 258.4,161.8 260.1,164.3 261.9,166.9 263.7,169.5 265.4,172.1 267.2,174.7 269.0,177.4 270.8,180.0 272.5,182.6 274.3,185.1 276.1,187.6 277.9,190.1 279.6,192.5 281.4,194.8 283.2,197.0 284.9,199.2 286.7,201.3 288.5,203.3 290.3,205.2 292.0,207.0 293.8,208.7 295.6,210.3 297.3,211.8 299.1,213.2 300.9,214.6 302.7,215.8 304.4,217.0 306.2,218.1 308.0,219.1 309.8,220.0 311.5,220.9 313.3,221.6 315.1,222.4 316.8,223.0 318.6,223.6 320.4,224.1 322.2,224.6 323.9,225.1 325.7,225.5 327.5,225.8 329.2,226.1 331.0,226.4 332.8,226.7 334.6,226.9 336.3,227.1 338.1,227.3 339.9,227.4 341.6,227.6 343.4,227.7 345.2,227.8 347.0,227.9 348.7,228.0 350.5,228.0 352.3,228.1 354.1,228.2 355.8,228.2 357.6,228.2 359.4,228.3 361.1,228.3 362.9,228.3 364.7,228.3 366.5,228.4 368.2,228.4 370.0,228.4 371.8,228.4 373.5,228.4 375.3,228.4 377.1,228.4 378.9,228.4 380.6,228.4 382.4,228.4 384.2,228.4 386.0,228.4 387.7,228.4 389.5,228.4 391.3,228.4 393.0,228.4 394.8,228.4 396.6,228.4 398.4,228.4 400.1,228.4 401.9,228.4 403.7,228.4 405.5,228.4 407.2,228.4 409.0,228.5 410.8,228.5 412.5,228.5 414.3,228.5 416.1,228.5 417.9,228.5 419.6,228.5 421.4,228.5 423.2,228.5 424.9,228.5 426.7,228.5 428.5,228.5 430.3,228.5 432.0,228.5 433.8,228.5 435.6,228.5 437.4,228.5 439.1,228.5 440.9,228.5 442.7,228.5 442.7,228.5 17.3,228.5" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.10"/>
<polyline points="17.3,228.5 19.1,228.5 20.9,228.5 22.6,228.5 24.4,228.5 26.2,228.5 28.0,228.5 29.7,228.5 31.5,228.5 33.3,228.5 35.1,228.5 36.8,228.5 38.6,228.5 40.4,228.5 42.1,228.5 43.9,228.5 45.7,228.5 47.5,228.5 49.2,228.5 51.0,228.5 52.8,228.4 54.5,228.4 56.3,228.4 58.1,228.4 59.9,228.4 61.6,228.4 63.4,228.4 65.2,228.4 67.0,228.4 68.7,228.4 70.5,228.4 72.3,228.4 74.0,228.4 75.8,228.4 77.6,228.4 79.4,228.4 81.1,228.4 82.9,228.4 84.7,228.4 86.4,228.4 88.2,228.4 90.0,228.4 91.8,228.4 93.5,228.4 95.3,228.3 97.1,228.3 98.9,228.3 100.6,228.3 102.4,228.2 104.2,228.2 105.9,228.2 107.7,228.1 109.5,228.0 111.3,228.0 113.0,227.9 114.8,227.8 116.6,227.7 118.3,227.6 120.1,227.4 121.9,227.3 123.7,227.1 125.4,226.9 127.2,226.7 129.0,226.4 130.8,226.1 132.5,225.8 134.3,225.5 136.1,225.1 137.8,224.6 139.6,224.1 141.4,223.6 143.2,223.0 144.9,222.4 146.7,221.6 148.5,220.9 150.3,220.0 152.0,219.1 153.8,218.1 155.6,217.0 157.3,215.8 159.1,214.6 160.9,213.2 162.7,211.8 164.4,210.3 166.2,208.7 168.0,207.0 169.7,205.2 171.5,203.3 173.3,201.3 175.1,199.2 176.8,197.0 178.6,194.8 180.4,192.5 182.2,190.1 183.9,187.6 185.7,185.1 187.5,182.6 189.2,180.0 191.0,177.4 192.8,174.7 194.6,172.1 196.3,169.5 198.1,166.9 199.9,164.3 201.6,161.8 203.4,159.3 205.2,156.9 207.0,154.7 208.7,152.5 210.5,150.4 212.3,148.5 214.0,146.7 215.8,145.0 217.6,143.5 219.4,142.3 221.1,141.1 222.9,140.2 224.7,139.5 226.5,139.0 228.2,138.7 230.0,138.5 231.8,138.7 233.5,139.0 235.3,139.5 237.1,140.2 238.9,141.1 240.6,142.3 242.4,143.5 244.2,145.0 245.9,146.7 247.7,148.5 249.5,150.4 251.3,152.5 253.0,154.7 254.8,156.9 256.6,159.3 258.4,161.8 260.1,164.3 261.9,166.9 263.7,169.5 265.4,172.1 267.2,174.7 269.0,177.4 270.8,180.0 272.5,182.6 274.3,185.1 276.1,187.6 277.9,190.1 279.6,192.5 281.4,194.8 283.2,197.0 284.9,199.2 286.7,201.3 288.5,203.3 290.3,205.2 292.0,207.0 293.8,208.7 295.6,210.3 297.3,211.8 299.1,213.2 300.9,214.6 302.7,215.8 304.4,217.0 306.2,218.1 308.0,219.1 309.8,220.0 311.5,220.9 313.3,221.6 315.1,222.4 316.8,223.0 318.6,223.6 320.4,224.1 322.2,224.6 323.9,225.1 325.7,225.5 327.5,225.8 329.2,226.1 331.0,226.4 332.8,226.7 334.6,226.9 336.3,227.1 338.1,227.3 339.9,227.4 341.6,227.6 343.4,227.7 345.2,227.8 347.0,227.9 348.7,228.0 350.5,228.0 352.3,228.1 354.1,228.2 355.8,228.2 357.6,228.2 359.4,228.3 361.1,228.3 362.9,228.3 364.7,228.3 366.5,228.4 368.2,228.4 370.0,228.4 371.8,228.4 373.5,228.4 375.3,228.4 377.1,228.4 378.9,228.4 380.6,228.4 382.4,228.4 384.2,228.4 386.0,228.4 387.7,228.4 389.5,228.4 391.3,228.4 393.0,228.4 394.8,228.4 396.6,228.4 398.4,228.4 400.1,228.4 401.9,228.4 403.7,228.4 405.5,228.4 407.2,228.4 409.0,228.5 410.8,228.5 412.5,228.5 414.3,228.5 416.1,228.5 417.9,228.5 419.6,228.5 421.4,228.5 423.2,228.5 424.9,228.5 426.7,228.5 428.5,228.5 430.3,228.5 432.0,228.5 433.8,228.5 435.6,228.5 437.4,228.5 439.1,228.5 440.9,228.5 442.7,228.5" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="259.0" y="145.7" fill="#d95926" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">σ</tspan><tspan> = 1/2</tspan></text>
<polygon points="17.3,228.5 19.1,228.5 20.9,228.5 22.6,228.5 24.4,228.5 26.2,228.5 28.0,228.5 29.7,228.5 31.5,228.5 33.3,228.5 35.1,228.5 36.8,228.5 38.6,228.5 40.4,228.5 42.1,228.5 43.9,228.5 45.7,228.5 47.5,228.5 49.2,228.5 51.0,228.5 52.8,228.5 54.5,228.5 56.3,228.5 58.1,228.5 59.9,228.5 61.6,228.5 63.4,228.5 65.2,228.5 67.0,228.5 68.7,228.5 70.5,228.5 72.3,228.5 74.0,228.5 75.8,228.5 77.6,228.5 79.4,228.5 81.1,228.5 82.9,228.5 84.7,228.5 86.4,228.5 88.2,228.5 90.0,228.5 91.8,228.5 93.5,228.5 95.3,228.5 97.1,228.5 98.9,228.5 100.6,228.5 102.4,228.5 104.2,228.5 105.9,228.5 107.7,228.5 109.5,228.5 111.3,228.5 113.0,228.5 114.8,228.5 116.6,228.5 118.3,228.5 120.1,228.5 121.9,228.5 123.7,228.5 125.4,228.5 127.2,228.5 129.0,228.5 130.8,228.5 132.5,228.5 134.3,228.5 136.1,228.5 137.8,228.5 139.6,228.4 141.4,228.4 143.2,228.4 144.9,228.4 146.7,228.4 148.5,228.4 150.3,228.4 152.0,228.4 153.8,228.4 155.6,228.4 157.3,228.4 159.1,228.3 160.9,228.3 162.7,228.2 164.4,228.2 166.2,228.0 168.0,227.9 169.7,227.6 171.5,227.3 173.3,226.9 175.1,226.4 176.8,225.8 178.6,224.9 180.4,223.8 182.2,222.5 183.9,220.8 185.7,218.8 187.5,216.3 189.2,213.3 191.0,209.7 192.8,205.5 194.6,200.7 196.3,195.2 198.1,188.9 199.9,181.9 201.6,174.1 203.4,165.6 205.2,156.5 207.0,146.8 208.7,136.7 210.5,126.3 212.3,115.8 214.0,105.3 215.8,95.1 217.6,85.4 219.4,76.5 221.1,68.5 222.9,61.6 224.7,56.0 226.5,52.0 228.2,49.5 230.0,48.6 231.8,49.5 233.5,52.0 235.3,56.0 237.1,61.6 238.9,68.5 240.6,76.5 242.4,85.4 244.2,95.1 245.9,105.3 247.7,115.8 249.5,126.3 251.3,136.7 253.0,146.8 254.8,156.5 256.6,165.6 258.4,174.1 260.1,181.9 261.9,188.9 263.7,195.2 265.4,200.7 267.2,205.5 269.0,209.7 270.8,213.3 272.5,216.3 274.3,218.8 276.1,220.8 277.9,222.5 279.6,223.8 281.4,224.9 283.2,225.8 284.9,226.4 286.7,226.9 288.5,227.3 290.3,227.6 292.0,227.9 293.8,228.0 295.6,228.2 297.3,228.2 299.1,228.3 300.9,228.3 302.7,228.4 304.4,228.4 306.2,228.4 308.0,228.4 309.8,228.4 311.5,228.4 313.3,228.4 315.1,228.4 316.8,228.4 318.6,228.4 320.4,228.4 322.2,228.5 323.9,228.5 325.7,228.5 327.5,228.5 329.2,228.5 331.0,228.5 332.8,228.5 334.6,228.5 336.3,228.5 338.1,228.5 339.9,228.5 341.6,228.5 343.4,228.5 345.2,228.5 347.0,228.5 348.7,228.5 350.5,228.5 352.3,228.5 354.1,228.5 355.8,228.5 357.6,228.5 359.4,228.5 361.1,228.5 362.9,228.5 364.7,228.5 366.5,228.5 368.2,228.5 370.0,228.5 371.8,228.5 373.5,228.5 375.3,228.5 377.1,228.5 378.9,228.5 380.6,228.5 382.4,228.5 384.2,228.5 386.0,228.5 387.7,228.5 389.5,228.5 391.3,228.5 393.0,228.5 394.8,228.5 396.6,228.5 398.4,228.5 400.1,228.5 401.9,228.5 403.7,228.5 405.5,228.5 407.2,228.5 409.0,228.5 410.8,228.5 412.5,228.5 414.3,228.5 416.1,228.5 417.9,228.5 419.6,228.5 421.4,228.5 423.2,228.5 424.9,228.5 426.7,228.5 428.5,228.5 430.3,228.5 432.0,228.5 433.8,228.5 435.6,228.5 437.4,228.5 439.1,228.5 440.9,228.5 442.7,228.5 442.7,228.5 17.3,228.5" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.10"/>
<polyline points="17.3,228.5 19.1,228.5 20.9,228.5 22.6,228.5 24.4,228.5 26.2,228.5 28.0,228.5 29.7,228.5 31.5,228.5 33.3,228.5 35.1,228.5 36.8,228.5 38.6,228.5 40.4,228.5 42.1,228.5 43.9,228.5 45.7,228.5 47.5,228.5 49.2,228.5 51.0,228.5 52.8,228.5 54.5,228.5 56.3,228.5 58.1,228.5 59.9,228.5 61.6,228.5 63.4,228.5 65.2,228.5 67.0,228.5 68.7,228.5 70.5,228.5 72.3,228.5 74.0,228.5 75.8,228.5 77.6,228.5 79.4,228.5 81.1,228.5 82.9,228.5 84.7,228.5 86.4,228.5 88.2,228.5 90.0,228.5 91.8,228.5 93.5,228.5 95.3,228.5 97.1,228.5 98.9,228.5 100.6,228.5 102.4,228.5 104.2,228.5 105.9,228.5 107.7,228.5 109.5,228.5 111.3,228.5 113.0,228.5 114.8,228.5 116.6,228.5 118.3,228.5 120.1,228.5 121.9,228.5 123.7,228.5 125.4,228.5 127.2,228.5 129.0,228.5 130.8,228.5 132.5,228.5 134.3,228.5 136.1,228.5 137.8,228.5 139.6,228.4 141.4,228.4 143.2,228.4 144.9,228.4 146.7,228.4 148.5,228.4 150.3,228.4 152.0,228.4 153.8,228.4 155.6,228.4 157.3,228.4 159.1,228.3 160.9,228.3 162.7,228.2 164.4,228.2 166.2,228.0 168.0,227.9 169.7,227.6 171.5,227.3 173.3,226.9 175.1,226.4 176.8,225.8 178.6,224.9 180.4,223.8 182.2,222.5 183.9,220.8 185.7,218.8 187.5,216.3 189.2,213.3 191.0,209.7 192.8,205.5 194.6,200.7 196.3,195.2 198.1,188.9 199.9,181.9 201.6,174.1 203.4,165.6 205.2,156.5 207.0,146.8 208.7,136.7 210.5,126.3 212.3,115.8 214.0,105.3 215.8,95.1 217.6,85.4 219.4,76.5 221.1,68.5 222.9,61.6 224.7,56.0 226.5,52.0 228.2,49.5 230.0,48.6 231.8,49.5 233.5,52.0 235.3,56.0 237.1,61.6 238.9,68.5 240.6,76.5 242.4,85.4 244.2,95.1 245.9,105.3 247.7,115.8 249.5,126.3 251.3,136.7 253.0,146.8 254.8,156.5 256.6,165.6 258.4,174.1 260.1,181.9 261.9,188.9 263.7,195.2 265.4,200.7 267.2,205.5 269.0,209.7 270.8,213.3 272.5,216.3 274.3,218.8 276.1,220.8 277.9,222.5 279.6,223.8 281.4,224.9 283.2,225.8 284.9,226.4 286.7,226.9 288.5,227.3 290.3,227.6 292.0,227.9 293.8,228.0 295.6,228.2 297.3,228.2 299.1,228.3 300.9,228.3 302.7,228.4 304.4,228.4 306.2,228.4 308.0,228.4 309.8,228.4 311.5,228.4 313.3,228.4 315.1,228.4 316.8,228.4 318.6,228.4 320.4,228.4 322.2,228.5 323.9,228.5 325.7,228.5 327.5,228.5 329.2,228.5 331.0,228.5 332.8,228.5 334.6,228.5 336.3,228.5 338.1,228.5 339.9,228.5 341.6,228.5 343.4,228.5 345.2,228.5 347.0,228.5 348.7,228.5 350.5,228.5 352.3,228.5 354.1,228.5 355.8,228.5 357.6,228.5 359.4,228.5 361.1,228.5 362.9,228.5 364.7,228.5 366.5,228.5 368.2,228.5 370.0,228.5 371.8,228.5 373.5,228.5 375.3,228.5 377.1,228.5 378.9,228.5 380.6,228.5 382.4,228.5 384.2,228.5 386.0,228.5 387.7,228.5 389.5,228.5 391.3,228.5 393.0,228.5 394.8,228.5 396.6,228.5 398.4,228.5 400.1,228.5 401.9,228.5 403.7,228.5 405.5,228.5 407.2,228.5 409.0,228.5 410.8,228.5 412.5,228.5 414.3,228.5 416.1,228.5 417.9,228.5 419.6,228.5 421.4,228.5 423.2,228.5 424.9,228.5 426.7,228.5 428.5,228.5 430.3,228.5 432.0,228.5 433.8,228.5 435.6,228.5 437.4,228.5 439.1,228.5 440.9,228.5 442.7,228.5" stroke="#199e70" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="248.9" y="63.0" fill="#199e70" font-size="12" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">σ</tspan><tspan> = 1/4</tspan></text>
<text x="17.3" y="48.2" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="0">넓이는 모두 1</text>
<path d="M462,140 L522,140" fill="none" stroke="currentColor" stroke-width="1.8" opacity="1.00" marker-end="url(#ah-delta-currentColor)"/>
<text x="492.0" y="128.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">σ</tspan><tspan> → 0</tspan></text>
<polyline points="533.3,228.5 686.7,228.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-delta-currentColor)"/>
<polyline points="610.0,228.5 610.0,42.5" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-delta-currentColor)"/>
<text x="616.7" y="53.8" fill="currentColor" font-size="15" font-weight="600" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">δ</tspan><tspan>(</tspan><tspan font-style="italic">x</tspan><tspan>)</tspan></text>
<text x="616.7" y="82.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.80" dy="0">넓이 1</text>
<text x="610.0" y="251.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="middle" opacity="0.70" dy="0">0</text>
</svg>
<figcaption><b>그림 15</b> — 폭 <i>σ</i> 를 줄일수록 높이 1/(<i>σ</i>√2π) 가 커지는 가우시안. 넓이는 모두 1 로 같다. <i>σ</i> → 0 의 극한이 <i>δ</i>(<i>x</i>) 다 — 한 점에만 몰려 있고 넓이가 1 이다.</figcaption>
</figure></div>

> **더 공부하려면** — 델타 함수를 함수열의 극한으로 보는 방법과 다른 함수열의 예는 Boas 3판 Ch.8 §11 (p.449), 함수열로 세우는 엄밀한 정의는 Arfken 7판 §1.11 (p.75).
{: .note-src}

### 골라내기

델타 함수의 쓸모는 거의 전부 다음 성질에서 나온다. $f(x)$ 를 연속인 보통 함수라고 하자.

곱 $f(x)\,\delta(x-a)$ 는 $x \ne a$ 인 곳에서 0이다. 0이 아닌 유일한 자리 $x = a$ 에서 $f$ 의 값은 $f(a)$ 다. 그러니 $f(x)$ 를 상수 $f(a)$ 로 바꿔 써도 곱은 달라지지 않는다.

$$f(x)\,\delta(x-a) = f(a)\,\delta(x-a)$$

양변을 적분한다. $f(a)$ 는 상수이므로 적분 밖으로 나오고, 남은 적분은 1이다.

$$\int_{-\infty}^{\infty} f(x)\,\delta(x-a)\,dx = f(a)\int_{-\infty}^{\infty}\delta(x-a)\,dx$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\int_{-\infty}^{\infty} f(x)\,\delta(x-a)\,dx = f(a)}$$

이것을 **sifting property(골라내기 성질)** 라 한다. 적분 속의 델타 함수는 $f$ 의 값 가운데 $x = a$ 에서의 값 하나만 골라낸다.

함수열로 보면 더 실감 난다. $\delta_\sigma(x-a)$ 는 $a$ 근처 폭 $\sigma$ 정도에서만 살아 있다. $\sigma$ 가 아주 작으면 그 좁은 구간에서 $f$ 는 거의 $f(a)$ 로 일정하다. 그러니 적분은 $f(a)$ 에 넓이 1을 곱한 것이다.

적분 구간이 $-\infty$ 부터 $\infty$ 일 필요는 없다. **봉우리 $x = a$ 가 구간 안에 있기만 하면** 결과는 같다. 봉우리가 구간 밖에 있으면 구간 안에서 $\delta(x-a)$ 가 어디서나 0이므로 적분은 0이다.

### 예제 — 골라내기

$$\int_{-1}^{4}(x^3 - 2x)\,\delta(x-2)\,dx$$

봉우리 $x = 2$ 가 구간 $-1 \le x \le 4$ 안에 있다. $x^3 - 2x$ 에 $x = 2$ 를 넣으면 $8 - 4 = 4$ 다. 답은 4다.

같은 피적분함수를 $-1 \le x \le 1$ 에서 적분하면 봉우리가 구간 밖에 있으므로 답은 0이다.

### 델타 함수끼리 같다는 것의 뜻

델타 함수는 적분 속에서만 뜻이 있다. 그래서 델타 함수가 들어간 두 식이 같다는 말도 적분으로 정한다.

> 델타 함수가 들어간 두 식 $D_1(x)$, $D_2(x)$ 가 **모든** 보통 함수 $f(x)$ 에 대해
>
> $$\int_{-\infty}^{\infty} f(x)\,D_1(x)\,dx = \int_{-\infty}^{\infty} f(x)\,D_2(x)\,dx$$
>
> 를 만족하면 $D_1(x) = D_2(x)$ 라고 쓴다.
{: .note-stmt}

"모든"이 핵심이다. $D_1$ 과 $D_2$ 가 어떤 점 $x_0$ 근처에서 다르다고 해 보자. $x_0$ 에만 뾰족하게 솟은 $f$ 를 골라 넣으면 두 적분이 달라진다. 그러니 모든 $f$ 에 대해 적분이 같다면 둘을 같은 것으로 보아도 된다. 앞의 $f(x)\delta(x-a) = f(a)\delta(x-a)$ 도 이런 뜻의 등식이다.

### 예제 — $\delta(kx) = \delta(x)/\lvert k\rvert$

$k$ 는 0이 아닌 상수다. 위의 뜻대로, 아무 함수 $f(x)$ 를 곱해 적분한 값을 비교한다.

$$I = \int_{-\infty}^{\infty} f(x)\,\delta(kx)\,dx$$

$u = kx$ 로 치환한다. $x = u/k$, $dx = du/k$ 다. 적분 구간이 어떻게 바뀌는지는 $k$ 의 부호에 달려 있다.

**$k > 0$ 일 때** — $x$ 가 $-\infty$ 에서 $\infty$ 로 가면 $u$ 도 $-\infty$ 에서 $\infty$ 로 간다. 마지막에 $\delta(u)$ 의 골라내기로 $f(u/k)$ 의 $u = 0$ 값인 $f(0)$ 이 남는다.

$$I = \frac{1}{k}\int_{-\infty}^{\infty} f\!\left(\frac{u}{k}\right)\delta(u)\,du = \frac{1}{k}\,f(0)$$

**$k < 0$ 일 때** — $x$ 가 $-\infty$ 에서 $\infty$ 로 가면 $u = kx$ 는 $+\infty$ 에서 $-\infty$ 로 간다. 구간의 위아래가 뒤집힌다. 바로 세우면 부호가 하나 붙는다.

$$\begin{aligned}
I &= \frac{1}{k}\int_{+\infty}^{-\infty} f\!\left(\frac{u}{k}\right)\delta(u)\,du \\
&= -\frac{1}{k}\int_{-\infty}^{\infty} f\!\left(\frac{u}{k}\right)\delta(u)\,du = -\frac{1}{k}\,f(0)
\end{aligned}$$

$k > 0$ 이면 $1/k = 1/\lvert k\rvert$ 이고, $k < 0$ 이면 $-1/k = 1/\lvert k\rvert$ 다. 두 경우가 하나로 묶인다.

$$\int_{-\infty}^{\infty} f(x)\,\delta(kx)\,dx = \frac{f(0)}{\lvert k\rvert} = \int_{-\infty}^{\infty} f(x)\,\frac{\delta(x)}{\lvert k\rvert}\,dx$$

모든 $f$ 에 대해 성립하므로 두 식은 같다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\delta(kx) = \frac{1}{\lvert k\rvert}\,\delta(x)}$$

$k = -1$ 로 놓으면 $\delta(-x) = \delta(x)$ 다. **델타 함수는 짝함수다.** 그래서 $\delta(x-a)$ 와 $\delta(a-x)$ 는 같은 것이다.

### 3차원

3차원 델타 함수는 1차원 셋을 곱해서 만든다.

$$\delta^3(\mathbf{r}) = \delta(x)\,\delta(y)\,\delta(z)$$

원점에서만 무한대이고 나머지에서는 0이다. 전 공간 적분은 세 개의 1차원 적분으로 갈라지고, 하나하나가 1이다.

$$\int_{\text{전 공간}}\delta^3(\mathbf{r})\,d\tau = \int_{-\infty}^{\infty}\delta(x)\,dx\int_{-\infty}^{\infty}\delta(y)\,dy\int_{-\infty}^{\infty}\delta(z)\,dz = 1$$

봉우리를 점 $\mathbf{a} = (a_x, a_y, a_z)$ 로 옮기면 $\delta^3(\mathbf{r}-\mathbf{a}) = \delta(x-a_x)\,\delta(y-a_y)\,\delta(z-a_z)$ 다. 골라내기도 1차원 골라내기를 세 번 하면 된다. $x$ 로 먼저 적분하면 $f(a_x, y, z)$ 가 남고, 이어서 $y$, $z$ 로 적분한다.

$$\begin{aligned}
&\int f(x,y,z)\,\delta(x-a_x)\,\delta(y-a_y)\,\delta(z-a_z)\,dx\,dy\,dz \\
&\qquad= \int f(a_x,y,z)\,\delta(y-a_y)\,\delta(z-a_z)\,dy\,dz \\
&\qquad= \int f(a_x,a_y,z)\,\delta(z-a_z)\,dz = f(a_x,a_y,a_z)
\end{aligned}$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\int_{\text{전 공간}} f(\mathbf{r})\,\delta^3(\mathbf{r}-\mathbf{a})\,d\tau = f(\mathbf{a})}$$

1차원 셋이 모두 짝함수이므로 $\delta^3(-\mathbf{r}) = \delta^3(\mathbf{r})$ 이다. 따라서 $\delta^3(\mathbf{r}-\mathbf{a})$ 와 $\delta^3(\mathbf{a}-\mathbf{r})$ 은 같다.

$\delta^3$ 의 단위는 부피의 역수 $\text{m}^{-3}$ 이다. 밀도와 단위가 같다. 그래서 **점 $\mathbf{r}'$ 에 놓인 점전하 $q$ 의 전하 밀도**를 이렇게 쓸 수 있다.

$$\rho(\mathbf{r}) = q\,\delta^3(\mathbf{r}-\mathbf{r}')$$

전 공간에서 적분하면 $q\int\delta^3(\mathbf{r}-\mathbf{r}')\,d\tau = q$ 로 전체 전하가 맞게 나온다. 이 절 첫머리에서 말한 "한 점에 모인 양의 밀도"가 바로 이것이다.

### $\hat{𝓻}/𝓇^2$ 의 발산

먼저 원천이 원점에 있는 $\mathbf{v} = \hat{r}/r^2$ 을 본다. 어디서나 바깥을 향하고, 멀어질수록 $1/r^2$ 로 약해지는 장이다. 점전하의 전기장이 정확히 이 모양이다. 이렇게 사방으로 퍼져 나가는 장이라면 발산이 커야 할 것 같다.

그런데 구면좌표의 발산 공식(§9)으로 계산하면, $v_r = 1/r^2$, $v_\theta = v_\phi = 0$ 이므로

$$\nabla\cdot\mathbf{v} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 \cdot \frac{1}{r^2}\right) = \frac{1}{r^2}\frac{\partial}{\partial r}(1) = 0$$

**발산이 0이다.** 단, 이 계산은 $r \ne 0$ 에서만 믿을 수 있다. $r = 0$ 에서는 $1/r^2$ 자체가 정의되지 않는다. 위 계산은 원점에서 0으로 나누기를 하고 있다.

이번에는 발산 정리 쪽에서 본다. 원점을 중심으로 한 반지름 $R$ 인 구면 위에서 $\mathbf{v} = \hat{r}/R^2$ 이다. 면적요소는 §9에서 구한 대로 $d\mathbf{a} = R^2\sin\theta\,d\theta\,d\phi\,\hat{r}$ 이다.

$$\mathbf{v}\cdot d\mathbf{a} = \frac{1}{R^2}\cdot R^2\sin\theta\,d\theta\,d\phi = \sin\theta\,d\theta\,d\phi$$

$$\oint\mathbf{v}\cdot d\mathbf{a} = \int_0^{\pi}\sin\theta\,d\theta\int_0^{2\pi}d\phi = \Big[-\cos\theta\Big]_0^{\pi}\cdot 2\pi = 2\cdot 2\pi = 4\pi$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" width="100%" role="img" aria-label="그림 16 — v = r̂/r2 의 단면. 화살표 길이는 1/r2 에 비례한다(원점 가까이는 잘라서 그렸다). 반지름이 다른 두 구면(점선)을 지나는 유량은 모두 4π 다. 넓이가 R2 로 커지는 만큼 장이 1/R2 로 약해지기 때문이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-radial-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="218.2,150.0 218.1,146.9 217.8,143.9 217.4,140.9 216.9,137.9 216.2,134.9 215.3,132.0 214.3,129.1 213.1,126.3 211.8,123.5 210.4,120.8 208.8,118.2 207.1,115.7 205.2,113.3 203.2,111.0 201.1,108.8 198.9,106.6 196.6,104.7 194.2,102.8 191.7,101.1 189.1,99.5 186.4,98.0 183.7,96.7 180.8,95.5 178.0,94.5 175.1,93.7 172.1,92.9 169.1,92.4 166.1,92.0 163.0,91.7 160.0,91.7 157.0,91.7 153.9,92.0 150.9,92.4 147.9,92.9 144.9,93.7 142.0,94.5 139.2,95.5 136.3,96.7 133.6,98.0 130.9,99.5 128.3,101.1 125.8,102.8 123.4,104.7 121.1,106.6 118.9,108.8 116.8,111.0 114.8,113.3 112.9,115.7 111.2,118.2 109.6,120.8 108.2,123.5 106.9,126.3 105.7,129.1 104.7,132.0 103.8,134.9 103.1,137.9 102.6,140.9 102.2,143.9 101.9,146.9 101.8,150.0 101.9,153.1 102.2,156.1 102.6,159.1 103.1,162.1 103.8,165.1 104.7,168.0 105.7,170.9 106.9,173.7 108.2,176.5 109.6,179.2 111.2,181.8 112.9,184.3 114.8,186.7 116.8,189.0 118.9,191.2 121.1,193.4 123.4,195.3 125.8,197.2 128.3,198.9 130.9,200.5 133.6,202.0 136.3,203.3 139.2,204.5 142.0,205.5 144.9,206.3 147.9,207.1 150.9,207.6 153.9,208.0 157.0,208.3 160.0,208.3 163.0,208.3 166.1,208.0 169.1,207.6 172.1,207.1 175.1,206.3 178.0,205.5 180.8,204.5 183.7,203.3 186.4,202.0 189.1,200.5 191.7,198.9 194.2,197.2 196.6,195.3 198.9,193.4 201.1,191.2 203.2,189.0 205.2,186.7 207.1,184.3 208.8,181.8 210.4,179.2 211.8,176.5 213.1,173.7 214.3,170.9 215.3,168.0 216.2,165.1 216.9,162.1 217.4,159.1 217.8,156.1 218.1,153.1 218.2,150.0" stroke="#3987e5" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.05" stroke-dasharray="5 4"/>
<polygon points="267.8,150.0 267.6,144.3 267.2,138.7 266.4,133.1 265.4,127.5 264.1,122.0 262.5,116.6 260.6,111.3 258.4,106.0 256.0,100.9 253.3,96.0 250.4,91.1 247.2,86.5 243.7,82.0 240.1,77.7 236.2,73.6 232.1,69.7 227.8,66.0 223.3,62.6 218.7,59.4 213.9,56.4 208.9,53.7 203.8,51.3 198.6,49.1 193.3,47.2 187.9,45.6 182.4,44.3 176.9,43.3 171.3,42.5 165.6,42.1 160.0,41.9 154.4,42.1 148.7,42.5 143.1,43.3 137.6,44.3 132.1,45.6 126.7,47.2 121.4,49.1 116.2,51.3 111.1,53.7 106.1,56.4 101.3,59.4 96.7,62.6 92.2,66.0 87.9,69.7 83.8,73.6 79.9,77.7 76.3,82.0 72.8,86.5 69.6,91.1 66.7,96.0 64.0,100.9 61.6,106.0 59.4,111.3 57.5,116.6 55.9,122.0 54.6,127.5 53.6,133.1 52.8,138.7 52.4,144.3 52.2,150.0 52.4,155.7 52.8,161.3 53.6,166.9 54.6,172.5 55.9,178.0 57.5,183.4 59.4,188.7 61.6,194.0 64.0,199.1 66.7,204.0 69.6,208.9 72.8,213.5 76.3,218.0 79.9,222.3 83.8,226.4 87.9,230.3 92.2,234.0 96.7,237.4 101.3,240.6 106.1,243.6 111.1,246.3 116.2,248.7 121.4,250.9 126.7,252.8 132.1,254.4 137.6,255.7 143.1,256.7 148.7,257.5 154.4,257.9 160.0,258.1 165.6,257.9 171.3,257.5 176.9,256.7 182.4,255.7 187.9,254.4 193.3,252.8 198.6,250.9 203.8,248.7 208.9,246.3 213.9,243.6 218.7,240.6 223.3,237.4 227.8,234.0 232.1,230.3 236.2,226.4 240.1,222.3 243.7,218.0 247.2,213.5 250.4,208.9 253.3,204.0 256.0,199.1 258.4,194.0 260.6,188.7 262.5,183.4 264.1,178.0 265.4,172.5 266.4,166.9 267.2,161.3 267.6,155.7 267.8,150.0" stroke="#d95926" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.05" stroke-dasharray="5 4"/>
<polyline points="190.6,150.0 215.1,150.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="181.6,128.3 199.0,110.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="160.0,119.3 160.0,94.7" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="138.4,128.3 121.0,110.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="129.4,150.0 104.9,150.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="138.4,171.7 121.0,189.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="160.0,180.7 160.0,205.3" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="181.6,171.7 199.0,189.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="236.9,129.3 257.9,123.7" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="216.3,93.6 231.6,78.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="180.6,72.9 186.2,51.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="139.4,72.9 133.8,51.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="103.7,93.6 88.4,78.1" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="83.1,129.3 62.1,123.7" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="83.1,170.7 62.1,176.3" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="103.7,206.4 88.4,221.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="139.4,227.1 133.8,248.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="180.6,227.1 186.2,248.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="216.3,206.4 231.6,221.9" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="236.9,170.7 257.9,176.3" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="285.5,150.0 294.3,150.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="276.0,101.8 284.0,98.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="248.7,61.0 254.9,54.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="208.0,33.7 211.4,25.6" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="160.0,24.1 160.0,15.4" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="112.0,33.7 108.6,25.6" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="71.3,61.0 65.1,54.8" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="44.0,101.8 36.0,98.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="34.5,150.0 25.7,150.0" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="44.0,198.2 36.0,201.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="71.3,239.0 65.1,245.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="112.0,266.3 108.6,274.4" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="160.0,275.9 160.0,284.6" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="208.0,266.3 211.4,274.4" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="248.7,239.0 254.9,245.2" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<polyline points="276.0,198.2 284.0,201.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-radial-currentColor)"/>
<circle cx="160.0" cy="150.0" r="4.0" fill="currentColor"/>
<text x="214.6" y="118.4" fill="#3987e5" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="4"><tspan font-style="italic">R</tspan><tspan dy="3.6" font-size="9.4">1</tspan></text>
<text x="253.4" y="213.2" fill="#d95926" font-size="13" font-weight="600" text-anchor="start" opacity="1.00" dy="4"><tspan font-style="italic">R</tspan><tspan dy="3.6" font-size="9.4">2</tspan></text>
<text x="345.0" y="52.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="start" opacity="0.85">구면을 뚫고 나가는 유량</text>
<text x="345.0" y="92.0" fill="#3987e5" font-size="14" font-weight="600" text-anchor="start" opacity="1.00"><tspan>반지름 </tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">1</tspan><tspan dy="-3.9"> :  4π</tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">1</tspan><tspan dy="-9.8" font-size="10.1">2</tspan><tspan dy="5.9"> × 1/</tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">1</tspan><tspan dy="-9.8" font-size="10.1">2</tspan><tspan dy="5.9"> = 4π</tspan></text>
<text x="345.0" y="124.0" fill="#d95926" font-size="14" font-weight="600" text-anchor="start" opacity="1.00"><tspan>반지름 </tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">2</tspan><tspan dy="-3.9"> :  4π</tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">2</tspan><tspan dy="-9.8" font-size="10.1">2</tspan><tspan dy="5.9"> × 1/</tspan><tspan font-style="italic">R</tspan><tspan dy="3.9" font-size="10.1">2</tspan><tspan dy="-9.8" font-size="10.1">2</tspan><tspan dy="5.9"> = 4π</tspan></text>
<text x="345.0" y="150.0" fill="currentColor" font-size="11.5" font-weight="400" text-anchor="start" opacity="0.70">(넓이)  ×  (장의 세기)</text>
<text x="345.0" y="192.0" fill="currentColor" font-size="13" font-weight="400" text-anchor="start" opacity="1.00"><tspan>두 구면 사이에서는 ∇·</tspan><tspan font-weight="700">v</tspan><tspan> = 0</tspan></text>
<text x="345.0" y="214.0" fill="currentColor" font-size="12" font-weight="400" text-anchor="start" opacity="0.75">— 들어온 만큼 나간다</text>
<text x="345.0" y="252.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="1.00">아무리 작은 구면이어도 4π</text>
<text x="345.0" y="274.0" fill="currentColor" font-size="13" font-weight="600" text-anchor="start" opacity="1.00">→ 4π 전부가 원점 한 점에서 나온다</text>
</svg>
<figcaption><b>그림 16</b> — <b>v</b> = <i>r̂</i>/<i>r</i><sup>2</sup> 의 단면. 화살표 길이는 1/<i>r</i><sup>2</sup> 에 비례한다(원점 가까이는 잘라서 그렸다). 반지름이 다른 두 구면(점선)을 지나는 유량은 모두 4π 다. 넓이가 <i>R</i><sup>2</sup> 로 커지는 만큼 장이 1/<i>R</i><sup>2</sup> 로 약해지기 때문이다.</figcaption>
</figure></div>

두 가지를 눈여겨보자.

- **$R$ 이 지워졌다.** 장의 세기가 $1/R^2$ 로 약해지는 만큼 구면의 넓이가 $R^2$ 로 커져서 정확히 상쇄된다. 반지름이 얼마이든 유량은 $4\pi$ 다.
- 발산 정리가 옳다면 $\int_V(\nabla\cdot\mathbf{v})\,d\tau = 4\pi$ 여야 한다. 원점만 품고 있으면 **아무리 작은 공이라도** 그렇다.

발산은 원점 밖에서 0인데, 원점을 품은 어떤 공에서 적분해도 $4\pi$ 다. 그렇다면 $4\pi$ 전부가 원점 한 점에서 나와야 한다. 0이 아닌 곳은 한 점뿐인데 적분은 유한하다. 델타 함수의 정의 그대로다. 적분값이 1이 아니라 $4\pi$ 이므로 $4\pi$ 를 곱해 둔다.

$$\nabla\cdot\left(\frac{\hat{r}}{r^2}\right) = 4\pi\,\delta^3(\mathbf{r})$$

맞는지 확인해 보자. 원점을 품은 부피에서 적분하면 오른쪽은 $4\pi\int\delta^3\,d\tau = 4\pi$ 로 구면 계산과 같다. 원점을 품지 않은 부피라면 그 안에서 왼쪽은 어디서나 0이고 오른쪽도 0이다. 발산 정리로 말하면, 그 닫힌 면으로 들어온 유량이 그대로 다시 나간다는 뜻이다.

원천이 원점이 아니라 원천점 $\mathbf{r}'$ 에 있으면 $\hat{r}/r^2$ 이 $\hat{𝓻}/𝓇^2$ 로 바뀐다. $\mathbf{r}'$ 은 상수이므로 $\partial/\partial x = \partial/\partial(x-x')$ 이다. 장점 좌표로 미분하는 것과 $𝓻$ 의 성분으로 미분하는 것이 같다는 뜻이다. 원점을 $\mathbf{r}'$ 로 옮겨 놓고 똑같은 계산을 한 셈이다.

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla\cdot\left(\frac{\hat{𝓻}}{𝓇^2}\right) = 4\pi\,\delta^3(𝓻) = 4\pi\,\delta^3(\mathbf{r}-\mathbf{r}')}$$

미분은 장점 $\mathbf{r}$ 로 하고 $\mathbf{r}'$ 은 고정한다. §1과 같은 약속이다.

§1에서 $\nabla(1/𝓇) = -\hat{𝓻}/𝓇^2$ 를 구했다. 양변의 발산을 취하면 왼쪽은 $\nabla\cdot\nabla = \nabla^2$ 이 된다.

$$\nabla^2\left(\frac{1}{𝓇}\right) = \nabla\cdot\nabla\left(\frac{1}{𝓇}\right) = -\nabla\cdot\left(\frac{\hat{𝓻}}{𝓇^2}\right)$$

$$\bbox[6px, border: 2px solid #ff6b6b]{\nabla^2\left(\frac{1}{𝓇}\right) = -4\pi\,\delta^3(𝓻)}$$

이 식이 §11에서 Helmholtz 정리를 증명하는 열쇠가 된다.

*어디서 쓰이나* — $\nabla\cdot\mathbf{B} = 0$ 과 $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ 를 Biot–Savart 법칙에서 유도할 때(5.3.2), 벡터 퍼텐셜의 식 $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$ 를 풀 때(5.4.1), 점전하·선전류를 밀도로 쓸 때.

**참고** — 양자역학에서도 그대로 다시 나온다. 델타 함수 퍼텐셜 $V(x) = -\alpha\delta(x)$ (QM 2.5절)를 다룰 때 위의 성질을 그대로 쓴다. 거기서는 Schrödinger 방정식을 $x = 0$ 주변에서 적분해 $\psi'$ 의 불연속을 얻는 데 쓰인다.
{: .notice--info}

---

## 0A.11 Helmholtz 정리와 퍼텐셜 ★★

> **참고 자료** — Griffiths §1.6 (p.52), 증명은 부록 B (p.582) / Boas Ch.6 §8 보존장과 퍼텐셜 (p.302) / 더 깊게 → Arfken 7판 §3.9 (p.170)
{: .note-src}

§6에서 "curl이 0이면 어떤 스칼라의 gradient로, divergence가 0이면 어떤 벡터의 curl로 쓸 수 있다"고 했다. 이 문장의 근거를 끝까지 세우는 것이 이 절의 목표다. 필요한 도구는 이미 다 있다. 핵심은 §10의 $\nabla^2(1/𝓇) = -4\pi\delta^3(𝓻)$ 하나다.

### 발산과 회전을 알면 장을 알 수 있나

Maxwell 방정식은 $\mathbf{E}$ 와 $\mathbf{B}$ 의 발산과 회전을 지정하는 네 개의 식이다. 그래서 다음 질문이 자연스럽다. 어떤 벡터장 $\mathbf{F}$ 에 대해

$$\nabla\cdot\mathbf{F} = D(\mathbf{r}), \qquad \nabla\times\mathbf{F} = \mathbf{C}(\mathbf{r})$$

가 주어지면 $\mathbf{F}$ 가 정해지는가? 여기서 $\mathbf{C}$ 는 아무렇게나 줄 수 없다. curl의 divergence는 항상 0이므로(§6) $\nabla\cdot\mathbf{C} = 0$ 이어야 한다.

이것만으로는 **정해지지 않는다.** 발산과 회전이 모두 0인 장이 0 말고도 있기 때문이다. 상수 벡터장이 그렇고, $\mathbf{F}_0 = x\,\hat{x} - y\,\hat{y}$ 도 그렇다. $\nabla\cdot\mathbf{F}_0 = 1 - 1 = 0$ 이고, 각 성분이 자기 좌표에만 의존하므로 curl도 0이다. 이런 장을 더해도 $D$ 와 $\mathbf{C}$ 는 그대로다.

빠진 것은 경계조건이다. 전자기학에서는 보통 **원천에서 아주 멀리 가면 장이 0이 된다**는 조건을 붙인다. 위의 $\mathbf{F}_0$ 은 멀리 갈수록 커지므로 이 조건에서 걸러진다. 이 조건까지 넣으면 답이 하나로 정해진다.

> **Helmholtz theorem(헬름홀츠 정리)** — $D$ 와 $\mathbf{C}$ 가 무한원에서 $1/r^2$ 보다 빨리 0이 되고, $\mathbf{F}$ 도 무한원에서 0이 되면, $\mathbf{F}$ 는 유일하게 정해지며 다음과 같다.
>
> $$\bbox[6px, border: 2px solid #ff6b6b]{\mathbf{F} = -\nabla U + \nabla\times\mathbf{W}}$$
>
> $$U(\mathbf{r}) = \frac{1}{4\pi}\int\frac{D(\mathbf{r}')}{𝓇}\,d\tau', \qquad \mathbf{W}(\mathbf{r}) = \frac{1}{4\pi}\int\frac{\mathbf{C}(\mathbf{r}')}{𝓇}\,d\tau'$$
>
> 적분은 전 공간에서 하고, $𝓇 = \lvert\mathbf{r}-\mathbf{r}'\rvert$ 이다.
{: .note-stmt}

$U$ 와 $\mathbf{W}$ 는 원천 $D$, $\mathbf{C}$ 를 거리 $𝓇$ 로 나눠 더한 것이다. 전자기학 1의 Coulomb 퍼텐셜 $V = \frac{1}{4\pi\epsilon_0}\int\rho/𝓇\,d\tau'$ 와 똑같은 꼴이다. 증명은 두 단계다. 이 $\mathbf{F}$ 가 정말 발산 $D$, 회전 $\mathbf{C}$ 를 갖는지(존재), 그리고 다른 답은 없는지(유일성).

### 존재 — 만든 $\mathbf{F}$ 가 정말 맞는가

**발산.** curl의 divergence는 0이므로(§6) $\mathbf{W}$ 항은 사라지고 $\nabla\cdot\mathbf{F} = -\nabla^2 U$ 다. $\nabla$ 는 장점 $\mathbf{r}$ 로 미분하는데, 적분 속에서 $\mathbf{r}$ 은 $𝓇$ 에만 들어 있다. $D(\mathbf{r}')$ 은 적분 변수 $\mathbf{r}'$ 의 함수라서 $\nabla$ 에게는 상수다. 그래서 $\nabla^2$ 를 적분 안으로 넣어 $1/𝓇$ 에만 걸 수 있다.

$$\begin{aligned}
-\nabla^2 U &= -\frac{1}{4\pi}\int D(\mathbf{r}')\,\nabla^2\!\left(\frac{1}{𝓇}\right)d\tau' \\
&= -\frac{1}{4\pi}\int D(\mathbf{r}')\,\big[-4\pi\,\delta^3(\mathbf{r}-\mathbf{r}')\big]\,d\tau' \\
&= \int D(\mathbf{r}')\,\delta^3(\mathbf{r}'-\mathbf{r})\,d\tau' = D(\mathbf{r})
\end{aligned}$$

둘째 줄에서 §10의 $\nabla^2(1/𝓇) = -4\pi\delta^3(𝓻)$ 를 썼다. 셋째 줄에서는 $\delta^3$ 가 짝함수라서 $\delta^3(\mathbf{r}-\mathbf{r}') = \delta^3(\mathbf{r}'-\mathbf{r})$ 로 바꾼 뒤, 적분 변수 $\mathbf{r}'$ 에 대해 3차원 골라내기를 했다. 발산은 맞다.

**회전.** gradient의 curl은 0이므로(§6) $U$ 항은 사라진다. 남은 것에 §6의 세 번째 항등식을 쓴다.

$$\nabla\times\mathbf{F} = \nabla\times(\nabla\times\mathbf{W}) = \nabla(\nabla\cdot\mathbf{W}) - \nabla^2\mathbf{W}$$

둘째 항은 발산 때와 똑같은 계산이다. $\mathbf{W}$ 의 각 성분이 $U$ 와 같은 꼴이기 때문이다.

$$\begin{aligned}
-\nabla^2\mathbf{W} &= -\frac{1}{4\pi}\int\mathbf{C}(\mathbf{r}')\,\nabla^2\!\left(\frac{1}{𝓇}\right)d\tau' \\
&= \int\mathbf{C}(\mathbf{r}')\,\delta^3(\mathbf{r}'-\mathbf{r})\,d\tau' = \mathbf{C}(\mathbf{r})
\end{aligned}$$

따라서 $\nabla\cdot\mathbf{W} = 0$ 만 보이면 끝이다. $\mathbf{C}(\mathbf{r}')$ 은 $\nabla$ 에게 상수이므로 곱 규칙 (3)이 $\nabla\cdot(f\mathbf{C}) = \mathbf{C}\cdot\nabla f$ 가 된다. 여기에 §1 참고 상자의 $\nabla(1/𝓇) = -\nabla'(1/𝓇)$ 를 쓴다.

$$4\pi\,\nabla\cdot\mathbf{W} = \int\mathbf{C}(\mathbf{r}')\cdot\nabla\!\left(\frac{1}{𝓇}\right)d\tau' = -\int\mathbf{C}(\mathbf{r}')\cdot\nabla'\!\left(\frac{1}{𝓇}\right)d\tau'$$

이제 미분이 원천 좌표 $\mathbf{r}'$ 에 걸려 있다. $\mathbf{r}'$ 에 대한 부분적분(§8)으로 미분을 $\mathbf{C}$ 쪽으로 넘긴다. §8의 식에서 $f = 1/𝓇$, $\mathbf{A} = \mathbf{C}$ 로 놓으면

$$4\pi\,\nabla\cdot\mathbf{W} = \int\frac{1}{𝓇}\,(\nabla'\cdot\mathbf{C})\,d\tau' - \oint\frac{1}{𝓇}\,\mathbf{C}\cdot d\mathbf{a}'$$

첫 항은 $\nabla'\cdot\mathbf{C} = 0$ 이라서 0이다. 둘째 항은 무한히 먼 곳의 면에서 하는 적분이다. 그 면에서 $1/𝓇$ 은 $1/r'$ 처럼 줄고, $\mathbf{C}$ 는 $1/r'^2$ 보다 빨리 줄고, 면의 넓이는 $r'^2$ 로 늘어난다. 셋을 곱하면 $1/r'$ 보다 빨리 0으로 간다. 그래서 $\nabla\cdot\mathbf{W} = 0$ 이고 $\nabla\times\mathbf{F} = \mathbf{C}$ 다.

**조건** — $D$ 와 $\mathbf{C}$ 가 $1/r^2$ 보다 빨리 줄어야 하는 이유는 $U$, $\mathbf{W}$ 의 적분이 수렴해야 하기 때문이다. 먼 곳에서는 $𝓇 \approx r'$ 이고 부피요소가 $d\tau' = r'^2\,dr'\,d\Omega$ ($d\Omega = \sin\theta'\,d\theta'\,d\phi'$) 이므로, 적분은 $\int^\infty X(r')\,r'\,dr'$ 꼴이 된다. 여기서 $X$ 는 $D$ 나 $\mathbf{C}$ 의 크기다. $X$ 가 $1/r'$ 처럼 줄면 피적분함수가 상수라서 발산하고, $1/r'^2$ 처럼 줄어도 $\int dr'/r' = \ln r'$ 로 발산한다. 무한 직선 도선이나 무한 평면처럼 원천 자체가 무한히 뻗은 문제는 이 조건을 어긴다. 그런 문제는 대칭성으로 따로 푼다.
{: .notice--warning}

### 유일성 — 다른 답은 없다

$\mathbf{F}_1$ 과 $\mathbf{F}_2$ 가 둘 다 조건을 만족한다고 하자. 차이 $\mathbf{G} = \mathbf{F}_1 - \mathbf{F}_2$ 는 다음을 만족한다.

$$\nabla\cdot\mathbf{G} = D - D = 0, \qquad \nabla\times\mathbf{G} = \mathbf{C} - \mathbf{C} = 0$$

그리고 무한원에서 $\mathbf{G} \to 0$ 이다. $\mathbf{G} = 0$ 임을 보이면 된다.

$\nabla\times\mathbf{G} = 0$ 이므로 §8(Green 정리에서 gradient 정리로)에 의해 $\mathbf{G} = -\nabla\phi$ 로 쓸 수 있다. 전 공간에는 구멍이 없으므로 이 단계에 문제가 없다. 여기에 $\nabla\cdot\mathbf{G} = 0$ 을 넣으면 $\nabla^2\phi = 0$ 이다.

곱 규칙 (3)에서 $f = \phi$, $\mathbf{A} = \nabla\phi$ 로 놓는다.

$$\nabla\cdot(\phi\,\nabla\phi) = \phi\,\nabla^2\phi + \nabla\phi\cdot\nabla\phi = 0 + \lvert\mathbf{G}\rvert^2$$

반지름 $R$ 인 공에서 적분하고 왼쪽에 발산 정리를 쓴다.

$$\int_V \lvert\mathbf{G}\rvert^2\,d\tau = \oint_S \phi\,\nabla\phi\cdot d\mathbf{a}$$

이제 $R \to \infty$ 로 보낸다. $\mathbf{F}_1$, $\mathbf{F}_2$ 가 유한한 영역의 원천이 만드는 장처럼 먼 곳에서 $1/r^2$ 로 줄어든다면, $\mathbf{G}$ 도 그렇고 $\phi$ 는 $1/r$ 처럼 줄어든다. 그러면 오른쪽 피적분함수는 $1/R^3$, 면의 넓이는 $R^2$ 이므로 오른쪽은 $1/R$ 처럼 0으로 간다.

$$\int_{\text{전 공간}}\lvert\mathbf{G}\rvert^2\,d\tau = 0$$

$\lvert\mathbf{G}\rvert^2$ 은 어디서나 0 이상이다. **음이 아닌 것을 더해서 0이 되려면 어디서나 0이어야 한다.** 따라서 $\mathbf{G} = 0$, 즉 $\mathbf{F}_1 = \mathbf{F}_2$ 다.

**참고** — 위 논증은 $\phi$ 가 먼 곳에서 $1/r$ 처럼 줄어든다고 가정했다. 일반적인 경우는 "$\nabla^2\phi = 0$ 을 만족하고 경계에서의 값이 정해진 함수는 하나뿐"이라는 Laplace 방정식의 유일성 정리로 정리된다. Griffiths §3.1.5 (p.119)에서 다룬다.
{: .notice--info}

### 퍼텐셜 — 정리에서 바로 나오는 것

Helmholtz 정리의 식에서 $D$ 나 $\mathbf{C}$ 하나를 0으로 놓으면 퍼텐셜이 나온다.

**$\nabla\times\mathbf{F} = 0$ 이면** $\mathbf{C} = 0$ 이라 $\mathbf{W} = 0$ 이고, $\mathbf{F} = -\nabla U$ 다. 스칼라 퍼텐셜 $V = U$ 가 생긴다. 정전기학에서는 $D = \rho/\epsilon_0$ 이므로

$$V(\mathbf{r}) = \frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{r}')}{𝓇}\,d\tau'$$

전자기학 1에서 익숙한 Coulomb 퍼텐셜 그대로다.

**$\nabla\cdot\mathbf{F} = 0$ 이면** $D = 0$ 이라 $U = 0$ 이고, $\mathbf{F} = \nabla\times\mathbf{W}$ 다. 벡터 퍼텐셜 $\mathbf{A} = \mathbf{W}$ 가 생긴다. 자기정역학에서는 $\mathbf{C} = \mu_0\mathbf{J}$ 이므로

$$\mathbf{A}(\mathbf{r}) = \frac{\mu_0}{4\pi}\int\frac{\mathbf{J}(\mathbf{r}')}{𝓇}\,d\tau'$$

5.4.1절에서 만나는 벡터 퍼텐셜이 이것이다. **$V$ 와 $\mathbf{A}$ 는 같은 정리의 두 반쪽이다.**

덤으로 하나 더 얻는다. 무한원에서 $1/r$ 보다 빨리 0이 되는 벡터장이면 무엇이든 curl이 없는 부분과 divergence가 없는 부분의 합 $\mathbf{F} = -\nabla V + \nabla\times\mathbf{A}$ 로 쪼갤 수 있다.

### 두 묶음의 동치

퍼텐셜이 있다는 것과 같은 말인 조건들을 모으면 다음과 같다. 각 묶음의 네 조건은 **모두 같은 말**이다. 하나가 성립하면 나머지도 모두 성립한다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 285" width="100%" role="img" aria-label="그림 17 — (a) a 에서 b 로 가는 두 경로 중 하나를 거꾸로 이으면 닫힌 경로가 된다. (b) 테두리를 공유하는 두 면은 테두리 방향(검정)이 같으면 da 도 같은 쪽(위)을 향한다. 면 2 를 뒤집어 붙이면 바깥쪽을 향하는 닫힌 면이 된다. 그래서 ‘닫힌 것에 대한 적분이 0’ 과 ‘경로·면에 무관’ 이 같은 말이다." style="max-width:700px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-indep-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-indep-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-indep-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="52.4,185.2 54.7,179.5 57.0,173.9 59.3,168.5 61.7,163.2 64.2,158.0 66.8,153.0 69.4,148.1 72.0,143.3 74.8,138.7 77.6,134.2 80.4,129.9 83.4,125.7 86.3,121.6 89.4,117.7 92.5,113.9 95.7,110.2 98.9,106.7 102.2,103.3 105.6,100.1 109.0,97.0 112.5,94.0 116.0,91.1 119.7,88.4 123.3,85.9 127.1,83.5 130.9,81.2 134.7,79.0 138.7,77.0 142.7,75.1 146.7,73.4 150.8,71.8 155.0,70.3 159.3,69.0 163.6,67.8 167.9,66.7 172.4,65.8 176.9,65.0 181.4,64.4 186.0,63.9 190.7,63.5 195.5,63.2 200.3,63.1 205.1,63.2 210.1,63.4 215.1,63.7 220.1,64.1 225.3,64.7 230.4,65.4 235.7,66.3 241.0,67.3 246.4,68.4 251.8,69.7 257.3,71.1 262.9,72.6 268.5,74.3 274.2,76.1 279.9,78.1 285.8,80.2 291.6,82.4 297.6,84.8 297.6,84.8 295.3,90.5 293.0,96.1 290.7,101.5 288.3,106.8 285.8,112.0 283.2,117.0 280.6,121.9 278.0,126.7 275.2,131.3 272.4,135.8 269.6,140.1 266.6,144.3 263.7,148.4 260.6,152.3 257.5,156.1 254.3,159.8 251.1,163.3 247.8,166.7 244.4,169.9 241.0,173.0 237.5,176.0 234.0,178.9 230.3,181.6 226.7,184.1 222.9,186.5 219.1,188.8 215.3,191.0 211.3,193.0 207.3,194.9 203.3,196.6 199.2,198.2 195.0,199.7 190.7,201.0 186.4,202.2 182.1,203.3 177.6,204.2 173.1,205.0 168.6,205.6 164.0,206.1 159.3,206.5 154.5,206.8 149.7,206.9 144.9,206.8 139.9,206.6 134.9,206.3 129.9,205.9 124.7,205.3 119.6,204.6 114.3,203.7 109.0,202.7 103.6,201.6 98.2,200.3 92.7,198.9 87.1,197.4 81.5,195.7 75.8,193.9 70.1,191.9 64.2,189.8 58.4,187.6 52.4,185.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.05"/>
<polyline points="52.4,185.2 54.7,179.5 57.0,173.9 59.3,168.5 61.7,163.2 64.2,158.0 66.8,153.0 69.4,148.1 72.0,143.3 74.8,138.7 77.6,134.2 80.4,129.9 83.4,125.7 86.3,121.6 89.4,117.7 92.5,113.9 95.7,110.2 98.9,106.7 102.2,103.3 105.6,100.1 109.0,97.0 112.5,94.0 116.0,91.1 119.7,88.4 123.3,85.9 127.1,83.5 130.9,81.2 134.7,79.0 138.7,77.0 142.7,75.1 146.7,73.4 150.8,71.8 155.0,70.3 159.3,69.0 163.6,67.8 167.9,66.7 172.4,65.8 176.9,65.0 181.4,64.4 186.0,63.9 190.7,63.5 195.5,63.2 200.3,63.1 205.1,63.2 210.1,63.4 215.1,63.7 220.1,64.1 225.3,64.7 230.4,65.4 235.7,66.3 241.0,67.3 246.4,68.4 251.8,69.7 257.3,71.1 262.9,72.6 268.5,74.3 274.2,76.1 279.9,78.1 285.8,80.2 291.6,82.4 297.6,84.8" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="52.4,185.2 58.4,187.6 64.2,189.8 70.1,191.9 75.8,193.9 81.5,195.7 87.1,197.4 92.7,198.9 98.2,200.3 103.6,201.6 109.0,202.7 114.3,203.7 119.6,204.6 124.7,205.3 129.9,205.9 134.9,206.3 139.9,206.6 144.9,206.8 149.7,206.9 154.5,206.8 159.3,206.5 164.0,206.1 168.6,205.6 173.1,205.0 177.6,204.2 182.1,203.3 186.4,202.2 190.7,201.0 195.0,199.7 199.2,198.2 203.3,196.6 207.3,194.9 211.3,193.0 215.3,191.0 219.1,188.8 222.9,186.5 226.7,184.1 230.3,181.6 234.0,178.9 237.5,176.0 241.0,173.0 244.4,169.9 247.8,166.7 251.1,163.3 254.3,159.8 257.5,156.1 260.6,152.3 263.7,148.4 266.6,144.3 269.6,140.1 272.4,135.8 275.2,131.3 278.0,126.7 280.6,121.9 283.2,117.0 285.8,112.0 288.3,106.8 290.7,101.5 293.0,96.1 295.3,90.5 297.6,84.8" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="155.0,70.3 159.3,69.0" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-indep-3987e5)"/>
<polyline points="211.3,193.0 215.3,191.0" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-indep-d95926)"/>
<circle cx="52.4" cy="185.2" r="4.0" fill="currentColor"/>
<circle cx="297.6" cy="84.8" r="4.0" fill="currentColor"/>
<text x="43.0" y="189.8" fill="currentColor" font-size="14" font-weight="400" text-anchor="end" opacity="1.00" dy="0"><tspan font-style="italic">a</tspan></text>
<text x="307.0" y="89.3" fill="currentColor" font-size="14" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">b</tspan></text>
<text x="142.0" y="60.1" fill="#3987e5" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">경로 1</text>
<text x="208.0" y="224.5" fill="#d95926" font-size="12" font-weight="600" text-anchor="middle" opacity="1.00" dy="0">경로 2</text>
<text x="175.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(a) 끝점이 같은 두 경로</text>
<text x="175.0" y="262.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∫</tspan><tspan dy="3.9" font-size="10.1">경로 1</tspan><tspan dy="-3.9"> − ∫</tspan><tspan dy="3.9" font-size="10.1">경로 2</tspan><tspan dy="-3.9"> = ∮</tspan><tspan dy="3.9" font-size="10.1">닫힌 경로</tspan></text>
<polygon points="624.0,135.2 623.7,140.8 622.8,146.3 621.3,151.8 619.2,157.2 616.5,162.5 613.2,167.6 609.4,172.4 605.1,177.1 600.3,181.5 595.0,185.6 589.3,189.4 583.2,192.9 576.7,196.0 569.9,198.8 562.9,201.1 555.6,203.0 548.1,204.6 540.5,205.7 532.8,206.3 525.0,206.5 517.2,206.3 509.5,205.7 501.9,204.6 494.4,203.0 487.1,201.1 480.1,198.8 473.3,196.0 466.8,192.9 460.7,189.4 455.0,185.6 449.7,181.5 444.9,177.1 440.6,172.4 436.8,167.6 433.5,162.5 430.8,157.2 428.7,151.8 427.2,146.3 426.3,140.8 426.0,135.2 426.0,135.2 426.1,137.1 426.5,139.0 427.2,140.9 428.2,142.8 429.4,144.7 430.8,146.6 432.6,148.4 434.6,150.2 436.8,151.9 439.3,153.6 442.0,155.3 444.9,156.9 448.1,158.4 451.4,159.9 455.0,161.3 458.8,162.6 462.7,163.9 466.8,165.0 471.1,166.1 475.5,167.1 480.1,168.1 484.7,168.9 489.5,169.6 494.4,170.3 499.4,170.8 504.4,171.3 509.5,171.6 514.7,171.9 519.8,172.0 525.0,172.1 530.2,172.0 535.3,171.9 540.5,171.6 545.6,171.3 550.6,170.8 555.6,170.3 560.5,169.6 565.3,168.9 569.9,168.1 574.5,167.1 578.9,166.1 583.2,165.0 587.3,163.9 591.2,162.6 595.0,161.3 598.6,159.9 601.9,158.4 605.1,156.9 608.0,155.3 610.7,153.6 613.2,151.9 615.4,150.2 617.4,148.4 619.2,146.6 620.6,144.7 621.8,142.8 622.8,140.9 623.5,139.0 623.9,137.1 624.0,135.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.14"/>
<polygon points="624.0,135.2 623.7,131.2 622.8,127.3 621.3,123.4 619.2,119.6 616.5,115.8 613.2,112.2 609.4,108.8 605.1,105.5 600.3,102.4 595.0,99.5 589.3,96.8 583.2,94.3 576.7,92.1 569.9,90.2 562.9,88.5 555.6,87.1 548.1,86.1 540.5,85.3 532.8,84.8 525.0,84.7 517.2,84.8 509.5,85.3 501.9,86.1 494.4,87.1 487.1,88.5 480.1,90.2 473.3,92.1 466.8,94.3 460.7,96.8 455.0,99.5 449.7,102.4 444.9,105.5 440.6,108.8 436.8,112.2 433.5,115.8 430.8,119.6 428.7,123.4 427.2,127.3 426.3,131.2 426.0,135.2 426.0,135.2 426.1,137.1 426.5,139.0 427.2,140.9 428.2,142.8 429.4,144.7 430.8,146.6 432.6,148.4 434.6,150.2 436.8,151.9 439.3,153.6 442.0,155.3 444.9,156.9 448.1,158.4 451.4,159.9 455.0,161.3 458.8,162.6 462.7,163.9 466.8,165.0 471.1,166.1 475.5,167.1 480.1,168.1 484.7,168.9 489.5,169.6 494.4,170.3 499.4,170.8 504.4,171.3 509.5,171.6 514.7,171.9 519.8,172.0 525.0,172.1 530.2,172.0 535.3,171.9 540.5,171.6 545.6,171.3 550.6,170.8 555.6,170.3 560.5,169.6 565.3,168.9 569.9,168.1 574.5,167.1 578.9,166.1 583.2,165.0 587.3,163.9 591.2,162.6 595.0,161.3 598.6,159.9 601.9,158.4 605.1,156.9 608.0,155.3 610.7,153.6 613.2,151.9 615.4,150.2 617.4,148.4 619.2,146.6 620.6,144.7 621.8,142.8 622.8,140.9 623.5,139.0 623.9,137.1 624.0,135.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.14"/>
<polyline points="624.0,135.2 623.7,140.8 622.8,146.3 621.3,151.8 619.2,157.2 616.5,162.5 613.2,167.6 609.4,172.4 605.1,177.1 600.3,181.5 595.0,185.6 589.3,189.4 583.2,192.9 576.7,196.0 569.9,198.8 562.9,201.1 555.6,203.0 548.1,204.6 540.5,205.7 532.8,206.3 525.0,206.5 517.2,206.3 509.5,205.7 501.9,204.6 494.4,203.0 487.1,201.1 480.1,198.8 473.3,196.0 466.8,192.9 460.7,189.4 455.0,185.6 449.7,181.5 444.9,177.1 440.6,172.4 436.8,167.6 433.5,162.5 430.8,157.2 428.7,151.8 427.2,146.3 426.3,140.8 426.0,135.2" stroke="#d95926" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="624.0,135.2 623.7,131.2 622.8,127.3 621.3,123.4 619.2,119.6 616.5,115.8 613.2,112.2 609.4,108.8 605.1,105.5 600.3,102.4 595.0,99.5 589.3,96.8 583.2,94.3 576.7,92.1 569.9,90.2 562.9,88.5 555.6,87.1 548.1,86.1 540.5,85.3 532.8,84.8 525.0,84.7 517.2,84.8 509.5,85.3 501.9,86.1 494.4,87.1 487.1,88.5 480.1,90.2 473.3,92.1 466.8,94.3 460.7,96.8 455.0,99.5 449.7,102.4 444.9,105.5 440.6,108.8 436.8,112.2 433.5,115.8 430.8,119.6 428.7,123.4 427.2,127.3 426.3,131.2 426.0,135.2" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="624.0,135.2 623.9,133.2 623.5,131.3 622.8,129.4 621.8,127.5 620.6,125.6 619.2,123.7 617.4,121.9 615.4,120.1 613.2,118.4 610.7,116.7 608.0,115.0 605.1,113.4 601.9,111.9 598.6,110.4 595.0,109.0 591.2,107.7 587.3,106.5 583.2,105.3 578.9,104.2 574.5,103.2 569.9,102.2 565.3,101.4 560.5,100.7 555.6,100.0 550.6,99.5 545.6,99.0 540.5,98.7 535.3,98.4 530.2,98.3 525.0,98.2 519.8,98.3 514.7,98.4 509.5,98.7 504.4,99.0 499.4,99.5 494.4,100.0 489.5,100.7 484.7,101.4 480.1,102.2 475.5,103.2 471.1,104.2 466.8,105.3 462.7,106.5 458.8,107.7 455.0,109.0 451.4,110.4 448.1,111.9 444.9,113.4 442.0,115.0 439.3,116.7 436.8,118.4 434.6,120.1 432.6,121.9 430.8,123.7 429.4,125.6 428.2,127.5 427.2,129.4 426.5,131.3 426.1,133.2 426.0,135.2" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="3 3"/>
<polyline points="426.0,135.2 426.1,137.1 426.5,139.0 427.2,140.9 428.2,142.8 429.4,144.7 430.8,146.6 432.6,148.4 434.6,150.2 436.8,151.9 439.3,153.6 442.0,155.3 444.9,156.9 448.1,158.4 451.4,159.9 455.0,161.3 458.8,162.6 462.7,163.9 466.8,165.0 471.1,166.1 475.5,167.1 480.1,168.1 484.7,168.9 489.5,169.6 494.4,170.3 499.4,170.8 504.4,171.3 509.5,171.6 514.7,171.9 519.8,172.0 525.0,172.1 530.2,172.0 535.3,171.9 540.5,171.6 545.6,171.3 550.6,170.8 555.6,170.3 560.5,169.6 565.3,168.9 569.9,168.1 574.5,167.1 578.9,166.1 583.2,165.0 587.3,163.9 591.2,162.6 595.0,161.3 598.6,159.9 601.9,158.4 605.1,156.9 608.0,155.3 610.7,153.6 613.2,151.9 615.4,150.2 617.4,148.4 619.2,146.6 620.6,144.7 621.8,142.8 622.8,140.9 623.5,139.0 623.9,137.1 624.0,135.2" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="550.6,170.8 555.6,170.3" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-indep-currentColor)"/>
<polyline points="525.0,84.7 525.0,51.6" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-indep-3987e5)"/>
<polyline points="525.0,206.5 525.0,176.9" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-indep-d95926)"/>
<polyline points="525.0,209.1 525.0,237.9" stroke="#d95926" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="4 3" marker-end="url(#ah-indep-d95926)"/>
<text x="534.4" y="56.3" fill="#3987e5" font-size="13" font-weight="400" text-anchor="start" opacity="1.00" dy="0"><tspan font-style="italic">d</tspan><tspan font-weight="700">a</tspan></text>
<text x="418.5" y="95.7" fill="#3987e5" font-size="12" font-weight="600" text-anchor="end" opacity="1.00" dy="0">면 1</text>
<text x="418.5" y="193.4" fill="#d95926" font-size="12" font-weight="600" text-anchor="end" opacity="1.00" dy="0">면 2</text>
<text x="536.3" y="235.3" fill="#d95926" font-size="11" font-weight="400" text-anchor="start" opacity="1.00" dy="0">뒤집으면 바깥쪽</text>
<text x="620.4" y="156.4" fill="currentColor" font-size="11" font-weight="400" text-anchor="start" opacity="0.85" dy="0">공통 테두리</text>
<text x="525.0" y="22.0" fill="currentColor" font-size="13" font-weight="700" text-anchor="middle" opacity="0.85">(b) 테두리가 같은 두 면</text>
<text x="525.0" y="262.0" fill="currentColor" font-size="14" font-weight="600" text-anchor="middle" opacity="1.00"><tspan>∫</tspan><tspan dy="3.9" font-size="10.1">면 1</tspan><tspan dy="-3.9"> − ∫</tspan><tspan dy="3.9" font-size="10.1">면 2</tspan><tspan dy="-3.9"> = ∮</tspan><tspan dy="3.9" font-size="10.1">닫힌 면</tspan></text>
</svg>
<figcaption><b>그림 17</b> — (a) <i>a</i> 에서 <i>b</i> 로 가는 두 경로 중 하나를 거꾸로 이으면 닫힌 경로가 된다. (b) 테두리를 공유하는 두 면은 테두리 방향(검정)이 같으면 <i>d</i><b>a</b> 도 같은 쪽(위)을 향한다. 면 2 를 뒤집어 붙이면 바깥쪽을 향하는 닫힌 면이 된다. 그래서 ‘닫힌 것에 대한 적분이 0’ 과 ‘경로·면에 무관’ 이 같은 말이다.</figcaption>
</figure></div>

**회전이 없는 장(irrotational field)**

| | 조건 |
|---|---|
| (a) | 어디서나 $\nabla\times\mathbf{F} = 0$ |
| (b) | 끝점만 같으면 $\int_a^b\mathbf{F}\cdot d\mathbf{l}$ 이 경로와 무관하다 |
| (c) | 모든 닫힌 경로에서 $\oint\mathbf{F}\cdot d\mathbf{l} = 0$ |
| (d) | $\mathbf{F} = -\nabla V$ 인 스칼라 $V$ 가 있다 |

| 방향 | 근거 |
|---|---|
| (a)⇒(c) | Stokes 정리 — $\oint\mathbf{F}\cdot d\mathbf{l} = \int(\nabla\times\mathbf{F})\cdot d\mathbf{a} = 0$ |
| (c)⇒(b) | 끝점이 같은 두 경로 중 하나를 거꾸로 이으면 닫힌 경로다(그림 17 (a)). 그 적분이 0이므로 두 경로의 적분이 같다 |
| (b)⇒(c) | 닫힌 경로 위에 두 점을 찍으면 끝점이 같은 두 경로로 갈라진다 |
| (c)⇒(a) | 한 점 둘레의 아주 작은 고리에 Stokes 정리를 쓰면 $(\nabla\times\mathbf{F})\cdot\hat{n}\,\Delta a = 0$ 이다. 고리의 방향 $\hat{n}$ 을 어떻게 잡아도 그러므로 $\nabla\times\mathbf{F} = 0$ |
| (a)⇒(d) | §8의 구성 $V(\mathbf{r}) = -\int_{\mathbf{r}_0}^{\mathbf{r}}\mathbf{F}\cdot d\mathbf{l}$, 또는 위의 Helmholtz 정리 |
| (d)⇒(a) | gradient의 curl은 0이다(§6) |

**발산이 없는 장(solenoidal field)**

| | 조건 |
|---|---|
| (a) | 어디서나 $\nabla\cdot\mathbf{F} = 0$ |
| (b) | 테두리만 같으면 $\int\mathbf{F}\cdot d\mathbf{a}$ 가 면과 무관하다 |
| (c) | 모든 닫힌 면에서 $\oint\mathbf{F}\cdot d\mathbf{a} = 0$ |
| (d) | $\mathbf{F} = \nabla\times\mathbf{A}$ 인 벡터 $\mathbf{A}$ 가 있다 |

| 방향 | 근거 |
|---|---|
| (a)⇒(c) | 발산 정리 — $\oint\mathbf{F}\cdot d\mathbf{a} = \int(\nabla\cdot\mathbf{F})\,d\tau = 0$ |
| (c)⇒(b) | 테두리가 같은 두 면 중 하나를 뒤집어 붙이면 닫힌 면이다(그림 17 (b)). 그 유량이 0이므로 두 면의 유량이 같다 |
| (b)⇒(c) | 닫힌 면 위에 고리를 하나 그리면 테두리가 같은 두 면으로 갈라진다 |
| (c)⇒(a) | 한 점을 둘러싼 아주 작은 상자에 발산 정리를 쓰면 $(\nabla\cdot\mathbf{F})\,\Delta\tau = 0$ |
| (a)⇒(d) | 위의 Helmholtz 정리 — $D = 0$ 이면 $\mathbf{F} = \nabla\times\mathbf{W}$ |
| (d)⇒(a) | curl의 divergence는 0이다(§6) |

정전기학의 $\mathbf{E}$ 는 윗묶음에, 자기정역학의 $\mathbf{B}$ 는 아랫묶음에 속한다. 화살표 가운데 **(a) ⇒ (d) 가 가장 어렵다.** 나머지는 적분 정리 하나로 끝나지만, 퍼텐셜을 실제로 만들어 내려면 §8의 경로 적분이나 Helmholtz 정리의 $1/𝓇$ 적분 같은 구성이 필요하다.

**중요** — 영역에 구멍이 있으면 동치가 깨진다. §8 참고 상자의 $(-y\,\hat{x} + x\,\hat{y})/(x^2+y^2)$ 는 원점 밖에서 (a)를 만족하지만, 원점을 감는 고리에서 (c)가 틀린다. 아랫묶음도 같다. §10의 $\hat{r}/r^2$ 은 원점 밖에서 발산이 0이지만, 원점을 감싸는 구면의 유량은 $4\pi$ 라서 (c)가 틀린다. 원점이라는 구멍을 감싼 경로나 면에는 Stokes 정리도 발산 정리도 쓸 수 없기 때문이다.
{: .notice--danger}

**참고** — 퍼텐셜은 하나로 정해지지 않는다. $V$ 에 상수 $c$ 를 더해도 $-\nabla(V + c) = -\nabla V$ 라서 장은 같다. $\mathbf{A}$ 에 아무 스칼라 $\lambda$ 의 gradient를 더해도 $\nabla\times(\mathbf{A} + \nabla\lambda) = \nabla\times\mathbf{A} + \nabla\times(\nabla\lambda) = \nabla\times\mathbf{A}$ 라서 $\mathbf{B}$ 는 같다(§6). 장을 바꾸지 않고 퍼텐셜을 바꿀 수 있는 이 자유도를 **gauge 자유도**라 부른다. 5.4.1절에서 $\nabla\cdot\mathbf{A} = 0$ 이 되도록 고르는 Coulomb gauge가 이 자유도를 쓰는 예다.
{: .notice--info}

*어디서 쓰이나* — 벡터 퍼텐셜의 도입과 Coulomb gauge(5.4.1), 변하는 자기장이 만드는 유도 전기장을 Biot–Savart 꼴로 구할 때(7.2.2).

---

## 한눈에 보기

급할 때 이 표만 보면 된다.

| 필요한 것 | 식 | 절 |
|---|---|---|
| 스칼라 삼중곱 | $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})$ = 세 벡터가 만드는 평행육면체의 부호 있는 부피 | §1 |
| 벡터 삼중곱 | $\mathbf{A}\times(\mathbf{B}\times\mathbf{C}) = \mathbf{B}(\mathbf{A}\cdot\mathbf{C}) - \mathbf{C}(\mathbf{A}\cdot\mathbf{B})$ | §1 |
| 분리 벡터 | $𝓻 = \mathbf{r} - \mathbf{r}'$ (원천점 → 장점) | §1 |
| 분리 벡터의 미분 | $\nabla(1/𝓇) = -\hat{𝓻}/𝓇^2$, $\nabla\times(\hat{𝓻}/𝓇^2) = 0$ | §1 |
| 자주 쓰는 gradient | $\nabla r = \hat{r}$ | §2 |
| 곱 규칙 (Poynting용) | $\nabla\cdot(\mathbf{A}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{A}) - \mathbf{A}\cdot(\nabla\times\mathbf{B})$ | §5 |
| 곱 규칙 (속박 전류용) | $\nabla\times(f\mathbf{A}) = f(\nabla\times\mathbf{A}) - \mathbf{A}\times(\nabla f)$ | §5 |
| 항상 0 | $\nabla\times(\nabla T) = 0$, $\nabla\cdot(\nabla\times\mathbf{v}) = 0$ | §6 |
| 파동방정식의 열쇠 | $\nabla\times(\nabla\times\mathbf{v}) = \nabla(\nabla\cdot\mathbf{v}) - \nabla^2\mathbf{v}$ | §6 |
| Green 정리 | $\oint(P\,dx + Q\,dy) = \iint(\partial_x Q - \partial_y P)\,dx\,dy$ | §8 |
| 발산 정리 | $\int_V(\nabla\cdot\mathbf{v})d\tau = \oint_S\mathbf{v}\cdot d\mathbf{a}$ | §8 |
| Stokes 정리 | $\int_S(\nabla\times\mathbf{v})\cdot d\mathbf{a} = \oint_P\mathbf{v}\cdot d\mathbf{l}$ | §8 |
| scale factor | 원통 $(1, s, 1)$, 구면 $(1, r, r\sin\theta)$ | §9 |
| 직교 곡선좌표의 grad·div·curl | $h_i$ 로 쓴 일반 공식 | §9 |
| 구면 부피요소 | $d\tau = r^2\sin\theta\,dr\,d\theta\,d\phi$ | §9 |
| 원통 부피요소 | $d\tau = s\,ds\,d\phi\,dz$ | §9 |
| 델타 함수 골라내기 | $\int f(x)\delta(x-a)dx = f(a)$, 3차원은 $\int f(\mathbf{r})\delta^3(\mathbf{r}-\mathbf{a})d\tau = f(\mathbf{a})$ | §10 |
| 델타 함수의 척도 변환 | $\delta(kx) = \delta(x)/\lvert k\rvert$, 특히 $\delta(-x) = \delta(x)$ | §10 |
| 점원천의 발산 | $\nabla\cdot(\hat{𝓻}/𝓇^2) = 4\pi\delta^3(𝓻)$ | §10 |
| $1/𝓇$ 의 Laplacian | $\nabla^2(1/𝓇) = -4\pi\delta^3(𝓻)$ | §10 |
| Helmholtz 정리 | $\mathbf{F} = -\nabla U + \nabla\times\mathbf{W}$ ($U$, $\mathbf{W}$ 는 $\nabla\cdot\mathbf{F}$, $\nabla\times\mathbf{F}$ 를 $4\pi𝓇$ 로 나눠 적분) | §11 |
| 퍼텐셜이 있을 조건 | $\nabla\times\mathbf{F} = 0 \iff \mathbf{F} = -\nabla V$, $\nabla\cdot\mathbf{F} = 0 \iff \mathbf{F} = \nabla\times\mathbf{A}$ | §11 |

---

## 연습문제

참조 문서이므로 많이 두지 않았다. 아래 여덟 개는 **5장에 들어가기 전에 손으로 한 번씩 해 보기를 권한다.** 전부 뒤에서 다시 쓰는 결과다. 문제마다 관련된 절과, 비슷한 연습을 더 하고 싶을 때 볼 Griffiths 4판의 문제 번호를 붙였다. 풀이는 각 문제 아래의 '풀이'를 누르면 펼쳐진다. 먼저 손으로 풀어 본 뒤 열기 바란다.

**0A-1** (§1 · 같은 유형 Griffiths Prob 1.13) 원천점 $\mathbf{r}' = (x', y', z')$ 을 고정하고, 장점 $\mathbf{r} = (x, y, z)$ 까지의 분리 벡터를 $𝓻$, 그 크기를 $𝓇$ 이라 하자.

- (a) $\nabla(𝓇^2)$ 을 구하라.
- (b) 임의의 실수 $n$ 에 대해 $\nabla(𝓇^n)$ 을 구하라.
- (c) (b)에서 $n = -1$ 로 놓아 §1의 $\nabla(1/𝓇)$ 와 맞는지 확인하라.

<details markdown="1">
<summary>풀이</summary>

**(a)** $𝓇^2 = (x-x')^2 + (y-y')^2 + (z-z')^2$ 에는 제곱근이 없으므로 바로 편미분한다. 원천 좌표는 상수다.

$$\frac{\partial(𝓇^2)}{\partial x} = 2(x-x'), \qquad \frac{\partial(𝓇^2)}{\partial y} = 2(y-y'), \qquad \frac{\partial(𝓇^2)}{\partial z} = 2(z-z')$$

세 성분을 모으면

$$\nabla(𝓇^2) = 2\big[(x-x')\,\hat{x} + (y-y')\,\hat{y} + (z-z')\,\hat{z}\big] = 2𝓻$$

**(b)** §1에서 본 연쇄법칙 $\nabla f(𝓇) = f'(𝓇)\,\nabla 𝓇$ 와 $\nabla 𝓇 = \hat{𝓻}$ 를 쓴다. $f = 𝓇^n$ 이면 $f' = n𝓇^{n-1}$ 이다.

$$\nabla(𝓇^n) = n\,𝓇^{n-1}\,\hat{𝓻}$$

검산한다. $n = 2$ 이면 $2𝓇\,\hat{𝓻} = 2𝓻$ 로 (a)와 같다. $n = 1$ 이면 $\hat{𝓻}$ 로 §1의 $\nabla 𝓇$ 와 같다.

**(c)** $n = -1$ 이면 $\nabla(𝓇^{-1}) = -𝓇^{-2}\,\hat{𝓻} = -\hat{𝓻}/𝓇^2$ 이다. §1의 결과와 같다.

</details>

**0A-2** (§5 · 같은 유형 Griffiths Prob 1.21) 곱 규칙 (4) $\nabla\cdot(\mathbf{A}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{A}) - \mathbf{A}\cdot(\nabla\times\mathbf{B})$ 를 성분으로 증명하라. *(Poynting 정리에서 그대로 쓴다.)*

<details markdown="1">
<summary>풀이</summary>

$\partial_x = \partial/\partial x$ 로 줄여 쓴다. 외적의 성분을 쓰고 발산을 취한다.

$$\nabla\cdot(\mathbf{A}\times\mathbf{B}) = \partial_x(A_yB_z - A_zB_y) + \partial_y(A_zB_x - A_xB_z) + \partial_z(A_xB_y - A_yB_x)$$

괄호 하나마다 곱의 미분법을 쓰면 항이 12개 나온다. 이것을 **$\mathbf{A}$ 가 미분된 항**과 **$\mathbf{B}$ 가 미분된 항**으로 나눈다.

$\mathbf{A}$ 가 미분된 6개를 $B_x$, $B_y$, $B_z$ 로 묶는다.

$$\begin{aligned}
&B_z\,\partial_xA_y - B_y\,\partial_xA_z + B_x\,\partial_yA_z - B_z\,\partial_yA_x + B_y\,\partial_zA_x - B_x\,\partial_zA_y \\
&\quad= B_x(\partial_yA_z - \partial_zA_y) + B_y(\partial_zA_x - \partial_xA_z) + B_z(\partial_xA_y - \partial_yA_x)
\end{aligned}$$

괄호 셋이 정확히 $\nabla\times\mathbf{A}$ 의 $x$, $y$, $z$ 성분이므로 이것은 $\mathbf{B}\cdot(\nabla\times\mathbf{A})$ 다.

$\mathbf{B}$ 가 미분된 6개를 $A_x$, $A_y$, $A_z$ 로 묶는다.

$$\begin{aligned}
&A_y\,\partial_xB_z - A_z\,\partial_xB_y + A_z\,\partial_yB_x - A_x\,\partial_yB_z + A_x\,\partial_zB_y - A_y\,\partial_zB_x \\
&\quad= -A_x(\partial_yB_z - \partial_zB_y) - A_y(\partial_zB_x - \partial_xB_z) - A_z(\partial_xB_y - \partial_yB_x)
\end{aligned}$$

이번에는 괄호 셋이 $\nabla\times\mathbf{B}$ 의 성분이고 앞에 모두 $-$ 가 붙어 있으므로 $-\mathbf{A}\cdot(\nabla\times\mathbf{B})$ 다. 두 묶음을 더하면 곱 규칙 (4)다.

</details>

**0A-3** (§6 · Griffiths Prob 1.27, 1.28) 어떤 벡터장 $\mathbf{v}$ 에 대해서도 $\nabla\cdot(\nabla\times\mathbf{v}) = 0$ 임을 성분으로 증명하라. 같은 방법으로 어떤 스칼라 $T$ 에 대해서도 $\nabla\times(\nabla T) = 0$ 임을 보여라. *(앞의 것은 $\mathbf{B} = \nabla\times\mathbf{A}$ 이면 $\nabla\cdot\mathbf{B} = 0$ 이 저절로 성립한다는 뜻이다.)*

<details markdown="1">
<summary>풀이</summary>

curl의 세 성분은

$$\nabla\times\mathbf{v} = (\partial_yv_z - \partial_zv_y)\,\hat{x} + (\partial_zv_x - \partial_xv_z)\,\hat{y} + (\partial_xv_y - \partial_yv_x)\,\hat{z}$$

이다. 발산을 취하면 2계 편도함수 6개가 나온다.

$$\nabla\cdot(\nabla\times\mathbf{v}) = \partial_x\partial_yv_z - \partial_x\partial_zv_y + \partial_y\partial_zv_x - \partial_y\partial_xv_z + \partial_z\partial_xv_y - \partial_z\partial_yv_x$$

같은 성분끼리 짝을 지으면

$$= (\partial_x\partial_y - \partial_y\partial_x)\,v_z + (\partial_y\partial_z - \partial_z\partial_y)\,v_x + (\partial_z\partial_x - \partial_x\partial_z)\,v_y = 0$$

2계 도함수가 연속이면 편미분의 순서를 바꿔도 같으므로 괄호가 모두 0이다.

$\nabla(T) = (\partial_xT, \partial_yT, \partial_zT)$ 의 curl도 같다. 예를 들어 $x$ 성분은

$$\big[\nabla\times(\nabla T)\big]_x = \partial_y(\partial_zT) - \partial_z(\partial_yT) = 0$$

이고, $y$, $z$ 성분도 문자만 돌려 쓰면 같은 이유로 0이다.

</details>

**0A-4** (§8 · 같은 유형 Griffiths Prob 1.33, 1.34)

- (a) $\mathbf{v} = x^2\,\hat{x} + yz\,\hat{y} + (xz + 1)\,\hat{z}$ 와 한 변이 1인 정육면체 $0 \le x, y, z \le 1$ 로 발산 정리를 확인하라.
- (b) $\mathbf{u} = -y^2\,\hat{x} + x\,\hat{y} + z\,\hat{z}$ 와 $xy$ 평면의 정사각형 $0 \le x, y \le 1$ 의 테두리(위에서 볼 때 시계 반대 방향)로 Stokes 정리를 확인하라. 면은 (i) 정사각형 자체와 (ii) (a)의 정육면체에서 바닥을 뺀 다섯 면, 두 가지로 잡아 보라.

<details markdown="1">
<summary>풀이</summary>

**(a) 부피 쪽.** 발산은

$$\nabla\cdot\mathbf{v} = \partial_x(x^2) + \partial_y(yz) + \partial_z(xz + 1) = 2x + z + x = 3x + z$$

정육면체에서 적분한다. $\int_0^1 x\,dx = \int_0^1 z\,dz = \frac{1}{2}$ 이고 나머지 방향의 적분은 1이다.

$$\int_V(3x + z)\,d\tau = 3\cdot\frac{1}{2} + \frac{1}{2} = 2$$

**(a) 면 쪽.** 여섯 면에서 바깥 방향 유량을 하나씩 구한다. $x = 1$ 면은 $d\mathbf{a} = dy\,dz\,\hat{x}$ 이고 $x = 0$ 면은 $d\mathbf{a} = -dy\,dz\,\hat{x}$ 다. 나머지도 같은 식이다.

| 면 | 그 면에서의 $\mathbf{v}\cdot d\mathbf{a}$ | 유량 |
|---|---|---|
| $x = 1$ | $v_x = 1$ 이므로 $dy\,dz$ | $1$ |
| $x = 0$ | $v_x = 0$ | $0$ |
| $y = 1$ | $v_y = z$ 이므로 $z\,dx\,dz$ | $1/2$ |
| $y = 0$ | $v_y = 0$ | $0$ |
| $z = 1$ | $v_z = x + 1$ 이므로 $(x+1)\,dx\,dy$ | $3/2$ |
| $z = 0$ | $v_z = 1$ 인데 바깥이 $-\hat{z}$ 이므로 $-dx\,dy$ | $-1$ |

합은 $1 + 0 + \frac{1}{2} + 0 + \frac{3}{2} - 1 = 2$ 로 부피 쪽과 같다. 바닥 면의 유량이 음수인 것은 그 면에서는 흐름이 상자 안으로 들어오기 때문이다.

**(b) curl.**

$$\nabla\times\mathbf{u} = (\partial_yu_z - \partial_zu_y)\,\hat{x} + (\partial_zu_x - \partial_xu_z)\,\hat{y} + (\partial_xu_y - \partial_yu_x)\,\hat{z} = (1 + 2y)\,\hat{z}$$

$x$, $y$ 성분은 모든 미분이 0이라서 0이고, $z$ 성분은 $\partial_x(x) - \partial_y(-y^2) = 1 + 2y$ 다.

**(b) 선적분.** 테두리는 $z = 0$ 에 있다. 네 변을 차례로 돈다.

| 변 | 그 변에서 | 적분 |
|---|---|---|
| $(0,0) \to (1,0)$ | $y = 0$ 이라 $u_x = 0$ | $0$ |
| $(1,0) \to (1,1)$ | $x = 1$ 이라 $u_y = 1$ | $\int_0^1 dy = 1$ |
| $(1,1) \to (0,1)$ | $y = 1$ 이라 $u_x = -1$, $x$ 는 1에서 0으로 | $\int_1^0(-1)\,dx = 1$ |
| $(0,1) \to (0,0)$ | $x = 0$ 이라 $u_y = 0$ | $0$ |

$$\oint\mathbf{u}\cdot d\mathbf{l} = 2$$

**(b)(i) 정사각형.** 시계 반대 방향 테두리에 오른손을 맞추면 $d\mathbf{a} = dx\,dy\,\hat{z}$ 다.

$$\int_S(\nabla\times\mathbf{u})\cdot d\mathbf{a} = \int_0^1\!\!\int_0^1(1 + 2y)\,dx\,dy = 1 + 2\cdot\frac{1}{2} = 2$$

**(b)(ii) 바닥 없는 상자.** 같은 테두리에 맞는 방향은 다섯 면 모두 바깥쪽이다. $\nabla\times\mathbf{u}$ 에는 $z$ 성분만 있으므로 법선이 $\pm\hat{x}$, $\pm\hat{y}$ 인 옆면 넷에서는 0이다. 윗면 $z = 1$ 은 $d\mathbf{a} = dx\,dy\,\hat{z}$ 이고 피적분함수 $1 + 2y$ 가 $z$ 와 무관하므로 (i)과 똑같이 2다.

세 값이 모두 2다. (ii)는 §8의 중요 상자, 그리고 §11의 "테두리가 같으면 면과 무관"을 직접 확인한 것이다. $\nabla\times\mathbf{u}$ 는 curl이므로 발산이 0이고, 그래서 면을 바꿔도 값이 같다.

</details>

**0A-5** (§10 · 같은 유형 Griffiths Prob 1.44, 1.45, 1.48) 다음 적분을 구하라.

- (a) $\int_0^4(x^2 - 3x + 1)\,\delta(x-2)\,dx$
- (b) $\int_{-1}^{1}e^x\,\delta(x-3)\,dx$
- (c) $\int_{-3}^{3}(x^3 + 2)\,\delta(2x-2)\,dx$
- (d) $\int_{-\infty}^{\infty}\cos x\;\delta(\pi - x)\,dx$
- (e) $\int_{\text{전 공간}}(r^2 + 2\,\mathbf{r}\cdot\mathbf{b})\,\delta^3(\mathbf{r}-\mathbf{a})\,d\tau$, 단 $\mathbf{a} = \hat{x} + 2\hat{y}$, $\mathbf{b} = \hat{x} - \hat{y} + \hat{z}$

<details markdown="1">
<summary>풀이</summary>

**(a)** 봉우리 $x = 2$ 가 구간 안에 있다. $4 - 6 + 1 = -1$.

**(b)** 봉우리 $x = 3$ 이 구간 $-1 \le x \le 1$ 밖에 있다. 답은 $0$.

**(c)** 먼저 델타 함수의 인자를 정리한다. $\delta(2x - 2) = \delta\big(2(x-1)\big)$ 이고 §10의 척도 변환에서 $k = 2$ 이므로

$$\delta(2x - 2) = \frac{1}{2}\,\delta(x-1)$$

봉우리 $x = 1$ 은 구간 안에 있다. 답은 $\frac{1}{2}(1 + 2) = \frac{3}{2}$. 인자를 정리하지 않고 $x = 1$ 만 넣어 3이라고 쓰는 것이 흔한 실수다.

**(d)** 델타 함수는 짝함수이므로 $\delta(\pi - x) = \delta(x - \pi)$ 다. 답은 $\cos\pi = -1$.

**(e)** 3차원 골라내기로 $\mathbf{r}$ 자리에 $\mathbf{a}$ 를 넣는다. $a^2 = 1 + 4 = 5$, $\mathbf{a}\cdot\mathbf{b} = 1 - 2 + 0 = -1$ 이므로 답은 $5 + 2(-1) = 3$.

</details>

**0A-6** (§10 · Griffiths Prob 1.46) 계단 함수 $\theta(x)$ 는 $x > 0$ 에서 1, $x \le 0$ 에서 0인 함수다.

- (a) $d\theta/dx = \delta(x)$ 임을 보여라.
- (b) $x\,\dfrac{d\delta(x)}{dx} = -\delta(x)$ 임을 보여라.

*(둘 다 §10의 "델타 함수끼리 같다는 것의 뜻"을 써서, 아무 함수 $f$ 를 곱해 적분한 값을 비교한다. 불연속인 함수를 미분하면 델타 함수가 나온다는 사실은 경계면 문제와 양자역학의 델타 함수 퍼텐셜에서 다시 쓴다.)*

<details markdown="1">
<summary>풀이</summary>

**(a)** 아무 보통 함수 $f$ 를 곱해 적분하고 부분적분한다.

$$\int_{-\infty}^{\infty}f(x)\,\frac{d\theta}{dx}\,dx = \Big[f\theta\Big]_{-\infty}^{\infty} - \int_{-\infty}^{\infty}\frac{df}{dx}\,\theta\,dx$$

경계항은 $\theta(\infty) = 1$, $\theta(-\infty) = 0$ 이므로 $f(\infty)$ 다. 둘째 항에서 $\theta$ 는 $x > 0$ 에서만 1이므로 적분 구간이 0부터 $\infty$ 로 줄어든다.

$$= f(\infty) - \int_0^{\infty}\frac{df}{dx}\,dx = f(\infty) - \big[f(\infty) - f(0)\big] = f(0)$$

한편 $\int f(x)\,\delta(x)\,dx = f(0)$ 이다. 모든 $f$ 에 대해 두 적분이 같으므로 $d\theta/dx = \delta(x)$ 다. 높이 1만큼 뛰는 계단의 기울기는 그 자리에서 무한대이고, 그 무한대를 적분하면 뛴 높이 1이 나온다는 뜻이다.

**(b)** 같은 방법이다. 이번에는 $xf(x)$ 를 한 덩어리로 보고 부분적분한다.

$$\int_{-\infty}^{\infty}f(x)\,x\,\frac{d\delta}{dx}\,dx = \Big[xf\,\delta\Big]_{-\infty}^{\infty} - \int_{-\infty}^{\infty}\frac{d}{dx}(xf)\,\delta(x)\,dx$$

$\delta(x)$ 는 $x = \pm\infty$ 에서 0이므로 경계항은 0이다. $\frac{d}{dx}(xf) = f + x\frac{df}{dx}$ 이므로

$$= -\int_{-\infty}^{\infty}\left(f + x\frac{df}{dx}\right)\delta(x)\,dx = -\big(f(0) + 0\cdot f'(0)\big) = -f(0)$$

이 값은 $\int f(x)\,\big[-\delta(x)\big]\,dx$ 와 같다. 모든 $f$ 에 대해 성립하므로 $x\,d\delta/dx = -\delta(x)$ 다.

</details>

**0A-7** (§10 · 같은 유형 Griffiths Ex 1.16, Prob 1.49) 원점을 중심으로 한 반지름 $R$ 인 공 $V$ 에서 다음 적분을 두 가지 방법으로 구하라. $k$ 는 상수다.

$$J = \int_V \cos(kr)\;\nabla\cdot\left(\frac{\hat{r}}{r^2}\right)d\tau$$

- (i) 델타 함수를 써서.
- (ii) 델타 함수를 쓰지 않고 §8의 부분적분으로 미분을 $\cos(kr)$ 쪽으로 넘겨서.

<details markdown="1">
<summary>풀이</summary>

**(i)** $\nabla\cdot(\hat{r}/r^2) = 4\pi\,\delta^3(\mathbf{r})$ 이고 원점이 $V$ 안에 있으므로, 골라내기로 $r = 0$ 을 넣는다.

$$J = \int_V\cos(kr)\,4\pi\,\delta^3(\mathbf{r})\,d\tau = 4\pi\cos 0 = 4\pi$$

**(ii)** §8의 부분적분 $\int_V f(\nabla\cdot\mathbf{A})\,d\tau = -\int_V\mathbf{A}\cdot(\nabla f)\,d\tau + \oint_S f\mathbf{A}\cdot d\mathbf{a}$ 에서 $f = \cos(kr)$, $\mathbf{A} = \hat{r}/r^2$ 으로 놓는다.

$f$ 는 $r$ 에만 의존하므로 구면좌표의 gradient(§9)에서 $r$ 성분만 남는다.

$$\nabla f = \frac{\partial f}{\partial r}\,\hat{r} = -k\sin(kr)\,\hat{r}, \qquad \mathbf{A}\cdot\nabla f = -\frac{k\sin(kr)}{r^2}$$

부피 항은 $d\tau = r^2\sin\theta\,dr\,d\theta\,d\phi$ 의 $r^2$ 이 $1/r^2$ 과 지워져서 간단해진다. 각도 적분은 $4\pi$ 다.

$$\begin{aligned}
-\int_V\mathbf{A}\cdot\nabla f\,d\tau &= \int_V\frac{k\sin(kr)}{r^2}\,r^2\sin\theta\,dr\,d\theta\,d\phi \\
&= 4\pi\int_0^R k\sin(kr)\,dr = 4\pi\big(1 - \cos kR\big)
\end{aligned}$$

면 항은 $r = R$ 인 구면에서 $f = \cos kR$ 이고, §10에서 본 대로 $\oint(\hat{r}/R^2)\cdot d\mathbf{a} = 4\pi$ 다.

$$\oint_S f\,\mathbf{A}\cdot d\mathbf{a} = \cos kR\cdot 4\pi$$

둘을 더하면 $4\pi(1 - \cos kR) + 4\pi\cos kR = 4\pi$ 로 (i)과 같다. $R$ 과 $k$ 가 모두 지워진다. 델타 함수를 쓴다는 것은 이 부분적분을 한 번에 끝내 둔 셈이다.

</details>

**0A-8** (§11 · 같은 유형 Griffiths Prob 1.50)

- (a) $\mathbf{F} = (2xy + z)\,\hat{x} + x^2\,\hat{y} + x\,\hat{z}$ 의 발산과 회전을 구하라. 스칼라 퍼텐셜 $V$ ($\mathbf{F} = -\nabla V$) 가 있다면 구하라. 벡터 퍼텐셜은 있는가?
- (b) $\mathbf{G} = y\,\hat{x}$ 의 발산과 회전을 구하라. 벡터 퍼텐셜 $\mathbf{A}$ ($\mathbf{G} = \nabla\times\mathbf{A}$) 를 하나 찾고, $\mathbf{A}' = \mathbf{A} + \nabla(xy)$ 도 같은 $\mathbf{G}$ 를 줌을 확인하라.

<details markdown="1">
<summary>풀이</summary>

**(a)** 발산은

$$\nabla\cdot\mathbf{F} = \partial_x(2xy + z) + \partial_y(x^2) + \partial_z(x) = 2y$$

회전은 성분별로

$$\begin{aligned}
(\nabla\times\mathbf{F})_x &= \partial_y(x) - \partial_z(x^2) = 0 \\
(\nabla\times\mathbf{F})_y &= \partial_z(2xy + z) - \partial_x(x) = 1 - 1 = 0 \\
(\nabla\times\mathbf{F})_z &= \partial_x(x^2) - \partial_y(2xy + z) = 2x - 2x = 0
\end{aligned}$$

curl이 0이므로 §11에 의해 스칼라 퍼텐셜이 있다. $-\partial V/\partial x = 2xy + z$ 를 $x$ 로 적분하면

$$V = -x^2y - xz + g(y, z)$$

$g$ 는 $x$ 로 미분하면 사라지는 부분이다. 나머지 두 성분과 비교한다. $-\partial V/\partial y = x^2 - \partial g/\partial y$ 가 $F_y = x^2$ 이어야 하므로 $\partial g/\partial y = 0$ 이다. $-\partial V/\partial z = x - \partial g/\partial z$ 가 $F_z = x$ 여야 하므로 $\partial g/\partial z = 0$ 이다. $g$ 는 상수다.

$$V = -(x^2y + xz) + c$$

발산이 $2y \ne 0$ 이므로 벡터 퍼텐셜은 없다. $\mathbf{F} = \nabla\times\mathbf{A}$ 라면 $\nabla\cdot\mathbf{F} = 0$ 이어야 하기 때문이다(§6).

**(b)** $\nabla\cdot\mathbf{G} = \partial_x(y) = 0$ 이다. 회전은 $z$ 성분만 남는다.

$$\nabla\times\mathbf{G} = \big(\partial_x(0) - \partial_y(y)\big)\,\hat{z} = -\hat{z}$$

§4 그림 6 (c)의 전단류와 같은 꼴이다. curl이 0이 아니므로 스칼라 퍼텐셜은 없고, 발산이 0이므로 벡터 퍼텐셜은 있다.

$\mathbf{A} = A_z(x, y)\,\hat{z}$ 꼴로 찾아본다. 이때

$$\nabla\times\mathbf{A} = \partial_yA_z\,\hat{x} - \partial_xA_z\,\hat{y}$$

이므로 $\partial_yA_z = y$, $\partial_xA_z = 0$ 이면 된다. $A_z = y^2/2$ 가 둘 다 만족한다.

$$\mathbf{A} = \frac{y^2}{2}\,\hat{z}$$

이제 $\nabla(xy) = y\,\hat{x} + x\,\hat{y}$ 이므로 $\mathbf{A}' = y\,\hat{x} + x\,\hat{y} + \frac{y^2}{2}\,\hat{z}$ 다. curl을 직접 계산하면

$$\nabla\times\mathbf{A}' = \big(\partial_y\tfrac{y^2}{2} - \partial_z x\big)\,\hat{x} + \big(\partial_z y - \partial_x\tfrac{y^2}{2}\big)\,\hat{y} + \big(\partial_x x - \partial_y y\big)\,\hat{z} = y\,\hat{x}$$

로 $\mathbf{G}$ 와 같다. gradient의 curl은 0이라서 더한 $\nabla(xy)$ 가 아무 흔적도 남기지 않는다. §11 참고 상자의 gauge 자유도가 이것이다.

</details>

---

← 이전 · [ED 00 길잡이](/u/q1tedws01c/ed-00/) ｜ [전체 목차](/u/q1tedws01c/ed/) ｜ [ED 0B 정전기학에서 가져올 것](/u/q1tedws01c/ed-0b/) · 다음 →
{: .notice--primary}
