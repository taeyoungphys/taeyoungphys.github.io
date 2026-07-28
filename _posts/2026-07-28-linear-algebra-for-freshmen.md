---
title: "1학년을 위한 선형대수 노트"
excerpt: "선형대수를 수강하지 않은 1학년이 양자정보 여름학교에 가기 전에 읽는 최소한의 선형대수 — R^2의 직관에서 C^n과 Dirac notation까지."
date: 2026-07-28
categories: [notes]
tags: [선형대수, 양자정보, 여름학교, 복소벡터공간, Dirac-notation, 텐서곱]
toc: true
toc_sticky: true
---

## 이 노트를 읽는 법

이 노트는 선형대수를 한 번도 수강하지 않은 상태에서 양자정보 여름학교에 가는 사람을 위해 쓰였다. 목표는 선형대수를 "다 아는 것"이 아니다. **여름학교에서 어떤 기호를 만났을 때 당황하지 않는 것**이다. 그것만 해도 충분하다.

각 절에는 다음과 같이 등급이 붙어 있다.

| 등급 | 의미 |
|---|---|
| ★★★ | 여름학교 가기 전에 반드시 읽을 것 |
| ★★ | 학교에서 관련 내용이 나오면 그때 다시 볼 것 |
| ★ | 여유가 될 때, 또는 참고용 |

**★★★만 읽어도 된다.** 시간이 없다면 ★★와 ★는 과감히 건너뛰고, 필요해질 때 돌아오면 된다.

노트는 두 부분으로 나뉜다.

- **Part I**은 실수 공간 $\mathbb{R}^2$에서 벡터공간과 변환이 무엇인지에 대한 **감각**을 잡는 데 목적이 있다. 그림이 많고 계산이 적다.
- **Part II**는 무대를 복소수 공간 $\mathbb{C}^n$으로 옮겨 양자정보에서 실제로 쓰는 표기와 계산을 다룬다. 그림이 적고 **손으로 하는 계산이 많다.**

두 부분 사이에는 **Bridge**라는 짧은 장이 있다. Part I에서 만든 직관 중 무엇이 살아남고 무엇이 죽는지를 정리한 곳으로, 이 노트에서 가장 중요한 페이지다.

각 장 끝에는 연습문제가 있다. **반드시 손으로 풀기 바란다.** 해답은 부록 A에 있다. 읽기만 해서는 절대 손에 붙지 않는 종류의 내용이다.

---

### 0장. 시작하기 전에

#### 0.1 자기점검 체크리스트 ★★★

아래 질문에 답할 수 있다면 이 노트의 목적은 달성된 것이다. 지금은 하나도 몰라도 정상이다. 다 읽은 뒤 다시 돌아와서 확인해보자.

1. $\|1+i\|^2$은 얼마인가?
2. 기저(basis)를 바꾸면 벡터 자체가 바뀌는가?
3. 행렬의 첫 번째 열은 무엇을 의미하는가?
4. $\det A = 0$이라는 것은 이 변환에 대해 무엇을 말해주는가?
5. 고유벡터(eigenvector)의 정의를 정확히 말할 수 있는가? "크기만 변하는 벡터"는 왜 부정확한가?
6. $\lvert\psi\rangle\langle\phi\rvert$는 스칼라인가, 벡터인가, 행렬인가?
7. $\sum_i \lvert i\rangle\langle i\rvert = \mathbb{1}$은 무슨 뜻이며, 언제 쓰는가?
8. Hermitian과 unitary는 각각 물리적으로 무엇에 대응하는가?
9. $XZ$와 $ZX$는 같은가?
10. $\mathbb{C}^2 \otimes \mathbb{C}^2$의 차원은 얼마인가? 왜 $4$이지 $2$가 아닌가?

#### 0.2 복소수 워밍업 ★★★

이 절은 **강의 전에 읽고 올 것.** 여기서 막히면 뒤가 전부 무너진다. 이미 아는 내용이라면 30초 만에 훑고 넘어가도 좋다.

복소수 $z = a + bi$ ($a, b \in \mathbb{R}$, $i^2 = -1$)에 대해 다음을 정의한다.

**켤레복소수 (complex conjugate)**

$$z^* = a - bi$$

즉 $i$의 부호만 뒤집는다. 물리에서는 $\bar{z}$ 대신 $z^\*$를 주로 쓴다.

**절댓값의 제곱 (modulus squared)**

$$|z|^2 = z^* z = (a-bi)(a+bi) = a^2 + b^2$$

여기서 결정적으로 중요한 사실이 하나 있다. $z^2$은 음수가 될 수도 있지만($i^2 = -1$), **$z^\*z$는 절대로 음수가 되지 않는다.** 항상 0 이상의 실수다. 이 성질 하나 때문에 앞으로 우리는 켤레를 취하는 연산을 온갖 곳에 끼워 넣게 된다. 확률은 음수일 수 없기 때문이다.

**극형식 (polar form)과 오일러 공식 (Euler's formula)**

$$e^{i\theta} = \cos\theta + i\sin\theta$$

이 식은 $e^x$, $\cos x$, $\sin x$의 Taylor 급수를 각각 써놓고 비교하면 바로 나온다. 미적분학에서 배운 내용이므로 여기서 유도는 생략한다.

임의의 복소수는 다음과 같이 쓸 수 있다.

$$z = r e^{i\theta}, \qquad r = |z| \ge 0, \quad \theta \in \mathbb{R}$$

$r$을 **크기(magnitude)**, $\theta$를 **위상(phase)**이라 부른다. 복소수를 "크기와 각도를 가진 화살표"로 생각하면 편하다.

**앞으로 계속 쓸 사실들**

| 성질 | 식 |
|---|---|
| 지수함수의 크기 | $\|e^{i\theta}\| = 1$ (모든 실수 $\theta$에 대해) |
| 켤레 | $(e^{i\theta})^\* = e^{-i\theta}$ |
| 곱의 켤레 | $(zw)^\* = z^\* w^\*$ |
| 합의 켤레 | $(z+w)^\* = z^\* + w^\*$ |
| 실수 판정 | $z^\* = z \iff z$는 실수 |
| 특수값 | $e^{i\pi} = -1$, $\quad e^{i\pi/2} = i$ |

$\|e^{i\theta}\| = 1$은 특히 자주 쓴다. **위상만 바꾸는 것은 크기를 전혀 바꾸지 않는다.** 이 사실이 양자역학 전체를 관통한다.

#### 연습문제 0

**0-1.** $z = 3 + 4i$일 때 $z^\*$와 $\|z\|^2$을 구하라.

**0-2.** $\|a + b\|^2$을 $a^\*, a, b^\*, b$로 전개하라. ($a, b$는 복소수)

**0-3.** $z = 1 + i$를 $re^{i\theta}$ 꼴로 나타내라.

**0-4.** $\frac{1}{\sqrt{2}}(1 + i)$의 크기는 얼마인가?

---

## Part I. 벡터공간과 변환

**무대: 실수 공간 $\mathbb{R}^2$**

Part I의 목적은 계산 연습이 아니라 **관점**을 얻는 것이다. 핵심 문장은 두 개다.

> 1. **기저(basis)는 좌표계의 선택일 뿐이다.** 벡터 자체는 기저와 무관하게 존재한다.
> 2. **행렬은 숫자 표가 아니라 변환(transformation)이다.** 벡터를 다른 벡터로 보내는 함수다.

이 두 문장이 노트 전체를 관통한다. Part II에서 새로운 기호가 쏟아질 텐데, 그때마다 이 두 문장으로 되돌아오면 길을 잃지 않는다.

---

### 1장. 벡터공간

#### 1.1 벡터공간이란 무엇인가 ★★★

고등학교에서 벡터를 "크기와 방향을 가진 화살표"로 배웠을 것이다. 이 정의는 직관적이지만 곧 한계에 부딪힌다. 우리가 앞으로 다룰 벡터는 화살표로 그릴 수 없기 때문이다.

수학에서 벡터의 정의는 훨씬 소박하다.

> **벡터공간 (vector space)이란,** 원소들끼리 **더할 수 있고**, 원소에 **스칼라를 곱할 수 있으며**, 그 결과가 다시 그 집합 안에 남아 있는 집합이다. 그 원소를 **벡터(vector)**라 부른다.

즉 "무엇으로 생겼는가"가 아니라 **"무엇을 할 수 있는가"**로 정의한다.[^1-1] 화살표처럼 생겼는지는 아무 상관이 없다.

[^1-1]: 엄밀하게는 결합법칙, 분배법칙, 항등원과 역원의 존재 등 여덟 개의 공리를 만족해야 한다. 그러나 우리가 다룰 공간들은 전부 자명하게 이 공리들을 만족하므로, 이 노트에서는 나열하지 않는다. 궁금하면 아무 선형대수 교재의 첫 장을 보면 된다.

여기서 "스칼라"란 곱하는 수를 말하는데, 그 수를 어디서 가져오는지에 따라 공간의 성격이 완전히 달라진다.

- 스칼라를 실수 $\mathbb{R}$에서 가져오면 **실벡터공간 (real vector space)**
- 스칼라를 복소수 $\mathbb{C}$에서 가져오면 **복소벡터공간 (complex vector space)**

Part I에서는 실벡터공간을, Part II에서는 복소벡터공간을 다룬다. 이 노트의 전체 구조가 사실 이 한 줄이다.

**예시 1: $\mathbb{R}^n$**

가장 익숙한 예다. 실수 성분 $n$개로 이루어진 벡터들이 모여 있는 벡터공간이다.

$$\mathbb{R}^2 = \left\{ \begin{pmatrix} x \\ y \end{pmatrix} : x, y \in \mathbb{R} \right\}$$

**예시 2: 다항식 공간**

차수가 2 이하인 다항식 전체의 집합을 생각하자.

$$P_2 = \{ a + bx + cx^2 : a, b, c \in \mathbb{R} \}$$

두 다항식을 더하면 여전히 차수 2 이하의 다항식이고, 상수배해도 마찬가지다. 따라서 $P_2$는 벡터공간이며, $1 + 2x$는 어엿한 **벡터**다. 화살표로 그릴 수 없지만 상관없다.

이 예시를 굳이 든 이유가 있다. **함수도 벡터가 될 수 있다**는 사실을 미리 봐두면, 나중에 양자역학에서 파동함수 $\psi(x)$를 벡터라고 부를 때 덜 당황한다.

**예시 3: $\mathbb{C}^n$**

복소수 성분 $n$개로 이루어진 벡터들이 모여 있는 벡터공간이다. **여름학교에서 다룰 공간은 사실상 이것 하나뿐이다.** Part II 전체가 이 공간에 대한 이야기다.

#### 1.2 Span, linear independence, basis ★★★

벡터 몇 개가 주어졌을 때, 그것들을 재료로 만들 수 있는 것이 무엇인지 묻는 것이 이 절의 주제다.

**선형결합 (linear combination)**

벡터 $\vec{v}_1, \ldots, \vec{v}_n$과 스칼라 $a_1, \ldots, a_n$에 대해

$$a_1 \vec{v}_1 + a_2 \vec{v}_2 + \cdots + a_n \vec{v}_n$$

을 이들의 선형결합이라 한다. 벡터공간에서 우리가 할 수 있는 일이 덧셈과 스칼라배뿐이므로, **선형결합은 우리가 할 수 있는 전부**다.

**Span**

$\vec{v}_1, \ldots, \vec{v}_n$의 모든 가능한 선형결합을 모아놓은 집합을 **span**이라 하고 $\text{span}\{\vec{v}_1, \ldots, \vec{v}_n\}$으로 쓴다. "이 재료들로 도달할 수 있는 모든 곳"이다.

예를 들어 $\mathbb{R}^2$에서

$$\text{span}\left\{ \begin{pmatrix} 1 \\ 0 \end{pmatrix} \right\} = x\text{축 전체 (직선)}$$

$$\text{span}\left\{ \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \end{pmatrix} \right\} = \mathbb{R}^2 \text{ 전체 (평면)}$$

**선형독립 (linear independence)**

$$a_1 \vec{v}_1 + \cdots + a_n \vec{v}_n = \vec{0} \implies a_1 = \cdots = a_n = 0$$

즉 **0을 만드는 방법이 자명한 방법(전부 0을 곱하기)밖에 없을 때** 이 벡터들이 선형독립이라 한다.

말이 추상적인데, 뜻은 간단하다. **어느 하나도 나머지로 만들어낼 수 없다**는 것이다. 만약 $\vec{v}_3 = 2\vec{v}_1 - \vec{v}_2$처럼 표현된다면 $2\vec{v}_1 - \vec{v}_2 - \vec{v}_3 = \vec{0}$이 되어 자명하지 않은 방법으로 0이 만들어지므로 선형종속(linearly dependent)이다. 이때 $\vec{v}_3$은 **군더더기**다. 있으나 없으나 span이 같다.

**기저 (basis)와 차원 (dimension)**

> 벡터공간 $V$의 **기저**란, **선형독립이면서 $V$ 전체를 span하는** 벡터들의 모음이다.

두 조건을 각각 읽어보면 이렇다.

- $V$ 전체를 span한다 → **모자라지 않다.** 모든 벡터를 만들 수 있다.
- 선형독립이다 → **남지 않는다.** 군더더기가 하나도 없다.

즉 기저는 **딱 필요한 만큼의 최소 재료**다. 기저에 속한 벡터의 개수를 그 공간의 **차원(dimension)**이라 하며, 놀랍게도 이 개수는 어떤 기저를 고르든 항상 같다.

기저가 주어지면 모든 벡터는 그 기저의 선형결합으로 **유일하게** 표현된다. 이 유일한 계수들이 바로 우리가 흔히 "벡터의 성분"이라 부르는 것이다.

#### 1.3 기저는 좌표계의 선택이다 ★★★

**이 절이 Part I에서 가장 중요하다.** 그리고 Part II의 6장에서 거의 그대로 다시 등장한다.

$\mathbb{R}^2$에서 표준기저 (standard basis)를 잡자.

$$\hat{e}_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad \hat{e}_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$$

어떤 벡터 $\vec{v} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$은 이 기저에서 $\vec{v} = 3\hat{e}_1 + 1\hat{e}_2$로 표현된다. 성분은 $(3, 1)$이다.

이제 다른 기저를 잡아보자.

$$\hat{f}_1 = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}, \qquad \hat{f}_2 = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$$

(45도 기울어진 좌표축이라고 생각하면 된다.) 같은 벡터 $\vec{v}$를 이 기저로 표현하면

$$\vec{v} = \begin{pmatrix} 3 \\ 1 \end{pmatrix} = 2\sqrt{2}\,\hat{f}_1 + \sqrt{2}\,\hat{f}_2$$

성분이 $(2\sqrt{2}, \sqrt{2})$로 완전히 달라졌다.

여기서 반드시 짚고 넘어가야 할 것이 있다.

> **벡터는 하나도 변하지 않았다.** 변한 것은 그것을 기술하는 좌표계뿐이다.

화살표는 그 자리에 그대로 있다. 우리가 자를 다르게 댔을 뿐이다. 성분 $(3,1)$과 $(2\sqrt{2}, \sqrt{2})$는 같은 대상의 서로 다른 **주소**다.

이 관점이 왜 중요한가. 앞으로 우리는 "같은 상태를 다른 기저로 측정한다"는 이야기를 계속 만나게 된다. 그때 상태가 바뀌는 것이 아니라 **우리가 보는 각도가 바뀌는 것**임을 알아야 한다. Part II에서 $\lvert 0\rangle, \lvert 1\rangle$ 기저와 $\lvert +\rangle, \lvert -\rangle$ 기저가 정확히 위의 $\hat{e}$와 $\hat{f}$의 관계에 있다.[^1-2]

