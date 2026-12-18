---
title: "대학원 고체물리 — 참고 문제 1"
excerpt: "1차원 free electron Fermi gas의 heat capacity 문제와 풀이 두 가지."
subject: "대학원 고체물리"
order: 901
kind: exercise
---

<!-- 원고 documents/03_대학원_고체물리/30_ref1-4_1차원_free_electron_Fermi_gas의_heat_capacity.md 에서 _tools/grad-notes/publish_sp.py 로 만든 파일. 여기서 고치지 말 것 -->

문제마다 풀이가 둘 있다. 풀이 1은 내가 쓴 풀이를 그대로 옮긴 것이고, 풀이 2는 Claude가 새로 쓴 풀이이다. 풀이 1에서 <span class="sol-wrong">검정색 박스</span> 안은 틀린 곳이다. 박스는 처음 틀린 곳과 틀린 결론에만 쳤고, 앞의 실수가 이어진 중간 식에는 치지 않았다. 바른 식은 풀이 2에 있다.

---

### 문제 4 Free electron Fermi gas의 heat capacity

> **Heat capacity of 1D free electron Fermi gas.** Calculate and discuss the heat capacity of 1D lattice, using the free electron Fermi gas model.
{: .note-stmt}

Free electron Fermi gas 모형을 이용하여 1차원 lattice의 heat capacity를 계산하고 논하라.

<details class="qm-sol" markdown="1">
<summary>풀이 1</summary>

free el. gas model ⇒

$$\mathcal H=\frac{p^2}{2m}=\frac{\hbar^2k^2}{2m}$$

ⅰ)

$$N=\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac{k_{\max}}{(2\pi/L)}=\frac L{2\pi}k_{\max}}$$

ⅱ)

$$D(\varepsilon)=\frac{dN}{d\varepsilon}=\frac L{2\pi}\frac{dk}{d\varepsilon}=\frac L{2\pi}\left(\frac{d\varepsilon}{dk}\right)^{-1}$$

$$=\frac L{2\pi}\left(\frac{\hbar^2}mk\right)^{-1}$$

