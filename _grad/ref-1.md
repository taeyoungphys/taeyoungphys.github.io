---
title: "대학원 양자역학 — 참고 문제 1"
excerpt: "세 문제와 풀이 두 가지."
subject: "대학원 양자역학"
order: 901
kind: exercise
---

<!-- 원고 documents/02_대학원_양자역학/24_ref-1_참고_문제_1.md 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

### 문제 1

> Write down the mathematical expressions for the following three unitary operators:
>
> (a) The translation operator along the x-axis.
>
> (b) The time-evolution operator.
>
> (c) The spin rotation operator.
{: .note-stmt}

다음 세 unitary(유니터리) operator(연산자)를 수식으로 써라.

(a) $x$축 방향의 translation operator(병진 연산자)

(b) Time-evolution operator(시간 변화 연산자)

(c) Spin rotation operator(스핀 회전 연산자)

<details class="qm-sol" markdown="1">
<summary>풀이 1</summary>

(a)

$$\begin{aligned}&\exp\left[-\Delta x\frac\partial{\partial x}\right]\\[5pt]&=\exp\left[-i\Delta x\,p_x/\hbar\right]\quad\text{for}\quad p_x=\frac\hbar i\frac\partial{\partial x}\end{aligned}$$

(b)

$$\begin{aligned}&\bbox[#000, 6px, border: 1px solid #8b93a5]{\exp\left[-\Delta t\frac\partial{\partial t}\right]}\\[5pt]&=\exp\left[-i\Delta t\,\mathcal H/\hbar\right]\end{aligned}$$

(c)

$$\exp\left[-i\Delta\varphi\,S_z/\hbar\right]$$

; 임의의 축을 $z$축으로 설정

((a)(b)와 달리 spin op.는 classical 물리량 X. analytic analog 없음).

</details>

<details class="qm-sol" markdown="1">
<summary>풀이 2</summary>

세 operator는 모두 같은 꼴이다. 바꾸는 양을 $\lambda$라고 하고 그 변화를 일으키는 Hermitian(에르미트) operator인 generator(생성자)를 $G$라고 하면 $\exp(-iG\lambda/\hbar)$로 쓸 수 있다. 위치에는 운동량, 시간에는 Hamiltonian(해밀토니언), 각에는 spin이 대응한다.

**(a) Translation**

State(상태)를 $x$축 방향으로 $\Delta x$만큼 옮기는 operator의 generator는 $p_x$이다.

$$\bbox[6px, border: 2px solid currentColor]{\mathscr T(\Delta x)=\exp\left(\frac{-ip_x\,\Delta x}\hbar\right)}$$

Wave function(파동함수)에 작용할 때는 $p_x=-i\hbar\,\partial/\partial x$를 넣는다. 그러면 지수가 미분이 되고, Taylor 전개로 정리하면 함수가 오른쪽으로 $\Delta x$만큼 옮겨진 것을 확인할 수 있다.

$$\exp\left(-\Delta x\frac\partial{\partial x}\right)\psi(x)=\psi(x)-\Delta x\frac{\partial\psi}{\partial x}+\frac{(\Delta x)^2}{2!}\frac{\partial^2\psi}{\partial x^2}-\cdots=\psi(x-\Delta x)$$

**(b) Time evolution**

Hamiltonian $H$가 시간에 따라 변하지 않을 때, $\Delta t$만큼의 시간 변화를 나타내는 operator는 다음과 같다.

$$\bbox[6px, border: 2px solid currentColor]{\mathcal U(\Delta t)=\exp\left(\frac{-iH\,\Delta t}\hbar\right)}$$

이 식도 미분으로 쓸 수 있다. $t+\Delta t$의 ket(켓)을 $t$에서 Taylor 전개하고 Schrödinger equation(슈뢰딩거 방정식) $i\hbar\,\partial\lvert\alpha;t\rangle/\partial t=H\lvert\alpha;t\rangle$를 이용한다. 이 ket에 $\partial/\partial t$를 작용하는 것은 $-iH/\hbar$를 작용하는 것과 같다.

$$|\alpha;t+\Delta t\rangle=\exp\left(+\Delta t\frac\partial{\partial t}\right)|\alpha;t\rangle=\exp\left(\frac{-iH\,\Delta t}\hbar\right)|\alpha;t\rangle$$

(a)에서는 $x-\Delta x$의 값을 가져오므로 미분 앞의 부호가 음수이고, (b)에서는 $t+\Delta t$의 ket을 구하므로 양수이다. $p_x$는 $-i\hbar\,\partial/\partial x$, $H$는 $+i\hbar\,\partial/\partial t$로 부호가 반대이기 때문에 $p_x$와 $H$로 쓰면 둘 다 지수에 $-i$가 붙는다.

**(c) Spin rotation**

단위벡터 $\hat{\mathbf n}$을 축으로 하여 각 $\phi$만큼 돌리는 operator의 generator는 $\mathbf S\cdot\hat{\mathbf n}$이다.

$$\bbox[6px, border: 2px solid currentColor]{\mathscr D(\hat{\mathbf n},\phi)=\exp\left(\frac{-i\,\mathbf S\cdot\hat{\mathbf n}\,\phi}\hbar\right)}$$

$z$축 둘레로 돌리면 $\exp(-iS_z\phi/\hbar)$이다. Spin 1/2에서는 $\mathbf S=\hbar\boldsymbol\sigma/2$이고 $(\boldsymbol\sigma\cdot\hat{\mathbf n})^2=1$이므로, 급수를 짝수 항과 홀수 항으로 나누어 다음과 같이 쓸 수 있다.

$$\exp\left(\frac{-i\,\boldsymbol\sigma\cdot\hat{\mathbf n}\,\phi}2\right)=\cos\frac\phi2-i\,\boldsymbol\sigma\cdot\hat{\mathbf n}\sin\frac\phi2$$

**확인**

- Unitary: $G$가 Hermitian이고 $\lambda$가 실수이면 $\left[\exp(-iG\lambda/\hbar)\right]^\dagger$ $=\exp(+iG\lambda/\hbar)$이다. 이는 원래 operator의 역이므로 둘을 곱하면 1이 된다.
- 회전 방향: $\lvert S_x;+\rangle=(\lvert+\rangle+\lvert-\rangle)/\sqrt2$에 $\exp(-iS_z\phi/\hbar)$를 $\phi=\pi/2$로 작용하면 $e^{-i\pi/4}(\lvert+\rangle+i\lvert-\rangle)/\sqrt2$가 된다. 전체 phase(위상)를 빼면 $\lvert S_y;+\rangle$이므로, $+x$를 향하던 spin이 오른손 방향으로 90° 돌아 $+y$를 향한다.

</details>

---

### 문제 2

> Consider a two-state quantum system described by the Hamiltonian
>
> $$H=a\left({|{\uparrow_x}\rangle}{\langle{\uparrow_x}|}-{|{\downarrow_x}\rangle}{\langle{\downarrow_x}|}+{|{\uparrow_x}\rangle}{\langle{\downarrow_x}|}+{|{\downarrow_x}\rangle}{\langle{\uparrow_x}|}\right).\tag{eq. 02}$$
>
> Here, $\lvert{\uparrow_x}\rangle$ and $\lvert{\downarrow_x}\rangle$ are eigenstates of the Pauli spin operator $\sigma_x$, with eigenvalues $+1$ and $-$, respectively. The parameter $a$ is a real constant with units of energy.
>
> Find the energy eigenvalues and their corresponding eigenkets.
{: .note-stmt}

다음 Hamiltonian으로 나타나는 two-state system을 생각하자.

$$H=a\left({|{\uparrow_x}\rangle}{\langle{\uparrow_x}|}-{|{\downarrow_x}\rangle}{\langle{\downarrow_x}|}+{|{\uparrow_x}\rangle}{\langle{\downarrow_x}|}+{|{\downarrow_x}\rangle}{\langle{\uparrow_x}|}\right)\tag{eq. 02}$$

여기서 $\lvert{\uparrow_x}\rangle$와 $\lvert{\downarrow_x}\rangle$는 Pauli spin operator $\sigma_x$의 eigenstate(고유상태)이고 eigenvalue(고윳값)는 각각 $+1$과 $-1$이다. $a$는 에너지의 단위를 가진 실수 상수이다.

에너지 eigenvalue와 이에 대응하는 eigenket(고유켓)을 구하라.

<details class="qm-sol" markdown="1">
<summary>풀이 1</summary>

다음과 같이 설정.

$$|{\uparrow_x}\rangle\Rightarrow|{\uparrow}\rangle=\begin{pmatrix}1\\0\end{pmatrix},\quad|{\downarrow_x}\rangle=|{\downarrow}\rangle=\begin{pmatrix}0\\1\end{pmatrix}$$

Then,

$$\mathcal H=a\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$

ⅰ)