[^1-2]: 실제로 $\hat{f}_1, \hat{f}_2$는 Part II의 $\lvert+\rangle, \lvert-\rangle$과 성분이 똑같다. 우연이 아니라 의도적으로 그렇게 골랐다.

> **정리**
> 벡터는 기저와 무관하게 존재한다. 성분(숫자 나열)은 기저를 고른 뒤에야 비로소 의미를 갖는다. **숫자를 벡터라고 착각하지 말 것.**

#### 연습문제 1

**1-1.** $\mathbb{R}^2$에서 $\vec{u} = (1,2)$, $\vec{v} = (2,4)$는 선형독립인가? 이유를 설명하라.

**1-2.** $\vec{w} = (1, 3)$을 위의 $\hat{f}_1, \hat{f}_2$ 기저로 전개하라. 즉 $\vec{w} = a\hat{f}_1 + b\hat{f}_2$인 $a, b$를 구하라.

**1-3.** $\mathbb{R}^3$에서 벡터 4개가 주어졌다. 이들이 선형독립일 수 있는가?

**1-4.** 차수가 2 이하인 다항식 공간 $P_2$의 기저를 하나 제시하고, 차원을 말하라.

---

### 2장. 행렬은 변환이다

#### 2.1 선형변환 ★★★

행렬을 처음 배울 때 대개 "숫자를 네모나게 배열한 것"으로 배운다. 이 관점으로는 행렬 곱셈 규칙이 왜 그렇게 이상하게 생겼는지 영원히 이해할 수 없다. 관점을 바꾸자.

> **행렬은 변환(transformation)이다.** 벡터를 입력받아 다른 벡터를 출력하는 함수다.

$$A: \vec{v} \longmapsto A\vec{v}$$

그런데 아무 함수나 되는 것은 아니고, 다음 성질을 만족하는 함수만 행렬로 표현된다.

$$A(a\vec{v} + b\vec{w}) = a(A\vec{v}) + b(A\vec{w})$$

이 성질을 **선형성 (linearity)**이라 하고, 이를 만족하는 변환을 **선형변환 (linear transformation)** 또는 **선형연산자 (linear operator)**라 부른다.

선형성을 말로 풀면 이렇다. **먼저 섞은 다음 변환하나, 각각 변환한 다음 섞으나 결과가 같다.** 이 성질 덕분에 우리는 엄청난 이득을 본다. 기저벡터가 어디로 가는지만 알면 **모든 벡터가 어디로 가는지 알 수 있기 때문이다.**

#### 2.2 행렬의 열은 기저벡터의 행선지다 ★★★

**이 절의 제목이 이 노트 전체의 중심 문장이다.**

$\mathbb{R}^2$에서 선형변환 $A$가 있다고 하자. 선형성에 의해, 임의의 벡터 $\vec{v} = v_1\hat{e}_1 + v_2\hat{e}_2$에 대해

$$A\vec{v} = v_1 (A\hat{e}_1) + v_2 (A\hat{e}_2)$$

가 성립한다. 즉 $A\hat{e}_1$과 $A\hat{e}_2$, 이 두 개만 알면 끝이다. 그래서 우리는 이 두 벡터를 나란히 적어놓기로 한다.

$$A = \Big[\ A\hat{e}_1 \ \Big|\ A\hat{e}_2 \ \Big]$$

**이것이 행렬이다.** 행렬이란 기저벡터들이 어디로 가는지를 적어놓은 명부일 뿐이다.

**예시.** 다음 행렬을 보자.

$$A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$$

첫 번째 열이 $(2,1)$이므로 $\hat{e}_1 = (1,0)$은 $(2,1)$로 간다. 두 번째 열이 $(1,2)$이므로 $\hat{e}_2 = (0,1)$은 $(1,2)$로 간다. 이제 $\vec{v} = (3,1)$이 어디로 가는지는 계산할 필요도 없이 알 수 있다.

$$A\vec{v} = 3\begin{pmatrix} 2 \\ 1 \end{pmatrix} + 1\begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 7 \\ 5 \end{pmatrix}$$

**행렬 곱셈이 왜 그렇게 생겼는가**

이 관점에서 보면 행렬 곱 $AB$는 그냥 **변환의 합성**이다. "먼저 $B$로 보내고, 그 결과를 다시 $A$로 보낸다." 즉 $(AB)\vec{v} = A(B\vec{v})$이다.

여기서 두 가지가 즉시 따라 나온다.

첫째, **순서가 중요하다.** 함수 합성이 그렇듯 $AB \ne BA$가 일반적이다. "먼저 회전하고 늘이기"와 "먼저 늘이고 회전하기"는 다른 결과를 준다. 이 비가환성(non-commutativity)이 9장에서 불확정성 원리로 이어진다.

둘째, 곱셈의 정의가 자연스러워진다. $AB$의 $j$번째 열은 "$\hat{e}_j$가 최종적으로 가는 곳", 즉 $A(B\hat{e}_j)$이다. 이것을 성분으로 쓰면 우리가 외웠던 그 공식이 나온다.

#### 2.3 변환은 공간을 어디로 보내는가 ★★

행렬이 벡터 하나를 다른 벡터로 보낸다면, 벡터가 모여 있는 **공간 전체**는 어디로 갈까?

$\mathbb{R}^2$의 모든 벡터에 $A$를 적용해서 나온 결과들을 전부 모으자. 이 집합을 **상 (image)** 또는 **열공간 (column space)**이라 하고 $\text{im}(A)$로 쓴다.

$$\text{im}(A) = \{ A\vec{v} : \vec{v} \in \mathbb{R}^2 \} = \text{span}\{\text{$A$의 열들}\}$$

두 번째 등호가 성립하는 이유는 2.2절에서 본 대로 $A\vec{v}$가 항상 $A$의 열들의 선형결합이기 때문이다. 그래서 "열공간"이라는 이름이 붙었다.

여기서 중요한 사실이 나온다. **상은 원래 공간보다 작아질 수 있다.** 예를 들어

$$B = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$$

의 두 열 $(1,2)$와 $(2,4)$는 서로 상수배 관계이므로 선형종속이다. 따라서 $\text{im}(B)$는 평면 전체가 아니라 **직선 하나**다. 이 변환은 2차원 평면 전체를 1차원 직선으로 **납작하게 눌러버린다.**

**핵 (kernel, null space)**

납작하게 눌렸다는 것은 정보가 소실되었다는 뜻이다. 소실된 정보를 재는 도구가 핵이다.

$$\ker(A) = \{ \vec{v} : A\vec{v} = \vec{0} \}$$

즉 **원점으로 뭉개져 버리는 벡터들의 집합**이다. 위의 $B$에 대해 $\vec{v} = (2,-1)$을 넣어보면 $B\vec{v} = (1\cdot 2 + 2\cdot(-1),\ 2\cdot 2 + 4\cdot(-1)) = (0,0)$이므로 $\vec{v} \in \ker(B)$다.

핵에 0이 아닌 벡터가 있다는 것은 **서로 다른 두 벡터가 같은 곳으로 간다**는 뜻이고, 따라서 되돌아올 수 없다는 뜻이다. 즉 역행렬이 없다.

#### 2.4 Rank ★★

$\text{im}(A)$의 차원을 $A$의 **계수 (rank)**라 한다. "이 변환이 출력해낼 수 있는 공간이 몇 차원인가"를 재는 수다.

- 위의 $A = \begin{pmatrix} 2&1\\1&2\end{pmatrix}$: 두 열이 선형독립 → $\text{rank}(A) = 2$ → 평면이 평면으로 간다
- 위의 $B = \begin{pmatrix} 1&2\\2&4\end{pmatrix}$: 두 열이 종속 → $\text{rank}(B) = 1$ → 평면이 직선으로 눌린다

$n \times n$ 행렬에 대해 $\text{rank} = n$이면 **full rank**라 하고, 이때 변환은 가역(invertible)이다.

> **정리**
> 선형변환은 공간을 통째로 다른 데로 옮기는 것이 아니라, **어떤 부분공간(subspace) 안으로 눌러 넣는 것**이다. 얼마나 눌렸는지를 재는 것이 rank이고, 눌리면서 소실된 방향이 kernel이다.

#### 연습문제 2

**2-1.** 다음 변환에 해당하는 $2\times2$ 행렬을 각각 구하라. (힌트: $\hat{e}_1, \hat{e}_2$가 어디로 가는지만 보라.)
 (a) $x$축에 대한 반사 (b) 반시계 방향 90도 회전 (c) 모든 벡터를 $x$축으로 정사영

**2-2.** 2-1에서 구한 (a)의 반사 행렬을 $F$, (b)의 회전 행렬을 $R$이라 하자. $FR$과 $RF$를 각각 계산하고 비교하라. 두 결과가 다르다는 것을 기하학적으로 어떻게 설명할 수 있는가?

**2-3.** $B = \begin{pmatrix} 1&2\\2&4\end{pmatrix}$의 $\ker(B)$를 구하라. 이 집합은 몇 차원인가?

**2-4.** $\text{rank}(A) + \dim\ker(A) = 2$가 위의 $A$와 $B$ 각각에 대해 성립함을 확인하라. (이 관계를 rank-nullity theorem이라 한다.)

---

### 3장. Determinant

#### 3.1 부피 배율로서의 det ★★

행렬이 변환이라면, "이 변환이 공간을 얼마나 늘이거나 줄이는가"를 하나의 수로 재고 싶어진다. 그것이 **행렬식 (determinant)**이다.

$\mathbb{R}^2$에서 $\hat{e}_1, \hat{e}_2$가 만드는 단위정사각형(넓이 1)을 생각하자. 변환 $A$를 가하면 이 정사각형은 $A\hat{e}_1$과 $A\hat{e}_2$가 만드는 평행사변형이 된다.

> $\det A$ = (변환 후 평행사변형의 넓이) ÷ (변환 전 정사각형의 넓이)

즉 **넓이 배율**이다. 3차원이면 부피 배율, $n$차원이면 $n$차원 부피의 배율이 된다.

$2\times2$ 행렬에 대한 계산 공식은 다음과 같다.

$$\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

**부호의 의미.** $\det A < 0$이면 넓이가 음수라는 뜻이 아니라, 변환이 **방향(orientation)을 뒤집었다**는 뜻이다. 거울에 비친 것처럼 뒤집힌다. 예를 들어 $x$축 반사 $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$의 행렬식은 $-1$이다. 넓이는 그대로($\|{-1}\|=1$)지만 뒤집혔다.

#### 3.2 $\det A = 0$의 의미 ★★

가장 중요한 경우다. 넓이 배율이 0이라는 것은 **평행사변형이 납작해져서 넓이가 사라졌다**는 뜻이다. 즉 2.3절에서 본 "공간이 눌리는" 현상이다.

다음은 전부 같은 말이다. 하나만 확인하면 나머지가 전부 따라온다.

$$\begin{aligned}
\det A = 0 \;&\iff\; \text{$A$의 열들이 선형종속} \;\iff\; \ker(A) \ne \{\vec{0}\}\\[0.3em]
&\iff\; \text{rank}(A) < n \;\iff\; A^{-1}\text{이 존재하지 않는다}
\end{aligned}$$

직관적으로 읽으면 이렇다. **공간이 납작하게 눌리면 정보가 소실되고, 소실된 정보는 복원할 수 없다.** 그래서 역행렬이 없다.

#### 3.3 이 그림의 유효 범위 ★★

여기서 반드시 경고를 하나 해두어야 한다.

**지금까지 설명한 det의 기하학적 의미는 실수 공간에서만 통한다.** Part II로 넘어가면 성분이 복소수가 되는데, 그러면 $\det A$도 복소수가 되어버린다. "넓이가 $2+3i$배가 되었다"는 말은 아무 의미가 없다.

더 중요한 사실은, **양자정보에서 det는 거의 쓰이지 않는다**는 것이다. 이유는 두 가지다.

1. 양자 게이트는 전부 **unitary**인데, unitary는 정의상 길이를 보존하므로 절대 공간을 납작하게 만들지 않는다. 즉 $\det = 0$인 상황이 아예 발생하지 않는다.
2. 표준 교재에서도 det는 다음 절의 characteristic equation을 세울 때 한 번 등장하고 그 뒤로는 거의 나오지 않는다.[^3-1]

[^3-1]: Nielsen & Chuang의 선형대수 정리 절(§2.1)에서도 determinant는 §2.1.5에서 characteristic function $c(\lambda) \equiv \det\|A - \lambda I\|$를 정의할 때만 쓰이고, 부피나 방향에 관한 기하학적 논의는 전혀 등장하지 않는다.

따라서 이렇게 정리하자.

> **det는 "기하학적 개념"이 아니라 "고유값을 구하는 계산 도구"다.**
> 위의 넓이 그림은 $\det = 0$일 때 역행렬이 없다는 사실을 기억하기 위한 보조 장치로만 쓰고, Part II로 넘어갈 때 그림은 두고 간다.

#### 연습문제 3

**3-1.** $\det\begin{pmatrix} 2&1\\1&2\end{pmatrix}$와 $\det\begin{pmatrix}1&2\\2&4\end{pmatrix}$를 계산하라. 결과를 2.3절의 논의와 연결해 설명하라.

**3-2.** 회전행렬 $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$의 행렬식을 구하라. 기하학적으로 왜 그 값이 나오는지 설명하라.

**3-3.** $\det(AB) = \det(A)\det(B)$가 "배율은 곱해진다"는 말임을 설명하라.

---

### 4장. Eigenvalue와 eigenvector

#### 4.1 정의 ★★★

변환 $A$는 대부분의 벡터를 늘이고 돌리고 뒤집는다. 그런데 어떤 특별한 벡터들은 **돌아가지 않는다.** 원래 있던 직선 위에 그대로 머문 채 길이만 달라진다. 이런 벡터를 찾는 것이 이 장의 목표다.

> $\vec{v} \ne \vec{0}$이고 어떤 스칼라 $\lambda$에 대해
> $$A\vec{v} = \lambda \vec{v}$$
> 가 성립하면, $\vec{v}$를 $A$의 **고유벡터 (eigenvector)**, $\lambda$를 그에 대응하는 **고유값 (eigenvalue)**이라 한다.

정의에서 $\vec{v} \ne \vec{0}$이라는 조건에 주의하자. $\vec{0}$은 어떤 $\lambda$에 대해서도 $A\vec{0} = \lambda\vec{0}$을 만족하므로, 이를 허용하면 정의가 무의미해진다.

**정의를 말로 옮기면**

$A\vec{v} = \lambda\vec{v}$는 "$A$를 가해도 $\vec{v}$가 자기 자신의 스칼라배로 남는다"는 뜻이다. 기하학적으로는 **$\vec{v}$가 span하는 직선 위를 벗어나지 않는다**는 뜻이다.

이 표현에 주의를 기울이자. 흔히 "고유벡터는 방향이 안 변하고 크기만 변하는 벡터"라고 설명하는데, 이 문장은 **부정확하다.** $\lambda < 0$이면 벡터는 정반대로 뒤집힌다. 일상적인 의미의 "방향"은 바뀌는 것이다. 그럼에도 뒤집힌 벡터는 여전히 **같은 직선 위에** 있으므로 고유벡터가 맞다.

이 구분이 지금은 사소해 보이겠지만, Part II에서 $\lambda$가 복소수가 되면 결정적으로 중요해진다. 미리 밝혀두면, 그때는 크기가 아예 안 변하고 **위상만** 변하는 경우가 주인공이 된다.

> **정리**
> 고유벡터는 "크기만 변하는 벡터"가 아니라 **"자기가 span하는 직선 위에 머무는 벡터"**다. 이 정의를 외워둘 것.

#### 4.2 고유값 구하기 ★★★

정의식을 옮겨 쓰자.

$$A\vec{v} = \lambda\vec{v} \implies (A - \lambda\mathbb{1})\vec{v} = \vec{0}$$

