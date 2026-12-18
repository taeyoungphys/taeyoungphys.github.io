---
title: "대학원 양자역학 — 참고 문제 2"
excerpt: "직접 풀어볼 세 문제."
subject: "대학원 양자역학"
order: 902
kind: exercise
---

<!-- 원고 documents/02_대학원_양자역학/25_ref-2_참고_문제_2.md 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->

### 문제 1

> A particle of mass $m$ is subject to a one-dimensional simple harmonic oscillator potential, so that the Hamiltonian is
>
> $$H=\frac{p^2}{2m}+\frac12m\omega^2x^2.$$
>
> At $t=0$ the state vector is given by
>
> $$|\alpha,t=0\rangle=\exp\left(-\frac{ipa}\hbar\right)|0\rangle,$$
>
> where $p$ is the momentum operator, $a$ is a real number with the dimension of length, and $\lvert0\rangle$ is the ground state of the oscillator, for which $\langle x\rangle=0=\langle p\rangle$.
>
> (a) Write down the Heisenberg equations of motion for the operators $x(t)$ and $p(t)$, and solve them to express $x(t)$ and $p(t)$ in terms of $x(0)$ and $p(0)$.
>
> (b) Show that
>
> $$\exp\left(\frac{ipa}\hbar\right)x\exp\left(-\frac{ipa}\hbar\right)=x+a.$$
>
> (c) Using the Heisenberg picture, evaluate the expectation values $\langle x\rangle$ and $\langle p\rangle$ for $t\ge0$.
{: .note-stmt}

질량이 $m$인 입자가 1차원 simple harmonic oscillator(단순 조화진동자) 퍼텐셜 속에 있어서 Hamiltonian(해밀토니언)이 다음과 같다.

$$H=\frac{p^2}{2m}+\frac12m\omega^2x^2$$

$t=0$에서 state vector(상태벡터)는 다음과 같다.

$$|\alpha,t=0\rangle=\exp\left(-\frac{ipa}\hbar\right)|0\rangle$$

여기서 $p$는 운동량 operator(연산자)이고 $a$는 길이의 차원을 가진 실수이다. $\lvert0\rangle$은 oscillator의 ground state(바닥상태)이고, 이 state(상태)에서 $\langle x\rangle=0=\langle p\rangle$이다.

(a) Operator $x(t)$와 $p(t)$의 Heisenberg equation of motion(하이젠베르크 운동방정식)을 쓰고, 이를 풀어 $x(t)$와 $p(t)$를 $x(0)$와 $p(0)$으로 나타내라.

(b) 다음을 보여라.

$$\exp\left(\frac{ipa}\hbar\right)x\exp\left(-\frac{ipa}\hbar\right)=x+a$$

(c) Heisenberg picture(하이젠베르크 묘사)를 이용하여 $t\ge0$에서 expectation value(기댓값) $\langle x\rangle$와 $\langle p\rangle$를 구하라.

---

### 문제 2

> A particle of mass $m$ in one dimension is trapped between two rigid walls:
>
> $$V(x)=\begin{cases}0&\text{for }0\lt x\lt L,\\\infty&\text{for }x\lt0,\;x\gt L.\end{cases}$$
>
> At $t=0$ the particle is known to be exactly at $x=L/2$ with certainty.
>
> (a) Write down the normalized energy eigenfunctions $u_n(x)$ and the energy eigenvalues $E_n$ $(n=1,2,3,\ldots)$.
>
> (b) Find the expansion coefficients $c_n$ of the initial state in terms of the energy eigenfunctions, and hence the relative probabilities for the particle to be found in the various energy eigenstates.
>
> (c) Write down the wave function $\psi(x,t)$ for $t\ge0$.
{: .note-stmt}

질량이 $m$인 1차원 입자가 단단한 두 벽 사이에 갇혀 있다.

$$V(x)=\begin{cases}0&(0\lt x\lt L)\\\infty&(x\lt0,\;x\gt L)\end{cases}$$

$t=0$에서 입자가 정확히 $x=L/2$에 있다는 것이 확실하게 알려져 있다.

(a) Normalize(정규화)된 에너지 eigenfunction(고유함수) $u_n(x)$와 에너지 eigenvalue(고윳값) $E_n$을 써라 $(n=1,2,3,\ldots)$.

(b) 처음 state를 에너지 eigenfunction으로 전개할 때의 계수 $c_n$을 구하고, 이로부터 입자가 여러 에너지 eigenstate(고유상태)에서 발견될 상대적인 확률을 구하라.

(c) $t\ge0$에서의 wave function(파동함수) $\psi(x,t)$를 써라.

---

### 문제 3

> Consider a spin 1 system ($j=1$). Work in the $J_z$ basis spanned by the kets $\lvert+\rangle\equiv\lvert1,1\rangle$, $\lvert0\rangle\equiv\lvert1,0\rangle$, and $\lvert-\rangle\equiv\lvert1,-1\rangle$.
>
> (a) Construct the matrix representations of the operators $J_x$ and $J_y$ in this basis. You may use
>
> $$J_\pm|j,m\rangle=\hbar\sqrt{(j\mp m)(j\pm m+1)}\,|j,m\pm1\rangle,$$
>
> where $J_\pm=J_x\pm iJ_y$.
>
> (b) Find the eigenvalues and the three corresponding normalized eigenstates of $J_x$ in terms of $\lvert+\rangle$, $\lvert0\rangle$, and $\lvert-\rangle$.
>
> (c) Find the eigenvalues and the three corresponding normalized eigenstates of $J_y$ in terms of $\lvert+\rangle$, $\lvert0\rangle$, and $\lvert-\rangle$.
{: .note-stmt}

Spin(스핀) 1인 계($j=1$)를 생각하자. Ket(켓) $\lvert+\rangle\equiv\lvert1,1\rangle$, $\lvert0\rangle\equiv\lvert1,0\rangle$, $\lvert-\rangle\equiv\lvert1,-1\rangle$로 이루어진 $J_z$ basis(기저)를 사용하라.

(a) 이 basis에서 operator $J_x$와 $J_y$의 matrix representation(행렬 표현)을 구하라. 다음 식을 써도 된다.

$$J_\pm|j,m\rangle=\hbar\sqrt{(j\mp m)(j\pm m+1)}\,|j,m\pm1\rangle$$

여기서 $J_\pm=J_x\pm iJ_y$이다.

(b) $J_x$의 eigenvalue와 이에 대응하는 normalize된 eigenstate 세 개를 구하고, eigenstate를 $\lvert+\rangle$, $\lvert0\rangle$, $\lvert-\rangle$로 나타내라.

(c) $J_y$의 eigenvalue와 이에 대응하는 normalize된 eigenstate 세 개를 구하고, eigenstate를 $\lvert+\rangle$, $\lvert0\rangle$, $\lvert-\rangle$로 나타내라.

---

← 이전 · [참고 문제 1](/g/lphr6svo0euh/ref-1/) ｜ [전체 목차](/g/lphr6svo0euh/)
{: .notice--primary}