$$\begin{vmatrix}1-\lambda&1\\1&-1-\lambda\end{vmatrix}=(\lambda-1)(\lambda+1)-1=\lambda^2-2=0$$

$$\bbox[#000, 6px, border: 1px solid #8b93a5]{\lambda=\pm\sqrt2}$$

ⅱ) $\lambda_+=\sqrt2$

$$\begin{pmatrix}1-\sqrt2&1\\1&-1-\sqrt2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x(1-\sqrt2)+y\\x-(1+\sqrt2)y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

$$\begin{pmatrix}1+\sqrt2\\1\end{pmatrix}\Rightarrow|\psi_+\rangle=\frac1{\sqrt{4+2\sqrt2}}\begin{pmatrix}1+\sqrt2\\1\end{pmatrix}$$

$1+2+2\sqrt2+1$

ⅲ) $\lambda_-=-\sqrt2$

$$\begin{pmatrix}1+\sqrt2&1\\1&-1+\sqrt2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}(1+\sqrt2)x+y\\x+(\sqrt2-1)y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

$$\Rightarrow\begin{pmatrix}1-\sqrt2\\1\end{pmatrix}\Rightarrow|\psi_-\rangle=\frac1{\sqrt{4-2\sqrt2}}\begin{pmatrix}1-\sqrt2\\1\end{pmatrix}$$