여기서 $\mathbb{1}$은 항등행렬(identity matrix)이다.[^4-1] 이 식은 "$\vec{v}$가 $\ker(A - \lambda\mathbb{1})$에 속한다"는 뜻인데, 우리는 $\vec{v} \ne \vec{0}$인 해를 원한다. 즉 **핵이 자명하지 않아야** 한다. 3.2절의 동치 관계에 의해 이것은 다음과 동등하다.

[^4-1]: 교재에 따라 $I$로도 쓴다. 이 노트에서는 숫자 1과의 혼동을 피하기 위해 $\mathbb{1}$을 쓴다.

$$\boxed{\ \det(A - \lambda\mathbb{1}) = 0\ }$$

이것을 **특성방정식 (characteristic equation)**이라 하고, 좌변의 $\lambda$에 대한 다항식을 **특성다항식 (characteristic polynomial)**이라 한다. 이 방정식을 풀면 고유값이 나오고, 각 고유값을 원래 식에 대입해 풀면 고유벡터가 나온다.

**드디어 det가 쓰이는 지점이 여기다.** 3장에서 배운 것 중 실제로 계속 쓰게 될 것은 이 용도 하나뿐이다.

**예제.** $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$의 고유값과 고유벡터를 구하자. (이 행렬은 Part I 내내 쓰고 있는 그 행렬이다.)

$$\det(A - \lambda\mathbb{1}) = \det\begin{pmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{pmatrix} = (2-\lambda)^2 - 1 = 0$$

$$(2-\lambda)^2 = 1 \implies 2 - \lambda = \pm 1 \implies \lambda = 1, \ 3$$

$\lambda = 3$일 때:

$$(A - 3\mathbb{1})\vec{v} = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} = \vec{0} \implies v_1 = v_2$$

따라서 $\vec{v} = (1,1)$ (또는 그 상수배). 정규화하면 $\frac{1}{\sqrt2}(1,1)$이다.

$\lambda = 1$일 때:

$$(A - \mathbb{1})\vec{v} = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} = \vec{0} \implies v_1 = -v_2$$

따라서 $\vec{v} = \frac{1}{\sqrt2}(1,-1)$.

**여기서 눈여겨볼 것.** 나온 두 고유벡터가 1.3절에서 예로 들었던 $\hat{f}_1, \hat{f}_2$와 정확히 같다. 그리고 이 둘은 서로 **수직**이다. 우연이 아니다. $A$가 대칭행렬($A = A^T$)이기 때문인데, 이 사실은 8장에서 spectral theorem이라는 이름으로 다시 만난다.

#### 4.3 Diagonalization ★★★

고유벡터를 왜 구하는가? **변환이 가장 단순해 보이는 좌표계를 찾기 위해서다.**

위의 예에서 기저를 $\hat{f}_1 = \frac{1}{\sqrt2}(1,1)$, $\hat{f}_2 = \frac{1}{\sqrt2}(1,-1)$로 바꿔보자. 이 기저에서 $A$가 하는 일은 무엇인가?

$$A\hat{f}_1 = 3\hat{f}_1, \qquad A\hat{f}_2 = 1\cdot\hat{f}_2$$

2.2절에 따르면 행렬의 열은 기저벡터의 행선지이므로, 이 기저에서 $A$의 행렬 표현은

$$\begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$$

**대각행렬이 되었다.** 원래는 $(2,1;1,2)$라는 뒤엉킨 행렬이었는데, 좌표계를 잘 고르니 "첫 번째 축 방향으로 3배, 두 번째 축 방향으로 1배"라는 지극히 단순한 변환으로 드러난 것이다.

일반적으로, 고유벡터들을 열로 갖는 행렬을 $P$라 하면

$$A = PDP^{-1}, \qquad D = \begin{pmatrix} \lambda_1 & & \\ & \ddots & \\ & & \lambda_n\end{pmatrix}$$

로 쓸 수 있다. 이를 **대각화 (diagonalization)**라 한다. $P^{-1}$은 "$\hat{f}$ 좌표계로 옮기기", $D$는 "각 축 방향으로 늘이기", $P$는 "원래 좌표계로 돌아오기"에 해당한다.

> **정리**
> 대각화란 **변환이 가장 단순해 보이는 기저를 찾는 일**이다. 1.3절에서 "기저는 좌표계의 선택"이라 했는데, 대각화는 그 선택 중 가장 좋은 것을 고르는 작업이다.

여기서 자연스러운 질문이 생긴다. **모든 행렬이 대각화 가능한가?** 답은 "아니다"이고, 바로 이 지점에서 우리는 복소수 공간으로 넘어가게 된다. 다음 Bridge 장의 주제다.

#### 연습문제 4

**4-1.** $C = \begin{pmatrix} 0&1\\1&0\end{pmatrix}$의 고유값과 고유벡터를 구하라. (이 행렬은 Part II에서 $X$라는 이름으로 다시 만난다.)

**4-2.** $Z' = \begin{pmatrix} 1&0\\0&-1\end{pmatrix}$의 고유값과 고유벡터를 구하라. 고유값이 음수인 경우 그 고유벡터는 변환 후 어떻게 되는가?

**4-3.** 대각행렬 $\begin{pmatrix} 5&0\\0&2\end{pmatrix}$의 고유값과 고유벡터를 구하라. 왜 계산이 이렇게 쉬운가?

**4-4.** $\det A$가 고유값들의 곱과 같음을 4.2절의 예제 $A$에 대해 확인하라.

---

## Bridge. 왜 복소수인가

지금까지는 벡터 공간을 실수 공간인 $\mathbb{R}^2$로 가정하였다. 이제부터는 벡터 공간을 복소수 공간 $\mathbb{C}^n$으로 옮겨보도록 하자. 실수 공간에서 복소수 공간으로 옮기면 유리한 이유가 두 가지가 있다. 이에 대해 알아보자.

### B.1 수학적 이유: 실수 공간에서는 고유값이 없을 수 있다 ★★★

예를 들어 아래와 같이 평면을 $\theta$만큼 돌리는 rotation matrix가 있다고 하자.

$$R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$$

4장에서 배운 대로 characteristic equation을 세우면,

$$\det(R-\lambda\mathbb{1}) = (\cos\theta-\lambda)^2 + \sin^2\theta = \lambda^2 - 2\lambda\cos\theta + 1 = 0$$

이 되고, 근의 공식을 적용하면

$$\lambda = \cos\theta \pm \sqrt{\cos^2\theta - 1} = \cos\theta \pm i\sin\theta = e^{\pm i\theta}$$

를 얻는다. 이때 $\theta$가 $0$이나 $\pi$가 아니면 실수 고유값이 존재하지 않는다는 놀라운 결론을 얻는다.

이를 다시 생각해보면 당연한 결과처럼 보인다. 화살표가 놓여져 있는 평면을 회전시킨다고 하였을 때, 평면을 0도 회전시키거나 180도로 회전시키지 않는 한, 그 방향이 그대로 유지되는 화살표가 존재하지 않기 때문이다.[^b-1] 따라서 실수 공간을 다루는 한 이 행렬은 diagonalization이 불가능하다.

[^b-1]: 180도 회전, 즉 $\theta=\pi$인 경우를 조심하자. 이때 화살표는 정반대로 뒤집히므로 일상적인 의미의 "방향"은 바뀐다. 그러나 4장에서 우리가 내린 정의는 **자기 자신이 span하는 직선 위에 머무는 벡터**였고, 뒤집힌 화살표는 여전히 같은 직선 위에 있다. 실제로 $R(\pi)=-\mathbb{1}$이므로 모든 벡터가 고유값 $\lambda=-1$의 고유벡터이다. 앞으로 "방향이 보존된다"는 표현을 볼 때마다 이 정의를 떠올리기 바란다.

그렇다면 복소수 공간으로 옮기면 어떻게 될까. 대수학의 기본정리(fundamental theorem of algebra)에 따르면 복소수 계수를 갖는 $n$차 다항식은 $\mathbb{C}$ 위에서 항상 $n$개의 근을 갖는다. Characteristic equation은 다름 아닌 다항식이므로, **복소수 공간에서는 모든 행렬이 반드시 고유값을 갖는다.** 방금 본 $R(\theta)$도 $\lambda = e^{\pm i\theta}$라는 어엿한 고유값을 얻었다. 실수 공간에서 "존재하지 않던" 것이 복소수 공간에서는 자연스럽게 존재하게 되는 것이다.

이것이 우리가 무대를 $\mathbb{C}^n$으로 옮기는 첫 번째 이유이다. 고유값과 diagonalization이 우리가 하려는 거의 모든 일의 도구인데, 실수 공간에서는 그 도구가 있을 때도 있고 없을 때도 있다. 복소수 공간에서는 항상 있다.

여기서 하나만 미리 눈여겨보고 넘어가자. 방금 얻은 고유값의 크기를 재보면

$$|\lambda| = |e^{\pm i\theta}| = 1$$

이다. 즉 **회전은 벡터의 길이를 전혀 바꾸지 않는다.** 당연한 이야기처럼 들리지만, 이 성질 — 길이를 보존하는 변환은 고유값의 크기가 1이다 — 이 8장에서 만날 unitary operator의 핵심이다. 양자 게이트가 전부 unitary인 이유도 결국 이것이다.

### B.2 물리적 이유: 위상은 실재한다 ★★★

두 번째 이유는 수학이 아니라 물리에서 온다. 다음 두 상태를 보자.

$$\lvert+\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle+\lvert1\rangle\big), \qquad \lvert-\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle-\lvert1\rangle\big)$$

(아직 $\lvert0\rangle$, $\lvert1\rangle$이라는 기호가 낯설다면 그냥 $\mathbb{R}^2$의 표준기저 $\hat{e}_1$, $\hat{e}_2$라고 생각해도 지금은 무방하다. 5장에서 제대로 정의한다.)

두 상태의 차이는 가운데 부호 하나뿐이다. 이 부호가 과연 의미가 있을까? 두 상태를 그대로 측정해보면 둘 다 $0$과 $1$이 각각 50%씩 나온다. **결과가 완전히 똑같다.** 그렇다면 부호는 아무 의미가 없는 것처럼 보인다.

그런데 측정하기 전에 Hadamard gate $H$를 한 번 걸어보면 이야기가 완전히 달라진다. $\lvert+\rangle$은 확률 1로 $0$을 주고, $\lvert-\rangle$은 확률 1로 $1$을 준다. 아까는 구별이 전혀 안 되던 두 상태가 이번에는 **100% 완벽하게 구별된다.**

즉 계수의 부호는, 더 일반적으로 말하면 **위상(phase)**은, 실험으로 확인할 수 있는 물리적 실체이다. 우리가 상태를 확률로 기술한다고 해보자. 확률은 항상 0 이상의 실수이므로 이 부호 정보를 담을 자리가 없다. 그래서 양자역학은 상태를 확률이 아니라 **probability amplitude**라는 복소수로 기술하고, 실제 확률은 그 절댓값의 제곱 $\|\cdot\|^2$을 취해서 얻는다.

이 구조가 왜 중요한지는 두 경로의 amplitude를 더할 때 드러난다. 각각의 amplitude가 $a$, $b$일 때

$$|a+b|^2 = |a|^2 + |b|^2 + 2\,\mathrm{Re}(a^*b)$$

가 된다. 만약 확률을 그냥 더했다면 앞의 두 항만 나왔을 것이다. 마지막에 붙은 교차항(cross term) $2\,\mathrm{Re}(a^\*b)$이 바로 **간섭(interference)**이며, $a$와 $b$의 상대적인 위상에 따라 이 항은 양수가 되기도 하고 음수가 되기도 한다. 즉 두 경로가 서로를 강화할 수도, 상쇄시킬 수도 있다.

**이 교차항이 양자 알고리즘의 전부라고 해도 과언이 아니다.** 양자 알고리즘은 결국 원하지 않는 답의 amplitude끼리는 상쇄 간섭하게 만들고, 원하는 답의 amplitude는 보강 간섭하게 만드는 기술이다. 복소수를 버리면 이 항이 사라지고, 남는 것은 고전 확률론뿐이다.

다만 한 가지 조심할 것이 있다. 위상이 언제나 관측되는 것은 아니다. 상태 전체에 같은 위상을 곱한 $e^{i\varphi}\lvert\psi\rangle$은 원래의 $\lvert\psi\rangle$과 **물리적으로 완전히 동일한 상태**이다. 어떤 측정으로도 둘을 구별할 수 없다. 이런 $e^{i\varphi}$를 **global phase**라 부르며, 아무 물리적 의미가 없다. 방금 우리가 본 $\lvert+\rangle$과 $\lvert-\rangle$의 차이는 $\lvert0\rangle$ 성분과 $\lvert1\rangle$ 성분 **사이의** 위상차, 즉 **relative phase**이고, 이것만이 관측 가능하다. 이 구분은 앞으로 계속 등장하니 지금 확실히 해두자.

### B.3 무엇이 살아남고 무엇이 죽는가 ★★★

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

## Part II. $\mathbb{C}^n$과 Dirac notation

**무대: 복소수 공간 $\mathbb{C}^n$**

Part II의 목적은 감각이 아니라 **계산**이다. 읽기만 해서는 아무것도 손에 붙지 않으니, 반드시 연습문제를 손으로 풀기 바란다.

목적지를 미리 밝혀두면 다음과 같다.

> **큐빗(qubit)은 $\mathbb{C}^2$의 단위벡터, 게이트(gate)는 unitary 행렬, 관측량(observable)은 Hermitian 행렬, 여러 큐빗을 합치는 것은 tensor product.**
> 양자정보는 사실상 **유한차원 복소 선형대수 그 자체**다.

앞으로 나올 모든 장이 이 문장의 어느 한 조각을 채운다.

---

### 5장. $\mathbb{C}^n$과 ket

#### 5.1 Dirac notation ★★★

물리학자들은 벡터를 다음과 같이 쓴다.

$$\lvert \psi \rangle$$

이를 **ket**이라 하고, 전체 표기법을 **Dirac notation**이라 한다. 여기서 $\psi$는 단순한 **이름표**일 뿐이다. $\lvert\psi\rangle$, $\lvert\phi\rangle$, $\lvert 0\rangle$, $\lvert\text{cat}\rangle$ 전부 유효한 표기다. 기호 $\lvert\ \cdot\ \rangle$가 "이것은 벡터다"라고 알려주는 역할을 한다.

처음에는 낯설지만 익숙해지면 대단히 편리하다. 벡터에 이름을 자유롭게 붙일 수 있고, 뒤에서 볼 bra와 짝을 이루면 내적과 외적이 한눈에 구분되기 때문이다.

**주의할 예외가 하나 있다.** 영벡터는 $\lvert 0\rangle$이 **아니라** 그냥 $0$으로 쓴다. 왜냐하면 $\lvert 0\rangle$이라는 기호는 이미 다른 뜻으로 예약되어 있기 때문이다. 바로 다음 절에서 본다.

#### 5.2 큐빗 ★★★

$\mathbb{C}^2$의 표준기저에 다음 이름을 붙인다.

$$\lvert 0\rangle = \begin{pmatrix} 1 \\ 0\end{pmatrix}, \qquad \lvert 1\rangle = \begin{pmatrix} 0 \\ 1\end{pmatrix}$$

이를 **computational basis**라 한다. Part I의 $\hat{e}_1, \hat{e}_2$에 새 이름을 붙인 것에 지나지 않는다. 고전 비트의 0과 1에 대응시킨 것이다.

이제 일반적인 상태는 이 둘의 선형결합으로 쓰인다.

$$\lvert\psi\rangle = \alpha\lvert 0\rangle + \beta\lvert 1\rangle = \begin{pmatrix}\alpha \\ \beta\end{pmatrix}, \qquad \alpha, \beta \in \mathbb{C}$$

