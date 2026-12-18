---
title: "대학원 양자역학 — Chapter 3 연습문제"
excerpt: "Sakurai 3장에서 배정된 일곱 문제와 풀이."
subject: "대학원 양자역학"
order: 390
kind: exercise
---

<!-- 원고 documents/02_대학원_양자역학/23_ch3-ex_Chapter_3_연습문제.md 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

> **이 편의 출처**
> - 연습문제_chapter3.pdf p.1–2 (Jinki Hong, *Quantum Physics I*)
> - Sakurai & Napolitano, *Modern Quantum Mechanics* 3판 3장 Problems (p.240–243), §3.3.3 (p.166–168)
{: .note-src}

3장에서 배정된 문제를 교재의 번호 순서대로 모았다. 먼저 문제를 읽고 직접 풀어본 다음, 「풀이」를 눌러 비교하면 된다. 풀이에서 쓰는 식은 각 문제의 「먼저 읽을 편」에서 다룬다.

---

### Problem 3.2

> **출처** — Sakurai Problem 3.2 (p.240) / 연습문제_chapter3.pdf p.1
{: .note-src}

> Find the eigenvalues and eigenvectors of $\sigma_y=\begin{pmatrix}0&-i\cr i&0\end{pmatrix}$. Suppose an electron is in the spin state $\begin{pmatrix}\alpha\cr\beta\end{pmatrix}$. If $s_y$ is measured, what is the probability of the result $\hbar/2$?
{: .note-stmt}

$\sigma_y=\begin{pmatrix}0&-i\cr i&0\end{pmatrix}$의 eigenvalue(고윳값)와 eigenvector(고유벡터)를 구하라. 전자가 spin(스핀) state(상태) $\begin{pmatrix}\alpha\cr\beta\end{pmatrix}$에 있다고 하자. $s_y$를 측정하여 $\hbar/2$를 얻을 확률은 얼마인가?

**먼저 읽을 편.** [<span class="nb">1-4편</span>](/g/lphr6svo0euh/ch1-4/), [<span class="nb">3-2편</span>](/g/lphr6svo0euh/qm-07/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$\sigma_y$는 <span class="nb">3-2편</span>의 $\sigma_2$이다. 이 문제의 $\alpha$와 $\beta$는 spinor(스피너)의 위와 아래 성분이고, <span class="nb">3-2편</span>의 (3.70)에 쓴 각이 아니다. $s_y$는 spin의 $y$ 성분으로, 이 노트의 $S_y$와 같다. State는 normalize(정규화)되어 있다고 하자. 즉 $\lvert\alpha\rvert^2+\lvert\beta\rvert^2=1$이다.

**1단계. Eigenvalue**

특성방정식을 쓴다.

$$\det\begin{pmatrix}-\lambda&-i\\i&-\lambda\end{pmatrix}=\lambda^2-(-i)(i)=\lambda^2-1=0$$

따라서 $\lambda=\pm1$이고, $S_y=\hbar\sigma_y/2$의 eigenvalue는 $\pm\hbar/2$이다.

**2단계. Eigenvector**

성분을 $(u,\,v)$로 놓고 $\sigma_y$를 곱하면 $(-iv,\,iu)=\lambda(u,\,v)$이다. 둘째 성분에서 $v=iu/\lambda$이므로 $\lambda=1$이면 $v=iu$, $\lambda=-1$이면 $v=-iu$이다. 이때 첫째 성분의 식도 함께 만족한다. $\lvert u\rvert^2+\lvert v\rvert^2=1$이 되도록 $u=1/\sqrt2$로 정한다.

$$\bbox[6px, border: 2px solid currentColor]{\lambda=\pm1,\qquad\chi_{y\pm}=\frac1{\sqrt2}\begin{pmatrix}1\\\pm i\end{pmatrix}}$$

**3단계. 확률**

$S_y=+\hbar/2$인 state는 $\chi_{y+}$이다. 측정 확률은 주어진 spinor를 이 방향에 사영한 크기의 제곱이다. Bra로 바꿀 때 $i$가 $-i$로 바뀌는 것에 주의하자.

$$P=\left|\chi_{y+}^\dagger\begin{pmatrix}\alpha\\\beta\end{pmatrix}\right|^2=\left|\frac1{\sqrt2}(1,\,-i)\begin{pmatrix}\alpha\\\beta\end{pmatrix}\right|^2=\frac12|\alpha-i\beta|^2$$

절댓값의 제곱을 전개하면 다음과 같다.

$$|\alpha-i\beta|^2=|\alpha|^2+|\beta|^2+2\,\text{Re}\big[\alpha^*(-i\beta)\big]=1+2\,\text{Im}(\alpha^*\beta)$$

마지막 등호에서는 $\text{Re}(-iz)=\text{Im}\,z$를 사용했다.

$$\bbox[6px, border: 2px solid currentColor]{P=\frac12|\alpha-i\beta|^2=\frac12+\text{Im}(\alpha^*\beta)}$$

**확인**

- 특별한 값: $\chi_{y+}$이면 $\alpha^\ast\beta=i/2$이므로 $P=1$이고, $\chi_{y-}$이면 $\alpha^\ast\beta=-i/2$이므로 $P=0$이다. $\chi_+$이면 $\beta=0$이므로 $P=1/2$이다.
- Relative phase(상대 위상): $\alpha$와 $\beta$가 모두 실수이면 크기와 관계없이 $P=1/2$이다. 이 state의 $\langle\mathbf S\rangle$는 $xz$평면에 있어서 $y$ 성분이 0이기 때문이다.
- Expectation value(기댓값): (3.49)에서 $\langle S_y\rangle=\hbar\,\text{Im}(\alpha^\ast\beta)$이다. 확률로 구해도 $\frac\hbar2P-\frac\hbar2(1-P)=\hbar\left(P-\frac12\right)$로 같다.

**방향으로 읽기**

<span class="nb">3-2편</span>에서 본 것처럼 spinor는 $\langle\mathbf S\rangle$가 향하는 단위벡터 $\hat{\mathbf n}$으로도 나타낼 수 있다. 이 단위벡터의 끝이 놓인 구면을 Bloch sphere(블로흐 구)라고 한다. $\langle S_y\rangle=\hbar n_y/2$를 위의 관계에 넣으면 확률은 $y$ 성분만으로 정해진다(그림 1).

$$P=\frac{1+n_y}2$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 340" width="100%" role="img" aria-label="그림 1. Problem 3.2의 확률을 Bloch sphere에서 읽는 방법. 왼쪽의 초록 점은 σy의 두 eigenvector가 놓인 +y와 −y이다. 오른쪽은 y축과 n̂을 포함하는 평면이다. n̂을 y축에 내린 자리가 −1에서 1까지 움직일 때 확률은 0에서 1까지 고르게 커진다. 그림의 n̂에서는 ny = 0.75이고 P = 0.875이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p3-2-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p3-2-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p3-2-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker></defs>
<polygon points="193.4,148.9 193.3,144.6 193.0,140.3 192.4,136.1 191.6,131.8 190.6,127.6 189.4,123.5 187.9,119.4 186.3,115.4 184.4,111.6 182.4,107.8 180.1,104.1 177.7,100.5 175.1,97.1 172.3,93.8 169.3,90.7 166.2,87.7 162.9,84.9 159.5,82.3 155.9,79.9 152.2,77.6 148.4,75.6 144.6,73.7 140.6,72.1 136.5,70.6 132.4,69.4 128.2,68.4 123.9,67.6 119.7,67.0 115.4,66.7 111.1,66.6 106.7,66.7 102.5,67.0 98.2,67.6 93.9,68.4 89.7,69.4 85.6,70.6 81.5,72.1 77.6,73.7 73.7,75.6 69.9,77.6 66.2,79.9 62.7,82.3 59.2,84.9 56.0,87.7 52.8,90.7 49.9,93.8 47.1,97.1 44.4,100.5 42.0,104.1 39.7,107.8 37.7,111.6 35.8,115.4 34.2,119.4 32.7,123.5 31.5,127.6 30.5,131.8 29.7,136.1 29.2,140.3 28.8,144.6 28.7,148.9 28.8,153.3 29.2,157.5 29.7,161.8 30.5,166.1 31.5,170.3 32.7,174.4 34.2,178.5 35.8,182.4 37.7,186.3 39.7,190.1 42.0,193.8 44.4,197.3 47.1,200.8 49.9,204.0 52.8,207.2 56.0,210.1 59.2,212.9 62.7,215.6 66.2,218.0 69.9,220.3 73.7,222.3 77.6,224.2 81.5,225.8 85.6,227.3 89.7,228.5 93.9,229.5 98.2,230.3 102.5,230.8 106.7,231.2 111.1,231.3 115.4,231.2 119.7,230.8 123.9,230.3 128.2,229.5 132.4,228.5 136.5,227.3 140.6,225.8 144.6,224.2 148.4,222.3 152.2,220.3 155.9,218.0 159.5,215.6 162.9,212.9 166.2,210.1 169.3,207.2 172.3,204.0 175.1,200.8 177.7,197.3 180.1,193.8 182.4,190.1 184.4,186.3 186.3,182.4 187.9,178.5 189.4,174.4 190.6,170.3 191.6,166.1 192.4,161.8 193.0,157.5 193.3,153.3 193.4,148.9" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.06"/>
<polygon points="193.4,148.9 193.3,144.6 193.0,140.3 192.4,136.1 191.6,131.8 190.6,127.6 189.4,123.5 187.9,119.4 186.3,115.4 184.4,111.6 182.4,107.8 180.1,104.1 177.7,100.5 175.1,97.1 172.3,93.8 169.3,90.7 166.2,87.7 162.9,84.9 159.5,82.3 155.9,79.9 152.2,77.6 148.4,75.6 144.6,73.7 140.6,72.1 136.5,70.6 132.4,69.4 128.2,68.4 123.9,67.6 119.7,67.0 115.4,66.7 111.1,66.6 106.7,66.7 102.5,67.0 98.2,67.6 93.9,68.4 89.7,69.4 85.6,70.6 81.5,72.1 77.6,73.7 73.7,75.6 69.9,77.6 66.2,79.9 62.7,82.3 59.2,84.9 56.0,87.7 52.8,90.7 49.9,93.8 47.1,97.1 44.4,100.5 42.0,104.1 39.7,107.8 37.7,111.6 35.8,115.4 34.2,119.4 32.7,123.5 31.5,127.6 30.5,131.8 29.7,136.1 29.2,140.3 28.8,144.6 28.7,148.9 28.8,153.3 29.2,157.5 29.7,161.8 30.5,166.1 31.5,170.3 32.7,174.4 34.2,178.5 35.8,182.4 37.7,186.3 39.7,190.1 42.0,193.8 44.4,197.3 47.1,200.8 49.9,204.0 52.8,207.2 56.0,210.1 59.2,212.9 62.7,215.6 66.2,218.0 69.9,220.3 73.7,222.3 77.6,224.2 81.5,225.8 85.6,227.3 89.7,228.5 93.9,229.5 98.2,230.3 102.5,230.8 106.7,231.2 111.1,231.3 115.4,231.2 119.7,230.8 123.9,230.3 128.2,229.5 132.4,228.5 136.5,227.3 140.6,225.8 144.6,224.2 148.4,222.3 152.2,220.3 155.9,218.0 159.5,215.6 162.9,212.9 166.2,210.1 169.3,207.2 172.3,204.0 175.1,200.8 177.7,197.3 180.1,193.8 182.4,190.1 184.4,186.3 186.3,182.4 187.9,178.5 189.4,174.4 190.6,170.3 191.6,166.1 192.4,161.8 193.0,157.5 193.3,153.3 193.4,148.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="28.7,149.2 28.8,149.9 28.9,150.7 29.0,151.4 29.2,152.1 29.5,152.9 29.8,153.6 30.2,154.3 30.7,155.0 31.2,155.8 31.7,156.5 32.3,157.2 33.0,157.9 33.7,158.6 34.4,159.3 35.3,159.9 36.1,160.6 37.0,161.3 38.0,161.9 39.0,162.6 40.1,163.2 41.2,163.9 42.4,164.5 43.6,165.1 44.9,165.7 46.2,166.3 47.5,166.9 48.9,167.4 50.3,168.0 51.8,168.5 53.3,169.0 54.9,169.5 56.5,170.0 58.1,170.5 59.8,171.0 61.5,171.4 63.2,171.9 65.0,172.3 66.8,172.7 68.6,173.1 70.5,173.5 72.4,173.8 74.3,174.1 76.3,174.5 78.2,174.8 80.2,175.1 82.2,175.3 84.2,175.6 86.3,175.8 88.4,176.0 90.4,176.2 92.5,176.4 94.6,176.5 96.8,176.7 98.9,176.8 101.0,176.9 103.2,177.0 105.3,177.0 107.5,177.1 109.6,177.1 111.8,177.1 113.9,177.1 116.1,177.1 118.2,177.0 120.4,176.9 122.5,176.8 124.7,176.7 126.8,176.6 128.9,176.4 131.0,176.3 133.1,176.1 135.1,175.9 137.2,175.7 139.2,175.4 141.2,175.1 143.2,174.9 145.2,174.6 147.2,174.3 149.1,173.9 151.0,173.6 152.9,173.2 154.7,172.8 156.5,172.4 158.3,172.0 160.0,171.6 161.8,171.1 163.4,170.7 165.1,170.2 166.7,169.7 168.3,169.2 169.8,168.7 171.3,168.2 172.7,167.6 174.1,167.0 175.5,166.5 176.8,165.9 178.1,165.3 179.3,164.7 180.5,164.1 181.6,163.4 182.7,162.8 183.8,162.2 184.8,161.5 185.7,160.8 186.6,160.2 187.4,159.5 188.2,158.8 188.9,158.1 189.6,157.4 190.2,156.7 190.8,156.0 191.3,155.3 191.8,154.6 192.2,153.8 192.5,153.1 192.8,152.4 193.0,151.6 193.2,150.9 193.3,150.2 193.4,149.4" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polyline points="156.8,217.4 158.3,216.4 159.7,215.3 161.1,214.2 162.5,213.0 163.8,211.8 165.1,210.5 166.4,209.3 167.6,207.9 168.7,206.5 169.9,205.1 171.0,203.7 172.0,202.2 173.1,200.7 174.0,199.1 175.0,197.5 175.8,195.9 176.7,194.2 177.5,192.5 178.2,190.8 178.9,189.0 179.6,187.2 180.2,185.4 180.8,183.6 181.3,181.7 181.8,179.9 182.2,178.0 182.6,176.0 182.9,174.1 183.2,172.2 183.4,170.2 183.5,168.2 183.7,166.2 183.7,164.2 183.8,162.2 183.7,160.1 183.7,158.1 183.5,156.1 183.4,154.0 183.2,152.0 182.9,149.9 182.6,147.8 182.2,145.8 181.8,143.7 181.3,141.7 180.8,139.6 180.2,137.6 179.6,135.6 178.9,133.6 178.2,131.5 177.5,129.5 176.7,127.6 175.8,125.6 175.0,123.6 174.0,121.7 173.1,119.8 172.0,117.9 171.0,116.0 169.9,114.2 168.7,112.3 167.6,110.5 166.4,108.7 165.1,107.0 163.8,105.3 162.5,103.6 161.1,101.9 159.7,100.3 158.3,98.7 156.8,97.1 155.3,95.6 153.8,94.1 152.2,92.7 150.7,91.2 149.1,89.9 147.4,88.5 145.8,87.2 144.1,86.0 142.4,84.8 140.6,83.6 138.9,82.5 137.1,81.4 135.3,80.4 133.5,79.4 131.7,78.5 129.9,77.6 128.0,76.8 126.2,76.0 124.3,75.3 122.4,74.6 120.5,73.9 118.7,73.4 116.8,72.8 114.9,72.4 113.0,71.9 111.1,71.6 109.2,71.2 107.3,71.0 105.4,70.8 103.5,70.6 101.6,70.5 99.7,70.4 97.8,70.4 95.9,70.5 94.1,70.6 92.2,70.8 90.4,71.0 88.6,71.3 86.8,71.6 85.0,72.0 83.2,72.4 81.5,72.9 79.8,73.4 78.0,74.0 76.4,74.6 74.7,75.3 73.1,76.0 71.5,76.8 69.9,77.7 68.3,78.6 66.8,79.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.35" fill="none"/>
<polyline points="38.3,135.7 111.1,148.9" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none" stroke-dasharray="4 4"/>
<polyline points="111.1,148.9 72.4,173.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="4 4"/>
<polyline points="72.4,173.8 45.3,191.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" marker-end="url(#ah-gqm-p3-2-currentColor)"/>
<text x="36.3" y="203.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<polyline points="111.1,148.9 183.8,162.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="4 4"/>
<polyline points="183.8,162.2 214.3,167.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" marker-end="url(#ah-gqm-p3-2-currentColor)"/>
<text x="216.3" y="157.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polyline points="111.1,148.9 111.1,71.6" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none" stroke-dasharray="4 4"/>
<polyline points="111.1,71.6 111.1,43.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none" marker-end="url(#ah-gqm-p3-2-currentColor)"/>
<text x="124.1" y="51.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">z</tspan></text>
<polyline points="148.9,130.9 165.6,158.9" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 4"/>
<polyline points="111.1,148.9 165.6,158.9" stroke="#d95926" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-2-d95926)"/>
<polyline points="111.1,148.9 148.1,131.3" stroke="#3987e5" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-2-3987e5)"/>
<text x="160.9" y="122.9" fill="#3987e5" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-weight="700">n</tspan><tspan dy="-6.1" dx="-8.6" font-size="11.5">ˆ</tspan></text>
<circle cx="183.8" cy="162.2" r="4.6" fill="#199e70"/>
<circle cx="38.3" cy="135.7" r="4.6" fill="#199e70"/>
<line x1="246" y1="30" x2="246" y2="326" stroke="currentColor" stroke-width="1" opacity="0.22"/>
<polygon points="444.6,148.6 444.5,144.2 444.1,139.8 443.6,135.5 442.8,131.1 441.7,126.9 440.5,122.6 439.0,118.5 437.3,114.4 435.4,110.5 433.3,106.6 431.0,102.9 428.6,99.2 425.9,95.7 423.0,92.4 420.0,89.2 416.8,86.2 413.5,83.3 410.0,80.6 406.3,78.2 402.6,75.9 398.7,73.8 394.8,71.9 390.7,70.2 386.6,68.7 382.3,67.5 378.1,66.4 373.7,65.6 369.4,65.1 365.0,64.7 360.6,64.6 356.2,64.7 351.8,65.1 347.5,65.6 343.1,66.4 338.9,67.5 334.6,68.7 330.5,70.2 326.4,71.9 322.5,73.8 318.6,75.9 314.9,78.2 311.2,80.6 307.7,83.3 304.4,86.2 301.2,89.2 298.2,92.4 295.3,95.7 292.6,99.2 290.2,102.9 287.9,106.6 285.8,110.5 283.9,114.4 282.2,118.5 280.7,122.6 279.5,126.9 278.4,131.1 277.6,135.5 277.1,139.8 276.7,144.2 276.6,148.6 276.7,153.0 277.1,157.4 277.6,161.7 278.4,166.1 279.5,170.3 280.7,174.6 282.2,178.7 283.9,182.8 285.8,186.7 287.9,190.6 290.2,194.3 292.6,198.0 295.3,201.5 298.2,204.8 301.2,208.0 304.4,211.0 307.7,213.9 311.2,216.6 314.9,219.0 318.6,221.3 322.5,223.4 326.4,225.3 330.5,227.0 334.6,228.5 338.9,229.7 343.1,230.8 347.5,231.6 351.8,232.1 356.2,232.5 360.6,232.6 365.0,232.5 369.4,232.1 373.7,231.6 378.1,230.8 382.3,229.7 386.6,228.5 390.7,227.0 394.8,225.3 398.7,223.4 402.6,221.3 406.3,219.0 410.0,216.6 413.5,213.9 416.8,211.0 420.0,208.0 423.0,204.8 425.9,201.5 428.6,198.0 431.0,194.3 433.3,190.6 435.4,186.7 437.3,182.8 439.0,178.7 440.5,174.6 441.7,170.3 442.8,166.1 443.6,161.7 444.1,157.4 444.5,153.0 444.6,148.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.45" fill="none"/>
<polyline points="276.6,148.6 444.6,148.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none"/>
<polyline points="423.6,93.0 423.6,148.6" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 4"/>
<polyline points="360.6,148.6 423.6,148.6" stroke="#d95926" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-2-d95926)"/>
<polyline points="360.6,148.6 422.3,94.2" stroke="#3987e5" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-2-3987e5)"/>
<polyline points="389.2,148.6 389.1,147.6 389.1,146.5 389.0,145.5 388.9,144.5 388.7,143.5 388.5,142.5 388.3,141.5 388.0,140.5 387.7,139.5 387.3,138.5 386.9,137.5 386.5,136.6 386.1,135.7 385.6,134.8 385.1,133.9 384.5,133.0 383.9,132.1 383.3,131.3 382.7,130.5 382.0,129.7" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="399.2" y="136.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">θ</tspan></text>
<text x="435.6" y="87.0" fill="#3987e5" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-weight="700">n</tspan><tspan dy="-6.1" dx="-8.6" font-size="11.5">ˆ</tspan></text>
<text x="392.1" y="168.6" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">n</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan></text>
<circle cx="444.6" cy="148.6" r="4.6" fill="#199e70"/>
<circle cx="276.6" cy="148.6" r="4.6" fill="#199e70"/>
<line x1="276.6" y1="284" x2="444.6" y2="284" stroke="currentColor" stroke-width="1.4"/>
<line x1="276.6" y1="279" x2="276.6" y2="289" stroke="currentColor" stroke-width="1.4"/>
<text x="276.6" y="307.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">0</text>
<line x1="360.6" y1="279" x2="360.6" y2="289" stroke="currentColor" stroke-width="1.4"/>
<text x="360.6" y="307.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">½</text>
<line x1="444.6" y1="279" x2="444.6" y2="289" stroke="currentColor" stroke-width="1.4"/>
<text x="444.6" y="307.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">1</text>
<line x1="423.6" y1="154.6" x2="423.6" y2="284" stroke="#d95926" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.6"/>
<circle cx="423.6" cy="284" r="5" fill="#d95926"/>
<text x="360.6" y="330.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">P</tspan><tspan> = (1 + </tspan><tspan font-style="italic">n</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan><tspan dy="-4.5">) / 2</tspan></text>
<text x="112.0" y="290.0" fill="#199e70" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>● </tspan><tspan font-style="italic">±y</tspan><tspan>:  (1, ±</tspan><tspan font-style="italic">i</tspan><tspan>) / √2</tspan></text>
<text x="112.0" y="330.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90">Bloch sphere</text>
<text x="360.6" y="30.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.90"><tspan>plane of </tspan><tspan font-style="italic">y</tspan><tspan> and </tspan><tspan font-weight="700">n</tspan><tspan dy="-6.1" dx="-8.6" font-size="11.5">ˆ</tspan></text>
</svg>
<figcaption><b>그림 1.</b> Problem 3.2의 확률을 Bloch sphere에서 읽는 방법. 왼쪽의 초록 점은 <i>σ<sub>y</sub></i>의 두 eigenvector가 놓인 +<i>y</i>와 −<i>y</i>이다. 오른쪽은 <i>y</i>축과 <b>n̂</b>을 포함하는 평면이다. <b>n̂</b>을 <i>y</i>축에 내린 자리가 −1에서 1까지 움직일 때 확률은 0에서 1까지 고르게 커진다. 그림의 <b>n̂</b>에서는 <i>n<sub>y</sub></i> = 0.75이고 <i>P</i> = 0.875이다. (직접 그림)</figcaption>
</figure></div>