∴ $E_+=a\sqrt2$ for

$$\begin{aligned}|\psi_+\rangle&=\frac1{\sqrt{4+2\sqrt2}}\begin{pmatrix}1+\sqrt2\\1\end{pmatrix}\\[5pt]&=\frac{1+\sqrt2}{\sqrt{4+2\sqrt2}}|{\uparrow_x}\rangle+\frac1{\sqrt{4+2\sqrt2}}|{\downarrow_x}\rangle\end{aligned}$$

$\dfrac1{4+2\sqrt2}+\dfrac{3+2\sqrt2}{4+2\sqrt2}=1$

$E_-=-a\sqrt2$ for

$$\begin{aligned}|\psi_-\rangle&=\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac1{\sqrt{4+2\sqrt2}}}\begin{pmatrix}1-\sqrt2\\1\end{pmatrix}\\[8pt]&=\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac{1-\sqrt2}{\sqrt{4+2\sqrt2}}}\,|{\uparrow_x}\rangle+\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac1{\sqrt{4+2\sqrt2}}}\,|{\downarrow_x}\rangle\end{aligned}$$

$$\begin{aligned}\langle\psi_+|\psi_-\rangle&=\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac1{4-8}}\begin{pmatrix}1-\sqrt2&1\end{pmatrix}\begin{pmatrix}1+\sqrt2\\1\end{pmatrix}\\[8pt]&=\bbox[#000, 6px, border: 1px solid #8b93a5]{\frac1{-2}}\times(-1+1)=0\;;\;\text{orthogonal.}\end{aligned}$$

$$\langle\psi_+|\psi_+\rangle=\langle\psi_-|\psi_-\rangle=1\;;\;\text{normalized}$$

</details>

<details class="qm-sol" markdown="1">
<summary>풀이 2</summary>

$\lvert{\uparrow_x}\rangle$와 $\lvert{\downarrow_x}\rangle$는 Hermitian operator $\sigma_x$의 서로 다른 eigenvalue에 속하므로 직교한다. 이 둘을 normalize(정규화)된 base ket(기저 켓)으로 하여 $H$를 matrix(행렬)로 쓰고 대각화하자.

**1단계. Matrix로 쓰기**

첫째 base ket을 $\lvert{\uparrow_x}\rangle$, 둘째를 $\lvert{\downarrow_x}\rangle$로 놓으면 각 outer product(외적)의 계수가 그대로 matrix element(행렬 요소)가 된다.

$$H\doteq\begin{pmatrix}a&a\\a&-a\end{pmatrix}$$

**2단계. Eigenvalue**

$$\det(H-E)=(a-E)(-a-E)-a^2=E^2-2a^2=0$$

$$\bbox[6px, border: 2px solid currentColor]{E_\pm=\pm\sqrt2\,a}$$

**3단계. Eigenket**

$\lvert E_\pm\rangle=c_1\lvert{\uparrow_x}\rangle+c_2\lvert{\downarrow_x}\rangle$라고 놓으면 $(H-E_\pm)\lvert E_\pm\rangle=0$의 둘째 성분은 다음과 같다.

$$a\,c_1-(a\pm\sqrt2\,a)\,c_2=0\quad\Rightarrow\quad c_1=(1\pm\sqrt2)\,c_2$$

$c_2=1$로 놓으면 길이의 제곱은 $(1\pm\sqrt2)^2+1=4\pm2\sqrt2$이다. 두 ket의 길이가 서로 다르므로 각각의 길이로 나누어야 한다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}|E_+\rangle&=\frac{(1+\sqrt2)\,|{\uparrow_x}\rangle+|{\downarrow_x}\rangle}{\sqrt{4+2\sqrt2}}\\[8pt]|E_-\rangle&=\frac{(1-\sqrt2)\,|{\uparrow_x}\rangle+|{\downarrow_x}\rangle}{\sqrt{4-2\sqrt2}}\end{aligned}}$$

**확인**

- 직접 작용하기: 주어진 $H$를 $(1\pm\sqrt2)\lvert{\uparrow_x}\rangle+\lvert{\downarrow_x}\rangle$에 작용하면 $a\left[(2\pm\sqrt2)\lvert{\uparrow_x}\rangle\pm\sqrt2\lvert{\downarrow_x}\rangle\right]$이다. $2\pm\sqrt2=\pm\sqrt2\,(1\pm\sqrt2)$이므로 처음 ket의 $\pm\sqrt2\,a$배이다.
- 직교성: 두 normalization 상수의 곱은 $\sqrt{(4+2\sqrt2)(4-2\sqrt2)}=\sqrt8$이다. 따라서 $\langle E_+\vert E_-\rangle=\left[(1+\sqrt2)(1-\sqrt2)+1\right]/\sqrt8=0$이다.
- Spin으로 읽기: 앞의 두 항은 $\sigma_x$이다. $\lvert{\uparrow_x}\rangle$와 $\lvert{\downarrow_x}\rangle$를 $(\lvert+\rangle\pm\lvert-\rangle)/\sqrt2$로 쓰면 뒤의 두 항은 $\sigma_z$가 된다. 즉 $H=a(\sigma_x+\sigma_z)=\sqrt2\,a\,\boldsymbol\sigma\cdot\hat{\mathbf n}$이고 $\hat{\mathbf n}=(\hat{\mathbf x}+\hat{\mathbf z})/\sqrt2$이다. $\boldsymbol\sigma\cdot\hat{\mathbf n}$의 eigenvalue는 언제나 $\pm1$이므로 에너지는 $\pm\sqrt2\,a$이다.