이것이 **중첩(superposition)**이다. 이름은 거창하지만 수학적으로는 그냥 **선형결합**이다. 1.2절에서 이미 배운 것이다.

다만 조건이 하나 붙는다.

$$|\alpha|^2 + |\beta|^2 = 1$$

이를 **normalization condition**이라 한다. 그 이유는 다음과 같다. 이 상태를 computational basis로 측정하면

- 결과 $0$이 나올 확률 = $\|\alpha\|^2$
- 결과 $1$이 나올 확률 = $\|\beta\|^2$

이고, 확률의 총합이 1이어야 하기 때문이다.[^5-1] 여기서 0장에서 강조했던 $\|z\|^2 = z^\*z \ge 0$이 쓰인다. 계수 자체는 복소수라 확률이 될 수 없지만, 그 절댓값 제곱은 항상 0 이상의 실수이므로 확률로 쓸 수 있다.

[^5-1]: 이 규칙을 **Born rule**이라 한다. 양자역학의 공준(postulate) 중 하나로, 유도되는 것이 아니라 가정되는 것이다. 여름학교에서 자세히 배울 것이다.

> **정리**
> 큐빗은 $\mathbb{C}^2$의 **단위벡터**다. "0이면서 동시에 1"이라는 신비로운 무언가가 아니라, 그냥 길이가 1인 복소 2차원 벡터다.

#### 5.3 다른 기저 ★★★

1.3절에서 "기저는 좌표계의 선택"이라 했다. $\mathbb{C}^2$에서도 마찬가지이며, computational basis 말고 다른 기저를 쓸 수 있다. 가장 자주 쓰는 것이 다음이다.

$$\lvert+\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle + \lvert1\rangle\big) = \frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}, \qquad \lvert-\rangle = \frac{1}{\sqrt2}\big(\lvert0\rangle - \lvert1\rangle\big) = \frac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}$$

이를 **Hadamard basis** 또는 $X$-basis라 한다. Part I의 $\hat{f}_1, \hat{f}_2$와 성분이 정확히 같다는 점에 주목하자.

반대로 $\lvert0\rangle, \lvert1\rangle$을 $\lvert\pm\rangle$로 표현할 수도 있다. 두 식을 더하고 빼면 바로 나온다.

$$\lvert0\rangle = \frac{1}{\sqrt2}\big(\lvert+\rangle + \lvert-\rangle\big), \qquad \lvert1\rangle = \frac{1}{\sqrt2}\big(\lvert+\rangle - \lvert-\rangle\big)$$

**여기가 개념적으로 중요한 지점이다.** $\lvert0\rangle$은 computational basis에서 보면 "확정된 상태"지만, Hadamard basis에서 보면 "완벽한 중첩 상태"다. **상태 자체는 하나도 안 변했다.** 우리가 어느 기저로 보느냐만 달라졌을 뿐이다.

따라서 "이 큐빗은 중첩 상태인가?"라는 질문은 그 자체로 불완전하다. **"어느 기저에 대해?"**를 물어야 한다.

#### 연습문제 5

**5-1.** $\lvert\psi\rangle = \frac{1}{\sqrt3}\lvert0\rangle + \sqrt{\frac{2}{3}}\lvert1\rangle$을 측정할 때 각 결과가 나올 확률을 구하라.

**5-2.** $\lvert\psi\rangle = \frac{1+i}{2}\lvert0\rangle + \frac{1}{\sqrt2}\lvert1\rangle$이 normalization condition을 만족하는지 확인하라.

**5-3.** $\lvert\psi\rangle = \frac{1}{\sqrt2}\lvert0\rangle + \frac{i}{\sqrt2}\lvert1\rangle$을 $\lvert\pm\rangle$ 기저로 전개하라.

**5-4.** $\lvert-\rangle$을 computational basis로 측정하면 각 결과의 확률은 얼마인가?

---

### 6장. Inner product와 bra

#### 6.1 내적의 정의 ★★★

$\mathbb{R}^n$에서 내적은 $\vec{u}\cdot\vec{v} = \sum_i u_i v_i$였다. $\mathbb{C}^n$에서는 이 정의를 그대로 쓸 수 없다. 그대로 쓰면 $\vec{v}\cdot\vec{v}$가 음수나 복소수가 되어 "길이"로 해석할 수 없기 때문이다.

예를 들어 $\vec{v} = (i, 0)$이면 $\sum_i v_i v_i = i^2 = -1$이다. 길이의 제곱이 $-1$일 수는 없다.

해결책은 0장에서 이미 봤다. **한쪽에 켤레를 씌운다.**

$$\langle \phi \lvert \psi\rangle \equiv \sum_i \phi_i^* \psi_i$$

이렇게 정의하면 $\langle\psi\lvert\psi\rangle = \sum_i \psi_i^\*\psi_i = \sum_i \|\psi_i\|^2 \ge 0$이 보장된다.

**내적의 성질**

| 성질 | 식 |
|---|---|
| 켤레 대칭성 | $\langle\phi\lvert\psi\rangle = \langle\psi\lvert\phi\rangle^\*$ |
| 두 번째 인수에 선형 | $\langle\phi\lvert(a\psi_1 + b\psi_2)\rangle = a\langle\phi\lvert\psi_1\rangle + b\langle\phi\lvert\psi_2\rangle$ |
| 첫 번째 인수에 반선형 | $\langle(a\phi_1 + b\phi_2)\lvert\psi\rangle = a^\*\langle\phi_1\lvert\psi\rangle + b^\*\langle\phi_2\lvert\psi\rangle$ |
| 양정치성 | $\langle\psi\lvert\psi\rangle \ge 0$, 등호는 $\lvert\psi\rangle = 0$일 때만 |

**주의:** 물리학에서는 **두 번째 인수(오른쪽)에 선형**인 관례를 쓴다. 수학 교재는 왼쪽에 선형인 반대 관례를 쓰는 경우가 많으니, 다른 책을 볼 때 확인하는 습관을 들이자.

켤레 대칭성에서 즉시 따라오는 사실 하나. $\langle\psi\lvert\psi\rangle = \langle\psi\lvert\psi\rangle^\*$이므로 **$\langle\psi\lvert\psi\rangle$는 항상 실수**다. 안심하고 길이로 쓸 수 있다.

**노름 (norm)**

$$\|\psi\| = \sqrt{\langle\psi\lvert\psi\rangle}$$

5장의 normalization condition은 이 표기로 $\langle\psi\lvert\psi\rangle = 1$이라고 간단히 쓸 수 있다.

#### 6.2 Bra ★★★

$\langle\phi\lvert\psi\rangle$라는 표기를 다시 보자. 마치 $\langle\phi\lvert$라는 물건과 $\lvert\psi\rangle$라는 물건을 곱한 것처럼 생겼다. 실제로 그렇게 봐도 된다.

$$\langle \phi \rvert \equiv \big(\lvert\phi\rangle\big)^\dagger = \begin{pmatrix}\phi_1^* & \phi_2^* & \cdots & \phi_n^*\end{pmatrix}$$

즉 **ket을 전치하고 켤레를 취한 행벡터**다. 이를 **bra**라 한다. Bra와 ket을 붙여 쓰면 bracket이 된다는 말장난에서 나온 이름이다.

이제 내적은 문자 그대로 **행벡터 × 열벡터**의 행렬곱이 된다.

$$\langle\phi\lvert\psi\rangle = \begin{pmatrix}\phi_1^* & \phi_2^*\end{pmatrix}\begin{pmatrix}\psi_1 \\ \psi_2\end{pmatrix} = \phi_1^*\psi_1 + \phi_2^*\psi_2$$

$(1\times n)\times(n\times 1) = (1\times 1)$, 즉 **스칼라**다. 이 타입 감각을 지금 확실히 해두자. 7장에서 순서를 뒤집으면 전혀 다른 물건이 나온다.

**계산 예.**

$$\langle 0\lvert 0\rangle = \begin{pmatrix}1&0\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix} = 1, \qquad \langle 0\lvert 1\rangle = \begin{pmatrix}1&0\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix} = 0$$

#### 6.3 직교정규기저 ★★★

기저 $\{\lvert i\rangle\}$가 다음을 만족하면 **orthonormal basis (직교정규기저)**라 한다.

$$\langle i \lvert j \rangle = \delta_{ij} = \begin{cases} 1 & i = j \\ 0 & i \ne j\end{cases}$$

즉 서로 직교하고(orthogonal), 각각의 길이가 1이다(normalized). $\{\lvert0\rangle, \lvert1\rangle\}$과 $\{\lvert+\rangle, \lvert-\rangle\}$ 모두 orthonormal basis다.

**직교정규기저가 왜 좋은가.** 전개계수를 내적 하나로 뽑아낼 수 있기 때문이다. $\lvert\psi\rangle = \sum_j c_j \lvert j\rangle$에 왼쪽에서 $\langle i\rvert$를 곱하면

$$\langle i\lvert\psi\rangle = \sum_j c_j \langle i\lvert j\rangle = \sum_j c_j \delta_{ij} = c_i$$

$$\therefore \quad \boxed{\ \lvert\psi\rangle = \sum_i \langle i\lvert\psi\rangle\, \lvert i\rangle\ }$$

**이 식을 반드시 외우자.** "성분을 구하려면 그 기저벡터와 내적하라"는 뜻이며, 앞으로 계산의 절반이 이것이다. 연립방정식을 풀 필요가 전혀 없다.

**예제.** $\lvert0\rangle$을 $\lvert\pm\rangle$ 기저로 전개하자.

$$\langle +\lvert 0\rangle = \frac{1}{\sqrt2}\begin{pmatrix}1&1\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix} = \frac{1}{\sqrt2}, \qquad \langle -\lvert 0\rangle = \frac{1}{\sqrt2}\begin{pmatrix}1&-1\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix} = \frac{1}{\sqrt2}$$

$$\therefore \quad \lvert0\rangle = \frac{1}{\sqrt2}\lvert+\rangle + \frac{1}{\sqrt2}\lvert-\rangle$$

5.3절에서 두 식을 더해서 얻었던 결과와 같다. 하지만 이 방법이 훨씬 기계적이고, 차원이 커져도 그대로 통한다.

#### 6.4 내적의 물리적 의미 ★★★

$\langle\phi\lvert\psi\rangle$는 일반적으로 복소수라서 그 자체로는 물리적 의미가 없다. 물리적 의미를 갖는 것은 절댓값의 제곱이다.

$$\big|\langle\phi\lvert\psi\rangle\big|^2 = \text{상태 } \lvert\psi\rangle \text{를 } \lvert\phi\rangle \text{ 기저로 측정했을 때 그 결과가 나올 확률}$$

이를 두 상태의 **겹침(overlap)**이라 부르기도 한다. 특별한 두 경우를 보자.

- $\langle\phi\lvert\psi\rangle = 0$ (직교): 확률 0. **절대 혼동되지 않는, 완벽히 구별 가능한 두 상태**
- $\|\langle\phi\lvert\psi\rangle\| = 1$: 확률 1. 같은 상태 (global phase 차이만 있음)

Part I에서 "직교 = 수직"이었던 것이 여기서는 **"직교 = 완벽히 구별 가능"**이라는 정보이론적 의미를 얻는다. Bridge의 표에서 예고했던 그것이다.

이 관점에서 5장의 Born rule을 다시 쓰면 훨씬 깔끔해진다.

$$P(i) = \big|\langle i\lvert\psi\rangle\big|^2$$

#### 연습문제 6

**6-1.** $\lvert\psi\rangle = \frac{1}{\sqrt2}(\lvert0\rangle + i\lvert1\rangle)$에 대해 $\langle\psi\lvert\psi\rangle$를 계산하고, 정규화되어 있는지 확인하라.

**6-2.** $\langle +\lvert -\rangle$을 계산하라. 두 상태는 직교하는가?

**6-3.** $\lvert1\rangle$을 $\lvert\pm\rangle$ 기저로 전개하라. 6.3절의 방법을 쓸 것.

**6-4.** $\lvert\psi\rangle = \frac{1}{\sqrt2}(\lvert0\rangle + i\lvert1\rangle)$을 $\lvert\pm\rangle$ 기저로 측정할 때 각 결과의 확률을 구하라.

**6-5.** $\langle\phi\lvert\psi\rangle = \langle\psi\lvert\phi\rangle^\*$임을 $\mathbb{C}^2$에서 성분으로 직접 확인하라.

---

### 7장. Outer product와 completeness

#### 7.1 외적은 행렬이다 ★★★

6.2절에서 $\langle\phi\lvert\psi\rangle$가 (행벡터)×(열벡터) = 스칼라임을 보았다. 이제 **순서를 뒤집어 보자.**

$$\lvert\psi\rangle\langle\phi\rvert = \begin{pmatrix}\psi_1\\\psi_2\end{pmatrix}\begin{pmatrix}\phi_1^* & \phi_2^*\end{pmatrix} = \begin{pmatrix}\psi_1\phi_1^* & \psi_1\phi_2^* \\ \psi_2\phi_1^* & \psi_2\phi_2^*\end{pmatrix}$$

$(n\times 1)\times(1\times n) = (n\times n)$, 즉 **행렬**이다. 이를 **outer product (외적)**라 한다.

> **이 노트에서 초심자가 가장 많이 헷갈리는 지점이 여기다.**
> $\langle\phi\lvert\psi\rangle$는 **스칼라**, $\lvert\psi\rangle\langle\phi\rvert$는 **행렬**이다.
> 기호의 순서만 보면 된다. 뾰족한 쪽이 바깥으로 벌어져 있으면 행렬이다.

**예제.**

$$\lvert0\rangle\langle0\rvert = \begin{pmatrix}1\\0\end{pmatrix}\begin{pmatrix}1&0\end{pmatrix} = \begin{pmatrix}1&0\\0&0\end{pmatrix}, \qquad \lvert0\rangle\langle1\rvert = \begin{pmatrix}1\\0\end{pmatrix}\begin{pmatrix}0&1\end{pmatrix} = \begin{pmatrix}0&1\\0&0\end{pmatrix}$$

#### 7.2 외적이 벡터에 작용하는 법 ★★★

행렬이므로 벡터에 작용시킬 수 있다. 결합법칙을 이용하면 계산이 놀랍도록 쉬워진다.

$$\big(\lvert a\rangle\langle b\rvert\big)\lvert\psi\rangle = \lvert a\rangle\underbrace{\langle b\lvert\psi\rangle}_{\text{스칼라}} = \langle b\lvert\psi\rangle\,\lvert a\rangle$$

즉 **어떤 벡터가 들어오든, 결과는 항상 $\lvert a\rangle$ 방향이다.** 계수만 $\langle b\lvert\psi\rangle$로 달라진다.

이것이 Dirac notation의 진짜 위력이다. 행렬 성분을 일일이 곱하지 않고, 기호를 옆에 있는 것끼리 붙여 읽기만 하면 된다. 이 습관을 지금 들이자.

#### 7.3 사영연산자 ★★★

$\lvert\psi\rangle$가 단위벡터일 때

$$P_\psi = \lvert\psi\rangle\langle\psi\rvert$$

를 **projector (사영연산자)**라 한다. 임의의 벡터를 $\lvert\psi\rangle$ 방향으로 사영시키는 연산자다.

$$P_\psi \lvert\phi\rangle = \langle\psi\lvert\phi\rangle\,\lvert\psi\rangle$$

가장 중요한 성질은 다음이다.

$$P_\psi^2 = \lvert\psi\rangle\underbrace{\langle\psi\lvert\psi\rangle}_{=1}\langle\psi\rvert = \lvert\psi\rangle\langle\psi\rvert = P_\psi$$