$\hat{\mathbf n}$과 $+y$축이 이루는 각을 $\theta$라고 하면 $n_y=\cos\theta$이므로 $P=\cos^2(\theta/2)$이다. <span class="nb">3-2편</span>에서 $z$축에 대해 구한 $\cos^2(\beta/2)$와 같은 결과이다.

</details>

---

### Problem 3.6

> **출처** — Sakurai Problem 3.6 (p.241) / 연습문제_chapter3.pdf p.1
{: .note-src}

> Consider a *spin* 1 particle. Evaluate the matrix elements of
>
> $$S_z(S_z+\hbar)(S_z-\hbar)\qquad\text{and}\qquad S_x(S_x+\hbar)(S_x-\hbar).$$
{: .note-stmt}

*Spin*이 1인 입자를 생각하자. 다음 두 operator(연산자)의 matrix element(행렬 요소)를 구하라.

$$S_z(S_z+\hbar)(S_z-\hbar),\qquad S_x(S_x+\hbar)(S_x-\hbar)$$

**먼저 읽을 편.** [<span class="nb">3-4편</span>](/g/lphr6svo0euh/qm-09/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

Spin도 angular momentum(각운동량)이므로 $j=1$에 대한 결과를 $\mathbf S$에 그대로 쓸 수 있다. (3.186b)에 따르면 $S_z$의 eigenvalue는 $\hbar,\,0,\,-\hbar$이다.

**1단계. $S_z$의 경우**

$\lvert1,m\rangle$에 첫째 operator를 작용하면 $S_z$가 모두 $m\hbar$로 바뀐다.

$$S_z(S_z+\hbar)(S_z-\hbar)|1,m\rangle=m(m+1)(m-1)\,\hbar^3\,|1,m\rangle$$

$m$은 $1,\,0,\,-1$ 가운데 하나이므로 세 인수 가운데 하나는 항상 0이다(그림 2).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 236" width="100%" role="img" aria-label="그림 2. 세 인수가 |1, m⟩에 작용할 때 곱해지는 수. 어느 m에서나 세 수 가운데 하나가 0이므로 곱은 0이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<text x="150.0" y="32.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">z</tspan></text>
<text x="258.0" y="32.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">z</tspan><tspan dy="-4.5"> + ħ</tspan></text>
<text x="376.0" y="32.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">z</tspan><tspan dy="-4.5"> − ħ</tspan></text>
<line x1="20" y1="44" x2="460" y2="44" stroke="currentColor" opacity="0.45"/>
<text x="58.0" y="79.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">m</tspan><tspan> = 1</tspan></text>
<rect x="114" y="55" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="150.0" y="79.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">ħ</text>
<rect x="222" y="55" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="258.0" y="79.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">2ħ</text>
<rect x="340" y="55" width="72" height="38" rx="7" fill="#d95926" fill-opacity="0.28" stroke="#d95926" stroke-width="1.3" stroke-opacity="1"/>
<text x="376.0" y="79.5" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0</text>
<text x="204.0" y="79.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="317.0" y="79.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="448.0" y="79.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">= 0</text>
<text x="58.0" y="133.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">m</tspan><tspan> = 0</tspan></text>
<rect x="114" y="109" width="72" height="38" rx="7" fill="#d95926" fill-opacity="0.28" stroke="#d95926" stroke-width="1.3" stroke-opacity="1"/>
<text x="150.0" y="133.5" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0</text>
<rect x="222" y="109" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="258.0" y="133.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">ħ</text>
<rect x="340" y="109" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="376.0" y="133.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">−ħ</text>
<text x="204.0" y="133.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="317.0" y="133.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="448.0" y="133.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">= 0</text>
<text x="58.0" y="187.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">m</tspan><tspan> = −1</tspan></text>
<rect x="114" y="163" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="150.0" y="187.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">−ħ</text>
<rect x="222" y="163" width="72" height="38" rx="7" fill="#d95926" fill-opacity="0.28" stroke="#d95926" stroke-width="1.3" stroke-opacity="1"/>
<text x="258.0" y="187.5" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0</text>
<rect x="340" y="163" width="72" height="38" rx="7" fill="none" fill-opacity="0" stroke="currentColor" stroke-width="1.3" stroke-opacity="0.4"/>
<text x="376.0" y="187.5" fill="currentColor" font-size="16" font-weight="500" text-anchor="middle" opacity="1.00">−2ħ</text>
<text x="204.0" y="187.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="317.0" y="187.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="0.80">×</text>
<text x="448.0" y="187.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">= 0</text>
</svg>
<figcaption><b>그림 2.</b> 세 인수가 |1, <i>m</i>⟩에 작용할 때 곱해지는 수. 어느 <i>m</i>에서나 세 수 가운데 하나가 0이므로 곱은 0이다. (직접 그림)</figcaption>
</figure></div>

세 $\lvert1,m\rangle$이 basis(기저)를 이루므로 이 operator는 어떤 state에 작용해도 0을 준다. 즉 모든 matrix element가 0이다.

**2단계. $S_x$의 경우**

$S_x$에 대해서도 같은 계산을 하려면 $S_x$의 eigenvalue를 알아야 한다. $y$축 둘레로 90° 돌리면 $+z$ 방향이 $+x$ 방향으로 간다. 이 rotation의 operator를 $U=e^{-iS_y\pi/2\hbar}$라고 하면 $US_zU^\dagger=S_x$가 될 것으로 예상할 수 있다.

직접 확인해보자. [<span class="nb">2-4편</span>](/g/lphr6svo0euh/qm-02/)의 Baker–Hausdorff lemma (2.168)에 $G=S_y$, $A=S_z$를 넣고 실수 변수를 $-\beta/\hbar$로 놓는다. $[S_y,\,S_z]=i\hbar S_x$이고 $[S_y,\,S_x]=-i\hbar S_z$이므로 commutator(교환자)를 구할 때마다 $S_x$와 $S_z$가 번갈아 나온다. 1차 항은 $-\frac{i\beta}\hbar\cdot i\hbar S_x=\beta S_x$이고, 여기에 같은 계산을 한 번 더 하면 $S_x$가 $-\beta S_z$로 바뀐다.

$$\begin{aligned}e^{-iS_y\beta/\hbar}\,S_z\,e^{iS_y\beta/\hbar}&=S_z+\beta S_x-\frac{\beta^2}{2!}S_z-\frac{\beta^3}{3!}S_x+\cdots\\&=S_z\cos\beta+S_x\sin\beta\end{aligned}$$

$\beta=\pi/2$이면 예상대로 $S_x$가 된다. 이제 세 인수를 모두 $U(\cdots)U^\dagger$로 쓰면 $U^\dagger U=1$이므로 사이의 $U$가 지워진다.

$$S_x(S_x+\hbar)(S_x-\hbar)=U\,S_z(S_z+\hbar)(S_z-\hbar)\,U^\dagger=0$$

따라서 두 operator의 matrix element는 모두 0이다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}\langle1,m'|S_z(S_z+\hbar)(S_z-\hbar)|1,m\rangle&=0\\\langle1,m'|S_x(S_x+\hbar)(S_x-\hbar)|1,m\rangle&=0\end{aligned}}$$