</details>

---

### 문제 3

> Consider an electron subjected to a uniform, time-independent magnetic field of magnitude $B$ directed along the $z$-axis. The Hamiltonian is given by
>
> $$H=\omega S_z,\tag{eq. 03}$$
>
> where $\omega\equiv eB/mc$.
>
> At $t=0$, the electron is prepared in an eigenstate of $S_x$ with eigenvalue $\hbar/2$.
>
> (a) Derive the Heisenberg equations of motion for the time-dependent spin operators $S_x(t)$, $S_y(t)$ and $S_z(t)$.
>
> (b) Solve these equations to obtain the explicit time dependence of $S_x(t)$, $S_y(t)$ and $S_z(t)$.
>
> (c) Calculate the expectation value $\langle S_x(t)\rangle$ as a function of time.
{: .note-stmt}

크기가 $B$이고 $z$축을 향하는 균일한 자기장 속에 전자가 있다. 자기장은 시간에 따라 변하지 않는다. Hamiltonian은 다음과 같다.

$$H=\omega S_z\tag{eq. 03}$$

여기서 $\omega\equiv eB/mc$이다. $t=0$에서 전자는 $S_x$의 eigenvalue가 $\hbar/2$인 eigenstate에 있다.

(a) 시간에 따라 변하는 spin operator $S_x(t)$, $S_y(t)$, $S_z(t)$의 Heisenberg equation of motion(하이젠베르크 운동방정식)을 유도하라.

(b) 이 방정식을 풀어 $S_x(t)$, $S_y(t)$, $S_z(t)$를 시간의 함수로 구하라.

(c) Expectation value(기댓값) $\langle S_x(t)\rangle$를 시간의 함수로 구하라.

<details class="qm-sol" markdown="1">
<summary>풀이 1</summary>

In SI unit,

$$\mathcal H=\frac{eB}mS_z=\omega S_z=\frac{eB}{2m}\hbar\sigma_z$$

Initial state ⇒

$$|+\rangle=|{\uparrow_x}\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}\quad\text{at }t=0$$

(a) In Schrödinger picture, $r$ is random axis.

$$\begin{aligned}&\to\langle\psi(t)|\mathbb S_r|\psi(t)\rangle_S\\[5pt]&=\langle\psi|e^{+i\mathcal Ht/\hbar}\,\mathbb S_r\,e^{-i\mathcal Ht/\hbar}|\psi\rangle\\[5pt]&=\langle\psi|\,\mathbb S_r(t)\,|\psi\rangle_H\;;\;\text{Heisenberg picture}\end{aligned}$$

$$\begin{aligned}\frac d{dt}\langle\mathbb S_r(t)\rangle&=\langle\psi|\Big[e^{+i\mathcal Ht/\hbar}\cdot\frac{i\mathcal H}\hbar\,\mathbb S_r\,e^{-i\mathcal Ht/\hbar}\\[5pt]&\quad{}+e^{i\mathcal Ht/\hbar}\,\frac{\partial\mathbb S_r}{\partial t}\,e^{-i\mathcal Ht/\hbar}\\[5pt]&\quad{}+e^{i\mathcal Ht/\hbar}\,\mathbb S_r\cdot\left(-\frac{i\mathcal H}\hbar\right)e^{-i\mathcal Ht/\hbar}\Big]|\psi\rangle\\[5pt]&=\frac i\hbar\langle[\mathcal H,\mathbb S_r(t)]\rangle+\cancelto{0}{\left\langle\frac{\partial\mathbb S_r}{\partial t}(t)\right\rangle}\end{aligned}$$

∵ $\mathbb S_r$ is not explict function of $t$.

∴ Heisenberg eq. :

$$\frac d{dt}\mathbb S_r(t)=\frac i\hbar[\mathcal H,S_r(t)]$$

$$\begin{aligned}\therefore\frac d{dt}S_x(t)&=\frac i\hbar[\mathcal H,S_x(t)]\\[5pt]&=\frac i{\cancel\hbar}\cdot\frac{eB}{2m}\hbar\cdot\frac{\cancel\hbar}2[\sigma_z,\sigma_x(t)]\\[5pt]&=i\frac{e\hbar}{4m}B[\sigma_z,\sigma_x(t)]\end{aligned}$$

$$\frac d{dt}S_y(t)=\frac i\hbar[\mathcal H,S_y(t)]=i\frac{e\hbar}{4m}B[\sigma_z,\sigma_y(t)]$$