$$=\frac L{2\pi}\times\frac m{\hbar^2}\frac1k=\frac{mL}{2\pi\hbar^2}\times\bbox[#000, 6px, border: 1px solid #8b93a5]{\sqrt{\frac{2m}{\hbar^2\varepsilon}}}$$

$$=L\sqrt{\frac{\bbox[#000, 6px, border: 1px solid #8b93a5]{m^2}}{2\pi^2\hbar^6\varepsilon}}$$

ⅲ)

$$U_{\text{tot}}=\underset{\substack{\uparrow\\\text{spin degeneracy}}}{\underline{2}}\int_0^\infty d\varepsilon\,D(\varepsilon)\cdot\varepsilon\cdot\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac1{e^{\varepsilon/\tau}+1}}$$

<span class="sol-wrong">$\dfrac1{e^{\varepsilon/\tau}+1}$ → Fermi-Dirac dist. (canonical ensemble)</span>

↳ Grandcanonical ensemble 가정이면 $\left(\dfrac1{e^{(\varepsilon-\mu)/\tau}+1}\right)$

$$\frac{U_{\text{tot}}}L=2\sqrt{\frac{m^2}{2\pi^2\hbar^6}}\int_0^\infty d\varepsilon\,\frac{\varepsilon^{1/2}}{e^{\varepsilon/\tau}+1}$$

$$\varepsilon/\tau\equiv x\;;\qquad dx=d\varepsilon/\tau$$

$$=2\sqrt{\frac{m^2}{2\pi^2\hbar^6}}\left(\int_0^\infty dx\,\frac{x^{1/2}}{e^x+1}\right)\times(k_BT)^{3/2}$$

ⅳ)

$$C_V=\left.\frac\partial{\partial T}\left(\frac{U_{\text{tot}}}L\right)\right|_L=\bbox[#000, 6px, border: 1px solid #8b93a5]{3\sqrt{\frac{m^2}{2\pi^2\hbar^6}}\times\left(k_B^{3/2}T^{1/2}\right)\left(\int_0^\infty dx\,\frac{x^{1/2}}{e^x+1}\right)}$$

<span class="sol-wrong">∴ $C_V\propto\sqrt T$. Where $\varepsilon\le\tau$,</span>

<span class="sol-wrong">$\tau\gg1$ 라면, Fermi-Dirac dist.는 $\dfrac1{e^{\varepsilon/\tau}+1}\sim\dfrac12$ 이 된다.</span>

<span class="sol-wrong">$\tau\ll1$ 라면, Fermi-Dirac dist.는 $f(\varepsilon=0)$ (can. ensemble), $f(\varepsilon=\mu)$ (grandcan. ensemble) 가 된다. 이 경우 모든 el.들은 Fermi 면에서 운동한다</span>

</details>

<details class="qm-sol" markdown="1">
<summary>풀이 2</summary>

금속에 열을 가할 때 모든 전자가 에너지를 받는 것은 아니다. Fermi energy(페르미 에너지) 근처에 있는 전자만 빈 state(상태)로 옮겨 갈 수 있다. 따라서 이 근처에 state가 얼마나 있는지를 먼저 구하고, 전자의 수를 고정한 채로 에너지가 온도에 따라 어떻게 변하는지 계산하면 된다. 길이 $L$인 줄에 전자가 $N$개 있다고 하자. 식 번호는 Kittel 8판 6장(p.134–144)의 것이다.

**1단계. Density of states**

주기가 $L$인 periodic boundary condition(주기적 경계조건)을 쓰면 $k$는 $2\pi/L$ 간격으로 놓인다. 1차원에서는 $k$와 $-k$가 에너지는 같지만 서로 다른 state이다. 따라서 에너지가 $\varepsilon=\hbar^2k^2/2m$ 이하인 state는 $-k$부터 $k$까지 길이 $2k$인 구간에 있다(그림 1). $k$마다 spin(스핀) state가 둘이므로, 에너지가 $\varepsilon$ 이하인 state의 수는 다음과 같다.

$$N(\varepsilon)=2\times\frac{2k}{2\pi/L}=\frac{2L}\pi k=\frac{2L}{\pi\hbar}\sqrt{2m\varepsilon}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 296" width="100%" role="img" aria-label="그림 1. 절대 영도의 1차원 free electron. 점 하나가 k 하나이고 전자가 두 개씩 들어간다. 전자는 −kF부터 kF까지 양쪽을 모두 채운다. 온도가 조금 올라갈 때 움직일 수 있는 것은 주황색 원으로 표시한 두 끝의 전자뿐이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-r1-4-band-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="56.0,231.7 430.9,231.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-r1-4-band-currentColor)"/>
<polyline points="240.0,231.7 240.0,13.9" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" marker-end="url(#ah-gsp-r1-4-band-currentColor)"/>
<polyline points="76.7,24.6 79.4,31.4 82.1,38.2 84.9,44.8 87.6,51.3 90.3,57.7 93.0,63.9 95.8,70.1 98.5,76.1 101.2,82.1 103.9,87.9 106.6,93.6 109.4,99.2 112.1,104.6 114.8,110.0 117.5,115.2 120.2,120.3 123.0,125.3 125.7,130.2 128.4,135.0 131.1,139.7 133.9,144.2 136.6,148.6 139.3,153.0 142.0,157.2 144.7,161.2 147.5,165.2 150.2,169.1 152.9,172.8 155.6,176.4 158.4,179.9 161.1,183.3 163.8,186.6 166.5,189.8 169.2,192.8 172.0,195.8 174.7,198.6 177.4,201.3 180.1,203.9 182.8,206.4 185.6,208.7 188.3,211.0 191.0,213.1 193.7,215.1 196.5,217.0 199.2,218.8 201.9,220.4 204.6,222.0 207.3,223.4 210.1,224.8 212.8,226.0 215.5,227.1 218.2,228.0 220.9,228.9 223.7,229.7 226.4,230.3 229.1,230.8 231.8,231.2 234.6,231.5 237.3,231.7 240.0,231.7 242.7,231.7 245.4,231.5 248.2,231.2 250.9,230.8 253.6,230.3 256.3,229.7 259.1,228.9 261.8,228.0 264.5,227.1 267.2,226.0 269.9,224.8 272.7,223.4 275.4,222.0 278.1,220.4 280.8,218.8 283.5,217.0 286.3,215.1 289.0,213.1 291.7,211.0 294.4,208.7 297.2,206.4 299.9,203.9 302.6,201.3 305.3,198.6 308.0,195.8 310.8,192.8 313.5,189.8 316.2,186.6 318.9,183.3 321.6,179.9 324.4,176.4 327.1,172.8 329.8,169.1 332.5,165.2 335.3,161.2 338.0,157.2 340.7,153.0 343.4,148.6 346.1,144.2 348.9,139.7 351.6,135.0 354.3,130.2 357.0,125.3 359.8,120.3 362.5,115.2 365.2,110.0 367.9,104.6 370.6,99.2 373.4,93.6 376.1,87.9 378.8,82.1 381.5,76.1 384.2,70.1 387.0,63.9 389.7,57.7 392.4,51.3 395.1,44.8 397.9,38.2 400.6,31.4 403.3,24.6" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none"/>
<polyline points="67.5,129.0 412.5,129.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="5 4"/>
<circle cx="81.9" cy="37.5" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="81.9,231.7 81.9,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="96.2" cy="71.2" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="96.2,231.7 96.2,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="110.6" cy="101.7" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="110.6,231.7 110.6,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="125.0" cy="129.0" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="125.0,231.7 125.0,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="139.4" cy="153.1" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="139.4,231.7 139.4,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="153.8" cy="173.9" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="153.8,231.7 153.8,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="168.1" cy="191.6" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="168.1,231.7 168.1,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="182.5" cy="206.0" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="182.5,231.7 182.5,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="196.9" cy="217.3" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="196.9,231.7 196.9,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="211.2" cy="225.3" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="211.2,231.7 211.2,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="225.6" cy="230.1" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="225.6,231.7 225.6,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="240.0" cy="231.7" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="240.0,231.7 240.0,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="254.4" cy="230.1" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="254.4,231.7 254.4,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="268.8" cy="225.3" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="268.8,231.7 268.8,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="283.1" cy="217.3" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="283.1,231.7 283.1,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="297.5" cy="206.0" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="297.5,231.7 297.5,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="311.9" cy="191.6" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="311.9,231.7 311.9,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="326.2" cy="173.9" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="326.2,231.7 326.2,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="340.6" cy="153.1" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="340.6,231.7 340.6,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="355.0" cy="129.0" r="5.0" fill="#3987e5" fill-opacity="1.00" stroke="#3987e5" stroke-width="1.5" stroke-opacity="1.00"/>
<polyline points="355.0,231.7 355.0,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="369.4" cy="101.7" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="369.4,231.7 369.4,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="383.8" cy="71.2" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="383.8,231.7 383.8,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<circle cx="398.1" cy="37.5" r="5.0" fill="#252a34" fill-opacity="1.00" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.60"/>
<polyline points="398.1,231.7 398.1,235.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="125.0,231.7 125.0,129.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none" stroke-dasharray="3 3"/>
<circle cx="125.0" cy="129.0" r="10.0" fill="none" fill-opacity="0.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="125.0" y="257.7" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">k</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<polyline points="355.0,231.7 355.0,129.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none" stroke-dasharray="3 3"/>
<circle cx="355.0" cy="129.0" r="10.0" fill="none" fill-opacity="0.00" stroke="#d95926" stroke-width="2.0" stroke-opacity="1.00"/>
<text x="355.0" y="257.7" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan></tspan><tspan font-style="italic">k</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<text x="416.5" y="134.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">ε</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<text x="250.0" y="28.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">ε</tspan></text>
<text x="432.0" y="255.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">k</tspan></text>
<text x="240.0" y="277.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90"><tspan>spacing 2π/</tspan><tspan font-style="italic">L</tspan></text>
</svg>
<figcaption><b>그림 1.</b> 절대 영도의 1차원 free electron. 점 하나가 <i>k</i> 하나이고 전자가 두 개씩 들어간다. 전자는 −<i>k<sub>F</sub></i>부터 <i>k<sub>F</sub></i>까지 양쪽을 모두 채운다. 온도가 조금 올라갈 때 움직일 수 있는 것은 주황색 원으로 표시한 두 끝의 전자뿐이다. (직접 그림)</figcaption>
</figure></div>

이를 $\varepsilon$으로 미분하면 density of states(상태 밀도)가 된다. $k=\sqrt{2m\varepsilon}/\hbar$이므로 $1/k=\hbar/\sqrt{2m\varepsilon}$이다.

$$D(\varepsilon)=\frac{dN}{d\varepsilon}=\frac{2L}\pi\frac{dk}{d\varepsilon}=\frac{2L}\pi\cdot\frac m{\hbar^2k}=\frac L{\pi\hbar}\sqrt{\frac{2m}\varepsilon}$$

3차원에서는 $D$가 $\sqrt\varepsilon$에 비례하여 커지지만, 1차원에서는 $1/\sqrt\varepsilon$에 비례하여 작아진다.

절대 영도에서는 전자 $N$개가 낮은 state부터 채운다. 채워진 가장 높은 에너지가 Fermi energy $\varepsilon_F$이므로 $N(\varepsilon_F)=N$에서 다음 식을 얻는다.

$$k_F=\frac{\pi N}{2L},\qquad\varepsilon_F=\frac{\hbar^2}{2m}\left(\frac{\pi N}{2L}\right)^2\tag{4}$$

또한 $N(\varepsilon)\propto\varepsilon^{1/2}$이므로 $D(\varepsilon)=N(\varepsilon)/2\varepsilon$이다. 특히 $\varepsilon_F$에서는 다음과 같다.

$$D(\varepsilon_F)=\frac N{2\varepsilon_F}$$

**2단계. Chemical potential은 어디에 있는가**

온도가 $T$일 때 에너지가 $\varepsilon$인 state에 전자가 있을 확률은 Fermi–Dirac distribution(페르미–디랙 분포)이다.

$$f(\varepsilon)=\frac1{e^{(\varepsilon-\mu)/k_BT}+1}\tag{5}$$

Chemical potential(화학 퍼텐셜) $\mu$는 마음대로 정할 수 있는 값이 아니다. 전자의 수가 언제나 $N$이 되도록 온도마다 정해진다.

$$N=\int_0^\infty d\varepsilon\,D(\varepsilon)f(\varepsilon)$$

절대 영도에서 $f$는 $\mu$보다 낮은 에너지에서 1, 높은 에너지에서 0인 계단 함수이다. 그러므로 이때 $\mu=\varepsilon_F$이다. 온도가 $k_BT\ll\varepsilon_F$로 낮으면 계단의 모서리가 $k_BT$ 정도의 폭으로 무뎌질 뿐이고, $\mu$는 $\varepsilon_F$ 가까이에 머문다.

얼마나 가까운지도 구할 수 있다. 낮은 온도에서 위의 적분은 다음과 같이 전개된다.

$$N=\int_0^\mu D\,d\varepsilon+\frac{\pi^2}6(k_BT)^2D'(\mu)+\cdots$$

첫째 항은 $N+(\mu-\varepsilon_F)D(\varepsilon_F)$이고, $D\propto\varepsilon^{-1/2}$이므로 $D'(\varepsilon_F)=-D(\varepsilon_F)/2\varepsilon_F$이다. 따라서

$$\mu\simeq\varepsilon_F\left[1+\frac{\pi^2}{12}\left(\frac{k_BT}{\varepsilon_F}\right)^2\right]$$

이다. 차이는 $(k_BT/\varepsilon_F)^2$ 정도로 작다. 1차원에서는 $\mu$가 조금 올라가는데, Kittel의 Fig. 8 (p.144)에서도 확인할 수 있다.

**3단계. Heat capacity**

전자의 에너지는 $U=\int_0^\infty d\varepsilon\,\varepsilon D(\varepsilon)f(\varepsilon)$이다. $N$이 변하지 않으므로 $\varepsilon_F\,dN/dT=0$이고, 이를 $dU/dT$에서 빼도 값은 같다.

$$C=\frac{dU}{dT}=\int_0^\infty d\varepsilon\,(\varepsilon-\varepsilon_F)\,D(\varepsilon)\frac{df}{dT}\tag{28}$$

$k_BT\ll\varepsilon_F$이면 $df/dT$는 $\varepsilon_F$ 근처의 좁은 폭에서만 0이 아니다. 이 안에서 $D(\varepsilon)$은 거의 변하지 않으므로 $D(\varepsilon_F)$로 놓고 적분 밖으로 꺼낼 수 있다. $\mu$도 $\varepsilon_F$로 놓는다. 이렇게 하여 무시한 항은 $T^3$에 비례하므로 낮은 온도에서는 괜찮다.

$x=(\varepsilon-\varepsilon_F)/k_BT$로 놓으면 $f=1/(e^x+1)$이고 $dx/dT=-x/T$이므로 다음과 같다.

$$\frac{df}{dT}=\frac{e^x}{(e^x+1)^2}\cdot\frac xT$$

$d\varepsilon=k_BT\,dx$를 함께 대입하자. 아래 끝은 $-\varepsilon_F/k_BT$인데, 이 값이 매우 크고 피적분함수는 $x=0$에서 멀어지면 지수함수로 작아지므로 $-\infty$로 바꾸어도 된다.

$$C=k_B^2T\,D(\varepsilon_F)\int_{-\infty}^\infty dx\,\frac{x^2e^x}{(e^x+1)^2}\tag{32}$$

남은 적분은 짝함수이므로 0부터 적분하여 두 배 한다. 부분적분을 한 번 하고 $1/(e^x+1)=e^{-x}-e^{-2x}+e^{-3x}-\cdots$로 전개한다.

$$\begin{aligned}\int_{-\infty}^\infty dx\,\frac{x^2e^x}{(e^x+1)^2}&=4\int_0^\infty\frac{x\,dx}{e^x+1}\\&=4\left(1-\frac1{2^2}+\frac1{3^2}-\cdots\right)\\&=4\cdot\frac{\pi^2}{12}=\frac{\pi^2}3\end{aligned}$$

따라서 $C=\frac{\pi^2}3D(\varepsilon_F)k_B^2T$이다. 여기까지는 3차원과 같은 식이고, 차원은 $D(\varepsilon_F)$에만 들어간다. 1단계의 $D(\varepsilon_F)=N/2\varepsilon_F$를 넣고 $\varepsilon_F=k_BT_F$로 Fermi temperature(페르미 온도) $T_F$를 정의하면 답을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{C=\frac{\pi^2}3D(\varepsilon_F)\,k_B^2T=\frac{\pi^2}6Nk_B\frac T{T_F}\qquad(T\ll T_F)}$$

즉 1차원에서도 전자의 heat capacity(열용량)는 온도 $T$에 비례한다. 단위 길이당 전자 수 $n=N/L$로 쓰면 다음과 같다.

$$\frac CL=\frac{4mk_B^2}{3\hbar^2n}\,T$$

**4단계. 낮은 온도: 움직이는 전자는 일부이다**

낮은 온도에서 전자는 $-k_F$부터 $k_F$까지 거의 모든 state를 채우고 있다. 안쪽에 있는 전자는 옮겨 갈 빈 state가 $k_BT$ 안에 없으므로 열을 받아도 그대로 있다. 열을 받는 것은 $\varepsilon_F$에서 $k_BT$ 안쪽에 있는 전자뿐이다(그림 2). 1차원에서 Fermi surface(페르미 면)는 $k=\pm k_F$의 두 점이므로, 이 두 점 근처의 전자만 움직인다고 할 수 있다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 284" width="100%" role="img" aria-label="그림 2. 1차원의 density of states와 전자가 차 있는 부분. kBT = 0.05εF에서 전자의 수가 변하지 않도록 μ를 정해 그렸다. 절대 영도에 비해 주황색 부분의 전자가 빠져나와 초록색 부분으로 올라갔다. 나머지 전자는 그대로이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-r1-4-dos-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polygon points="40.0,252.0 40.0,16.0 55.1,16.0 56.3,25.1 57.5,33.3 58.8,40.6 60.0,47.2 61.3,53.3 62.5,58.8 63.7,63.9 65.0,68.6 66.2,73.0 67.4,77.1 68.7,80.9 69.9,84.5 71.1,87.8 72.4,91.0 73.6,94.0 74.8,96.8 76.1,99.5 77.3,102.0 78.6,104.4 79.8,106.8 81.0,109.0 82.3,111.1 83.5,113.1 84.7,115.0 86.0,116.9 87.2,118.6 88.4,120.4 89.7,122.0 90.9,123.6 92.2,125.1 93.4,126.6 94.6,128.0 95.9,129.4 97.1,130.7 98.3,132.0 99.6,133.3 100.8,134.5 102.0,135.7 103.3,136.8 104.5,137.9 105.8,139.0 107.0,140.0 108.2,141.1 109.5,142.1 110.7,143.0 111.9,144.0 113.2,144.9 114.4,145.8 115.6,146.6 116.9,147.5 118.1,148.3 119.3,149.1 120.6,149.9 121.8,150.7 123.1,151.5 124.3,152.2 125.5,152.9 126.8,153.6 128.0,154.3 129.2,155.0 130.5,155.7 131.7,156.3 132.9,157.0 134.2,157.6 135.4,158.2 136.7,158.8 137.9,159.4 139.1,160.0 140.4,160.5 141.6,161.1 142.8,161.6 144.1,162.2 145.3,162.7 146.5,163.2 147.8,163.7 149.0,164.2 150.2,164.7 151.5,165.2 152.7,165.7 154.0,166.2 155.2,166.6 156.4,167.1 157.7,167.5 158.9,168.0 160.1,168.4 161.4,168.8 162.6,169.3 163.8,169.7 165.1,170.1 166.3,170.5 167.6,170.9 168.8,171.3 170.0,171.7 171.3,172.0 172.5,172.4 173.7,172.8 175.0,173.1 176.2,173.5 177.4,173.9 178.7,174.2 179.9,174.6 181.1,174.9 182.4,175.2 183.6,175.6 184.9,175.9 186.1,176.2 187.3,176.5 188.6,176.9 189.8,177.2 191.0,177.5 192.3,177.8 193.5,178.1 194.7,178.4 196.0,178.7 197.2,179.0 198.5,179.3 199.7,179.6 200.9,179.9 202.2,180.1 203.4,180.4 204.6,180.7 205.9,181.0 207.1,181.3 208.3,181.5 209.6,181.8 210.8,182.1 212.0,182.4 213.3,182.6 214.5,182.9 215.8,183.2 217.0,183.4 218.2,183.7 219.5,184.0 220.7,184.3 221.9,184.5 223.2,184.8 224.4,185.1 225.6,185.4 226.9,185.7 228.1,186.0 229.4,186.3 230.6,186.6 231.8,186.9 233.1,187.2 234.3,187.5 235.5,187.9 236.8,188.2 238.0,188.6 239.2,189.0 240.5,189.3 241.7,189.8 243.0,190.2 244.2,190.6 245.4,191.1 246.7,191.6 247.9,192.1 249.1,192.6 250.4,193.2 251.6,193.8 252.8,194.5 254.1,195.1 255.3,195.9 256.5,196.6 257.8,197.4 259.0,198.3 260.3,199.2 261.5,200.2 262.7,201.2 264.0,202.2 265.2,203.3 266.4,204.5 267.7,205.8 268.9,207.0 270.1,208.4 271.4,209.8 272.6,211.2 273.9,212.6 275.1,214.2 276.3,215.7 277.6,217.2 278.8,218.8 280.0,220.4 281.3,222.0 282.5,223.6 283.7,225.2 285.0,226.7 286.2,228.2 287.4,229.7 288.7,231.2 289.9,232.6 291.2,233.9 292.4,235.2 293.6,236.4 294.9,237.6 296.1,238.7 297.3,239.8 298.6,240.7 299.8,241.7 301.0,242.5 302.3,243.3 303.5,244.1 304.8,244.8 306.0,245.4 307.2,246.0 308.5,246.5 309.7,247.0 310.9,247.5 312.2,247.9 313.4,248.3 314.6,248.6 315.9,248.9 317.1,249.2 318.3,249.5 319.6,249.7 320.8,250.0 322.1,250.1 323.3,250.3 324.5,250.5 325.8,250.6 327.0,250.8 328.2,250.9 329.5,251.0 330.7,251.1 331.9,251.2 333.2,251.3 334.4,251.3 335.7,251.4 336.9,251.5 338.1,251.5 339.4,251.6 340.6,251.6 341.8,251.6 343.1,251.7 344.3,251.7 345.5,251.7 346.8,251.8 348.0,251.8 349.2,251.8 350.5,251.8 351.7,251.8 353.0,251.9 354.2,251.9 355.4,251.9 356.7,251.9 357.9,251.9 359.1,251.9 360.4,251.9 361.6,251.9 362.8,251.9 364.1,251.9 365.3,252.0 366.6,252.0 367.8,252.0 369.0,252.0 370.3,252.0 371.5,252.0 372.7,252.0 374.0,252.0 375.2,252.0 376.4,252.0 377.7,252.0 378.9,252.0 380.1,252.0 381.4,252.0 382.6,252.0 383.9,252.0 385.1,252.0 386.3,252.0 387.6,252.0 388.8,252.0 390.0,252.0 391.3,252.0 392.5,252.0 393.7,252.0 395.0,252.0 396.2,252.0 397.5,252.0 398.7,252.0 399.9,252.0 401.2,252.0 402.4,252.0 403.6,252.0 404.9,252.0 406.1,252.0 407.3,252.0 408.6,252.0 409.8,252.0 411.1,252.0 412.3,252.0 413.5,252.0 414.8,252.0 416.0,252.0 417.2,252.0 418.5,252.0 419.7,252.0 420.9,252.0 422.2,252.0 423.4,252.0 424.6,252.0 425.9,252.0 425.9,252.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.22"/>
<polygon points="208.8,181.5 210.0,181.7 211.2,182.0 212.4,182.2 213.6,182.5 214.9,182.7 216.1,182.9 217.3,183.2 218.5,183.4 219.7,183.6 220.9,183.9 222.1,184.1 223.3,184.3 224.5,184.5 225.7,184.8 226.9,185.0 228.1,185.2 229.3,185.4 230.5,185.6 231.7,185.8 232.9,186.0 234.1,186.2 235.4,186.4 236.6,186.6 237.8,186.8 239.0,187.0 240.2,187.2 241.4,187.4 242.6,187.6 243.8,187.8 245.0,188.0 246.2,188.2 247.4,188.4 248.6,188.6 249.8,188.7 251.0,188.9 252.2,189.1 253.4,189.3 254.6,189.5 255.9,189.6 257.1,189.8 258.3,190.0 259.5,190.2 260.7,190.3 261.9,190.5 263.1,190.7 264.3,190.8 265.5,191.0 266.7,191.1 267.9,191.3 269.1,191.5 270.3,191.6 271.5,191.8 272.7,191.9 273.9,192.1 275.1,192.2 276.4,192.4 277.6,192.6 278.8,192.7 280.0,192.9 281.2,193.0 281.2,221.9 280.0,220.3 278.8,218.8 277.6,217.2 276.4,215.7 275.1,214.2 273.9,212.8 272.7,211.3 271.5,209.9 270.3,208.6 269.1,207.3 267.9,206.0 266.7,204.8 265.5,203.6 264.3,202.5 263.1,201.5 261.9,200.5 260.7,199.5 259.5,198.6 258.3,197.8 257.1,197.0 255.9,196.2 254.6,195.5 253.4,194.8 252.2,194.1 251.0,193.5 249.8,193.0 248.6,192.4 247.4,191.9 246.2,191.4 245.0,190.9 243.8,190.5 242.6,190.0 241.4,189.6 240.2,189.2 239.0,188.9 237.8,188.5 236.6,188.2 235.4,187.8 234.1,187.5 232.9,187.2 231.7,186.9 230.5,186.6 229.3,186.3 228.1,186.0 226.9,185.7 225.7,185.4 224.5,185.1 223.3,184.9 222.1,184.6 220.9,184.3 219.7,184.0 218.5,183.8 217.3,183.5 216.1,183.2 214.9,183.0 213.6,182.7 212.4,182.4 211.2,182.2 210.0,181.9 208.8,181.6" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.55"/>
<polygon points="281.2,252.0 281.2,221.9 282.2,223.2 283.3,224.6 284.3,225.9 285.4,227.2 286.5,228.5 287.5,229.8 288.6,231.0 289.6,232.2 290.7,233.4 291.7,234.5 292.8,235.6 293.8,236.6 294.9,237.6 295.9,238.6 297.0,239.5 298.1,240.3 299.1,241.1 300.2,241.9 301.2,242.6 302.3,243.3 303.3,244.0 304.4,244.6 305.4,245.1 306.5,245.6 307.6,246.1 308.6,246.6 309.7,247.0 310.7,247.4 311.8,247.8 312.8,248.1 313.9,248.4 314.9,248.7 316.0,249.0 317.1,249.2 318.1,249.4 319.2,249.7 320.2,249.8 321.3,250.0 322.3,250.2 323.4,250.3 324.4,250.5 325.5,250.6 326.5,250.7 327.6,250.8 328.7,250.9 329.7,251.0 330.8,251.1 331.8,251.2 332.9,251.2 333.9,251.3 335.0,251.4 336.0,251.4 337.1,251.5 338.2,251.5 339.2,251.6 340.3,251.6 341.3,251.6 342.4,251.7 343.4,251.7 344.5,251.7 345.5,251.7 346.6,251.8 347.7,251.8 348.7,251.8 349.8,251.8 350.8,251.8 351.9,251.8 352.9,251.9 354.0,251.9 355.0,251.9 356.1,251.9 357.1,251.9 358.2,251.9 359.3,251.9 360.3,251.9 361.4,251.9 362.4,251.9 363.5,251.9 364.5,251.9 365.6,252.0 365.6,252.0" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="#199e70" fill-opacity="0.65"/>
<polyline points="55.1,16.0 57.0,29.5 58.8,40.8 60.7,50.7 62.6,59.2 64.5,66.8 66.3,73.5 68.2,79.5 70.1,85.0 72.0,90.0 73.9,94.5 75.7,98.7 77.6,102.6 79.5,106.2 81.4,109.5 83.2,112.7 85.1,115.6 87.0,118.4 88.9,120.9 90.8,123.4 92.6,125.7 94.5,127.9 96.4,130.0 98.3,132.0 100.1,133.9 102.0,135.7 103.9,137.4 105.8,139.0 107.7,140.6 109.5,142.1 111.4,143.6 113.3,145.0 115.2,146.3 117.1,147.6 118.9,148.9 120.8,150.1 122.7,151.2 124.6,152.4 126.4,153.5 128.3,154.5 130.2,155.5 132.1,156.5 134.0,157.5 135.8,158.4 137.7,159.3 139.6,160.2 141.5,161.0 143.3,161.9 145.2,162.7 147.1,163.5 149.0,164.2 150.9,165.0 152.7,165.7 154.6,166.4 156.5,167.1 158.4,167.8 160.3,168.4 162.1,169.1 164.0,169.7 165.9,170.3 167.8,170.9 169.6,171.5 171.5,172.1 173.4,172.7 175.3,173.2 177.2,173.8 179.0,174.3 180.9,174.8 182.8,175.3 184.7,175.8 186.5,176.3 188.4,176.8 190.3,177.3 192.2,177.7 194.1,178.2 195.9,178.6 197.8,179.1 199.7,179.5 201.6,179.9 203.4,180.3 205.3,180.7 207.2,181.1 209.1,181.5 211.0,181.9 212.8,182.3 214.7,182.7 216.6,183.1 218.5,183.4 220.4,183.8 222.2,184.1 224.1,184.5 226.0,184.8 227.9,185.2 229.7,185.5 231.6,185.8 233.5,186.1 235.4,186.4 237.3,186.8 239.1,187.1 241.0,187.4 242.9,187.7 244.8,188.0 246.6,188.3 248.5,188.5 250.4,188.8 252.3,189.1 254.2,189.4 256.0,189.7 257.9,189.9 259.8,190.2 261.7,190.5 263.5,190.7 265.4,191.0 267.3,191.2 269.2,191.5 271.1,191.7 272.9,192.0 274.8,192.2 276.7,192.4 278.6,192.7 280.5,192.9 282.3,193.1 284.2,193.4 286.1,193.6 288.0,193.8 289.8,194.0 291.7,194.2 293.6,194.5 295.5,194.7 297.4,194.9 299.2,195.1 301.1,195.3 303.0,195.5 304.9,195.7 306.7,195.9 308.6,196.1 310.5,196.3 312.4,196.5 314.3,196.7 316.1,196.9 318.0,197.0 319.9,197.2 321.8,197.4 323.7,197.6 325.5,197.8 327.4,198.0 329.3,198.1 331.2,198.3 333.0,198.5 334.9,198.6 336.8,198.8 338.7,199.0 340.6,199.1 342.4,199.3 344.3,199.5 346.2,199.6 348.1,199.8 349.9,200.0 351.8,200.1 353.7,200.3 355.6,200.4 357.5,200.6 359.3,200.7 361.2,200.9 363.1,201.0 365.0,201.2 366.8,201.3 368.7,201.5 370.6,201.6 372.5,201.8 374.4,201.9 376.2,202.0 378.1,202.2 380.0,202.3 381.9,202.4 383.8,202.6 385.6,202.7 387.5,202.8 389.4,203.0 391.3,203.1 393.1,203.2 395.0,203.4 396.9,203.5 398.8,203.6 400.7,203.8 402.5,203.9 404.4,204.0 406.3,204.1 408.2,204.2 410.0,204.4 411.9,204.5 413.8,204.6 415.7,204.7 417.6,204.8 419.4,205.0 421.3,205.1 423.2,205.2 425.1,205.3 426.9,205.4 428.8,205.5 430.7,205.6" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.90" fill="none"/>
<polyline points="55.1,16.0 56.3,25.1 57.5,33.3 58.8,40.6 60.0,47.2 61.3,53.3 62.5,58.8 63.7,63.9 65.0,68.6 66.2,73.0 67.4,77.1 68.7,80.9 69.9,84.5 71.1,87.8 72.4,91.0 73.6,94.0 74.8,96.8 76.1,99.5 77.3,102.0 78.6,104.4 79.8,106.8 81.0,109.0 82.3,111.1 83.5,113.1 84.7,115.0 86.0,116.9 87.2,118.6 88.4,120.4 89.7,122.0 90.9,123.6 92.2,125.1 93.4,126.6 94.6,128.0 95.9,129.4 97.1,130.7 98.3,132.0 99.6,133.3 100.8,134.5 102.0,135.7 103.3,136.8 104.5,137.9 105.8,139.0 107.0,140.0 108.2,141.1 109.5,142.1 110.7,143.0 111.9,144.0 113.2,144.9 114.4,145.8 115.6,146.6 116.9,147.5 118.1,148.3 119.3,149.1 120.6,149.9 121.8,150.7 123.1,151.5 124.3,152.2 125.5,152.9 126.8,153.6 128.0,154.3 129.2,155.0 130.5,155.7 131.7,156.3 132.9,157.0 134.2,157.6 135.4,158.2 136.7,158.8 137.9,159.4 139.1,160.0 140.4,160.5 141.6,161.1 142.8,161.6 144.1,162.2 145.3,162.7 146.5,163.2 147.8,163.7 149.0,164.2 150.2,164.7 151.5,165.2 152.7,165.7 154.0,166.2 155.2,166.6 156.4,167.1 157.7,167.5 158.9,168.0 160.1,168.4 161.4,168.8 162.6,169.3 163.8,169.7 165.1,170.1 166.3,170.5 167.6,170.9 168.8,171.3 170.0,171.7 171.3,172.0 172.5,172.4 173.7,172.8 175.0,173.1 176.2,173.5 177.4,173.9 178.7,174.2 179.9,174.6 181.1,174.9 182.4,175.2 183.6,175.6 184.9,175.9 186.1,176.2 187.3,176.5 188.6,176.9 189.8,177.2 191.0,177.5 192.3,177.8 193.5,178.1 194.7,178.4 196.0,178.7 197.2,179.0 198.5,179.3 199.7,179.6 200.9,179.9 202.2,180.1 203.4,180.4 204.6,180.7 205.9,181.0 207.1,181.3 208.3,181.5 209.6,181.8 210.8,182.1 212.0,182.4 213.3,182.6 214.5,182.9 215.8,183.2 217.0,183.4 218.2,183.7 219.5,184.0 220.7,184.3 221.9,184.5 223.2,184.8 224.4,185.1 225.6,185.4 226.9,185.7 228.1,186.0 229.4,186.3 230.6,186.6 231.8,186.9 233.1,187.2 234.3,187.5 235.5,187.9 236.8,188.2 238.0,188.6 239.2,189.0 240.5,189.3 241.7,189.8 243.0,190.2 244.2,190.6 245.4,191.1 246.7,191.6 247.9,192.1 249.1,192.6 250.4,193.2 251.6,193.8 252.8,194.5 254.1,195.1 255.3,195.9 256.5,196.6 257.8,197.4 259.0,198.3 260.3,199.2 261.5,200.2 262.7,201.2 264.0,202.2 265.2,203.3 266.4,204.5 267.7,205.8 268.9,207.0 270.1,208.4 271.4,209.8 272.6,211.2 273.9,212.6 275.1,214.2 276.3,215.7 277.6,217.2 278.8,218.8 280.0,220.4 281.3,222.0 282.5,223.6 283.7,225.2 285.0,226.7 286.2,228.2 287.4,229.7 288.7,231.2 289.9,232.6 291.2,233.9 292.4,235.2 293.6,236.4 294.9,237.6 296.1,238.7 297.3,239.8 298.6,240.7 299.8,241.7 301.0,242.5 302.3,243.3 303.5,244.1 304.8,244.8 306.0,245.4 307.2,246.0 308.5,246.5 309.7,247.0 310.9,247.5 312.2,247.9 313.4,248.3 314.6,248.6 315.9,248.9 317.1,249.2 318.3,249.5 319.6,249.7 320.8,250.0 322.1,250.1 323.3,250.3 324.5,250.5 325.8,250.6 327.0,250.8 328.2,250.9 329.5,251.0 330.7,251.1 331.9,251.2 333.2,251.3 334.4,251.3 335.7,251.4 336.9,251.5 338.1,251.5 339.4,251.6 340.6,251.6 341.8,251.6 343.1,251.7 344.3,251.7 345.5,251.7 346.8,251.8 348.0,251.8 349.2,251.8 350.5,251.8 351.7,251.8 353.0,251.9 354.2,251.9 355.4,251.9 356.7,251.9 357.9,251.9 359.1,251.9 360.4,251.9 361.6,251.9 362.8,251.9 364.1,251.9 365.3,252.0 366.6,252.0 367.8,252.0 369.0,252.0 370.3,252.0 371.5,252.0 372.7,252.0 374.0,252.0 375.2,252.0 376.4,252.0 377.7,252.0 378.9,252.0 380.1,252.0 381.4,252.0 382.6,252.0 383.9,252.0 385.1,252.0 386.3,252.0 387.6,252.0 388.8,252.0 390.0,252.0 391.3,252.0 392.5,252.0 393.7,252.0 395.0,252.0 396.2,252.0 397.5,252.0 398.7,252.0 399.9,252.0 401.2,252.0 402.4,252.0 403.6,252.0 404.9,252.0 406.1,252.0 407.3,252.0 408.6,252.0 409.8,252.0 411.1,252.0 412.3,252.0 413.5,252.0 414.8,252.0 416.0,252.0 417.2,252.0 418.5,252.0 419.7,252.0 420.9,252.0 422.2,252.0 423.4,252.0 424.6,252.0 425.9,252.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="281.2,252.0 281.2,139.9" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 3"/>
<polyline points="40.0,252.0 457.2,252.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-r1-4-dos-currentColor)"/>
<polyline points="40.0,252.0 40.0,13.6" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-r1-4-dos-currentColor)"/>
<text x="281.2" y="274.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">ε</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<text x="450.0" y="274.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">ε</tspan></text>
<text x="40.0" y="274.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<text x="382.5" y="193.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">D</tspan><tspan>(</tspan><tspan font-style="italic">ε</tspan><tspan>)</tspan></text>
<text x="126.8" y="211.9" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">D</tspan><tspan>(</tspan><tspan font-style="italic">ε</tspan><tspan>) </tspan><tspan font-style="italic">f</tspan><tspan>(</tspan><tspan font-style="italic">ε</tspan><tspan>)</tspan></text>
<text x="232.9" y="167.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>emptied</tspan></text>
<text x="319.8" y="233.1" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>filled</tspan></text>
<polyline points="281.2,119.8 257.1,119.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" marker-end="url(#ah-gsp-r1-4-dos-currentColor)"/>
<polyline points="281.2,119.8 305.3,119.8" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" marker-end="url(#ah-gsp-r1-4-dos-currentColor)"/>
<text x="281.2" y="109.8" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>~ </tspan><tspan font-style="italic">k</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">B</tspan><tspan dy="-4.5" font-style="italic">T</tspan></text>
</svg>
<figcaption><b>그림 2.</b> 1차원의 density of states와 전자가 차 있는 부분. <i>k<sub>B</sub>T</i> = 0.05<i>ε<sub>F</sub></i>에서 전자의 수가 변하지 않도록 <i>μ</i>를 정해 그렸다. 절대 영도에 비해 주황색 부분의 전자가 빠져나와 초록색 부분으로 올라갔다. 나머지 전자는 그대로이다. (직접 그림)</figcaption>
</figure></div>

이 그림만으로도 결과를 어림할 수 있다. 움직이는 전자의 수는 $N\,T/T_F$ 정도이고, 하나가 받는 에너지는 $k_BT$ 정도이다. 따라서 늘어난 에너지는 $Nk_BT^2/T_F$ 정도이고, 이를 $T$로 미분하면 $C\sim Nk_BT/T_F$가 된다. 앞의 계수만 빼면 위의 답과 같다.

**5단계. 높은 온도: 고전적인 값으로 돌아간다**

$T\gg T_F$이면 전자의 수를 $N$으로 유지하기 위해 $\mu$가 음수로 내려가고, $-\mu$가 $k_BT$보다 훨씬 커진다. 이때 모든 에너지에서 $f\simeq e^{(\mu-\varepsilon)/k_BT}\ll1$이다. State마다 전자가 있을 확률이 매우 작아서 Pauli exclusion principle(파울리 배타 원리)의 영향이 사라지고, 전자는 고전적인 기체처럼 행동한다. 자유도가 하나이므로 heat capacity는 다음 값에 가까워진다.

$$C\to\frac12Nk_B\qquad(T\gg T_F)$$

그림 3은 온도마다 $\mu$를 수치로 정하여 전체를 계산한 것이다. 낮은 온도의 직선과 높은 온도의 $\frac12$이 하나의 곡선으로 이어진다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 330" width="100%" role="img" aria-label="그림 3. 전자의 수를 고정하고 수치로 계산한 heat capacity(파란 선). 낮은 온도에서는 위에서 구한 직선(주황색)과 겹치고, 온도가 TF보다 훨씬 높아지면 고전적인 값 ½에 가까워진다. 금속의 TF는 104–105 K이므로(Kittel p.139) 실온은 가로축의 맨 왼쪽이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gsp-r1-4-heat-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="58.0,109.8 458.0,109.8" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="6 4"/>
<polyline points="58.0,266.0 155.3,16.0" stroke="#d95926" stroke-width="2.0" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="6 4"/>
<polyline points="58.0,266.0 62.0,255.7 66.0,245.3 70.0,234.7 74.0,223.6 78.0,211.8 82.0,199.2 86.0,186.2 90.0,173.4 94.0,161.4 98.0,150.5 102.0,140.9 106.0,132.5 110.0,125.3 114.0,119.2 118.0,114.0 122.0,109.6 126.0,105.9 130.0,102.8 134.0,100.1 138.0,97.9 148.0,93.6 158.0,90.7 168.0,88.8 178.0,87.5 188.0,86.6 198.0,86.1 208.0,85.7 218.0,85.5 228.0,85.5 238.0,85.5 248.0,85.6 258.0,85.7 268.0,85.8 278.0,86.0 288.0,86.2 298.0,86.4 308.0,86.6 318.0,86.9 328.0,87.1 338.0,87.3 348.0,87.5 358.0,87.8 368.0,88.0 378.0,88.2 388.0,88.4 398.0,88.6 408.0,88.8 418.0,89.0 428.0,89.2 438.0,89.4 448.0,89.6 458.0,89.8" stroke="#3987e5" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="58.0,266.0 466.0,266.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-r1-4-heat-currentColor)"/>
<polyline points="58.0,266.0 58.0,12.9" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gsp-r1-4-heat-currentColor)"/>
<polyline points="58.0,266.0 58.0,261.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="58.0" y="287.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>0</tspan></text>
<polyline points="158.0,266.0 158.0,261.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="158.0" y="287.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>0.5</tspan></text>
<polyline points="258.0,266.0 258.0,261.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="258.0" y="287.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>1</tspan></text>
<polyline points="358.0,266.0 358.0,261.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="358.0" y="287.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>1.5</tspan></text>
<polyline points="458.0,266.0 458.0,261.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="458.0" y="287.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>2</tspan></text>
<polyline points="58.0,187.9 61.0,187.9" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="51.0" y="192.9" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>0.25</tspan></text>
<polyline points="58.0,109.8 61.0,109.8" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="51.0" y="114.8" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>0.5</tspan></text>
<polyline points="58.0,31.6 61.0,31.6" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none"/>
<text x="51.0" y="36.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>0.75</tspan></text>
<text x="68.0" y="30.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">C</tspan><tspan dx="1.0">/</tspan><tspan font-style="italic">Nk</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">B</tspan></text>
<text x="258.0" y="312.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">T</tspan><tspan dx="1.0">/</tspan><tspan font-style="italic">T</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<text x="164.0" y="41.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>(π</tspan><tspan dy="-6.7" font-size="11.5">2</tspan><tspan dy="6.7" dx="1.0">/6) </tspan><tspan font-style="italic">T</tspan><tspan dx="1.0">/</tspan><tspan font-style="italic">T</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">F</tspan></text>
<text x="288.0" y="78.5" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>fixed number</tspan></text>
<text x="288.0" y="131.8" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="0.90"><tspan>classical ½</tspan></text>
</svg>
<figcaption><b>그림 3.</b> 전자의 수를 고정하고 수치로 계산한 heat capacity(파란 선). 낮은 온도에서는 위에서 구한 직선(주황색)과 겹치고, 온도가 <i>T<sub>F</sub></i>보다 훨씬 높아지면 고전적인 값 ½에 가까워진다. 금속의 <i>T<sub>F</sub></i>는 10<sup>4</sup>–10<sup>5</sup> K이므로(Kittel p.139) 실온은 가로축의 맨 왼쪽이다. (직접 그림)</figcaption>
</figure></div>

**$\mu=0$으로 놓을 수 없는 까닭**

만약 모든 온도에서 $\mu=0$이라고 하면 어떻게 될까? 이때 전자의 수는 $x=\varepsilon/k_BT$로 바꾸어 계산할 수 있다.

$$\int_0^\infty d\varepsilon\,\frac{D(\varepsilon)}{e^{\varepsilon/k_BT}+1}=\frac L{\pi\hbar}\sqrt{2mk_BT}\int_0^\infty\frac{x^{-1/2}\,dx}{e^x+1}\propto\sqrt T$$

온도를 올리면 전자의 수가 늘어나고, 절대 영도에서는 전자가 하나도 없게 된다. 금속 안의 전자는 새로 생기거나 없어지지 않으므로 이런 가정은 할 수 없다. 이렇게 계산한 에너지는 $T^{3/2}$에 비례하고 그 미분은 $\sqrt T$에 비례하는데, 전자의 수가 변하기 때문에 나오는 결과이다.

Fermi–Dirac distribution에 $\mu$가 들어가는 것은 grand canonical ensemble(대정준 앙상블)을 쓰든 canonical ensemble(정준 앙상블)을 쓰든 같다. 전자가 매우 많으면 두 방법은 같은 분포를 주고, 전자의 수를 고정하는 조건이 $\mu$의 값을 정한다.

**확인**

- 단위: $D(\varepsilon_F)$의 단위는 에너지의 역수이고 $k_B^2T$의 단위는 (에너지)²/온도²×온도이다. 곱하면 에너지/온도가 되어 heat capacity의 단위와 같다.
- 수치 계산: 전자의 수를 고정하고 적분하면 $T=0.01\,T_F$에서 $C=0.016456\,Nk_B$이고, 구한 식은 $0.016449\,Nk_B$이다. $T=0.1\,T_F$에서는 $0.174\,Nk_B$와 $0.164\,Nk_B$로 5%쯤 차이가 난다.
- 3차원과의 비교: $D(\varepsilon_F)$가 $3N/2\varepsilon_F$인 3차원에서는 $\frac{\pi^2}2Nk_BT/T_F$이다 (36). $N$과 $T_F$가 같으면 1차원의 값은 그 $\frac13$이다.
- 크기: 금속의 $T_F$는 $10^4$–$10^5$ K이다 (Kittel p.139의 Table 1). $T_F=5\times10^4$ K라면 300 K에서 $C\simeq0.01\,Nk_B$로, 고전적인 값 $\frac12Nk_B$의 2%에 지나지 않는다.

</details>

---

[전체 목차](/g/lphr6svo0euh/sp/)
{: .notice--primary}
