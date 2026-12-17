# -*- coding: utf-8 -*-
"""1-7편 본문의 식을 검산한다.

    python check_ch1-7.py

위치 operator 는 x 를 곱하는 것, translation 은 f(x) → f(x − a) 로 놓고 확인한다. 하나라도 틀리면 1 을 돌려준다.
"""
import math
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I = sp.I
x, y, a, b, e = sp.symbols("x y a b epsilon", real=True)
hb, D = sp.symbols("hbar Delta", positive=True)
f = sp.Function("f")
zero = lambda q: sp.simplify(sp.expand(q)) == 0

# ---------------------------------------------------------------- 연속 spectrum 과 위치 측정
u = sp.symbols("u", real=True)
ok("(1.184b) 를 |ξ″⟩ 에 작용하면 |ξ″⟩", sp.integrate(sp.DiracDelta(u - a) * sp.cos(u), (u, -sp.oo, sp.oo)) == sp.cos(a))
g = lambda t: np.exp(-t ** 2 / 2) / np.pi ** 0.25
t = np.linspace(-9, 9, 180001)
dt = t[1] - t[0]
win = abs(t - 0.4) <= 0.01
after = np.where(win, g(t), 0)
ok("(1.187) 뒤의 길이의 제곱 ≃ |ψ(x′)|²Δ", abs((after ** 2).sum() * dt / (g(0.4) ** 2 * 0.02) - 1) < 1e-2)

# ---------------------------------------------------------------- translation
T = lambda q, s: q.subs(x, x - s)
w = sp.exp(-x ** 2) * (1 + x + x ** 3)
ok("(1.199) 이어서 옮기기", zero(T(T(w, a), b) - T(w, a + b)))
ok("(1.198) inner product 가 변하지 않는다", abs(sp.N(sp.integrate(sp.expand(T(w, 2) ** 2), (x, -sp.oo, sp.oo)) - sp.integrate(sp.expand(w ** 2), (x, -sp.oo, sp.oo)), 30)) < 1e-12)
ok("[x, 𝒯(a)] = a𝒯(a), 1차까지 (1.207)", zero(x * T(w, a) - T(x * w, a) - a * T(w, a)))
ok("봉우리가 +a 로 옮겨진다", sp.solve(sp.diff(T(sp.exp(-x ** 2), a), x), x) == [a])
K = lambda q: -I * sp.diff(q, x)
ok("1 − iKε 의 1차 항 = f(x − ε) 의 1차 항", zero(sp.diff(f(x - e), e).subs(e, 0).doit() - (-I * K(f(x)))))
ok("(1.209) [x, K] = i", zero(x * K(f(x)) - K(x * f(x)) - I * f(x)))
ok("(1.209) [y, K_x] = 0", zero(y * K(f(x) * sp.sin(y)) - K(y * f(x) * sp.sin(y))))
z = sp.symbols("z")
ok("−iε[x, K] = ε 이면 [x, K] = i", sp.solve(-I * e * z - e, z) == [I])

# 1차 항의 꼴: A 가 anti-Hermitian 일 때만 (1 + εA)†(1 + εA) = 1 + O(ε²)
rng = np.random.default_rng(2)
M = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
H = M + M.conj().T
dev = lambda A, s: np.linalg.norm((np.eye(4) + s * A).conj().T @ (np.eye(4) + s * A) - np.eye(4))
ok("(1.203) Hermitian K 이면 unitarity 의 오차가 2차", abs(dev(-1j * H, 1e-3) / dev(-1j * H, 1e-4) - 100) < 1e-2)
ok("Hermitian 이 아니면 오차가 1차", abs(dev(-1j * M, 1e-4) / dev(-1j * M, 1e-5) - 10) < 1e-2)

# ---------------------------------------------------------------- generating function
X, P, dx = sp.symbols("x P dx")
F = X * P + P * dx
ok("(1.210) p = ∂F/∂x = P, X = ∂F/∂P = x + dx", sp.diff(F, X) == P and sp.diff(F, P) == X + dx)