$$\frac d{dt}S_z(t)=\frac i\hbar[\mathcal H,S_z(t)]=i\frac{e\hbar}{4m}B[\sigma_z,\sigma_z(t)]$$

(b)

$$\begin{aligned}{}[\sigma_z,\sigma_x(t)]&=[\sigma_z,\,e^{+i\mathcal Ht/\hbar}\sigma_xe^{-i\mathcal Ht/\hbar}]\\[5pt]&=e^{+i\mathcal Ht/\hbar}\sigma_x\cancelto{0}{[\sigma_z,\,e^{-i\mathcal Ht/\hbar}]}\\[5pt]&\quad{}+e^{+i\mathcal Ht/\hbar}[\sigma_z,\sigma_x]e^{-i\mathcal Ht/\hbar}\\[5pt]&\quad{}+\cancelto{0}{[\sigma_z,\,e^{+i\mathcal Ht/\hbar}]}\sigma_xe^{-i\mathcal Ht/\hbar}\\[5pt]&=2i\,\sigma_y(t)\end{aligned}$$

$$\frac d{dt}S_x(t)=i^2\frac{e\hbar}{2m}B\,\sigma_y(t)=i^2\frac{eB}mS_y(t)=-\omega S_y(t)$$

$$\frac d{dt}S_y(t)=i\frac{e\hbar}{4m}B[-2i\,\sigma_x(t)]=\omega S_x(t)$$

$$\frac{d^2}{dt^2}S_x(t)=\frac d{dt}[-\omega S_y(t)]=-\omega\cdot[+\omega S_x(t)]=-\omega^2S_x(t)$$

$$\therefore S_x(t)=A\cos(\omega t)+B\sin(\omega t)$$

(∵ $S_x(t=0)=S_x$ ⇒ <span class="sol-wrong">$B=0$</span>, $A=S_x$)