**확인**

Matrix로 직접 계산해보자. [Problem 3.20](#problem-320)에서 구할 $S_x$의 matrix를 $X=S_x/\hbar$로 쓰면 다음과 같다.

$$X=\frac1{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\qquad X^2=\frac12\begin{pmatrix}1&0&1\\0&2&0\\1&0&1\end{pmatrix},\qquad X^3=X$$

$X(X+1)(X-1)=X^3-X=0$이므로 같은 결과이다. $S_y$에 대해 같은 식을 쓰면 <span class="nb">3-4편</span>의 (3.207)이 된다. 다만 이 식이 모든 spin에서 성립하는 것은 아니다. 예를 들어 spin이 1/2이면 $S_z$의 eigenvalue가 $\pm\hbar/2$이므로 세 인수가 모두 0이 아니다.

</details>

---

### Problem 3.10

> **출처** — Sakurai Problem 3.10 (p.241) / 연습문제_chapter3.pdf p.1
{: .note-src}

> Consider a sequence of Euler rotations represented by
>
> $$\begin{aligned}\mathscr D^{(1/2)}(\alpha,\beta,\gamma)&=\exp\left(\frac{-i\sigma_3\alpha}2\right)\exp\left(\frac{-i\sigma_2\beta}2\right)\exp\left(\frac{-i\sigma_3\gamma}2\right)\\&=\begin{pmatrix}e^{-i(\alpha+\gamma)/2}\cos\dfrac\beta2&-e^{-i(\alpha-\gamma)/2}\sin\dfrac\beta2\\e^{i(\alpha-\gamma)/2}\sin\dfrac\beta2&e^{i(\alpha+\gamma)/2}\cos\dfrac\beta2\end{pmatrix}.\end{aligned}$$
>
> Because of the group properties of rotations, we expect that this sequence of operations is equivalent to a *single* rotation about some axis by an angle $\theta$. Find $\theta$.
{: .note-stmt}

다음과 같이 나타낸 일련의 Euler rotation(오일러 회전)을 생각하자.

$$\begin{aligned}\mathscr D^{(1/2)}(\alpha,\beta,\gamma)&=\exp\left(\frac{-i\sigma_3\alpha}2\right)\exp\left(\frac{-i\sigma_2\beta}2\right)\exp\left(\frac{-i\sigma_3\gamma}2\right)\\&=\begin{pmatrix}e^{-i(\alpha+\gamma)/2}\cos\dfrac\beta2&-e^{-i(\alpha-\gamma)/2}\sin\dfrac\beta2\\e^{i(\alpha-\gamma)/2}\sin\dfrac\beta2&e^{i(\alpha+\gamma)/2}\cos\dfrac\beta2\end{pmatrix}\end{aligned}$$

Rotation은 group(군)의 성질을 가지므로, 이 일련의 조작은 어떤 축 둘레로 각 $\theta$만큼 돌린 *하나의* rotation과 같을 것으로 예상할 수 있다. $\theta$를 구하라.

**먼저 읽을 편.** [<span class="nb">3-2편</span>](/g/lphr6svo0euh/qm-07/), [<span class="nb">3-3편</span>](/g/lphr6svo0euh/qm-08/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

오른쪽에 있는 matrix가 먼저 작용한다. 즉 주어진 rotation은 $z$축 둘레로 $\gamma$, $y$축 둘레로 $\beta$, $z$축 둘레로 $\alpha$만큼 차례로 돌린 것이다. 세 축은 모두 공간에 고정되어 있다.

(3.81)에 따라 SU(2)의 matrix를 곱하면 다시 SU(2)의 matrix가 되고, <span class="nb">3-3편</span>에서 본 것처럼 SU(2)의 matrix는 모두 (3.62)의 꼴로 쓸 수 있다. 그러므로 답이 되는 축과 각이 반드시 있다. 축을 몰라도 각을 구할 수 있도록 trace(대각합)를 비교하자.

**1단계. 한 번에 돌린 matrix의 trace**

Pauli matrix(파울리 행렬)의 trace는 0이고 2×2 단위행렬의 trace는 2이다. 따라서 (3.62)에서 $\sin$의 항이 사라지고 축이 남지 않는다.

$$\mathrm{Tr}\left[\mathbf 1\cos\left(\frac\theta2\right)-i\boldsymbol\sigma\cdot\hat{\mathbf n}\sin\left(\frac\theta2\right)\right]=2\cos\left(\frac\theta2\right)$$

**2단계. 주어진 matrix의 trace**

대각 성분을 더한다.

$$\left(e^{-i(\alpha+\gamma)/2}+e^{i(\alpha+\gamma)/2}\right)\cos\frac\beta2=2\cos\left(\frac{\alpha+\gamma}2\right)\cos\frac\beta2$$

**3단계. 각**

두 matrix가 같으므로 trace도 같다.

$$\bbox[6px, border: 2px solid currentColor]{\cos\left(\frac\theta2\right)=\cos\left(\frac{\alpha+\gamma}2\right)\cos\left(\frac\beta2\right),\qquad\theta=2\arccos\left[\cos\left(\frac{\alpha+\gamma}2\right)\cos\left(\frac\beta2\right)\right]}$$

**4단계. 각의 범위와 축**

$\arccos$의 주값은 $0$에서 $\pi$까지이므로 이 식의 $\theta$는 $0\le\theta\le2\pi$이다. 이때 $\sin(\theta/2)\ge0$이고, <span class="nb">3-3편</span>에서 $a$와 $b$로 축을 구한 방법을 그대로 쓸 수 있다. 주어진 matrix에서 $a=e^{-i(\alpha+\gamma)/2}\cos(\beta/2)$, $b=-e^{-i(\alpha-\gamma)/2}\sin(\beta/2)$이므로 축은 다음과 같다.

$$\hat{\mathbf n}\sin\left(\frac\theta2\right)=\left(-\sin\frac{\alpha-\gamma}2\sin\frac\beta2,\ \cos\frac{\alpha-\gamma}2\sin\frac\beta2,\ \sin\frac{\alpha+\gamma}2\cos\frac\beta2\right)$$

그런데 3차원의 회전각은 $0$에서 $\pi$까지로 정하는 경우가 많다. $\pi$보다 큰 각으로 돌린 것은 반대 축으로 $2\pi-\theta$만큼 돌린 것과 같기 때문이다. $\theta\gt\pi$인 것은 $\cos(\theta/2)\lt0$일 때이고, $2\pi-\theta$를 쓰면 $\cos\left(\pi-\frac\theta2\right)=-\cos\frac\theta2$로 부호가 바뀐다. 그러므로 $0$에서 $\pi$까지로 정한 회전각을 $\Theta$라고 하면 두 경우를 한 식으로 쓸 수 있다.

$$\Theta=2\arccos\left|\cos\left(\frac{\alpha+\gamma}2\right)\cos\left(\frac\beta2\right)\right|\qquad(0\le\Theta\le\pi)$$

절댓값 안이 음수이면 축도 $-\hat{\mathbf n}$으로 뒤집는다. $\Theta=0$이면 돌리지 않은 것이므로 축은 정해지지 않는다. 이것이 <span class="nb">3-3편</span>에서 본 $U$와 $-U$의 관계이다. 2×2 matrix로서 주어진 식과 정확히 같은 것은 $(\hat{\mathbf n},\,\theta)$이고, $(-\hat{\mathbf n},\,2\pi-\theta)$의 2×2 matrix는 부호가 반대이다. 하지만 두 matrix가 같은 $R$에 대응하므로 3차원에서 물체를 돌린 결과는 같다.

그림 3은 $\alpha=\gamma=45°$, $\beta=90°$인 경우이다. $\cos(\theta/2)=\cos45°\cos45°=1/2$이므로 $\theta=120°$이고, $\hat{\mathbf n}\approx(0,\,0.82,\,0.58)$이다.

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 340" width="100%" role="img" aria-label="그림 3. α = γ = 45°, β = 90°인 rotation이 구면 위의 점 A를 옮기는 길. 왼쪽은 z축, y축, z축 둘레로 차례로 돌린 것이고, 오른쪽은 n̂ 둘레로 120°만큼 한 번에 돌린 것이다. 지나는 길은 다르지만 도착하는 점 B는 같다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p3-10-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p3-10-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p3-10-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker><marker id="ah-gqm-p3-10-199e70" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#199e70"/></marker></defs>
<line x1="240" y1="20" x2="240" y2="316" stroke="currentColor" stroke-width="1" opacity="0.22"/>
<polygon points="204.3,153.2 204.2,148.6 203.8,144.0 203.2,139.4 202.4,134.9 201.3,130.4 200.0,126.0 198.5,121.6 196.7,117.4 194.7,113.2 192.5,109.2 190.1,105.2 187.5,101.5 184.7,97.8 181.7,94.3 178.6,91.0 175.2,87.8 171.7,84.8 168.1,82.0 164.3,79.4 160.3,77.0 156.3,74.8 152.1,72.8 147.9,71.0 143.5,69.5 139.1,68.2 134.7,67.1 130.1,66.3 125.6,65.7 121.0,65.3 116.4,65.2 111.8,65.3 107.2,65.7 102.6,66.3 98.1,67.1 93.6,68.2 89.2,69.5 84.8,71.0 80.6,72.8 76.4,74.8 72.4,77.0 68.4,79.4 64.7,82.0 61.0,84.8 57.5,87.8 54.2,91.0 51.0,94.3 48.0,97.8 45.2,101.5 42.6,105.2 40.2,109.2 38.0,113.2 36.0,117.4 34.2,121.6 32.7,126.0 31.4,130.4 30.3,134.9 29.5,139.4 28.9,144.0 28.5,148.6 28.4,153.2 28.5,157.8 28.9,162.4 29.5,166.9 30.3,171.4 31.4,175.9 32.7,180.3 34.2,184.7 36.0,188.9 38.0,193.1 40.2,197.1 42.6,201.1 45.2,204.9 48.0,208.5 51.0,212.0 54.2,215.4 57.5,218.5 61.0,221.5 64.7,224.3 68.4,226.9 72.4,229.3 76.4,231.5 80.6,233.5 84.8,235.3 89.2,236.8 93.6,238.1 98.1,239.2 102.6,240.0 107.2,240.6 111.8,241.0 116.4,241.1 121.0,241.0 125.6,240.6 130.1,240.0 134.7,239.2 139.1,238.1 143.5,236.8 147.9,235.3 152.1,233.5 156.3,231.5 160.3,229.3 164.3,226.9 168.1,224.3 171.7,221.5 175.2,218.5 178.6,215.4 181.7,212.0 184.7,208.5 187.5,204.9 190.1,201.1 192.5,197.1 194.7,193.1 196.7,188.9 198.5,184.7 200.0,180.3 201.3,175.9 202.4,171.4 203.2,166.9 203.8,162.4 204.2,157.8 204.3,153.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.06"/>
<polygon points="204.3,153.2 204.2,148.6 203.8,144.0 203.2,139.4 202.4,134.9 201.3,130.4 200.0,126.0 198.5,121.6 196.7,117.4 194.7,113.2 192.5,109.2 190.1,105.2 187.5,101.5 184.7,97.8 181.7,94.3 178.6,91.0 175.2,87.8 171.7,84.8 168.1,82.0 164.3,79.4 160.3,77.0 156.3,74.8 152.1,72.8 147.9,71.0 143.5,69.5 139.1,68.2 134.7,67.1 130.1,66.3 125.6,65.7 121.0,65.3 116.4,65.2 111.8,65.3 107.2,65.7 102.6,66.3 98.1,67.1 93.6,68.2 89.2,69.5 84.8,71.0 80.6,72.8 76.4,74.8 72.4,77.0 68.4,79.4 64.7,82.0 61.0,84.8 57.5,87.8 54.2,91.0 51.0,94.3 48.0,97.8 45.2,101.5 42.6,105.2 40.2,109.2 38.0,113.2 36.0,117.4 34.2,121.6 32.7,126.0 31.4,130.4 30.3,134.9 29.5,139.4 28.9,144.0 28.5,148.6 28.4,153.2 28.5,157.8 28.9,162.4 29.5,166.9 30.3,171.4 31.4,175.9 32.7,180.3 34.2,184.7 36.0,188.9 38.0,193.1 40.2,197.1 42.6,201.1 45.2,204.9 48.0,208.5 51.0,212.0 54.2,215.4 57.5,218.5 61.0,221.5 64.7,224.3 68.4,226.9 72.4,229.3 76.4,231.5 80.6,233.5 84.8,235.3 89.2,236.8 93.6,238.1 98.1,239.2 102.6,240.0 107.2,240.6 111.8,241.0 116.4,241.1 121.0,241.0 125.6,240.6 130.1,240.0 134.7,239.2 139.1,238.1 143.5,236.8 147.9,235.3 152.1,233.5 156.3,231.5 160.3,229.3 164.3,226.9 168.1,224.3 171.7,221.5 175.2,218.5 178.6,215.4 181.7,212.0 184.7,208.5 187.5,204.9 190.1,201.1 192.5,197.1 194.7,193.1 196.7,188.9 198.5,184.7 200.0,180.3 201.3,175.9 202.4,171.4 203.2,166.9 203.8,162.4 204.2,157.8 204.3,153.2" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="28.4,153.2 28.4,153.9 28.5,154.7 28.7,155.5 28.9,156.3 29.1,157.1 29.5,157.9 29.9,158.6 30.3,159.4 30.8,160.2 31.4,160.9 32.0,161.7 32.7,162.5 33.4,163.2 34.2,163.9 35.1,164.7 36.0,165.4 37.0,166.1 38.0,166.8 39.1,167.5 40.2,168.2 41.4,168.9 42.6,169.5 43.9,170.2 45.2,170.8 46.6,171.5 48.0,172.1 49.5,172.7 51.0,173.3 52.5,173.9 54.2,174.4 55.8,175.0 57.5,175.5 59.2,176.0 61.0,176.5 62.8,177.0 64.7,177.5 66.5,178.0 68.4,178.4 70.4,178.8 72.4,179.2 74.4,179.6 76.4,180.0 78.5,180.3 80.6,180.6 82.7,181.0 84.8,181.2 87.0,181.5 89.2,181.8 91.4,182.0 93.6,182.2 95.8,182.4 98.1,182.6 100.3,182.7 102.6,182.9 104.9,183.0 107.2,183.1 109.5,183.2 111.8,183.2 114.1,183.2 116.4,183.2 118.7,183.2 121.0,183.2 123.3,183.2 125.6,183.1 127.8,183.0 130.1,182.9 132.4,182.7 134.7,182.6 136.9,182.4 139.1,182.2 141.3,182.0 143.5,181.8 145.7,181.5 147.9,181.2 150.0,181.0 152.1,180.6 154.2,180.3 156.3,180.0 158.3,179.6 160.3,179.2 162.3,178.8 164.3,178.4 166.2,178.0 168.1,177.5 169.9,177.0 171.7,176.5 173.5,176.0 175.2,175.5 176.9,175.0 178.6,174.4 180.2,173.9 181.7,173.3 183.3,172.7 184.7,172.1 186.2,171.5 187.5,170.8 188.9,170.2 190.1,169.5 191.4,168.9 192.5,168.2 193.7,167.5 194.7,166.8 195.8,166.1 196.7,165.4 197.6,164.7 198.5,163.9 199.3,163.2 200.0,162.5 200.7,161.7 201.3,160.9 201.9,160.2 202.4,159.4 202.9,158.6 203.2,157.9 203.6,157.1 203.8,156.3 204.1,155.5 204.2,154.7 204.3,153.9 204.3,153.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none"/>
<polyline points="116.4,153.2 45.2,170.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="45.2,170.8 15.3,178.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="7.3" y="190.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<polyline points="116.4,153.2 168.1,177.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="168.1,177.5 193.9,189.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="201.9" y="201.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polyline points="116.4,153.2 116.4,70.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="116.4,70.5 116.4,39.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="129.4" y="47.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">z</tspan></text>
<polyline points="85.4,135.6 86.3,135.8 87.2,135.9 88.1,136.0 89.1,136.2 90.0,136.3 90.9,136.4 91.9,136.5 92.8,136.6 93.8,136.7 94.7,136.8 95.7,136.9 96.6,137.0 97.6,137.1 98.6,137.2 99.5,137.2 100.5,137.3 101.5,137.4 102.5,137.4 103.5,137.5 104.4,137.6 105.4,137.6 106.4,137.7 107.4,137.7 108.4,137.7 109.4,137.8 110.4,137.8 111.4,137.8 112.4,137.8 113.4,137.9 114.4,137.9 115.4,137.9 116.4,137.9 117.4,137.9 118.4,137.9 119.4,137.9 120.3,137.8 121.3,137.8 122.3,137.8 123.3,137.8 124.3,137.7 125.3,137.7 126.3,137.7 127.3,137.6 128.3,137.6 129.3,137.5 130.2,137.4 131.2,137.4 132.2,137.3 133.2,137.2 134.1,137.2 135.1,137.1 136.1,137.0 137.0,136.9 138.0,136.8 139.0,136.7 139.9,136.6 140.8,136.5 141.8,136.4 142.7,136.3 143.7,136.2" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-10-3987e5)"/>
<polyline points="143.7,136.2 142.7,136.9 141.8,137.6 140.9,138.4 140.0,139.2 139.2,140.0 138.3,140.9 137.4,141.8 136.6,142.7 135.8,143.6 135.0,144.5 134.2,145.5 133.4,146.4 132.7,147.4 132.0,148.4 131.3,149.5 130.6,150.5 129.9,151.6 129.2,152.7 128.6,153.7 128.0,154.8 127.4,156.0 126.9,157.1 126.3,158.2 125.8,159.4 125.3,160.5 124.8,161.7 124.4,162.9 123.9,164.1 123.5,165.3 123.2,166.5 122.8,167.7 122.5,168.9 122.2,170.1 121.9,171.3 121.7,172.5 121.5,173.7 121.3,174.9 121.1,176.1 120.9,177.3 120.8,178.5 120.7,179.7 120.7,180.9 120.6,182.1 120.6,183.3 120.6,184.5 120.7,185.7 120.7,186.8 120.8,188.0 121.0,189.2 121.1,190.3 121.3,191.4 121.5,192.5 121.7,193.6 122.0,194.7 122.3,195.8 122.6,196.8 122.9,197.9 123.2,198.9 123.6,199.9 124.0,200.9" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-10-d95926)"/>
<polyline points="124.0,200.9 125.1,200.9 126.3,200.8 127.4,200.8 128.5,200.7 129.6,200.7 130.7,200.6 131.8,200.5 132.9,200.5 134.0,200.4 135.1,200.3 136.2,200.2 137.3,200.1 138.4,200.0 139.5,199.9 140.5,199.8 141.6,199.7 142.7,199.6 143.8,199.5 144.8,199.3 145.9,199.2 146.9,199.1 148.0,198.9 149.0,198.8 150.0,198.7 151.1,198.5 152.1,198.3 153.1,198.2 154.1,198.0 155.1,197.8 156.1,197.7 157.1,197.5 158.1,197.3 159.1,197.1 160.0,196.9 161.0,196.7 162.0,196.5 162.9,196.3 163.8,196.1 164.8,195.9 165.7,195.7 166.6,195.4 167.5,195.2 168.4,195.0 169.3,194.8 170.2,194.5 171.0,194.3 171.9,194.0 172.8,193.8 173.6,193.5 174.4,193.3 175.2,193.0 176.1,192.7 176.9,192.5 177.6,192.2 178.4,191.9" stroke="#199e70" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-10-199e70)"/>
<circle cx="85.4" cy="135.6" r="5.0" fill="currentColor"/>
<text x="71.4" y="140.6" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">A</text>
<circle cx="182.2" cy="190.5" r="5.0" fill="currentColor"/>
<text x="180.2" y="213.5" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">B</text>
<polygon points="446.3,153.2 446.2,148.6 445.8,144.0 445.2,139.4 444.4,134.9 443.3,130.4 442.0,126.0 440.5,121.6 438.7,117.4 436.7,113.2 434.5,109.2 432.1,105.2 429.5,101.5 426.7,97.8 423.7,94.3 420.6,91.0 417.2,87.8 413.7,84.8 410.1,82.0 406.3,79.4 402.3,77.0 398.3,74.8 394.1,72.8 389.9,71.0 385.5,69.5 381.1,68.2 376.7,67.1 372.1,66.3 367.6,65.7 363.0,65.3 358.4,65.2 353.8,65.3 349.2,65.7 344.6,66.3 340.1,67.1 335.6,68.2 331.2,69.5 326.8,71.0 322.6,72.8 318.4,74.8 314.4,77.0 310.4,79.4 306.7,82.0 303.0,84.8 299.5,87.8 296.2,91.0 293.0,94.3 290.0,97.8 287.2,101.5 284.6,105.2 282.2,109.2 280.0,113.2 278.0,117.4 276.2,121.6 274.7,126.0 273.4,130.4 272.3,134.9 271.5,139.4 270.9,144.0 270.5,148.6 270.4,153.2 270.5,157.8 270.9,162.4 271.5,166.9 272.3,171.4 273.4,175.9 274.7,180.3 276.2,184.7 278.0,188.9 280.0,193.1 282.2,197.1 284.6,201.1 287.2,204.9 290.0,208.5 293.0,212.0 296.2,215.4 299.5,218.5 303.0,221.5 306.7,224.3 310.4,226.9 314.4,229.3 318.4,231.5 322.6,233.5 326.8,235.3 331.2,236.8 335.6,238.1 340.1,239.2 344.6,240.0 349.2,240.6 353.8,241.0 358.4,241.1 363.0,241.0 367.6,240.6 372.1,240.0 376.7,239.2 381.1,238.1 385.5,236.8 389.9,235.3 394.1,233.5 398.3,231.5 402.3,229.3 406.3,226.9 410.1,224.3 413.7,221.5 417.2,218.5 420.6,215.4 423.7,212.0 426.7,208.5 429.5,204.9 432.1,201.1 434.5,197.1 436.7,193.1 438.7,188.9 440.5,184.7 442.0,180.3 443.3,175.9 444.4,171.4 445.2,166.9 445.8,162.4 446.2,157.8 446.3,153.2" stroke="none" stroke-width="0.0" stroke-linejoin="round" stroke-linecap="round" fill="currentColor" fill-opacity="0.06"/>
<polygon points="446.3,153.2 446.2,148.6 445.8,144.0 445.2,139.4 444.4,134.9 443.3,130.4 442.0,126.0 440.5,121.6 438.7,117.4 436.7,113.2 434.5,109.2 432.1,105.2 429.5,101.5 426.7,97.8 423.7,94.3 420.6,91.0 417.2,87.8 413.7,84.8 410.1,82.0 406.3,79.4 402.3,77.0 398.3,74.8 394.1,72.8 389.9,71.0 385.5,69.5 381.1,68.2 376.7,67.1 372.1,66.3 367.6,65.7 363.0,65.3 358.4,65.2 353.8,65.3 349.2,65.7 344.6,66.3 340.1,67.1 335.6,68.2 331.2,69.5 326.8,71.0 322.6,72.8 318.4,74.8 314.4,77.0 310.4,79.4 306.7,82.0 303.0,84.8 299.5,87.8 296.2,91.0 293.0,94.3 290.0,97.8 287.2,101.5 284.6,105.2 282.2,109.2 280.0,113.2 278.0,117.4 276.2,121.6 274.7,126.0 273.4,130.4 272.3,134.9 271.5,139.4 270.9,144.0 270.5,148.6 270.4,153.2 270.5,157.8 270.9,162.4 271.5,166.9 272.3,171.4 273.4,175.9 274.7,180.3 276.2,184.7 278.0,188.9 280.0,193.1 282.2,197.1 284.6,201.1 287.2,204.9 290.0,208.5 293.0,212.0 296.2,215.4 299.5,218.5 303.0,221.5 306.7,224.3 310.4,226.9 314.4,229.3 318.4,231.5 322.6,233.5 326.8,235.3 331.2,236.8 335.6,238.1 340.1,239.2 344.6,240.0 349.2,240.6 353.8,241.0 358.4,241.1 363.0,241.0 367.6,240.6 372.1,240.0 376.7,239.2 381.1,238.1 385.5,236.8 389.9,235.3 394.1,233.5 398.3,231.5 402.3,229.3 406.3,226.9 410.1,224.3 413.7,221.5 417.2,218.5 420.6,215.4 423.7,212.0 426.7,208.5 429.5,204.9 432.1,201.1 434.5,197.1 436.7,193.1 438.7,188.9 440.5,184.7 442.0,180.3 443.3,175.9 444.4,171.4 445.2,166.9 445.8,162.4 446.2,157.8 446.3,153.2" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.40" fill="none"/>
<polyline points="270.4,153.2 270.4,153.9 270.5,154.7 270.7,155.5 270.9,156.3 271.1,157.1 271.5,157.9 271.9,158.6 272.3,159.4 272.8,160.2 273.4,160.9 274.0,161.7 274.7,162.5 275.4,163.2 276.2,163.9 277.1,164.7 278.0,165.4 279.0,166.1 280.0,166.8 281.1,167.5 282.2,168.2 283.4,168.9 284.6,169.5 285.9,170.2 287.2,170.8 288.6,171.5 290.0,172.1 291.5,172.7 293.0,173.3 294.5,173.9 296.2,174.4 297.8,175.0 299.5,175.5 301.2,176.0 303.0,176.5 304.8,177.0 306.7,177.5 308.5,178.0 310.4,178.4 312.4,178.8 314.4,179.2 316.4,179.6 318.4,180.0 320.5,180.3 322.6,180.6 324.7,181.0 326.8,181.2 329.0,181.5 331.2,181.8 333.4,182.0 335.6,182.2 337.8,182.4 340.1,182.6 342.3,182.7 344.6,182.9 346.9,183.0 349.2,183.1 351.5,183.2 353.8,183.2 356.1,183.2 358.4,183.2 360.7,183.2 363.0,183.2 365.3,183.2 367.6,183.1 369.8,183.0 372.1,182.9 374.4,182.7 376.7,182.6 378.9,182.4 381.1,182.2 383.3,182.0 385.5,181.8 387.7,181.5 389.9,181.2 392.0,181.0 394.1,180.6 396.2,180.3 398.3,180.0 400.3,179.6 402.3,179.2 404.3,178.8 406.3,178.4 408.2,178.0 410.1,177.5 411.9,177.0 413.7,176.5 415.5,176.0 417.2,175.5 418.9,175.0 420.6,174.4 422.2,173.9 423.7,173.3 425.3,172.7 426.7,172.1 428.2,171.5 429.5,170.8 430.9,170.2 432.1,169.5 433.4,168.9 434.5,168.2 435.7,167.5 436.7,166.8 437.8,166.1 438.7,165.4 439.6,164.7 440.5,163.9 441.3,163.2 442.0,162.5 442.7,161.7 443.3,160.9 443.9,160.2 444.4,159.4 444.9,158.6 445.2,157.9 445.6,157.1 445.8,156.3 446.1,155.5 446.2,154.7 446.3,153.9 446.3,153.2" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none"/>
<polyline points="358.4,153.2 287.2,170.8" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="287.2,170.8 257.3,178.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="249.3" y="190.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<polyline points="358.4,153.2 410.1,177.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="410.1,177.5 435.9,189.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="443.9" y="201.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polyline points="358.4,153.2 358.4,70.5" stroke="currentColor" stroke-width="1.0" stroke-linejoin="round" stroke-linecap="round" opacity="0.30" fill="none" stroke-dasharray="4 4"/>
<polyline points="358.4,70.5 358.4,39.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="371.4" y="47.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">z</tspan></text>
<polyline points="327.4,135.6 327.7,137.3 328.0,139.0 328.4,140.6 328.9,142.3 329.3,144.0 329.8,145.6 330.4,147.3 331.0,148.9 331.6,150.6 332.2,152.2 332.9,153.8 333.7,155.4 334.4,157.0 335.2,158.5 336.1,160.1 336.9,161.6 337.8,163.1 338.8,164.6 339.7,166.1 340.7,167.6 341.7,169.0 342.8,170.4 343.9,171.8 345.0,173.2 346.2,174.5 347.3,175.8 348.5,177.1 349.7,178.3 351.0,179.6 352.3,180.8 353.6,181.9 354.9,183.0 356.2,184.1 357.6,185.2 358.9,186.2 360.3,187.2 361.7,188.2 363.2,189.1 364.6,190.0 366.1,190.8 367.5,191.7 369.0,192.4 370.5,193.2 372.0,193.8 373.5,194.5 375.0,195.1 376.6,195.7 378.1,196.2 379.6,196.7 381.2,197.1 382.7,197.5 384.3,197.9 385.8,198.2 387.4,198.5 388.9,198.7 390.5,198.9 392.0,199.1 393.5,199.2 395.1,199.2 396.6,199.2 398.1,199.2 399.6,199.1 401.1,199.0 402.6,198.8 404.1,198.6 405.6,198.4 407.0,198.1 408.4,197.8 409.9,197.4 411.3,197.0 412.6,196.5 414.0,196.0 415.4,195.4 416.7,194.9 418.0,194.2 419.3,193.6" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<polyline points="358.4,153.2 415.8,115.3" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="6 4" marker-end="url(#ah-gqm-p3-10-currentColor)"/>
<text x="427.8" y="117.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-weight="700">n</tspan><tspan dy="-6.1" dx="-8.6" font-size="11.5">ˆ</tspan></text>
<circle cx="327.4" cy="135.6" r="5.0" fill="currentColor"/>
<text x="313.4" y="140.6" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">A</text>
<circle cx="424.2" cy="190.5" r="5.0" fill="currentColor"/>
<text x="422.2" y="213.5" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">B</text>
<text x="14.0" y="290.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>1. </tspan><tspan font-style="italic">γ</tspan><tspan> = 45° about </tspan><tspan font-style="italic">z</tspan></text>
<text x="14.0" y="310.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>2. </tspan><tspan font-style="italic">β</tspan><tspan> = 90° about </tspan><tspan font-style="italic">y</tspan></text>
<text x="14.0" y="330.0" fill="#199e70" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>3. </tspan><tspan font-style="italic">α</tspan><tspan> = 45° about </tspan><tspan font-style="italic">z</tspan></text>
<text x="361.0" y="310.0" fill="currentColor" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan font-style="italic">θ</tspan><tspan> = 120° about </tspan><tspan font-weight="700">n</tspan><tspan dy="-6.1" dx="-8.6" font-size="11.5">ˆ</tspan></text>
</svg>
<figcaption><b>그림 3.</b> <i>α</i> = <i>γ</i> = 45°, <i>β</i> = 90°인 rotation이 구면 위의 점 A를 옮기는 길. 왼쪽은 <i>z</i>축, <i>y</i>축, <i>z</i>축 둘레로 차례로 돌린 것이고, 오른쪽은 <b>n̂</b> 둘레로 120°만큼 한 번에 돌린 것이다. 지나는 길은 다르지만 도착하는 점 B는 같다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $\beta=0$이면 $z$축으로만 돌리므로 각이 더해져야 한다. 답에서도 $0\le\alpha+\gamma\le2\pi$일 때 $\theta=\alpha+\gamma$이다. $\alpha=\gamma=0$이면 $0\le\beta\le\pi$에서 $\theta=\beta$이다.
- $\beta=0$, $\alpha+\gamma=2\pi$이면 $\theta=2\pi$이고 $\Theta=0$이다. 2×2 matrix는 $-1$이지만 $R$은 1이므로 물체는 제자리에 있다.
- $R$의 trace로 확인: $R_z(\alpha)R_y(\beta)R_z(\gamma)$를 곱하여 대각 성분을 더하면 다음과 같다.

  $$\mathrm{Tr}\,R=\cos\beta+(1+\cos\beta)\cos(\alpha+\gamma)=4\cos^2\left(\frac{\alpha+\gamma}2\right)\cos^2\left(\frac\beta2\right)-1$$

  <span class="nb">3-3편</span>의 $\mathrm{Tr}\,R=1+2\cos\Theta=4\cos^2(\Theta/2)-1$과 비교하면 $\cos^2(\Theta/2)$가 위의 답과 같다. 3×3 matrix에서는 제곱만 정해지므로 $\cos(\theta/2)$의 부호, 즉 $U$와 $-U$를 구별할 수 없다.