# ---------------------------------------------------------------- finite translation
n, N = sp.symbols("n N", positive=True, integer=True)
ok("N(N−1)…(N−n+1)/Nⁿ → 1", all(sp.limit(sp.prod([(N - j) for j in range(m)]) / N ** m, N, sp.oo) == 1 for m in range(1, 6)))
poly = np.polynomial.Polynomial


def steps(count, s):
    p = poly([1.0])
    for _ in range(count):
        p = p - (s / count) * (p.deriv() - poly([0, 1]) * p)
    return p


grid = np.linspace(-4, 7, 1101)
err = [np.max(abs(steps(c, 2.0)(grid) * np.exp(-grid ** 2 / 2) - np.exp(-(grid - 2) ** 2 / 2))) for c in (1, 4, 20, 40)]
ok("그림 5: N 이 커지면 어긋남이 줄어든다 (%.2f, %.2f, %.2f, %.2f)" % tuple(err), all(p > q for p, q in zip(err, err[1:])) and 1.7 < err[2] / err[3] < 2.5)

# ---------------------------------------------------------------- [p_i, p_j]
px, py = sp.symbols("p_x p_y", commutative=False)
A, B = -I * py * b / hb, -I * px * a / hb
ex = lambda q: 1 + q + q * q / 2
second = lambda q: sum(c for c in sp.expand(q).as_ordered_terms() if sp.degree(c.subs({a: e, b: e}).subs({px: 1, py: 1}), e) <= 2)
ok("(1.221) 2차까지 −ΔxΔy[p_y, p_x]/ħ²", sp.expand(second(ex(A) * ex(B)) - second(ex(B) * ex(A)) + a * b / hb ** 2 * (py * px - px * py)) == 0)
ok("두 방향의 translation 은 commute 한다", zero(f(x, y).subs(x, x - a).subs(y, y - b) - f(x, y).subs(y, y - b).subs(x, x - a)))

# ---------------------------------------------------------------- momentum eigenket, de Broglie
p, l = sp.symbols("p l", positive=True)
pw = sp.exp(I * p * x / hb)
ok("𝒯(l)|p′⟩ = exp(−ip′l/ħ)|p′⟩", zero(T(pw, l) / pw - sp.exp(-I * p * l / hb)))
ok("λ = 2πħ/p′ 만큼 옮기면 phase 가 1", sp.simplify(sp.exp(-I * p * l / hb).subs(l, 2 * sp.pi * hb / p)) == 1)
ok("(1.216) ¼|iħ|² = ħ²/4", sp.Abs(I * hb) ** 2 / 4 == hb ** 2 / 4)

# ---------------------------------------------------------------- Poisson bracket
q_, p_ = sp.symbols("q p", real=True)
pb = lambda A, B: sp.diff(A, q_) * sp.diff(B, p_) - sp.diff(A, p_) * sp.diff(B, q_)
pop = lambda s: -I * hb * sp.diff(s, x)
com = lambda A, B: (lambda s: A(B(s)) - B(A(s)))
xo, x2, p2 = (lambda s: x * s), (lambda s: x ** 2 * s), (lambda s: pop(pop(s)))
ok("[x², p]: 고전 2x, 양자 2x", pb(q_ ** 2, p_) == 2 * q_ and zero(com(x2, pop)(f(x)) / (I * hb) - 2 * x * f(x)))
ok("[x², p²]: 고전 4xp, 양자 2(xp + px)",
   pb(q_ ** 2, p_ ** 2) == 4 * q_ * p_ and zero(com(x2, p2)(f(x)) / (I * hb) - 2 * (xo(pop(f(x))) + pop(xo(f(x))))))
Aa, Bb, Cc = sp.symbols("A B C", commutative=False)
c = lambda m, k: m * k - k * m
jac = [c(Aa, c(Bb, Cc)), c(Bb, c(Cc, Aa)), c(Cc, c(Aa, Bb))]
ok("Jacobi identity, 항은 12개", sp.expand(sum(jac)) == 0 and sum(len(sp.expand(q).as_ordered_terms()) for q in jac) == 12)
ok("(1.232e)", sp.expand(c(Aa, Bb * Cc) - c(Aa, Bb) * Cc - Bb * c(Aa, Cc)) == 0)

print("\n모두 맞다" if not FAILED else "\n틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