**두 번 사영해도 결과가 같다.** 당연하다. 이미 그림자를 드리운 것에 다시 그림자를 드리워도 그대로다. 이 성질($P^2 = P$)을 **멱등성(idempotency)**이라 하며, 사영연산자의 정의로 삼기도 한다.

측정 확률도 사영연산자로 쓸 수 있다.

$$P(i) = |\langle i\lvert\psi\rangle|^2 = \langle\psi\lvert i\rangle\langle i\lvert\psi\rangle = \langle\psi\rvert P_i \lvert\psi\rangle$$

가운데에 $\lvert i\rangle\langle i\rvert$가 자연스럽게 나타난 것에 주목하자. 다음 절의 예고편이다.

#### 7.4 Completeness relation ★★★

**이 절이 Part II에서 가장 중요하다.** 양자정보 계산의 상당 부분이 여기서 나온다.

$\{\lvert i\rangle\}$가 orthonormal basis일 때 다음이 성립한다.

$$\boxed{\ \sum_i \lvert i\rangle\langle i\rvert = \mathbb{1}\ }$$

이를 **completeness relation (완전성 관계)** 또는 **resolution of the identity**라 한다.

**증명은 세 줄이다.** 6.3절의 전개식을 보자.

$$\lvert\psi\rangle = \sum_i \langle i\lvert\psi\rangle\,\lvert i\rangle = \sum_i \lvert i\rangle\langle i\lvert\psi\rangle = \left(\sum_i \lvert i\rangle\langle i\rvert\right)\lvert\psi\rangle$$

임의의 $\lvert\psi\rangle$에 대해 성립하므로 괄호 안이 항등연산자다. (첫 번째 등호에서 두 번째로 갈 때 한 일은 스칼라 $\langle i\lvert\psi\rangle$를 뒤로 옮긴 것뿐이다.)

**확인.** computational basis에 대해

$$\lvert0\rangle\langle0\rvert + \lvert1\rangle\langle1\rvert = \begin{pmatrix}1&0\\0&0\end{pmatrix} + \begin{pmatrix}0&0\\0&1\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix} = \mathbb{1} \quad \checkmark$$

**이걸 어디에 쓰는가.** $\mathbb{1}$은 아무 데나 곱해도 아무것도 바뀌지 않는다. 그래서 **계산 중간 어디에든 마음대로 끼워 넣을 수 있다.** 이것이 이 관계의 전부이자 핵심이다.

**활용 1: 기저 변환**

$\lvert\psi\rangle$를 $\lvert\pm\rangle$ 기저로 바꾸고 싶다면, 그냥 $\lvert\pm\rangle$의 completeness relation을 앞에 끼워 넣으면 된다.

$$\lvert\psi\rangle = \mathbb{1}\lvert\psi\rangle = \big(\lvert+\rangle\langle+\rvert + \lvert-\rangle\langle-\rvert\big)\lvert\psi\rangle = \langle+\lvert\psi\rangle\,\lvert+\rangle + \langle-\lvert\psi\rangle\,\lvert-\rangle$$

6.3절에서 했던 일이 한 줄로 끝난다.

**활용 2: 행렬 성분**

연산자 $A$의 행렬 성분은 다음과 같이 정의된다.

$$A_{ij} = \langle i\rvert A \lvert j\rangle$$

그러면 completeness relation을 양쪽에 끼워서 $A$를 성분으로 분해할 수 있다.

$$A = \mathbb{1}A\mathbb{1} = \sum_{i,j}\lvert i\rangle\langle i\rvert A\lvert j\rangle\langle j\rvert = \sum_{i,j}A_{ij}\,\lvert i\rangle\langle j\rvert$$

**즉 $\lvert i\rangle\langle j\rvert$들이 행렬공간의 기저 역할을 한다.** 행렬을 "숫자 표"가 아니라 "외적들의 선형결합"으로 보는 관점이며, 8장의 spectral decomposition이 바로 이것의 특수한 경우다.

**활용 3: 행렬곱**

$$\langle i\rvert AB\lvert j\rangle = \langle i\rvert A\,\mathbb{1}\,B\lvert j\rangle = \sum_k \langle i\rvert A\lvert k\rangle\langle k\rvert B\lvert j\rangle = \sum_k A_{ik}B_{kj}$$

우리가 외웠던 행렬곱 공식이 저절로 유도된다.

> **정리**
> 계산이 막히면 **일단 $\sum_i\lvert i\rangle\langle i\rvert$를 끼워 넣어보자.** 여름학교 강사가 아무 설명 없이 이 짓을 할 것이므로, 미리 익숙해져 두면 좋다.

#### 연습문제 7

**7-1.** $\lvert1\rangle\langle0\rvert$을 $2\times2$ 행렬로 써라. 이 연산자를 $\lvert0\rangle$과 $\lvert1\rangle$에 각각 작용시킨 결과는?

**7-2.** $\lvert+\rangle\langle+\rvert$을 $2\times2$ 행렬로 써라. $P^2 = P$임을 직접 확인하라.

**7-3.** $\lvert+\rangle\langle+\rvert + \lvert-\rangle\langle-\rvert = \mathbb{1}$임을 직접 계산으로 확인하라.

**7-4.** $\langle0\rvert A\lvert1\rangle$이 행렬 $A$의 몇 행 몇 열 성분인가?

**7-5.** $A = \begin{pmatrix}a&b\\c&d\end{pmatrix}$를 $\lvert i\rangle\langle j\rvert$ 네 개의 선형결합으로 써라.

---

### 8장. Hermitian과 unitary

#### 8.1 Adjoint ★★★

Bridge에서 예고한 대로, 복소수 공간에서는 transpose 대신 **adjoint (에르미트 켤레)**를 쓴다.

$$A^\dagger \equiv (A^T)^* = (A^*)^T$$

즉 **전치한 다음 모든 성분에 켤레를 취한다.** 기호 $\dagger$는 "dagger"라고 읽는다.

$$\begin{pmatrix} a & b \\ c & d\end{pmatrix}^\dagger = \begin{pmatrix} a^* & c^* \\ b^* & d^*\end{pmatrix}$$

주요 성질은 다음과 같다.

| 성질 | 식 |
|---|---|
| 두 번 하면 제자리 | $(A^\dagger)^\dagger = A$ |
| 곱은 순서가 뒤집힌다 | $(AB)^\dagger = B^\dagger A^\dagger$ |
| Ket과 bra | $(\lvert\psi\rangle)^\dagger = \langle\psi\rvert$ |
| 내적 옮기기 | $\langle\phi\rvert A\lvert\psi\rangle = \langle A^\dagger\phi\lvert\psi\rangle$ |

마지막 줄이 adjoint의 진짜 정의에 가깝다. **$A$를 내적의 반대편으로 넘기면 $A^\dagger$가 된다**는 뜻이다.

실전 요령: **$\dagger$를 취하는 것은 "식 전체를 거꾸로 읽고 각 조각에 $\dagger$를 붙이는 것"**이다. 예를 들어

$$\big(A\lvert\psi\rangle\big)^\dagger = \langle\psi\rvert A^\dagger$$

#### 8.2 Hermitian operator ★★★

$$A = A^\dagger$$

를 만족하는 연산자를 **Hermitian operator**라 한다. Part I의 대칭행렬($A = A^T$)의 복소수 버전이다.

**왜 중요한가.** 양자역학에서 **관측량(observable)은 전부 Hermitian**이다. 에너지, 운동량, 스핀 전부 그렇다. 그 이유가 다음 정리에 있다.

**정리 1. Hermitian operator의 고유값은 실수다.**

증명해보자. $A\lvert\psi\rangle = \lambda\lvert\psi\rangle$이고 $\langle\psi\lvert\psi\rangle = 1$이라 하자. 양변에 왼쪽에서 $\langle\psi\rvert$를 곱하면

$$\langle\psi\rvert A\lvert\psi\rangle = \lambda$$

이제 이 값의 켤레를 취해보자. 스칼라의 켤레는 $\dagger$와 같으므로

$$\lambda^* = \big(\langle\psi\rvert A\lvert\psi\rangle\big)^\dagger = \langle\psi\rvert A^\dagger\lvert\psi\rangle = \langle\psi\rvert A\lvert\psi\rangle = \lambda$$

세 번째 등호에서 $A = A^\dagger$를 썼다. $\lambda^\* = \lambda$이므로 $\lambda$는 실수다. $\blacksquare$

**이것이 결정적이다.** 측정으로 얻는 값은 실험실에서 읽는 실제 눈금이므로 반드시 실수여야 한다. Hermitian operator는 그것을 보장하는 최소한의 조건인 셈이다.

**정리 2. 서로 다른 고유값에 대응하는 고유벡터는 직교한다.**

6.4절에서 직교는 "완벽히 구별 가능"을 뜻한다고 했다. 즉 **측정 결과가 다르면 그 상태들은 원리적으로 구별 가능하다.** 물리적으로 대단히 자연스러운 요구다.

#### 8.3 Spectral decomposition ★★★

위 두 정리를 합치면 다음을 얻는다.

> **Spectral theorem.** Hermitian operator $A$는 항상 **직교정규 고유벡터로 이루어진 기저**로 대각화할 수 있다. 즉
> $$A = \sum_i \lambda_i \lvert i\rangle\langle i\rvert$$
> 여기서 $\lambda_i$는 실수 고유값, $\{\lvert i\rangle\}$는 orthonormal basis다.

이 형태를 **spectral decomposition (스펙트럼 분해)**이라 한다. 이 노트에서 가장 중요한 식 중 하나이므로 반드시 익숙해지자.

**이 식을 읽는 법.** 그냥 수식으로 보지 말고 다음과 같이 읽자.

> "이 관측량은 $\lambda_1, \lambda_2, \ldots$라는 **측정 결과 목록**을 가지며, 각 결과에 대응하는 **상태**가 $\lvert 1\rangle, \lvert2\rangle, \ldots$이다."

즉 spectral decomposition은 **측정 장치의 사양서**다. 어떤 값들이 나올 수 있고, 각각에 어떤 상태가 대응하는지가 한 줄에 다 들어 있다.

7.4절에서 본 $A = \sum_{i,j}A_{ij}\lvert i\rangle\langle j\rvert$와 비교해보자. 일반적으로는 $i \ne j$인 항($\lvert1\rangle\langle2\rvert$ 같은)이 존재하지만, **고유벡터 기저를 고르면 그런 항이 전부 사라지고 대각항만 남는다.** 4.3절에서 "대각화란 변환이 가장 단순해 보이는 기저를 찾는 일"이라 했던 것이 여기서 완성된다.

**예제.** $Z = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$은 Hermitian이다. 고유값은 $+1$ (고유벡터 $\lvert0\rangle$)과 $-1$ (고유벡터 $\lvert1\rangle$)이므로

$$Z = (+1)\lvert0\rangle\langle0\rvert + (-1)\lvert1\rangle\langle1\rvert = \lvert0\rangle\langle0\rvert - \lvert1\rangle\langle1\rvert$$

실제로 계산해보면 $\begin{pmatrix}1&0\\0&0\end{pmatrix} - \begin{pmatrix}0&0\\0&1\end{pmatrix} = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$로 맞다.

#### 8.4 Unitary operator ★★★

$$U^\dagger U = U U^\dagger = \mathbb{1}$$

를 만족하는 연산자를 **unitary operator**라 한다. Part I의 직교행렬($O^TO = \mathbb{1}$)의 복소수 버전이다. 정의에서 곧바로 $U^{-1} = U^\dagger$임을 알 수 있다. **역행렬을 구하는 것이 켤레전치를 취하는 것만큼 쉽다.**

**핵심 성질: 내적을 보존한다.**

$$\langle U\phi\lvert U\psi\rangle = \langle\phi\rvert U^\dagger U\lvert\psi\rangle = \langle\phi\rvert\mathbb{1}\lvert\psi\rangle = \langle\phi\lvert\psi\rangle$$

내적이 보존되면 길이도 보존된다($\lvert\phi\rangle = \lvert\psi\rangle$로 두면 된다). 즉 **unitary는 단위벡터를 단위벡터로 보낸다.**

**양자 게이트가 unitary인 이유가 여기 있다.** 두 가지로 정리하자.

1. **확률이 보존된다.** 상태는 항상 단위벡터여야 하는데(확률의 합 = 1), unitary만이 이를 보장한다.
2. **가역적이다.** $U^{-1} = U^\dagger$가 항상 존재하므로 모든 양자 연산은 되돌릴 수 있다. 정보가 소실되지 않는다.

두 번째 성질 때문에 3장의 경고가 완성된다. Unitary는 절대 공간을 납작하게 만들지 않으므로 $\det U = 0$인 일이 일어나지 않고, 따라서 **det는 양자정보에서 쓸 일이 없다.**

**정리 3. Unitary operator의 고유값은 크기가 1이다.**

$U\lvert\psi\rangle = \lambda\lvert\psi\rangle$이고 $\lvert\psi\rangle$가 단위벡터라 하자. Unitary는 길이를 보존하므로

$$1 = \langle\psi\lvert\psi\rangle = \langle U\psi\lvert U\psi\rangle = \langle\lambda\psi\lvert\lambda\psi\rangle = \lambda^*\lambda\langle\psi\lvert\psi\rangle = |\lambda|^2$$

따라서 $\|\lambda\| = 1$이며, $\lambda = e^{i\theta}$ 꼴로 쓸 수 있다. $\blacksquare$

**Bridge에서 예고한 지점이 바로 여기다.** Unitary의 고유벡터는 크기가 **전혀** 변하지 않는다. 오직 위상만 $e^{i\theta}$만큼 돌아간다. 4.1절에서 "고유벡터는 크기만 변하는 벡터"라는 표현이 부정확하다고 경고한 이유가 이것이다. 양자정보에서 주인공이 되는 것은 정확히 **크기는 안 변하고 위상만 변하는** 경우다.

$$Z\lvert1\rangle = -\lvert1\rangle = e^{i\pi}\lvert1\rangle$$

크기는 그대로, 위상만 $\pi$만큼 돌았다. 그리고 B.2절에서 봤듯 이 위상차가 간섭을 통해 실제로 관측된다.

**한눈에 보기**

| | Hermitian $A = A^\dagger$ | Unitary $U^\dagger U = \mathbb{1}$ |
|---|---|---|
| 고유값 | 실수 | 크기 1인 복소수 $e^{i\theta}$ |
| 물리적 대응 | 관측량 (observable) | 게이트, 시간발전 |
| 하는 일 | 측정 결과를 정한다 | 상태를 회전시킨다 |
| 실수 버전 | 대칭행렬 $A = A^T$ | 직교행렬 $O^TO = \mathbb{1}$ |

#### 연습문제 8

**8-1.** $\begin{pmatrix}1 & 2+i \\ 2-i & 3\end{pmatrix}$가 Hermitian인지 확인하라.

**8-2.** Hadamard gate $H = \frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$이 Hermitian이면서 동시에 unitary임을 확인하라. 이로부터 $H^2 = \mathbb{1}$임을 보여라.

**8-3.** $H\lvert0\rangle$, $H\lvert1\rangle$, $H\lvert+\rangle$을 각각 계산하라. B.2절에서 주장한 "$H$가 $\lvert+\rangle$와 $\lvert-\rangle$를 완벽히 구별한다"는 말이 무슨 뜻인지 설명하라.

**8-4.** Phase gate $S = \begin{pmatrix}1&0\\0&i\end{pmatrix}$가 unitary임을 확인하고, 고유값을 구하여 정리 3을 확인하라.

**8-5.** $X = \begin{pmatrix}0&1\\1&0\end{pmatrix}$의 spectral decomposition을 구하라. (고유값과 고유벡터는 연습문제 4-1에서 이미 구했다.)

---

### 9장. Pauli matrices

#### 9.1 정의 ★★