</details>

---

### Problem 3.19

> **출처** — Sakurai Problem 3.19 (p.242–243) / 연습문제_chapter3.pdf p.2, 배정된 부분은 (a)
{: .note-src}

> a. Using the fact that $J_x$, $J_y$, $J_z$, and $J_\pm\equiv J_x\pm iJ_y$ satisfy the usual angular-momentum commutation relations, prove that
>
> $$\mathbf J^2=J_z^2+J_+J_--\hbar J_z.$$
{: .note-stmt}

a. $J_x$, $J_y$, $J_z$와 $J_\pm\equiv J_x\pm iJ_y$가 angular momentum의 commutation relation(교환 관계)을 만족한다는 사실을 이용하여 다음 식을 증명하라.

$$\mathbf J^2=J_z^2+J_+J_--\hbar J_z$$

**먼저 읽을 편.** [<span class="nb">3-4편</span>](/g/lphr6svo0euh/qm-09/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$J_+J_-$를 전개한다. $J_x$와 $J_y$의 순서를 바꾸지 않도록 주의한다.

$$\begin{aligned}J_+J_-&=(J_x+iJ_y)(J_x-iJ_y)\\&=J_x^2-iJ_xJ_y+iJ_yJ_x+J_y^2=J_x^2+J_y^2-i[J_x,\,J_y]\end{aligned}$$

$[J_x,\,J_y]=i\hbar J_z$를 넣으면 마지막 항은 $-i\cdot i\hbar J_z=\hbar J_z$이다. 또한 $J_x^2+J_y^2=\mathbf J^2-J_z^2$이다.

$$J_+J_-=\mathbf J^2-J_z^2+\hbar J_z$$

이를 $\mathbf J^2$에 대해 정리하면 증명이 끝난다.

$$\bbox[6px, border: 2px solid currentColor]{\mathbf J^2=J_z^2+J_+J_--\hbar J_z}$$

<span class="nb">3-4편</span>의 (3.176)과 같은 식이다.

**확인**

$\lvert j,j\rangle$에 양쪽을 작용해보자. 왼쪽은 $j(j+1)\hbar^2$이다. 오른쪽에서는 먼저 $J_+J_-$를 작용한 값이 필요하다. $J_+\lvert j,j\rangle=0$이고 $[J_+,\,J_-]=2\hbar J_z$이므로 $J_+J_-\lvert j,j\rangle=2\hbar J_z\lvert j,j\rangle=2j\hbar^2\lvert j,j\rangle$이다. 따라서 $\hbar^2$의 계수가 $j^2+2j-j=j(j+1)$이 되어 양쪽이 같다. $j=\frac12$이면 두 값이 모두 $\frac34\hbar^2$이다.

</details>

배정된 것은 (a)뿐이지만 (b)도 짧게 풀어둔다.

> b. Using this result, or otherwise, derive the coefficient $c_-$ that appears in
>
> $$J_-|jm\rangle=c_-|j,m-1\rangle.$$
{: .note-stmt}

b. 이 결과를 이용하거나 다른 방법으로, 다음 식에 나오는 계수 $c_-$를 유도하라.

$$J_-|jm\rangle=c_-|j,m-1\rangle$$

<details class="qm-sol" markdown="1">
<summary>덧붙임: (b)의 풀이</summary>

$J_-^\dagger=J_+$이므로 $J_-\lvert j,m\rangle$의 norm(노름)을 제곱하면 $\langle j,m\rvert J_+J_-\lvert j,m\rangle$이다. 즉 한 칸 내려갔다가 되돌아오는 계산이다(그림 4).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 190" width="100%" role="img" aria-label="그림 4. J−로 한 칸 내려갔다가 J+로 되돌아오면 처음의 state에 |c−|2이 곱해진다. 이 값을 (a)의 식으로 구한다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p3-19-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p3-19-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="110.0,42.0 360.0,42.0" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="372.0" y="47.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">j</tspan><tspan>, </tspan><tspan font-style="italic">m</tspan><tspan>⟩</tspan></text>
<polyline points="110.0,150.0 360.0,150.0" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="372.0" y="155.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>|</tspan><tspan font-style="italic">j</tspan><tspan>, </tspan><tspan font-style="italic">m</tspan><tspan> − 1⟩</tspan></text>
<polyline points="170.0,49.0 170.0,142.0" stroke="#3987e5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-19-3987e5)"/>
<polyline points="300.0,143.0 300.0,50.0" stroke="#d95926" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-19-d95926)"/>
<text x="158.0" y="101.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="end" opacity="1.00"><tspan font-style="italic">J</tspan><tspan dy="4.5" font-size="11.5">−</tspan></text>
<text x="182.0" y="101.0" fill="#3987e5" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">c</tspan><tspan dy="4.5" font-size="11.5">−</tspan></text>
<text x="288.0" y="101.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">c</tspan><tspan dy="4.5" font-size="11.5">−</tspan><tspan dy="-4.5">*</tspan></text>
<text x="312.0" y="101.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan font-style="italic">J</tspan><tspan dy="4.5" font-size="11.5">+</tspan></text>
</svg>
<figcaption><b>그림 4.</b> <i>J</i><sub>−</sub>로 한 칸 내려갔다가 <i>J</i><sub>+</sub>로 되돌아오면 처음의 state에 |<i>c</i><sub>−</sub>|<sup>2</sup>이 곱해진다. 이 값을 (a)의 식으로 구한다. (직접 그림)</figcaption>
</figure></div>