$$\bbox[#000, 6px, border: 1px solid #8b93a5]{S_x(t)=S_x\cos(\omega t)}$$

$$\frac d{dt}S_x(t)=-S_x\sin(\omega t)\cdot\omega=-\omega S_y(t)$$

$$\bbox[#000, 6px, border: 1px solid #8b93a5]{\therefore S_y(t)=+S_x\sin(\omega t)}$$

$$\frac d{dt}S_z(t)=0\quad\because[\sigma_z,\sigma_z(t)]=0$$

$$\therefore S_z(t)=S_z$$

↳ $\langle S_z(0)\rangle=\langle S_z\rangle=0$

(c)

$$\begin{aligned}&\langle+|S_x(t)|+\rangle\\[5pt]&=\cos(\omega t)\,\langle+|S_x|+\rangle\\[5pt]&=\cos(\omega t)\times\frac\hbar2=\frac\hbar2\cos\left[\frac{eB}mt\right]\end{aligned}$$

$$|\psi(t)\rangle=\frac1{\sqrt2}e^{-i\frac{e\hbar}{2m}Bt/\hbar}|{\uparrow}\rangle+\frac1{\sqrt2}e^{+i\frac{e\hbar}{2m}Bt/\hbar}|{\downarrow}\rangle$$

$$\begin{aligned}\langle S_x\rangle&=\frac\hbar4\begin{pmatrix}e^{+i\frac{e\hbar}{2m}Bt/\hbar}&e^{-i\frac{e\hbar}{2m}Bt/\hbar}\end{pmatrix}\\[5pt]&\quad\times\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}e^{-i\frac{e\hbar}{2m}Bt/\hbar}\\e^{+i\frac{e\hbar}{2m}Bt/\hbar}\end{pmatrix}\end{aligned}$$

$$=\frac\hbar4\begin{pmatrix}e^{+i\frac{e\hbar}{2m}Bt/\hbar}&e^{-i\frac{e\hbar}{2m}Bt/\hbar}\end{pmatrix}\bbox[#000, 6px, border: 1px solid #8b93a5]{\begin{pmatrix}e^{+i\frac{e\hbar}{2m}Bt}\\e^{-i\frac{e\hbar}{2m}Bt}\end{pmatrix}}$$

$$=\frac\hbar4\left[e^{i\left(\frac{e\hbar}m\right)Bt/\hbar}+e^{-i\left(\frac{e\hbar}m\right)Bt/\hbar}\right]$$

$$=\frac\hbar2\cos\left[\left(\frac{e\hbar}m\right)Bt/\hbar\right]$$

$$=\frac\hbar2\cos\left(\frac{eB}mt\right)$$

∴ Schrödinger picture − Heisenberg picture 결과 일치.

</details>

<details class="qm-sol" markdown="1">
<summary>풀이 2</summary>

Heisenberg picture(하이젠베르크 묘사)에서는 state ket이 그대로 있고 operator가 시간에 따라 변한다. 필요한 식은 다음 두 가지이다.

$$S_i(t)=e^{iHt/\hbar}\,S_i\,e^{-iHt/\hbar},\qquad\frac{dS_i(t)}{dt}=\frac1{i\hbar}\left[S_i(t),\,H\right]$$

$S_i$는 $t=0$에서의 operator이다. 문제의 $e$는 전자의 전하의 크기이고, 따라서 $\omega\gt0$이다.

**(a) Equation of motion**

$H=\omega S_z$는 $e^{-iHt/\hbar}$와 commute하므로 $S_z(t)=S_z$이고, $H=\omega S_z(t)$로 써도 된다. 또한 세 operator가 같은 unitary operator로 함께 변하므로 같은 시각의 commutation relation(교환 관계)은 변하지 않는다.

$$[S_x(t),\,S_z(t)]=-i\hbar S_y(t),\qquad[S_y(t),\,S_z(t)]=i\hbar S_x(t)$$

이를 운동방정식에 넣는다.

$$\frac{dS_x(t)}{dt}=\frac\omega{i\hbar}\left[S_x(t),\,S_z(t)\right]=-\omega S_y(t)$$

$$\frac{dS_y(t)}{dt}=\frac\omega{i\hbar}\left[S_y(t),\,S_z(t)\right]=\omega S_x(t)$$

$$\frac{dS_z(t)}{dt}=\frac\omega{i\hbar}\left[S_z(t),\,S_z(t)\right]=0$$

$$\bbox[6px, border: 2px solid currentColor]{\frac{dS_x}{dt}=-\omega S_y,\quad\frac{dS_y}{dt}=\omega S_x,\quad\frac{dS_z}{dt}=0}$$

**(b) 시간에 따른 변화**

$S_x(t)$와 $S_y(t)$의 식은 서로 얽혀 있다. $S_\pm(t)=S_x(t)\pm iS_y(t)$로 묶으면 둘로 나뉜다.

$$\frac{dS_\pm}{dt}=-\omega S_y\pm i\omega S_x=\pm i\omega\,(S_x\pm iS_y)=\pm i\omega S_\pm$$

$$S_\pm(t)=e^{\pm i\omega t}\,S_\pm(0)=(\cos\omega t\pm i\sin\omega t)(S_x\pm iS_y)$$

$S_x(t)$는 두 식을 더해 2로 나눈 것이고, $S_y(t)$는 $S_+(t)$에서 $S_-(t)$를 빼고 $2i$로 나눈 것이다.

$$\bbox[6px, border: 2px solid currentColor]{\begin{aligned}S_x(t)&=S_x\cos\omega t-S_y\sin\omega t\\[5pt]S_y(t)&=S_y\cos\omega t+S_x\sin\omega t\\[5pt]S_z(t)&=S_z\end{aligned}}$$

시간으로 두 번 미분하여 $d^2S_x/dt^2=-\omega^2S_x$로 풀어도 된다. 이때는 초기조건이 두 개 필요하다. $S_x(0)=S_x$가 $\cos\omega t$의 계수를 정하고, $t=0$에서의 미분 $dS_x/dt=-\omega S_y$가 $\sin\omega t$의 계수 $-S_y$를 정한다.

**(c) Expectation value**

Heisenberg picture의 state ket은 언제나 처음의 $\lvert S_x;+\rangle=(\lvert+\rangle+\lvert-\rangle)/\sqrt2$이다. 이 state에서 $\langle S_x\rangle=\hbar/2$이다. $S_y$는 $\lvert+\rangle$와 $\lvert-\rangle$를 잇는 두 matrix element가 $-i\hbar/2$와 $+i\hbar/2$이므로, 계수가 같은 이 state에서는 서로 지워져 $\langle S_y\rangle=0$이다. 따라서 (b)의 식에서 $S_x$ 항만 남는다.

$$\bbox[6px, border: 2px solid currentColor]{\langle S_x(t)\rangle=\frac\hbar2\cos\omega t=\frac\hbar2\cos\left(\frac{eB}{mc}t\right)}$$

<div class="lanote-fig"><figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 262" width="100%" role="img" aria-label="그림 1. B의 방향(+z)에서 내려다본 ⟨S⟩(왼쪽)와 두 성분의 시간 변화(오른쪽). ⟨S⟩는 +x에서 출발하여 시계 반대 방향으로 돌고, 파란색과 주황색 성분이 각각 cos ωt와 sin ωt를 따른다. (직접 그림)" style="max-width:480px;height:auto;display:block;margin:0 auto;font-family:inherit;overflow:visible">
<defs><marker id="ah-gqm-r1-3-currentColor" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0.6 L10,5 L0,9.4 z" fill="currentColor"/></marker></defs>
<polyline points="12.0,139.0 209.4,139.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-gqm-r1-3-currentColor)"/>
<polyline points="96.0,226.5 96.0,48.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.60" fill="none" marker-end="url(#ah-gqm-r1-3-currentColor)"/>
<text x="189.8" y="161.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5">⟩</tspan></text>
<text x="86.0" y="58.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan><tspan dy="-4.5">⟩</tspan></text>
<polyline points="166.0,139.0 165.8,134.1 165.3,129.3 164.5,124.4 163.3,119.7 161.8,115.1 159.9,110.5 157.8,106.1 155.4,101.9 152.6,97.9 149.6,94.0 146.4,90.4 142.8,87.0 139.1,83.8 135.1,81.0 131.0,78.4 126.7,76.1 122.2,74.1 117.6,72.4 112.9,71.1 108.2,70.1 103.3,69.4 98.4,69.0 93.6,69.0 88.7,69.4 83.8,70.1 79.1,71.1 74.4,72.4 69.8,74.1 65.3,76.1 61.0,78.4 56.9,81.0 52.9,83.8 49.2,87.0 45.6,90.4 42.4,94.0 39.4,97.9 36.6,101.9 34.2,106.1 32.1,110.5 30.2,115.1 28.7,119.7 27.5,124.4 26.7,129.3 26.2,134.1 26.0,139.0 26.2,143.9 26.7,148.7 27.5,153.6 28.7,158.3 30.2,162.9 32.1,167.5 34.2,171.9 36.6,176.1 39.4,180.1 42.4,184.0 45.6,187.6 49.2,191.0 52.9,194.2 56.9,197.0 61.0,199.6 65.3,201.9 69.8,203.9 74.4,205.6 79.1,206.9 83.8,207.9 88.7,208.6 93.6,209.0 98.4,209.0 103.3,208.6 108.2,207.9 112.9,206.9 117.6,205.6 122.2,203.9 126.7,201.9 131.0,199.6 135.1,197.0 139.1,194.2 142.8,191.0 146.4,187.6 149.6,184.0 152.6,180.1 155.4,176.1 157.8,171.9 159.9,167.5 161.8,162.9 163.3,158.3 164.5,153.6 165.3,148.7 165.8,143.9 166.0,139.0" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" stroke-dasharray="5 4"/>
<polyline points="131.0,139.0 131.0,78.4" stroke="#3987e5" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="3 4"/>
<polyline points="96.0,78.4 131.0,78.4" stroke="#d95926" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-dasharray="3 4"/>
<polyline points="96.0,139.0 131.0,139.0" stroke="#3987e5" stroke-width="4.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="96.0,139.0 96.0,78.4" stroke="#d95926" stroke-width="4.0" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="96.0,139.0 131.0,78.4" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" marker-end="url(#ah-gqm-r1-3-currentColor)"/>
<polyline points="119.8,139.0 119.8,138.0 119.7,136.9 119.6,135.9 119.4,134.9 119.2,133.8 119.0,132.8 118.7,131.8 118.4,130.9 118.0,129.9 117.6,128.9 117.1,128.0 116.6,127.1 116.1,126.2 115.5,125.3 114.9,124.5 114.2,123.7 113.5,122.9 112.8,122.2 112.1,121.5 111.3,120.8 110.5,120.1 109.7,119.5 108.8,118.9 107.9,118.4" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="128.9" y="127.1" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
<text x="139.0" y="72.4" fill="currentColor" font-size="16" font-weight="700" text-anchor="start" opacity="1.00"><tspan>⟨</tspan><tspan font-weight="700">S</tspan><tspan>⟩</tspan></text>
<polyline points="276.0,132.0 464.2,132.0" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-r1-3-currentColor)"/>
<polyline points="276.0,209.0 276.0,44.5" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round" opacity="0.70" fill="none" marker-end="url(#ah-gqm-r1-3-currentColor)"/>
<polyline points="276.0,62.0 277.9,62.2 279.7,62.7 281.6,63.5 283.5,64.7 285.3,66.2 287.2,68.1 289.1,70.2 290.9,72.6 292.8,75.4 294.7,78.4 296.5,81.6 298.4,85.2 300.3,88.9 302.1,92.9 304.0,97.0 305.9,101.3 307.7,105.8 309.6,110.4 311.5,115.1 313.3,119.8 315.2,124.7 317.1,129.6 318.9,134.4 320.8,139.3 322.7,144.2 324.5,148.9 326.4,153.6 328.3,158.2 330.1,162.7 332.0,167.0 333.9,171.1 335.7,175.1 337.6,178.8 339.5,182.4 341.3,185.6 343.2,188.6 345.1,191.4 346.9,193.8 348.8,195.9 350.7,197.8 352.5,199.3 354.4,200.5 356.3,201.3 358.1,201.8 360.0,202.0 361.9,201.8 363.7,201.3 365.6,200.5 367.5,199.3 369.3,197.8 371.2,195.9 373.1,193.8 374.9,191.4 376.8,188.6 378.7,185.6 380.5,182.4 382.4,178.8 384.3,175.1 386.1,171.1 388.0,167.0 389.9,162.7 391.7,158.2 393.6,153.6 395.5,148.9 397.3,144.2 399.2,139.3 401.1,134.4 402.9,129.6 404.8,124.7 406.7,119.8 408.5,115.1 410.4,110.4 412.3,105.8 414.1,101.3 416.0,97.0 417.9,92.9 419.7,88.9 421.6,85.2 423.5,81.6 425.3,78.4 427.2,75.4 429.1,72.6 430.9,70.2 432.8,68.1 434.7,66.2 436.5,64.7 438.4,63.5 440.3,62.7 442.1,62.2 444.0,62.0" stroke="#3987e5" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="276.0,132.0 277.9,127.1 279.7,122.3 281.6,117.4 283.5,112.7 285.3,108.1 287.2,103.5 289.1,99.1 290.9,94.9 292.8,90.9 294.7,87.0 296.5,83.4 298.4,80.0 300.3,76.8 302.1,74.0 304.0,71.4 305.9,69.1 307.7,67.1 309.6,65.4 311.5,64.1 313.3,63.1 315.2,62.4 317.1,62.0 318.9,62.0 320.8,62.4 322.7,63.1 324.5,64.1 326.4,65.4 328.3,67.1 330.1,69.1 332.0,71.4 333.9,74.0 335.7,76.8 337.6,80.0 339.5,83.4 341.3,87.0 343.2,90.9 345.1,94.9 346.9,99.1 348.8,103.5 350.7,108.1 352.5,112.7 354.4,117.4 356.3,122.3 358.1,127.1 360.0,132.0 361.9,136.9 363.7,141.7 365.6,146.6 367.5,151.3 369.3,155.9 371.2,160.5 373.1,164.9 374.9,169.1 376.8,173.1 378.7,177.0 380.5,180.6 382.4,184.0 384.3,187.2 386.1,190.0 388.0,192.6 389.9,194.9 391.7,196.9 393.6,198.6 395.5,199.9 397.3,200.9 399.2,201.6 401.1,202.0 402.9,202.0 404.8,201.6 406.7,200.9 408.5,199.9 410.4,198.6 412.3,196.9 414.1,194.9 416.0,192.6 417.9,190.0 419.7,187.2 421.6,184.0 423.5,180.6 425.3,177.0 427.2,173.1 429.1,169.1 430.9,164.9 432.8,160.5 434.7,155.9 436.5,151.3 438.4,146.6 440.3,141.7 442.1,136.9 444.0,132.0" stroke="#d95926" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<polyline points="272.0,62.0 280.0,62.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="268.0" y="67.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">ħ/2</text>
<polyline points="272.0,202.0 280.0,202.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="268.0" y="207.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="end" opacity="1.00">−ħ/2</text>
<polyline points="444.0,128.0 444.0,136.0" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" opacity="0.80" fill="none"/>
<text x="447.0" y="154.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00">2π</text>
<text x="452.0" y="118.0" fill="currentColor" font-size="16" font-weight="400" text-anchor="start" opacity="1.00"><tspan font-style="italic">ωt</tspan></text>
<text x="409.7" y="50.0" fill="#3987e5" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">x</tspan><tspan dy="-4.5">⟩</tspan></text>
<text x="322.8" y="50.0" fill="#d95926" font-size="16" font-weight="700" text-anchor="middle" opacity="1.00"><tspan>⟨</tspan><tspan font-style="italic">S</tspan><tspan dy="4.5" font-size="11.5" font-style="italic">y</tspan><tspan dy="-4.5">⟩</tspan></text>
</svg>
<figcaption><b>그림 1.</b> <i>B</i>의 방향(+<i>z</i>)에서 내려다본 ⟨<b>S</b>⟩(왼쪽)와 두 성분의 시간 변화(오른쪽). ⟨<b>S</b>⟩는 +<i>x</i>에서 출발하여 시계 반대 방향으로 돌고, 파란색과 주황색 성분이 각각 cos <i>ωt</i>와 sin <i>ωt</i>를 따른다. (직접 그림)</figcaption>
</figure></div>

**확인**

- 나머지 성분: 같은 방법으로 $\langle S_y(t)\rangle=\frac\hbar2\sin\omega t$, $\langle S_z(t)\rangle=0$을 얻는다. $\langle\mathbf S\rangle$는 길이 $\hbar/2$를 유지하면서 $z$축 둘레를 각속도 $\omega$로 돈다(그림 1).
- 측정값: $S_x^2=S_y^2=\hbar^2/4$이고 $S_xS_y+S_yS_x=0$이므로 $S_x(t)^2=\frac{\hbar^2}4(\cos^2\omega t+\sin^2\omega t)=\frac{\hbar^2}4$이다. 즉 어느 시각에 재도 나오는 값은 $\pm\hbar/2$이고, 변하는 것은 두 값이 나올 확률이다.
- Schrödinger picture(슈뢰딩거 묘사): $\lvert\pm\rangle$의 에너지는 $\pm\hbar\omega/2$이므로 $t$에서의 ket은 $(e^{-i\omega t/2}\lvert+\rangle+e^{+i\omega t/2}\lvert-\rangle)/\sqrt2$이다. 이 ket으로 $S_x$의 expectation value를 구하면 $\frac\hbar4(e^{i\omega t}+e^{-i\omega t})=\frac\hbar2\cos\omega t$로 같은 결과가 나온다.

</details>

---

← 이전 · [Chapter 3 연습문제](/g/lphr6svo0euh/ch3-ex/) ｜ [전체 목차](/g/lphr6svo0euh/) ｜ [참고 문제 2](/g/lphr6svo0euh/ref-2/) · 다음 →
{: .notice--primary}