$\mathbb{C}^2$에서 가장 자주 등장하는 세 개의 행렬이다. **여름학교 내내 이 셋을 보게 될 것이다.**

$$X = \begin{pmatrix}0&1\\1&0\end{pmatrix}, \qquad Y = \begin{pmatrix}0&-i\\i&0\end{pmatrix}, \qquad Z = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$$

이를 **Pauli matrices**라 하며, $\sigma_x, \sigma_y, \sigma_z$ 또는 $\sigma_1, \sigma_2, \sigma_3$으로도 쓴다. 항등행렬 $\mathbb{1}$을 $\sigma_0$ 또는 $I$로 두고 넷을 묶어 다루는 경우도 많다.

**직관적 의미**

- $X$: $\lvert0\rangle \leftrightarrow \lvert1\rangle$을 뒤바꾼다. 고전 컴퓨터의 NOT gate에 해당하여 **bit flip**이라 부른다.
- $Z$: $\lvert0\rangle$은 그대로 두고 $\lvert1\rangle$에만 $-1$을 곱한다. 상대위상을 뒤집으므로 **phase flip**이라 한다.
- $Y$: 사실 $Y = iXZ$이며, bit flip과 phase flip을 동시에 한다.

#### 9.2 기본 성질 ★★

**성질 1. 셋 다 Hermitian이면서 동시에 unitary다.**

$$\sigma^\dagger = \sigma, \qquad \sigma^\dagger \sigma = \mathbb{1}$$

두 성질을 함께 가지므로 다음이 따라온다.

$$X^2 = Y^2 = Z^2 = \mathbb{1}$$

Hermitian이라는 것은 **관측량으로 쓸 수 있다**는 뜻이고, unitary라는 것은 **게이트로도 쓸 수 있다**는 뜻이다. 파울리 행렬이 양자정보에서 그토록 자주 등장하는 이유가 이 이중 신분에 있다.

**성질 2. 고유값은 전부 $\pm1$이다.** ($\sigma^2 = \mathbb{1}$이므로 $\lambda^2 = 1$)

고유벡터는 각각 다르다. 이 표를 외워두면 편하다.

| 연산자 | $\lambda = +1$ | $\lambda = -1$ |
|---|---|---|
| $Z$ | $\lvert0\rangle$ | $\lvert1\rangle$ |
| $X$ | $\lvert+\rangle = \frac{1}{\sqrt2}(\lvert0\rangle+\lvert1\rangle)$ | $\lvert-\rangle = \frac{1}{\sqrt2}(\lvert0\rangle-\lvert1\rangle)$ |
| $Y$ | $\lvert{+i}\rangle = \frac{1}{\sqrt2}(\lvert0\rangle+i\lvert1\rangle)$ | $\lvert{-i}\rangle = \frac{1}{\sqrt2}(\lvert0\rangle-i\lvert1\rangle)$ |

**세 개의 서로 다른 orthonormal basis**가 나왔다는 점에 주목하자. 1.3절과 5.3절에서 강조했던 "기저는 좌표계의 선택"이 여기서 세 갈래로 구체화된다. 양자정보에서 "$X$ 기저로 측정한다"는 말은 $X$의 고유벡터 기저로 측정한다는 뜻이다.

#### 9.3 곱셈표와 비가환성 ★★

파울리 행렬끼리의 곱은 다음과 같다. **손으로 직접 확인해볼 것.**

$$XY = iZ, \qquad YZ = iX, \qquad ZX = iY$$

$$YX = -iZ, \qquad ZY = -iX, \qquad XZ = -iY$$

즉 순환 순서($X \to Y \to Z \to X$)로 곱하면 $+i$가, 거꾸로 곱하면 $-i$가 붙는다.

여기서 결정적인 사실이 보인다.

$$XZ = -ZX \ne ZX$$

**순서를 바꾸면 부호가 뒤집힌다.** 2.2절에서 "행렬 곱은 변환의 합성이므로 순서가 중요하다"고 했던 것의 가장 극적인 예다.

**교환자 (commutator)**

두 연산자가 얼마나 교환하지 않는지를 재는 양을 정의한다.

$$[A, B] \equiv AB - BA$$

$[A,B] = 0$이면 두 연산자는 **교환한다(commute)**고 말한다. 파울리 행렬의 경우

$$[X, Y] = XY - YX = iZ - (-iZ) = 2iZ$$

마찬가지로 $[Y,Z] = 2iX$, $[Z,X] = 2iY$이다.

**물리적 의미.** 두 관측량이 교환하지 않으면 **동시에 확정된 값을 가질 수 없다.** 이것이 불확정성 원리(uncertainty principle)의 수학적 원천이다. 예를 들어 $X$와 $Z$는 교환하지 않으므로, 어떤 상태도 $X$ 값과 $Z$ 값을 동시에 확정적으로 가질 수 없다. 실제로 $\lvert0\rangle$은 $Z$에 대해 확정적($\lambda = +1$)이지만 $X$로 측정하면 $\pm1$이 반반씩 나온다.[^9-1]

[^9-1]: 반대로 교환하는 두 관측량은 공통 고유벡터 기저를 가지므로 동시에 측정할 수 있다. 여름학교에서 "commuting observables"라는 표현이 나오면 이 뜻이다.

**반교환자 (anti-commutator)**

$$\{A, B\} \equiv AB + BA$$

파울리 행렬은 서로 다른 것끼리 **반교환**한다. 즉 $\{X, Y\} = XY + YX = iZ - iZ = 0$이다.

#### 9.4 파울리 행렬은 기저다 ★

7.4절에서 $\lvert i\rangle\langle j\rvert$ 네 개가 $2\times2$ 행렬 공간의 기저가 된다고 했다. 사실 $\{\mathbb{1}, X, Y, Z\}$도 마찬가지로 기저가 된다. 즉 임의의 $2\times2$ 행렬 $A$는

$$A = a_0\mathbb{1} + a_1 X + a_2 Y + a_3 Z$$

로 유일하게 쓸 수 있다. 특히 $A$가 Hermitian이면 계수 $a_i$가 전부 실수가 된다.

예를 들어 Hadamard gate는 $H = \frac{1}{\sqrt2}(X + Z)$이다. 직접 계산해보면

$$\frac{1}{\sqrt2}\left[\begin{pmatrix}0&1\\1&0\end{pmatrix} + \begin{pmatrix}1&0\\0&-1\end{pmatrix}\right] = \frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix} \quad \checkmark$$

#### 연습문제 9

**9-1.** $XZ$와 $ZX$를 직접 계산하여 $XZ = -ZX$임을 확인하라.

**9-2.** $Y = iXZ$임을 확인하라.

**9-3.** $X$의 고유값과 고유벡터가 표와 같음을 확인하라. (연습문제 4-1과 같은 계산이다.)

**9-4.** $\lvert0\rangle$을 $X$로 측정하면 $+1$과 $-1$이 각각 어떤 확률로 나오는가? 6.4절의 공식을 쓸 것.

**9-5.** $[Z, X] = 2iY$임을 확인하라.

---

### 10장. Tensor product

> **이 장은 반드시 읽을 것.** 표준 선형대수 강의에서 거의 다루지 않지만, 여름학교에서는 이틀째부터 쏟아진다. 시간이 부족하면 다른 장을 건너뛰더라도 이 장은 확보하자.

#### 10.1 왜 필요한가 ★★★

지금까지는 큐빗 하나만 다뤘다. 큐빗이 두 개면 어떻게 될까?

자연스러운 첫 추측은 "$\mathbb{C}^2$ 두 개니까 $\mathbb{C}^2 \oplus \mathbb{C}^2 = \mathbb{C}^4$, 차원이 $2+2=4$"일 것이다. 결론적으로 차원이 4인 것은 맞지만, **이유가 완전히 다르다.** 그리고 그 차이가 양자정보의 모든 것을 결정한다.

고전 비트 두 개를 생각해보자. 가능한 상태는 $00, 01, 10, 11$의 **네 가지**다. 각 경우가 하나의 기저벡터에 대응해야 하므로, 필요한 차원은 $2 \times 2 = 4$다. **더하기가 아니라 곱하기다.**

이 구조를 만들어내는 연산이 **tensor product (텐서곱)**이며 $\otimes$로 쓴다.

$$\mathbb{C}^2 \otimes \mathbb{C}^2 = \mathbb{C}^4$$

$$\dim(V \otimes W) = \dim V \times \dim W$$

큐빗이 2개일 때는 $2\times2 = 4$이고 $2+2$도 4라서 우연히 같지만, 3개가 되면 확연히 갈린다.

$$\underbrace{2 \times 2 \times 2 = 8}_{\text{tensor product}} \qquad \text{vs} \qquad \underbrace{2+2+2 = 6}_{\text{단순 합}}$$

일반적으로 큐빗 $n$개의 상태공간은 $\mathbb{C}^{2^n}$이며, **차원이 지수적으로 증가한다.** 큐빗 300개면 차원이 $2^{300}$으로, 관측 가능한 우주의 원자 수보다 많다. 이 지수적 크기가 양자컴퓨터의 잠재력이자, 고전 컴퓨터로 양자계를 시뮬레이션하기 어려운 이유다.

#### 10.2 계산 규칙 ★★★

**기저**

두 큐빗의 기저는 각 기저의 조합 네 개다.

$$\lvert0\rangle\otimes\lvert0\rangle, \quad \lvert0\rangle\otimes\lvert1\rangle, \quad \lvert1\rangle\otimes\lvert0\rangle, \quad \lvert1\rangle\otimes\lvert1\rangle$$

매번 $\otimes$를 쓰기 번거로우므로 다음과 같이 줄여 쓴다. 세 표기는 전부 같은 뜻이다.

$$\lvert0\rangle\otimes\lvert1\rangle = \lvert0\rangle\lvert1\rangle = \lvert01\rangle$$

**성분 계산 (Kronecker product)**

성분으로 계산할 때는 다음 규칙을 따른다. 첫 번째 벡터의 각 성분에 두 번째 벡터 전체를 곱해서 쌓는다.

$$\begin{pmatrix}a_1\\a_2\end{pmatrix}\otimes\begin{pmatrix}b_1\\b_2\end{pmatrix} = \begin{pmatrix}a_1 b_1\\a_1 b_2\\a_2 b_1\\a_2 b_2\end{pmatrix}$$

확인해보자.

$$\lvert01\rangle = \begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix} = \begin{pmatrix}1\cdot 0\\1\cdot 1\\0\cdot 0\\0\cdot 1\end{pmatrix} = \begin{pmatrix}0\\1\\0\\0\end{pmatrix}$$

$\mathbb{C}^4$의 두 번째 기저벡터가 되었다. 성분 순서가 $\lvert00\rangle, \lvert01\rangle, \lvert10\rangle, \lvert11\rangle$ 순임을 확인하자. 이진수를 세는 순서와 같다.

**연산자의 텐서곱**

행렬도 같은 방식으로 곱한다.

$$A \otimes B = \begin{pmatrix}a_{11}B & a_{12}B \\ a_{21}B & a_{22}B\end{pmatrix}$$

각 성분 자리에 행렬 $B$가 통째로 들어간다. 예를 들어

$$X\otimes X = \begin{pmatrix}0\cdot X & 1\cdot X\\ 1\cdot X & 0\cdot X\end{pmatrix} = \begin{pmatrix}0&0&0&1\\0&0&1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}$$

**핵심 규칙**

$$(A\otimes B)(\lvert\psi\rangle\otimes\lvert\phi\rangle) = A\lvert\psi\rangle \otimes B\lvert\phi\rangle$$

**각자 자기 짝에게만 작용한다.** 이 규칙만 알면 성분 계산 없이 대부분의 문제가 풀린다. 예를 들어

$$(X\otimes X)\lvert00\rangle = X\lvert0\rangle\otimes X\lvert0\rangle = \lvert1\rangle\otimes\lvert1\rangle = \lvert11\rangle$$

위 행렬의 첫 번째 열이 $(0,0,0,1)^T = \lvert11\rangle$인 것과 일치한다.

**내적**

$$\big(\langle a\rvert\otimes\langle b\rvert\big)\big(\lvert c\rangle\otimes\lvert d\rangle\big) = \langle a\lvert c\rangle\,\langle b\lvert d\rangle$$

역시 자기 짝끼리만 만난다. 예를 들어 $\langle 01\lvert01\rangle = \langle0\lvert0\rangle\langle1\lvert1\rangle = 1\cdot1 = 1$이고, $\langle 01\lvert10\rangle = \langle0\lvert1\rangle\langle1\lvert0\rangle = 0\cdot0 = 0$이다.

#### 10.3 Entanglement ★★★

이제 이 장의 진짜 목적지에 도착했다.

두 큐빗의 일반적인 상태는 네 기저의 선형결합이다.

$$\lvert\Psi\rangle = c_{00}\lvert00\rangle + c_{01}\lvert01\rangle + c_{10}\lvert10\rangle + c_{11}\lvert11\rangle$$

어떤 상태들은 각 큐빗의 상태를 따로 지정해서 만들 수 있다. 즉

$$\lvert\Psi\rangle = \lvert\psi\rangle\otimes\lvert\phi\rangle$$

꼴로 쓸 수 있다. 이런 상태를 **product state (곱 상태)** 또는 separable state라 한다. "1번 큐빗은 이 상태, 2번 큐빗은 저 상태"라고 각각 말할 수 있는 경우다.

그런데 **모든 상태가 이렇게 쓰이지는 않는다.** 그렇게 쓸 수 없는 상태를 **entangled state (얽힌 상태)**라 한다.

> **얽힘의 정의는 신비로운 것이 아니다.**
> "$\otimes$ 꼴로 인수분해되지 않는다"는 **순수하게 대수적인 성질**이다.

**Bell state가 얽혀 있음을 증명하자**

가장 유명한 얽힘 상태는 다음이다.

$$\lvert\Phi^+\rangle = \frac{1}{\sqrt2}\big(\lvert00\rangle + \lvert11\rangle\big)$$

이것이 product state가 **아님**을 보이자. 귀류법을 쓴다. 만약 product state라면 어떤 $\lvert\psi\rangle = a\lvert0\rangle + b\lvert1\rangle$과 $\lvert\phi\rangle = c\lvert0\rangle + d\lvert1\rangle$이 존재하여

$$\lvert\psi\rangle\otimes\lvert\phi\rangle = ac\lvert00\rangle + ad\lvert01\rangle + bc\lvert10\rangle + bd\lvert11\rangle = \frac{1}{\sqrt2}\lvert00\rangle + \frac{1}{\sqrt2}\lvert11\rangle$$

계수를 비교하면 다음 네 조건을 얻는다.

$$ac = \frac{1}{\sqrt2}, \qquad ad = 0, \qquad bc = 0, \qquad bd = \frac{1}{\sqrt2}$$

첫 번째 식에서 $ac \ne 0$이므로 $a \ne 0$이고 $c \ne 0$이다. 그런데 두 번째 식 $ad = 0$에서 $a \ne 0$이므로 $d = 0$이어야 한다. 그러면 네 번째 식이 $b \cdot 0 = \frac{1}{\sqrt2}$, 즉 $0 = \frac{1}{\sqrt2}$가 되어 **모순이다.** $\blacksquare$

따라서 $\lvert\Phi^+\rangle$은 어떤 방법으로도 두 개의 개별 큐빗 상태로 분리할 수 없다.

**이것이 의미하는 바.** "1번 큐빗은 어떤 상태인가?"라는 질문에 **답이 존재하지 않는다.** 두 큐빗이 개별적으로는 상태를 갖지 않고 오직 전체로서만 상태를 갖는다. 얽힘이 양자정보의 핵심 자원인 이유가 여기 있으며, 양자 텔레포테이션, 초고밀도 부호화, Bell 부등식 위배가 전부 이 성질에서 나온다.