(a)의 결과를 쓰면 operator가 모두 eigenvalue로 바뀐다.

$$|c_-|^2=\langle j,m|\left(\mathbf J^2-J_z^2+\hbar J_z\right)|j,m\rangle=\hbar^2\left[j(j+1)-m^2+m\right]$$

대괄호 안을 인수분해한다.

$$\begin{aligned}j(j+1)-m^2+m&=j^2-m^2+j+m\\&=(j+m)(j-m)+(j+m)\\&=(j+m)(j-m+1)\end{aligned}$$

Phase는 관례에 따라 $c_-$가 0 이상의 실수가 되게 고른다.

$$\bbox[6px, border: 2px solid currentColor]{c_-=\hbar\sqrt{(j+m)(j-m+1)}}$$

**확인**

- <span class="nb">3-4편</span>의 (3.192)와 같다. <span class="nb">3-4편</span>에서 본 것처럼 $J_+$의 계수를 0 이상의 실수로 고르면 $J_-$의 계수도 0 이상의 실수가 되므로, 두 관례는 서로 어긋나지 않는다.
- $m=-j$이면 $c_-=0$이다. 아래끝에서 더 내려갈 수 없다.
- $j=\frac12$, $m=\frac12$이면 $c_-=\hbar$이고, $j=1$, $m=1$이면 $c_-=\sqrt2\hbar$이다. <span class="nb">3-4편</span>에서 구한 matrix의 성분과 같다.

</details>

---

### Problem 3.20

> **출처** — Sakurai Problem 3.20 (p.243) / 연습문제_chapter3.pdf p.2
{: .note-src}

> Construct the matrix representations of the operators $J_x$ and $J_y$ for a spin 1 system, in the $J_z$ basis, spanned by the kets $\lvert+\rangle\equiv\lvert1,1\rangle$, $\lvert0\rangle\equiv\lvert1,0\rangle$, and $\lvert-\rangle\equiv\lvert1,-1\rangle$. Use these matrices to find the three analogous eigenstates for each of the two operators $J_x$ and $J_y$ in terms of $\lvert+\rangle$, $\lvert0\rangle$, and $\lvert-\rangle$.
{: .note-stmt}

Spin이 1인 계에서 operator $J_x$와 $J_y$의 matrix representation(행렬 표현)을 구하라. Basis는 $\lvert+\rangle\equiv\lvert1,1\rangle$, $\lvert0\rangle\equiv\lvert1,0\rangle$, $\lvert-\rangle\equiv\lvert1,-1\rangle$로 이루어진 $J_z$ basis이다. 이 matrix를 이용하여, 두 operator $J_x$와 $J_y$ 각각에 대해 이에 해당하는 세 eigenstate(고유상태)를 $\lvert+\rangle$, $\lvert0\rangle$, $\lvert-\rangle$로 나타내라.

**먼저 읽을 편.** [<span class="nb">3-4편</span>](/g/lphr6svo0euh/qm-09/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

**1단계. Matrix 구하기**

(3.157)에서 $J_x=(J_++J_-)/2$이고 $J_y=(J_+-J_-)/2i$이다. (3.193)에서 $j=1$일 때 0이 아닌 성분은 모두 $\sqrt2\hbar$이다. 행과 열을 $\lvert+\rangle$, $\lvert0\rangle$, $\lvert-\rangle$의 순서로 놓으면 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{J_x=\frac\hbar{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\qquad J_y=\frac\hbar{\sqrt2}\begin{pmatrix}0&-i&0\\i&0&-i\\0&i&0\end{pmatrix}}$$

둘째는 <span class="nb">3-4편</span>의 (3.206)과 같은 식이다.

**2단계. $J_x$의 eigenstate**

$J_x$의 eigenvalue를 $\lambda\hbar$, eigenstate의 세 성분을 $(u,\,v,\,w)$라고 하자. Matrix를 곱하면 다음 세 식을 얻는다.

$$\frac v{\sqrt2}=\lambda u,\qquad\frac{u+w}{\sqrt2}=\lambda v,\qquad\frac v{\sqrt2}=\lambda w$$

$\lambda\ne0$이면 첫째와 셋째 식에서 $u=w$이고 $v=\sqrt2\lambda u$이다. 이를 둘째 식에 넣으면 $\sqrt2u=\sqrt2\lambda^2u$이므로 $\lambda=\pm1$이다. $\lambda=0$이면 $v=0$이고 $w=-u$이다. 각각 normalize하면 다음과 같다. 전체 phase는 자유롭게 고를 수 있으므로 첫 성분을 양수로 잡았다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}|J_x;\pm\hbar\rangle&=\frac12\left(|+\rangle\pm\sqrt2\,|0\rangle+|-\rangle\right)\\|J_x;0\rangle&=\frac1{\sqrt2}\left(|+\rangle-|-\rangle\right)\end{aligned}}$$

**3단계. $J_y$의 eigenstate**

같은 방법으로 세 식을 쓴다.

$$\frac{-iv}{\sqrt2}=\lambda u,\qquad\frac{i(u-w)}{\sqrt2}=\lambda v,\qquad\frac{iv}{\sqrt2}=\lambda w$$

$\lambda\ne0$이면 첫째와 셋째 식에서 $w=-u$이고, 첫째 식에서 $v=i\sqrt2\lambda u$이다. 이를 둘째 식에 넣으면 $i\sqrt2u=i\sqrt2\lambda^2u$이므로 이번에도 $\lambda=\pm1$이다. $\lambda=0$이면 $v=0$이고 $w=u$이다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}|J_y;\pm\hbar\rangle&=\frac12\left(|+\rangle\pm i\sqrt2\,|0\rangle-|-\rangle\right)\\|J_y;0\rangle&=\frac1{\sqrt2}\left(|+\rangle+|-\rangle\right)\end{aligned}}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 250" width="100%" role="img" aria-label="그림 5. Jx와 Jy의 eigenstate에서 세 성분의 절댓값을 제곱한 것. 두 operator의 막대는 똑같고, 성분의 부호와 i만 다르다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">

<polyline points="52.0,129.3 242.0,129.3" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<text x="44.0" y="134.8" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="0.85">1/4</text>
<polyline points="52.0,64.7 242.0,64.7" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<text x="44.0" y="70.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="0.85">1/2</text>
<polygon points="69.8,194.0 69.8,129.3 105.4,129.3 105.4,194.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="87.6" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|+⟩</text>
<polygon points="129.2,194.0 129.2,64.7 164.8,64.7 164.8,194.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="147.0" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|0⟩</text>
<polygon points="188.6,194.0 188.6,129.3 224.2,129.3 224.2,194.0" stroke="#3987e5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#3987e5" fill-opacity="0.50"/>
<text x="206.4" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|−⟩</text>
<polyline points="52.0,194.0 242.0,194.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none"/>
<text x="147.0" y="26.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">eigenvalue ±ħ</text>
<polyline points="270.0,129.3 460.0,129.3" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polyline points="270.0,64.7 460.0,64.7" stroke="currentColor" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.25" fill="none"/>
<polygon points="287.8,194.0 287.8,64.7 323.4,64.7 323.4,194.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="305.6" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|+⟩</text>
<text x="365.0" y="186.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">0</text>
<text x="365.0" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|0⟩</text>
<polygon points="406.6,194.0 406.6,64.7 442.2,64.7 442.2,194.0" stroke="#d95926" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" fill="#d95926" fill-opacity="0.50"/>
<text x="424.4" y="216.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00">|−⟩</text>
<polyline points="270.0,194.0 460.0,194.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" fill="none"/>
<text x="365.0" y="26.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00">eigenvalue 0</text>
</svg>
<figcaption><b>그림 5.</b> <i>J</i><sub>x</sub>와 <i>J</i><sub>y</sub>의 eigenstate에서 세 성분의 절댓값을 제곱한 것. 두 operator의 막대는 똑같고, 성분의 부호와 <i>i</i>만 다르다. (직접 그림)</figcaption>
</figure></div>

**확인**

- Eigenvalue가 다른 eigenstate는 서로 직교한다. 예를 들어 $J_x$의 eigenvalue가 $\hbar$와 $-\hbar$인 두 state의 내적은 $\frac14(1-2+1)=0$이다. 세 성분의 절댓값을 제곱하여 더하면 $\frac14+\frac12+\frac14=1$이다(그림 5).
- $\lvert+\rangle$을 $y$축 둘레로 90° 돌리면 $+z$가 $+x$가 되므로 $J_x$의 eigenstate가 나와야 한다. (3.209)의 첫째 열에 $\beta=\pi/2$를 넣으면 $\left(\frac12,\,\frac1{\sqrt2},\,\frac12\right)$이고, 이는 $\lvert J_x;\hbar\rangle$과 같다.
- $\lvert J_x;\hbar\rangle$을 $z$축 둘레로 90° 돌리면 $J_y$의 eigenstate가 되어야 한다. 세 성분에 $e^{-i\pi/2}=-i$, $1$, $e^{i\pi/2}=i$를 각각 곱하면 $\frac12\left(-i,\,\sqrt2,\,i\right)$이고, 여기에 전체 phase $i$를 곱하면 $\frac12\left(1,\,i\sqrt2,\,-1\right)$이다. 이는 $\lvert J_y;\hbar\rangle$과 같다.