**네 개의 Bell state**

다음 네 상태를 묶어 **Bell basis**라 하며, $\mathbb{C}^4$의 orthonormal basis를 이룬다. 넷 다 얽혀 있다.

$$\lvert\Phi^\pm\rangle = \frac{1}{\sqrt2}\big(\lvert00\rangle \pm \lvert11\rangle\big), \qquad \lvert\Psi^\pm\rangle = \frac{1}{\sqrt2}\big(\lvert01\rangle \pm \lvert10\rangle\big)$$

#### 10.4 CNOT gate ★★

얽힘을 실제로 만들어내는 게이트를 하나 보자. **CNOT (controlled-NOT)**은 첫 번째 큐빗(control)이 $\lvert1\rangle$일 때만 두 번째 큐빗(target)에 $X$를 가한다.

$$\text{CNOT} = \begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}$$

작용을 정리하면 다음과 같다.

$$\lvert00\rangle \to \lvert00\rangle, \quad \lvert01\rangle\to\lvert01\rangle, \quad \lvert10\rangle\to\lvert11\rangle, \quad \lvert11\rangle\to\lvert10\rangle$$

**Bell state 만들기.** $\lvert00\rangle$에서 시작해 첫 큐빗에 $H$를 걸고 CNOT을 가하면

$$\lvert00\rangle \xrightarrow{H\otimes\mathbb{1}} \frac{1}{\sqrt2}\big(\lvert00\rangle + \lvert10\rangle\big) \xrightarrow{\text{CNOT}} \frac{1}{\sqrt2}\big(\lvert00\rangle + \lvert11\rangle\big) = \lvert\Phi^+\rangle$$

**얽힘이 생성되었다.** 게이트 두 개면 충분하다.

여기서 주목할 점이 있다. CNOT은 $A\otimes B$ 꼴로 **쓸 수 없다.** 만약 그렇게 쓸 수 있다면 10.2절의 규칙에 의해 product state는 항상 product state로 남을 것이고, 얽힘은 절대 생성되지 않을 것이다. **얽힘을 만들려면 반드시 2큐빗 게이트가 필요하다.**

#### 연습문제 10

**10-1.** $\lvert1\rangle\otimes\lvert0\rangle$을 $\mathbb{C}^4$의 열벡터로 나타내라.

**10-2.** $\lvert+\rangle\otimes\lvert+\rangle$을 전개하여 $\lvert00\rangle, \lvert01\rangle, \lvert10\rangle, \lvert11\rangle$의 선형결합으로 써라. 이 상태는 얽혀 있는가?

**10-3.** $Z\otimes X$를 $4\times4$ 행렬로 써라.

**10-4.** $(X\otimes\mathbb{1})\lvert\Phi^+\rangle$을 계산하라. 결과는 어떤 Bell state인가?

**10-5.** $\lvert\Psi^-\rangle = \frac{1}{\sqrt2}(\lvert01\rangle - \lvert10\rangle)$이 얽힌 상태임을 10.3절과 같은 방법으로 증명하라.

**10-6.** 큐빗 10개의 상태를 기술하려면 복소수가 몇 개 필요한가? 50개라면?

---

### 11장. Operator function

#### 11.1 행렬의 함수 ★

$e^A$, $\sqrt{A}$ 같은 표현을 여름학교에서 만나게 될 것이다. 행렬을 지수함수에 넣는다는 것이 무슨 뜻일까?

답은 8.3절의 spectral decomposition에 있다. Hermitian operator가 $A = \sum_i \lambda_i\lvert i\rangle\langle i\rvert$로 분해된다면, 임의의 함수 $f$에 대해 다음과 같이 정의한다.

$$f(A) \equiv \sum_i f(\lambda_i)\,\lvert i\rangle\langle i\rvert$$

즉 **고유값에만 함수를 적용하고 고유벡터는 그대로 둔다.** 대각화된 기저에서 보면 그냥 대각 성분에 함수를 씌우는 것이다.

$$f\begin{pmatrix}\lambda_1 & 0\\0&\lambda_2\end{pmatrix} = \begin{pmatrix}f(\lambda_1)&0\\0&f(\lambda_2)\end{pmatrix}$$

#### 11.2 회전 게이트 ★

미적분학에서 배운 Taylor 급수를 쓰면 흥미로운 결과가 나온다. 파울리 행렬은 $X^2 = \mathbb{1}$을 만족하므로, $X$의 거듭제곱은 두 가지밖에 없다.

$$X^0 = \mathbb{1}, \quad X^1 = X, \quad X^2 = \mathbb{1}, \quad X^3 = X, \quad \ldots$$

이제 지수함수의 Taylor 급수에 대입하자.

$$e^{-i\theta X/2} = \sum_{n=0}^\infty \frac{1}{n!}\left(\frac{-i\theta}{2}\right)^n X^n$$

$n$이 짝수인 항은 $\mathbb{1}$을, 홀수인 항은 $X$를 남기므로 급수가 두 덩어리로 갈라진다.

$$= \underbrace{\left[\sum_{k}\frac{(-1)^k}{(2k)!}\left(\frac{\theta}{2}\right)^{2k}\right]}_{\cos(\theta/2)}\mathbb{1} \; - \; i\underbrace{\left[\sum_{k}\frac{(-1)^k}{(2k+1)!}\left(\frac{\theta}{2}\right)^{2k+1}\right]}_{\sin(\theta/2)}X$$

$$\boxed{\ e^{-i\theta X/2} = \cos\frac{\theta}{2}\,\mathbb{1} - i\sin\frac{\theta}{2}\,X\ }$$

**무한급수가 두 항으로 닫혔다.** 이것을 $R_x(\theta)$라 부르며, Bloch sphere에서 $x$축을 중심으로 $\theta$만큼 회전시키는 게이트다. $Y, Z$에 대해서도 똑같이 성립한다.

일반적으로 $A^2 = \mathbb{1}$인 임의의 연산자에 대해 다음이 성립한다.

$$e^{i\theta A} = \cos\theta\,\mathbb{1} + i\sin\theta\,A$$

오일러 공식 $e^{i\theta} = \cos\theta + i\sin\theta$와 형태가 똑같다. 실제로 $A = 1$인 스칼라 경우가 바로 오일러 공식이다.

#### 11.3 Hermitian에서 unitary로 ★

이 장에서 가장 중요한 사실은 다음이다.

> $H$가 Hermitian이면 $U = e^{-iHt}$는 항상 unitary다.

증명은 짧다. $(e^{-iHt})^\dagger = e^{+iH^\dagger t} = e^{iHt}$이므로

$$U^\dagger U = e^{iHt}e^{-iHt} = \mathbb{1}$$

(지수 법칙을 쓸 때 두 지수가 교환해야 하는데, 여기서는 같은 $H$라서 문제없다.)

**이것이 양자역학의 기본 구조다.** 슈뢰딩거 방정식의 해는

$$\lvert\psi(t)\rangle = e^{-iHt/\hbar}\lvert\psi(0)\rangle$$

이며, 여기서 $H$는 Hamiltonian(에너지 관측량, Hermitian)이다. 즉

$$\underbrace{\text{Hermitian}}_{\text{관측량, 에너지}} \quad\longrightarrow\quad \underbrace{\text{unitary}}_{\text{시간발전, 게이트}}$$

**8장에서 따로 배운 두 개념이 지수함수로 연결된다.** Hermitian은 "무엇이 측정되는가"를, 그로부터 생성된 unitary는 "시간에 따라 어떻게 변하는가"를 말해준다. 실험실에서 양자 게이트를 구현한다는 것은 결국 적절한 $H$를 만들어 적절한 시간 동안 켜두는 일이다.

#### 11.4 그 밖에 이름만 알아둘 것 ★

여름학교 후반부에 나올 수 있는 개념들이다. 지금 이해할 필요는 없고, **단어를 들어봤다는 정도면 충분하다.**

| 이름 | 한 줄 요약 |
|---|---|
| **Singular value decomposition (SVD)** | 정사각행렬이 아니어도 되는 일반화된 대각화. $A = UDV^\dagger$ |
| **Schmidt decomposition** | 얽힌 상태를 $\sum_i \lambda_i \lvert i_A\rangle\otimes\lvert i_B\rangle$ 꼴로 쓰는 것. SVD의 양자 버전이며, 얽힘의 양을 재는 출발점 |
| **Density operator** $\rho$ | 상태를 벡터가 아니라 행렬로 기술하는 방법. 얽힌 계의 부분을 다룰 때 필요 |
| **Partial trace** | 여러 큐빗 중 일부만 남기고 나머지를 "지우는" 연산 |
| **Trace** $\text{tr}(A) = \sum_i A_{ii}$ | 대각합. 기저를 바꿔도 값이 변하지 않으며, 고유값의 합과 같다 |

이 중 **trace**만은 지금 알아두면 좋다. 정의가 간단하고 계산도 쉬우며, 여름학교 첫날부터 나올 가능성이 높다.

#### 연습문제 11

**11-1.** $Z^2 = \mathbb{1}$임을 이용해 $e^{-i\theta Z/2}$를 $\cos, \sin$으로 나타내라.

**11-2.** 11-1의 결과에 $\theta = \pi$를 대입하라. 결과를 $Z$와 비교하면 어떤 관계인가?

**11-3.** $e^{-i\theta X/2}\lvert0\rangle$을 계산하라. $\theta = \pi$일 때 어떤 상태가 되는가?

**11-4.** $\text{tr}(X)$, $\text{tr}(Z)$, $\text{tr}(\mathbb{1})$을 각각 구하라.

---

## 부록 A. 연습문제 해답

### 0장

**0-1.** $z^\* = 3-4i$, $\;\|z\|^2 = z^\*z = 9+16 = 25$

**0-2.** $\|a+b\|^2 = (a+b)^\*(a+b) = (a^\*+b^\*)(a+b) = \|a\|^2 + \|b\|^2 + a^\*b + ab^\*$. 마지막 두 항은 서로 켤레이므로 합이 $2\,\mathrm{Re}(a^\*b)$. 따라서 $\|a+b\|^2 = \|a\|^2+\|b\|^2+2\,\mathrm{Re}(a^\*b)$. **이 식이 B.2절의 간섭항이다.**

**0-3.** $\|1+i\| = \sqrt2$, 편각은 $\pi/4$. 따라서 $z = \sqrt2\,e^{i\pi/4}$

**0-4.** $\left\|\frac{1+i}{\sqrt2}\right\| = \frac{\sqrt2}{\sqrt2} = 1$

### 1장

**1-1.** 선형종속이다. $\vec{v} = 2\vec{u}$이므로 $2\vec{u} - \vec{v} = \vec{0}$이라는 자명하지 않은 조합이 0을 만든다.

**1-2.** $\hat{f}$가 직교정규이므로 계수는 내적으로 바로 나온다. $a = \hat{f}_1\cdot\vec{w} = \frac{1}{\sqrt2}(1+3) = 2\sqrt2$, $\;b = \hat{f}_2\cdot\vec{w} = \frac{1}{\sqrt2}(1-3) = -\sqrt2$. 검산: $2\sqrt2\cdot\frac{1}{\sqrt2}(1,1) - \sqrt2\cdot\frac{1}{\sqrt2}(1,-1) = (2,2)-(1,-1) = (1,3)$ ✓

**1-3.** 불가능하다. $\dim\mathbb{R}^3 = 3$이므로 4개 이상의 벡터는 반드시 선형종속이다.

**1-4.** 예: $\{1, x, x^2\}$. 차원은 3.

### 2장

**2-1.** (a) $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ (b) $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ (c) $\begin{pmatrix}1&0\\0&0\end{pmatrix}$

각각 $\hat{e}_1, \hat{e}_2$의 행선지를 열로 적으면 된다. (c)에서 $\hat{e}_2$는 원점으로 뭉개지므로 두 번째 열이 0이다.

**2-2.** $FR = \begin{pmatrix}0&-1\\-1&0\end{pmatrix}$, $\;RF = \begin{pmatrix}0&1\\1&0\end{pmatrix}$. 서로 다르다.

기하학적으로: "회전한 뒤 반사"와 "반사한 뒤 회전"은 결과가 다르다. 반사가 방향(orientation)을 뒤집기 때문에, 반사 이후의 회전은 반대 방향으로 도는 것처럼 보인다.

**2-3.** $v_1 + 2v_2 = 0$이므로 $\ker(B) = \text{span}\{(2,-1)\}$. 1차원이다.

**2-4.** $A$: $\text{rank}=2$, $\dim\ker = 0$ → 합 2 ✓ / $B$: $\text{rank}=1$, $\dim\ker=1$ → 합 2 ✓

### 3장

**3-1.** $\det A = 4-1 = 3$, $\;\det B = 4-4 = 0$. $B$는 평면을 직선으로 눌러버리므로 평행사변형의 넓이가 0이 되고, 따라서 역행렬이 없다. 2.3절에서 $\ker(B)\ne\{0\}$이었던 것과 같은 이야기다.

**3-2.** $\det R = \cos^2\theta + \sin^2\theta = 1$. 회전은 넓이를 바꾸지도, 방향을 뒤집지도 않으므로 배율이 정확히 1이다.

**3-3.** $B$를 가하면 부피가 $\det B$배, 이어서 $A$를 가하면 다시 $\det A$배가 된다. 배율은 곱해지므로 전체 배율은 $\det A \cdot \det B$이다.

### 4장

**4-1.** $\det(C-\lambda\mathbb{1}) = \lambda^2 - 1 = 0$이므로 $\lambda = \pm1$.
$\lambda=+1$: $v_1 = v_2$ → $\frac{1}{\sqrt2}(1,1)$ / $\lambda=-1$: $v_1 = -v_2$ → $\frac{1}{\sqrt2}(1,-1)$

**4-2.** $\lambda = +1$ → $(1,0)$, $\;\lambda=-1$ → $(0,1)$.
$\lambda=-1$인 고유벡터는 변환 후 **정반대로 뒤집힌다.** 일상적 의미의 "방향"은 바뀌지만, 여전히 같은 직선 위에 있으므로 정의상 고유벡터가 맞다.

**4-3.** $\lambda = 5, 2$이고 고유벡터는 $\hat{e}_1, \hat{e}_2$. 대각행렬은 이미 각 축 방향으로 늘이는 변환이므로, 표준기저가 곧 고유벡터 기저다. 즉 **이미 대각화되어 있다.**

**4-4.** $\det A = 3$, 고유값의 곱 $= 1\times3 = 3$ ✓

### 5장

**5-1.** $P(0) = \left\|\frac{1}{\sqrt3}\right\|^2 = \frac13$, $\;P(1) = \frac23$

**5-2.** $\left\|\frac{1+i}{2}\right\|^2 = \frac{1+1}{4} = \frac12$, $\;\left\|\frac{1}{\sqrt2}\right\|^2 = \frac12$. 합이 1이므로 정규화되어 있다. ✓

**5-3.** $\langle+\lvert\psi\rangle = \frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}(1 + i) = \frac{1+i}{2}$, $\;\langle-\lvert\psi\rangle = \frac{1-i}{2}$

$$\therefore\ \lvert\psi\rangle = \frac{1+i}{2}\lvert+\rangle + \frac{1-i}{2}\lvert-\rangle$$

**5-4.** 둘 다 $\frac12$.

### 6장

**6-1.** $\langle\psi\rvert = \frac{1}{\sqrt2}(1, -i)$이므로 $\langle\psi\lvert\psi\rangle = \frac12(1\cdot1 + (-i)(i)) = \frac12(1+1) = 1$ ✓
켤레를 취하지 않았다면 $\frac12(1 + i^2) = 0$이 되어 길이가 0인 엉터리 결과가 나온다. **6.1절에서 켤레가 필요한 이유가 이것이다.**