</details>

---

### Problem 3.21

> **출처** — Sakurai Problem 3.21 (p.243) / 연습문제_chapter3.pdf p.2
{: .note-src}

> Show that the orbital angular-momentum operator $\mathbf L$ commutes both with the operators $\mathbf p^2$ and $\mathbf x^2$, that is prove (3.264).
{: .note-stmt}

Orbital angular momentum(궤도 각운동량) operator $\mathbf L$이 operator $\mathbf p^2$, $\mathbf x^2$과 모두 commute함을 보여라. 즉 (3.264)를 증명하라.

**먼저 읽을 편.** [<span class="nb">1-7편</span>](/g/lphr6svo0euh/ch1-7/), [<span class="nb">3-5편</span>](/g/lphr6svo0euh/qm-10/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

$\mathbf L$의 성분은 $L_i=\sum_{kl}\varepsilon_{ikl}x_kp_l$로 쓴다. <span class="nb">3-5편</span>의 (3.210)과 같은 식이다. 먼저 $\mathbf p$와 $\mathbf x$의 한 성분과의 commutator를 구하고, 이를 이용하여 제곱과의 commutator를 구한다. 사용할 식은 (1.215)와 다음 규칙이다.

$$[A,\,BC]=[A,\,B]C+B[A,\,C]$$

**1단계. 한 성분과의 commutator**

$p_l$과 $p_j$는 commute하므로 $[L_i,\,p_j]$에는 $[x_k,\,p_j]=i\hbar\delta_{kj}$만 남는다.

$$[L_i,\,p_j]=\sum_{kl}\varepsilon_{ikl}[x_k,\,p_j]\,p_l=i\hbar\sum_l\varepsilon_{ijl}\,p_l$$

$[L_i,\,x_j]$에는 $[p_l,\,x_j]=-i\hbar\delta_{lj}$만 남는다. 뒤의 두 첨자를 바꾸면 $\varepsilon_{ikj}=-\varepsilon_{ijk}$이므로 음의 부호가 지워진다.

$$[L_i,\,x_j]=\sum_{kl}\varepsilon_{ikl}\,x_k[p_l,\,x_j]=-i\hbar\sum_k\varepsilon_{ikj}\,x_k=i\hbar\sum_k\varepsilon_{ijk}\,x_k$$

두 식은 꼴이 같다. $\mathbf x$와 $\mathbf p$는 회전할 때 똑같이 바뀌는 벡터이기 때문이다.

**2단계. 제곱과의 commutator**

$\mathbf p^2=\sum_jp_jp_j$에 위의 규칙과 1단계의 결과를 쓴다.

$$[L_i,\,\mathbf p^2]=\sum_j\left([L_i,\,p_j]\,p_j+p_j\,[L_i,\,p_j]\right)=i\hbar\sum_{jk}\varepsilon_{ijk}\left(p_kp_j+p_jp_k\right)$$

괄호 안은 $j$와 $k$를 바꾸어도 같고, $\varepsilon_{ijk}$는 $j$와 $k$를 바꾸면 부호가 바뀐다. 따라서 $(j,\,k)$의 항과 $(k,\,j)$의 항이 서로 지워져 합은 0이다. 예를 들어 $i=z$이면 다음과 같다.

$$[L_z,\,\mathbf p^2]=i\hbar\left(p_yp_x+p_xp_y\right)-i\hbar\left(p_xp_y+p_yp_x\right)=0$$

앞의 괄호는 $[L_z,\,p_x]=i\hbar p_y$에서, 뒤의 괄호는 $[L_z,\,p_y]=-i\hbar p_x$에서 나왔다. $p_z$는 $L_z$와 commute하므로 항을 주지 않는다. $\mathbf x^2$에 대해서는 $p$를 $x$로 바꾸기만 하면 된다.

$$[L_i,\,\mathbf x^2]=i\hbar\sum_{jk}\varepsilon_{ijk}\left(x_kx_j+x_jx_k\right)=0$$

$i$는 세 성분 가운데 어느 것이어도 되므로 증명이 끝났다.

$$\bbox[6px, border: 2px solid currentColor]{[\mathbf L,\,\mathbf p^2]=[\mathbf L,\,\mathbf x^2]=0}\tag{3.264}$$

**3단계. 기하학적 의미**

$\mathbf L$은 rotation의 generator(생성자)이므로, $\mathbf L$과 commute하는 양은 돌려도 변하지 않는다. $\mathbf x^2$과 $\mathbf p^2$은 벡터의 길이를 제곱한 것이다. 벡터를 돌리면 성분은 바뀌지만 길이는 그대로이다(그림 6).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 6. z축 둘레로 돌리기 전(점선)과 돌린 뒤(실선)의 x와 p. z축 위에서 내려다보았다. 두 벡터의 성분은 달라지지만 길이는 그대로이다. Commutator가 0이라는 결과는 이 사실을 operator로 나타낸 것이다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p3-21-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p3-21-3987e5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#3987e5"/></marker><marker id="ah-gqm-p3-21-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="8.8,141.6 225.9,141.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<polyline points="111.8,244.8 111.8,24.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<text x="229.9" y="161.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="125.8" y="30.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polygon points="203.8,141.6 203.7,136.8 203.3,132.0 202.7,127.2 201.8,122.4 200.7,117.7 199.3,113.1 197.7,108.6 195.8,104.1 193.8,99.8 191.5,95.5 189.0,91.4 186.2,87.4 183.3,83.6 180.2,79.9 176.9,76.4 173.4,73.1 169.7,70.0 165.9,67.1 161.9,64.3 157.8,61.8 153.6,59.5 149.2,57.4 144.8,55.6 140.2,54.0 135.6,52.6 130.9,51.5 126.2,50.6 121.4,50.0 116.6,49.6 111.8,49.5 107.0,49.6 102.2,50.0 97.4,50.6 92.7,51.5 88.0,52.6 83.4,54.0 78.8,55.6 74.4,57.4 70.0,59.5 65.8,61.8 61.7,64.3 57.7,67.1 53.9,70.0 50.2,73.1 46.7,76.4 43.4,79.9 40.3,83.6 37.4,87.4 34.6,91.4 32.1,95.5 29.8,99.8 27.8,104.1 25.9,108.6 24.3,113.1 22.9,117.7 21.8,122.4 20.9,127.2 20.3,132.0 19.9,136.8 19.8,141.6 19.9,146.4 20.3,151.2 20.9,156.0 21.8,160.8 22.9,165.4 24.3,170.1 25.9,174.6 27.8,179.1 29.8,183.4 32.1,187.7 34.6,191.8 37.4,195.8 40.3,199.6 43.4,203.2 46.7,206.7 50.2,210.1 53.9,213.2 57.7,216.1 61.7,218.9 65.8,221.4 70.0,223.7 74.4,225.8 78.8,227.6 83.4,229.2 88.0,230.6 92.7,231.7 97.4,232.6 102.2,233.2 107.0,233.6 111.8,233.7 116.6,233.6 121.4,233.2 126.2,232.6 130.9,231.7 135.6,230.6 140.2,229.2 144.8,227.6 149.2,225.8 153.6,223.7 157.8,221.4 161.9,218.9 165.9,216.1 169.7,213.2 173.4,210.1 176.9,206.7 180.2,203.2 183.3,199.6 186.2,195.8 189.0,191.8 191.5,187.7 193.8,183.4 195.8,179.1 197.7,174.6 199.3,170.1 200.7,165.4 201.8,160.8 202.7,156.0 203.3,151.2 203.7,146.4 203.8,141.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="4 4"/>
<polyline points="111.8,141.6 199.3,113.1" stroke="#3987e5" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" stroke-dasharray="6 4" marker-end="url(#ah-gqm-p3-21-3987e5)"/>
<polyline points="111.8,141.6 143.3,55.0" stroke="#3987e5" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-21-3987e5)"/>
<polyline points="147.8,127.5 147.3,126.3 146.8,125.1 146.2,124.0 145.6,122.9 145.0,121.8 144.3,120.7 143.6,119.6 142.9,118.6 142.1,117.6 141.3,116.6 140.5,115.6 139.6,114.7 138.7,113.8 137.8,112.9 136.8,112.1 135.8,111.3 134.8,110.5 133.8,109.8 132.8,109.1 131.7,108.4 130.6,107.8 129.5,107.2 128.3,106.6 127.2,106.1" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<text x="151.5" y="108.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">φ</tspan></text>
<text x="145.3" y="46.0" fill="#3987e5" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-weight="700">x</tspan></text>
<polyline points="246.8,141.6 463.9,141.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<polyline points="349.8,244.8 349.8,24.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<text x="467.9" y="161.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">p</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan></text>
<text x="363.8" y="30.6" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">p</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan></text>
<polygon points="417.9,141.6 417.8,138.0 417.5,134.5 417.0,130.9 416.4,127.4 415.6,123.9 414.5,120.5 413.4,117.2 412.0,113.9 410.5,110.6 408.8,107.5 406.9,104.5 404.9,101.5 402.7,98.7 400.4,96.0 397.9,93.4 395.4,90.9 392.6,88.6 389.8,86.4 386.9,84.4 383.8,82.6 380.7,80.8 377.5,79.3 374.2,77.9 370.8,76.8 367.4,75.7 364.0,74.9 360.5,74.3 356.9,73.8 353.4,73.5 349.8,73.4 346.2,73.5 342.7,73.8 339.1,74.3 335.6,74.9 332.2,75.7 328.8,76.8 325.4,77.9 322.1,79.3 318.9,80.8 315.8,82.6 312.7,84.4 309.8,86.4 307.0,88.6 304.2,90.9 301.7,93.4 299.2,96.0 296.9,98.7 294.7,101.5 292.7,104.5 290.8,107.5 289.1,110.6 287.6,113.9 286.2,117.2 285.1,120.5 284.0,123.9 283.2,127.4 282.6,130.9 282.1,134.5 281.8,138.0 281.7,141.6 281.8,145.2 282.1,148.7 282.6,152.3 283.2,155.8 284.0,159.2 285.1,162.7 286.2,166.0 287.6,169.3 289.1,172.5 290.8,175.7 292.7,178.7 294.7,181.7 296.9,184.5 299.2,187.2 301.7,189.8 304.2,192.3 307.0,194.6 309.8,196.8 312.7,198.8 315.8,200.6 318.9,202.3 322.1,203.9 325.4,205.2 328.8,206.4 332.2,207.5 335.6,208.3 339.1,208.9 342.7,209.4 346.2,209.7 349.8,209.8 353.4,209.7 356.9,209.4 360.5,208.9 364.0,208.3 367.4,207.5 370.8,206.4 374.2,205.2 377.5,203.9 380.7,202.3 383.8,200.6 386.9,198.8 389.8,196.8 392.6,194.6 395.4,192.3 397.9,189.8 400.4,187.2 402.7,184.5 404.9,181.7 406.9,178.7 408.8,175.7 410.5,172.5 412.0,169.3 413.4,166.0 414.5,162.7 415.6,159.2 416.4,155.8 417.0,152.3 417.5,148.7 417.8,145.2 417.9,141.6" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none" stroke-dasharray="4 4"/>
<polyline points="349.8,141.6 375.3,78.4" stroke="#d95926" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.85" fill="none" stroke-dasharray="6 4" marker-end="url(#ah-gqm-p3-21-d95926)"/>
<polyline points="349.8,141.6 315.8,82.6" stroke="#d95926" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-21-d95926)"/>
<polyline points="362.1,104.9 360.9,104.5 359.7,104.2 358.4,103.9 357.2,103.6 356.0,103.4 354.7,103.2 353.4,103.1 352.2,103.0 350.9,102.9 349.6,102.9 348.4,102.9 347.1,103.0 345.8,103.1 344.6,103.3 343.3,103.4 342.1,103.7 340.8,104.0 339.6,104.3 338.4,104.6 337.2,105.0 336.0,105.5 334.8,105.9 333.7,106.4 332.5,107.0" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-21-currentColor)"/>
<text x="345.9" y="91.4" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">φ</tspan></text>
<text x="307.8" y="73.6" fill="#d95926" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-weight="700">p</tspan></text>
</svg>
<figcaption><b>그림 6.</b> <i>z</i>축 둘레로 돌리기 전(점선)과 돌린 뒤(실선)의 <b>x</b>와 <b>p</b>. <i>z</i>축 위에서 내려다보았다. 두 벡터의 성분은 달라지지만 길이는 그대로이다. Commutator가 0이라는 결과는 이 사실을 operator로 나타낸 것이다. (직접 그림)</figcaption>
</figure></div>

**확인**

- $\mathbf x^2$은 position representation(위치 표현)에서 $r^2$이다. <span class="nb">3-5편</span>에서 구한 $L_x$, $L_y$, $L_z$에는 $r$의 미분이 없으므로 $r^2$을 곱하는 순서를 바꾸어도 된다.
- $\mathbf L$이 $\mathbf x^2$과 commute하므로 $r$의 함수인 $V(r)$과도 commute한다. 따라서 $H=\mathbf p^2/2m+V(r)$이면 $[\mathbf L,\,H]=0$이다. 교재의 (3.265)이고, 고전역학에서 중심력을 받는 입자의 angular momentum이 보존되는 것에 해당한다.

</details>

---

### Problem 3.22

> **출처** — Sakurai Problem 3.22 (p.243) / 연습문제_chapter3.pdf p.2
{: .note-src}

> For the orbital angular-momentum operator $\mathbf L=\mathbf x\times\mathbf p$, derive (3.218), that is
>
> $$\langle\mathbf x'|L_z|\alpha\rangle=-i\hbar\frac\partial{\partial\phi}\langle\mathbf x'|\alpha\rangle$$
>
> by using the standard spherical coordinate transformation $x'=r\cos\phi\sin\theta$, $y'=r\sin\phi\sin\theta$, $z'=r\cos\theta$.
{: .note-stmt}

Orbital angular momentum operator $\mathbf L=\mathbf x\times\mathbf p$에 대해 (3.218), 즉 다음 식을 유도하라.

$$\langle\mathbf x'|L_z|\alpha\rangle=-i\hbar\frac\partial{\partial\phi}\langle\mathbf x'|\alpha\rangle$$

표준적인 spherical coordinate(구면좌표) 변환 $x'=r\cos\phi\sin\theta$, $y'=r\sin\phi\sin\theta$, $z'=r\cos\theta$를 이용하라.

**먼저 읽을 편.** [<span class="nb">1-8편</span>](/g/lphr6svo0euh/ch1-8/), [<span class="nb">3-5편</span>](/g/lphr6svo0euh/qm-10/)

<details class="qm-sol" markdown="1">
<summary>풀이</summary>

<span class="nb">3-5편</span>에서는 wave function(파동함수)을 조금 돌려서 (3.218)을 얻었다. 이번에는 운동량의 position representation에서 출발한다. (1.249)를 세 방향에 쓰면 $p_x$와 $p_y$는 각각 $-i\hbar\,\partial/\partial x'$과 $-i\hbar\,\partial/\partial y'$이 된다.

**1단계. $L_z$를 $x'$과 $y'$의 미분으로 쓰기**

$L_z=xp_y-yp_x$를 $\langle\mathbf x'\rvert$와 $\lvert\alpha\rangle$ 사이에 넣는다. 위치 operator는 바로 옆의 $\langle\mathbf x'\rvert$에 작용하여 수가 된다.

$$\begin{aligned}\langle\mathbf x'|L_z|\alpha\rangle&=x'\langle\mathbf x'|p_y|\alpha\rangle-y'\langle\mathbf x'|p_x|\alpha\rangle\\&=-i\hbar\left(x'\frac\partial{\partial y'}-y'\frac\partial{\partial x'}\right)\langle\mathbf x'|\alpha\rangle\end{aligned}$$

**2단계. $\phi$의 미분 구하기**

$r$과 $\theta$를 고정하고 $\phi$만 바꿀 때 세 좌표의 변화는 다음과 같다.

$$\begin{aligned}\frac{\partial x'}{\partial\phi}&=-r\sin\phi\sin\theta=-y'\\\frac{\partial y'}{\partial\phi}&=r\cos\phi\sin\theta=x'\\\frac{\partial z'}{\partial\phi}&=0\end{aligned}$$

즉 점은 $(-y',\,x',\,0)$ 방향으로 움직인다. 이는 $z$축 둘레를 도는 원의 접선 방향이다(그림 7).

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 282" width="100%" role="img" aria-label="그림 7. r과 θ를 정해 두고 φ만 늘릴 때 점이 움직이는 방향(주황). 왼쪽에서 이 점은 반지름이 r sin θ인 수평인 원을 따라 움직인다. 오른쪽은 z축 위에서 내려다본 것이고, 접선의 x 성분과 y 성분은 −y′과 x′에 비례한다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-p3-22-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker><marker id="ah-gqm-p3-22-d95926" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="#d95926"/></marker></defs>
<polyline points="120.0,173.2 54.4,234.5" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<text x="43.4" y="238.5" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<polyline points="120.0,173.2 223.8,189.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<text x="226.8" y="209.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polyline points="120.0,173.2 120.0,47.1" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<text x="133.0" y="55.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">z</tspan></text>
<polygon points="90.5,143.3 94.3,143.9 98.3,144.3 102.3,144.7 106.3,145.0 110.4,145.3 114.5,145.4 118.6,145.5 122.8,145.5 126.9,145.4 131.0,145.2 135.0,144.9 139.1,144.6 143.0,144.2 147.0,143.7 150.8,143.1 154.5,142.5 158.2,141.7 161.8,141.0 165.2,140.1 168.5,139.2 171.7,138.2 174.7,137.1 177.6,136.0 180.4,134.9 182.9,133.6 185.3,132.4 187.5,131.1 189.6,129.7 191.4,128.3 193.1,126.9 194.5,125.4 195.7,123.9 196.8,122.4 197.6,120.9 198.2,119.4 198.6,117.8 198.8,116.3 198.8,114.7 198.5,113.1 198.0,111.6 197.4,110.1 196.5,108.5 195.4,107.0 194.0,105.6 192.5,104.1 190.8,102.7 188.9,101.3 186.8,100.0 184.6,98.7 182.1,97.4 179.5,96.2 176.7,95.1 173.7,94.0 170.7,93.0 167.4,92.0 164.1,91.1 160.6,90.2 157.0,89.5 153.3,88.8 149.5,88.2 145.7,87.6 141.7,87.1 137.7,86.8 133.7,86.4 129.6,86.2 125.5,86.1 121.4,86.0 117.2,86.0 113.1,86.1 109.0,86.3 105.0,86.5 100.9,86.9 97.0,87.3 93.0,87.8 89.2,88.4 85.5,89.0 81.8,89.7 78.2,90.5 74.8,91.4 71.5,92.3 68.3,93.3 65.3,94.3 62.4,95.5 59.6,96.6 57.1,97.8 54.7,99.1 52.5,100.4 50.4,101.8 48.6,103.2 46.9,104.6 45.5,106.1 44.3,107.5 43.2,109.0 42.4,110.6 41.8,112.1 41.4,113.7 41.2,115.2 41.2,116.8 41.5,118.3 42.0,119.9 42.6,121.4 43.5,122.9 44.6,124.4 46.0,125.9 47.5,127.4 49.2,128.8 51.1,130.2 53.2,131.5 55.4,132.8 57.9,134.0 60.5,135.2 63.3,136.4 66.3,137.5 69.3,138.5 72.6,139.5 75.9,140.4 79.4,141.2 83.0,142.0 86.7,142.7 90.5,143.3" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none"/>
<polyline points="120.0,173.2 168.5,196.7 168.5,139.2" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" stroke-dasharray="4 4"/>
<polyline points="120.0,115.7 168.5,139.2" stroke="#199e70" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="120.0,173.2 167.1,140.2" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<polyline points="168.5,139.2 211.9,126.4" stroke="#d95926" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-22-d95926)"/>
<polyline points="105.0,187.2 106.6,187.5 108.3,187.7 110.0,187.9 111.7,188.0 113.4,188.1 115.1,188.2 116.9,188.3 118.6,188.3 120.3,188.3 122.1,188.3 123.8,188.3 125.6,188.2 127.3,188.1 129.0,188.0 130.7,187.8 132.4,187.6 134.0,187.4 135.6,187.1 137.2,186.9 138.8,186.6 140.3,186.3 141.8,185.9 143.2,185.5 144.6,185.1" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<text x="127.6" y="207.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">φ</tspan></text>
<text x="157.3" y="168.2" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">r</tspan></text>
<text x="112.0" y="115.7" fill="#199e70" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan font-style="italic">r</tspan><tspan> sin </tspan><tspan font-style="italic">θ</tspan></text>
<circle cx="168.5" cy="139.2" r="4.6" fill="currentColor"/>
<polyline points="255.3,230.7 463.3,230.7" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<polyline points="279.3,254.7 279.3,33.3" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.65" fill="none" marker-end="url(#ah-gqm-p3-22-currentColor)"/>
<text x="465.3" y="250.7" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">x</tspan></text>
<text x="293.3" y="39.3" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan font-style="italic">y</tspan></text>
<polyline points="411.0,251.9 411.6,247.8 412.0,243.6 412.4,239.4 412.6,235.2 412.7,231.0 412.6,226.8 412.4,222.6 412.1,218.4 411.6,214.2 411.1,210.1 410.4,205.9 409.5,201.8 408.5,197.7 407.4,193.7 406.2,189.6 404.8,185.7 403.4,181.7 401.8,177.9 400.0,174.0 398.2,170.3 396.2,166.5 394.2,162.9 392.0,159.3 389.7,155.8 387.2,152.3 384.7,149.0 382.1,145.7 379.4,142.5 376.5,139.4 373.6,136.4 370.6,133.5 367.5,130.6 364.3,127.9 361.0,125.3 357.7,122.8 354.2,120.3 350.7,118.0 347.1,115.8 343.5,113.8 339.7,111.8 336.0,110.0 332.1,108.2 328.3,106.6 324.3,105.2 320.4,103.8 316.3,102.6 312.3,101.5 308.2,100.5 304.1,99.6 299.9,98.9 295.8,98.4 291.6,97.9 287.4,97.6 283.2,97.4 279.0,97.3 274.8,97.4 270.6,97.6 266.4,98.0 262.2,98.4 258.1,99.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.50" fill="none"/>
<polyline points="279.3,230.7 391.2,158.0" stroke="#199e70" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="391.2,158.0 391.2,63.0 329.4,63.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none" stroke-dasharray="4 4"/>
<polyline points="391.2,158.0 329.4,63.0" stroke="#d95926" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-p3-22-d95926)"/>
<circle cx="391.2" cy="158.0" r="4.6" fill="currentColor"/>
<text x="402.2" y="161.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan>(</tspan><tspan font-style="italic">x</tspan><tspan>′, </tspan><tspan font-style="italic">y</tspan><tspan>′)</tspan></text>
<text x="398.2" y="115.5" fill="#d95926" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">x</tspan><tspan>′</tspan></text>
<text x="360.3" y="55.0" fill="#d95926" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>−</tspan><tspan font-style="italic">y</tspan><tspan>′</tspan></text>
</svg>
<figcaption><b>그림 7.</b> <i>r</i>과 <i>θ</i>를 정해 두고 <i>φ</i>만 늘릴 때 점이 움직이는 방향(주황). 왼쪽에서 이 점은 반지름이 <i>r</i> sin <i>θ</i>인 수평인 원을 따라 움직인다. 오른쪽은 <i>z</i>축 위에서 내려다본 것이고, 접선의 <i>x</i> 성분과 <i>y</i> 성분은 −<i>y</i>′과 <i>x</i>′에 비례한다. (직접 그림)</figcaption>
</figure></div>

이를 chain rule에 넣는다.

$$\frac\partial{\partial\phi}=\frac{\partial x'}{\partial\phi}\frac\partial{\partial x'}+\frac{\partial y'}{\partial\phi}\frac\partial{\partial y'}+\frac{\partial z'}{\partial\phi}\frac\partial{\partial z'}=-y'\frac\partial{\partial x'}+x'\frac\partial{\partial y'}$$

**3단계. 비교하기**

오른쪽은 1단계의 괄호 안과 같다. 따라서 (3.218)을 얻는다.

$$\bbox[6px, border: 2px solid currentColor]{\langle\mathbf x'|L_z|\alpha\rangle=-i\hbar\frac\partial{\partial\phi}\langle\mathbf x'|\alpha\rangle}$$

**확인**

- 단위: $\phi$에는 단위가 없으므로 $L_z$의 단위는 $\hbar$와 같다.
- $x'+iy'=r\sin\theta\,e^{i\phi}$로 두 식을 비교해보자. 1단계의 식을 쓰면 $-i\hbar\left(ix'-y'\right)=\hbar\left(x'+iy'\right)$이고, 답을 쓰면 $-i\hbar\cdot i\,r\sin\theta\,e^{i\phi}=\hbar\,r\sin\theta\,e^{i\phi}$이다. 두 결과가 같고, eigenvalue는 $\hbar$이다.
- $r$에만 의존하는 함수에서는 $\partial r/\partial x'=x'/r$, $\partial r/\partial y'=y'/r$이므로 1단계의 괄호가 $x'y'/r-y'x'/r=0$을 준다. $\phi$의 미분도 0이다.

</details>

---

← 이전 · [<span class="nb">3-5</span> Orbital angular momentum과 spherical coordinate](/g/lphr6svo0euh/qm-10/) ｜ [전체 목차](/g/lphr6svo0euh/) ｜ [참고 문제 1](/g/lphr6svo0euh/ref-1/) · 다음 →
{: .notice--primary}