**6-2.** $\langle+\lvert-\rangle = \frac12(1\cdot1 + 1\cdot(-1)) = 0$. 직교한다.

**6-3.** $\langle+\lvert1\rangle = \frac{1}{\sqrt2}$, $\langle-\lvert1\rangle = -\frac{1}{\sqrt2}$이므로 $\lvert1\rangle = \frac{1}{\sqrt2}(\lvert+\rangle - \lvert-\rangle)$

**6-4.** 5-3의 계수를 쓰면 $P(+) = \left\|\frac{1+i}{2}\right\|^2 = \frac12$, $P(-) = \frac12$.

**6-5.** $\langle\phi\lvert\psi\rangle = \phi_1^\*\psi_1 + \phi_2^\*\psi_2$이고 $\langle\psi\lvert\phi\rangle = \psi_1^\*\phi_1 + \psi_2^\*\phi_2$. 후자의 켤레를 취하면 $\psi_1\phi_1^\* + \psi_2\phi_2^\*$가 되어 전자와 같다. ✓

### 7장

**7-1.** $\lvert1\rangle\langle0\rvert = \begin{pmatrix}0&0\\1&0\end{pmatrix}$

작용: $\lvert0\rangle \mapsto \langle0\lvert0\rangle\lvert1\rangle = \lvert1\rangle$, $\;\lvert1\rangle\mapsto\langle0\lvert1\rangle\lvert1\rangle = 0$
즉 $\lvert0\rangle$은 $\lvert1\rangle$로 올려보내고 $\lvert1\rangle$은 없애버린다. (양자역학의 raising operator가 이런 형태다.)

**7-2.** $\lvert+\rangle\langle+\rvert = \frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$. 제곱하면 $\frac14\begin{pmatrix}2&2\\2&2\end{pmatrix} = \frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ ✓

**7-3.** $\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix} + \frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix}$ ✓

**7-4.** 1행 2열 성분. (첨자를 0부터 세는 관례로는 $A_{01}$)

**7-5.** $A = a\lvert0\rangle\langle0\rvert + b\lvert0\rangle\langle1\rvert + c\lvert1\rangle\langle0\rvert + d\lvert1\rangle\langle1\rvert$

### 8장

**8-1.** 전치하면 $\begin{pmatrix}1&2-i\\2+i&3\end{pmatrix}$, 켤레를 취하면 $\begin{pmatrix}1&2+i\\2-i&3\end{pmatrix}$로 원래 행렬과 같다. Hermitian이다. ✓
(요령: 대각 성분이 실수이고, 대각선 대칭 위치의 두 성분이 서로 켤레이면 Hermitian이다.)

**8-2.** $H$는 실수 대칭행렬이므로 $H^\dagger = H^T = H$, 즉 Hermitian.
$H^2 = \frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}^2 = \frac12\begin{pmatrix}2&0\\0&2\end{pmatrix} = \mathbb{1}$
따라서 $H^\dagger H = H^2 = \mathbb{1}$이므로 unitary이기도 하다. **$H$를 두 번 걸면 원래대로 돌아온다.**

**8-3.** $H\lvert0\rangle = \lvert+\rangle$, $\;H\lvert1\rangle = \lvert-\rangle$, $\;H\lvert+\rangle = \lvert0\rangle$

마지막을 계산해보면 $H\cdot\frac{1}{\sqrt2}(1,1)^T = \frac12(1+1,\,1-1)^T = (1,0)^T = \lvert0\rangle$. 마찬가지로 $H\lvert-\rangle = \lvert1\rangle$.

따라서 $\lvert+\rangle$에 $H$를 걸면 확실히 $\lvert0\rangle$이 되어 측정 결과가 반드시 0이고, $\lvert-\rangle$은 반드시 1이 나온다. **그냥 측정하면 둘 다 50:50이라 구별 불가능했지만, $H$를 한 번 거치면 100% 구별된다.** B.2절에서 위상이 물리적 실체라고 한 근거가 이것이다.

**8-4.** $S^\dagger S = \begin{pmatrix}1&0\\0&-i\end{pmatrix}\begin{pmatrix}1&0\\0&i\end{pmatrix} = \mathbb{1}$ ✓
고유값은 $1$과 $i$이고 $\|1\| = \|i\| = 1$이므로 정리 3에 부합한다. $\lvert1\rangle$은 크기가 전혀 변하지 않고 위상만 $\pi/2$만큼 돈다.

**8-5.** 연습문제 4-1에서 $\lambda = +1$ → $\lvert+\rangle$, $\lambda = -1$ → $\lvert-\rangle$이었으므로

$$X = \lvert+\rangle\langle+\rvert - \lvert-\rangle\langle-\rvert$$

검산: $\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix} - \frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix} = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ ✓

### 9장

**9-1.** $XZ = \begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}1&0\\0&-1\end{pmatrix} = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $\;ZX = \begin{pmatrix}0&1\\-1&0\end{pmatrix}$

부호가 전부 반대이므로 $XZ = -ZX$ ✓ 참고로 $ZX = \begin{pmatrix}0&1\\-1&0\end{pmatrix} = iY$이다.

**9-2.** $iXZ = i\begin{pmatrix}0&-1\\1&0\end{pmatrix} = \begin{pmatrix}0&-i\\i&0\end{pmatrix} = Y$ ✓

**9-3.** 연습문제 4-1과 동일. $\lambda=+1$ → $\lvert+\rangle$, $\lambda=-1$ → $\lvert-\rangle$

**9-4.** $P(+1) = \|\langle+\lvert0\rangle\|^2 = \left\|\frac{1}{\sqrt2}\right\|^2 = \frac12$, $\;P(-1) = \frac12$

$\lvert0\rangle$은 $Z$에 대해서는 확정적($+1$이 확률 1)이지만 $X$에 대해서는 완전히 무작위다. **$[X,Z]\ne0$이 이런 결과를 낳는다.**

**9-5.** $[Z,X] = ZX - XZ = iY - (-iY) = 2iY$ ✓

### 10장

**10-1.** $\lvert10\rangle = (0,0,1,0)^T$

**10-2.** $\lvert+\rangle\otimes\lvert+\rangle = \frac12(\lvert00\rangle+\lvert01\rangle+\lvert10\rangle+\lvert11\rangle)$

**얽혀 있지 않다.** 애초에 $\otimes$로 만들었으므로 정의상 product state다. 네 항이 전부 나타난다고 해서 얽힌 것이 아니라는 점에 주의하자. **얽힘의 판정 기준은 항의 개수가 아니라 인수분해 가능성이다.**

**10-3.** $Z\otimes X = \begin{pmatrix}1\cdot X & 0\\ 0 & -1\cdot X\end{pmatrix} = \begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}$

**10-4.** $(X\otimes\mathbb{1})\lvert\Phi^+\rangle = \frac{1}{\sqrt2}(X\lvert0\rangle\otimes\lvert0\rangle + X\lvert1\rangle\otimes\lvert1\rangle) = \frac{1}{\sqrt2}(\lvert10\rangle+\lvert01\rangle) = \lvert\Psi^+\rangle$

**한쪽 큐빗만 건드려도 Bell state 사이를 이동할 수 있다.** 초고밀도 부호화(superdense coding)의 핵심 아이디어다.

**10-5.** product state라 가정하면 $ac = 0$, $ad = \frac{1}{\sqrt2}$, $bc = -\frac{1}{\sqrt2}$, $bd = 0$이다.
$ad \ne 0$에서 $a\ne0$, 그런데 $ac = 0$이므로 $c = 0$. 그러면 $bc = 0 \ne -\frac{1}{\sqrt2}$로 모순. $\blacksquare$

**10-6.** 큐빗 10개면 $2^{10} = 1024$개. 50개면 $2^{50} \approx 1.1\times10^{15}$개로, 복소수 하나를 16바이트로 저장한다 해도 약 18페타바이트가 필요하다. **고전 컴퓨터로 양자계를 시뮬레이션하기 어려운 이유가 이것이다.**

### 11장

**11-1.** $e^{-i\theta Z/2} = \cos\frac{\theta}{2}\mathbb{1} - i\sin\frac{\theta}{2}Z = \begin{pmatrix}e^{-i\theta/2}&0\\0&e^{i\theta/2}\end{pmatrix}$

**11-2.** $\theta=\pi$이면 $-iZ$가 된다. 즉 $Z$와 global phase $-i$만큼만 차이가 나며, B.2절에서 봤듯 global phase는 물리적으로 무의미하다. **따라서 $R_z(\pi)$와 $Z$는 물리적으로 같은 게이트다.**

**11-3.** $e^{-i\theta X/2}\lvert0\rangle = \cos\frac{\theta}{2}\lvert0\rangle - i\sin\frac{\theta}{2}\lvert1\rangle$

$\theta = \pi$이면 $-i\lvert1\rangle$이 되어, global phase를 빼면 $\lvert1\rangle$이다. **$x$축을 중심으로 180도 회전시키면 $\lvert0\rangle$이 $\lvert1\rangle$로 간다.** ($X$가 bit flip인 것과 일관된다.)

**11-4.** $\text{tr}(X) = 0+0 = 0$, $\;\text{tr}(Z) = 1+(-1) = 0$, $\;\text{tr}(\mathbb{1}) = 2$

파울리 행렬은 셋 다 trace가 0이다. 고유값이 $+1, -1$이고 trace가 고유값의 합이므로 당연한 결과다.

---

## 부록 B. 기호 대조표

여름학교에서 기호가 막힐 때 펼칠 페이지다. 세 번째 열은 Part I에서 실수 공간으로 배운 대응물이다.

| 기호 | 읽는 법 / 뜻 | Part I의 대응물 |
|---|---|---|
| $z^\*$ | $z$의 켤레복소수 | (실수에서는 $z^\* = z$) |
| $\lvert\psi\rangle$ | ket. 열벡터 | 벡터 $\vec{v}$ |
| $\langle\psi\rvert$ | bra. 행벡터, ket의 켤레전치 | 전치 $\vec{v}^{\,T}$ |
| $\langle\phi\lvert\psi\rangle$ | 내적. **스칼라** | 점곱 $\vec{u}\cdot\vec{v}$ |
| $\lvert\psi\rangle\langle\phi\rvert$ | 외적. **행렬** | (거의 다루지 않음) |
| $\lvert\psi\rangle\langle\psi\rvert$ | 사영연산자 $P$, $P^2 = P$ | 정사영 행렬 |
| $\sum_i\lvert i\rangle\langle i\rvert = \mathbb{1}$ | completeness relation | 기저 전개의 다른 표현 |
| $\langle\phi\rvert A\lvert\psi\rangle$ | 행렬 성분. $A_{ij} = \langle i\rvert A\lvert j\rangle$ | $\vec{u}^{\,T}A\vec{v}$ |
| $A^T$ | 전치 | 전치 |
| $A^\*$ | 성분별 켤레 | (변화 없음) |
| $A^\dagger$ | adjoint, $(A^T)^\*$ | 전치 $A^T$ |
| $A = A^\dagger$ | Hermitian. 관측량 | 대칭행렬 $A = A^T$ |
| $U^\dagger U = \mathbb{1}$ | unitary. 게이트 | 직교행렬 $O^TO = \mathbb{1}$ |
| $A = \sum_i\lambda_i\lvert i\rangle\langle i\rvert$ | spectral decomposition | 대각화 $A = PDP^{-1}$ |
| $[A,B] = AB-BA$ | 교환자 | (행렬곱의 비가환성) |
| $\{A,B\} = AB+BA$ | 반교환자 | — |
| $\otimes$ | tensor product | (다루지 않음) |
| $\lvert\phi\rangle\lvert\psi\rangle$, $\lvert\phi\psi\rangle$ | $\lvert\phi\rangle\otimes\lvert\psi\rangle$의 줄임 | — |
| $\mathbb{1}$, $I$ | 항등연산자 | 단위행렬 |
| $\text{tr}(A)$ | 대각합 $\sum_i A_{ii}$ | 대각합 |

**기억할 한 줄:** 실수 공간에서 $T$가 붙던 자리에 복소수 공간에서는 $\dagger$가 붙는다.

---

## 부록 C. 다음 단계

### C.1 표준 교재

양자정보의 표준 교재는 **Nielsen & Chuang, _Quantum Computation and Quantum Information_** 이다. 이 노트가 다룬 내용이 이 책 **§2.1 "Linear algebra"** (61쪽부터)에 대응한다. 소절 구성은 다음과 같으며, 이 노트의 어느 장에 해당하는지 함께 적었다.

| N&C | 제목 | 이 노트 |
|---|---|---|
| §2.1.1 | Bases and linear independence | 1장 |
| §2.1.2 | Linear operators and matrices | 2장 |
| §2.1.3 | The Pauli matrices | 9장 |
| §2.1.4 | Inner products | 6, 7장 |
| §2.1.5 | Eigenvectors and eigenvalues | 4장 |
| §2.1.6 | Adjoints and Hermitian operators | 8장 |
| §2.1.7 | Tensor products | 10장 |
| §2.1.8 | Operator functions | 11장 |
| §2.1.9 | The commutator and anti-commutator | 9장 |
| §2.1.10 | The polar and singular value decompositions | 11.4절 (이름만) |

이 노트에는 있지만 N&C §2.1에는 없는 것이 하나 있다. **Part I의 기하학적 그림 전체**다. N&C는 선형대수를 어느 정도 수강한 독자를 전제하고 곧바로 $\mathbb{C}^n$에서 시작하기 때문이다. 반대로 N&C에는 있지만 이 노트에서 뺀 것도 있는데, 대표적으로 §2.1.10의 polar/singular value decomposition이다.

책 62쪽에는 양자역학 표기와 그에 대응하는 선형대수 개념을 나란히 정리한 표(Figure 2.1)가 있다. 부록 B와 같은 용도이니 함께 보면 좋다.

### C.2 읽는 순서에 대한 조언

N&C 저자들 스스로가 양자역학에 익숙하지 않은 독자에게 다음과 같이 권한다. **§2.1을 처음에는 빠르게 훑으면서 표기법의 기본만 파악하고**, 곧바로 2장의 본론인 양자역학의 공준(postulates)으로 넘어간 뒤, 필요해질 때마다 선형대수 부분으로 돌아와 깊이 공부하라는 것이다.

저자들이 지적하는 바에 따르면, 양자역학의 공준을 소화하는 데 가장 큰 장애물은 공준 자체가 아니라 **그것을 이해하는 데 필요한 방대한 선형대수 개념들**이며, 여기에 물리학자 특유의 Dirac notation이 겹치면서 실제보다 훨씬 어려워 보이게 된다는 것이다.

이 노트는 정확히 그 장애물을 미리 치워두려는 시도다. 여름학교에서 새 개념이 나올 때마다 이 노트의 해당 장으로 돌아와 확인하는 방식으로 쓰면 가장 효과적일 것이다.

### C.3 여름학교에서 곧 만나게 될 것들

이 노트를 다 읽었다면 다음 개념들을 만날 준비가 되어 있다.

| 주제 | 이 노트에서 준비한 부분 |
|---|---|
| 양자역학의 공준 (postulates) | 5장(상태), 8장(측정과 시간발전) |
| Bloch sphere | 5장, 9장, 11장 |
| 양자 게이트와 회로 | 8장, 9장, 10장 |
| Quantum teleportation | 10장 (얽힘, Bell state) |
| Density operator $\rho$ | 7장 (외적, 사영연산자) |
| Deutsch, Grover, Shor 알고리즘 | B.2절 (간섭), 10장 (텐서곱) |

---

**끝.** 궁금한 점이 있다면 다시 노트를 살펴보는 것을 권한다. 막히거나 그래도 여전히 잘 모르겠다면 나에게 물어봐도 좋다. 여름학교에서 많은 것을 배우고 돌아오길 바란다.
