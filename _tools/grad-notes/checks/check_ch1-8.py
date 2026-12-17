# -*- coding: utf-8 -*-
"""1-8편 본문의 식을 검산한다.

    python check_ch1-8.py

하나라도 틀리면 1 을 돌려준다.
"""
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I, oo, pi = sp.I, sp.oo, sp.pi
x, p, k, e, x0, p0 = sp.symbols("x p k epsilon x0 p0", real=True)
hb, d, mu = sp.symbols("hbar d mu", positive=True)
zero = lambda q: sp.simplify(sp.expand(q)) == 0
whole = lambda q, v=x: sp.integrate(sp.expand(q), (v, -oo, oo))
P = lambda f: -I * hb * sp.diff(f, x)

# ---------------------------------------------------------------- overlap, f(x)
g = pi ** sp.Rational(-1, 4) * sp.exp(-x ** 2 / 2)
ok("그림 1 왼쪽: overlap = exp(−1.2²/4)", zero(sp.simplify(whole(g * g.subs(x, x - sp.Rational(6, 5)))) - sp.exp(-sp.Rational(9, 25))))
ok("그림 1 오른쪽: 짝함수와 홀함수는 직교", whole(g * sp.sqrt(2) * x * g) == 0)
u, v = sp.symbols("u v", real=True)
ok("(1.244) x″²δ(x′ − x″) = x′²δ(x′ − x″)",
   sp.integrate(v ** 2 * sp.DiracDelta(u - v) * sp.cos(v), (v, -oo, oo)) == u ** 2 * sp.cos(u))

# ---------------------------------------------------------------- 운동량
f = sp.Function("f")
ok("(1.247) f(x − ε) 의 1차 항 = −(ip/ħ) f", zero(sp.diff(f(x - e), e).subs(e, 0).doit() - (-I / hb) * P(f(x))))
ok("[x, p] = iħ", zero(x * P(f(x)) - P(x * f(x)) - I * hb * f(x)))
A, B = (1 + I * x) * sp.exp(-x ** 2), (x - 2 * I) * sp.exp(-x ** 2 / 2)
ok("p 는 Hermitian", zero(whole(sp.conjugate(B) * P(A)) - sp.conjugate(whole(sp.conjugate(A) * P(B)))))
Q = lambda q: hb * sp.diff(q, x)
ok("−i 가 없으면 Hermitian 이 아니다", not zero(whole(sp.conjugate(B) * Q(A)) - sp.conjugate(whole(sp.conjugate(A) * Q(B)))))
# p|x0⟩ = +iħ ∂|x0⟩/∂x0 : δ 대신 좁은 Gaussian 으로 확인한다
spike = sp.exp(-(x - x0) ** 2 / (2 * d ** 2))
ok("p|x′⟩ = +iħ ∂/∂x′|x′⟩", zero(P(spike) - I * hb * sp.diff(spike, x0)))

# ---------------------------------------------------------------- ⟨x′|p′⟩
pw = sp.exp(I * p * x / hb) / sp.sqrt(2 * pi * hb)
ok("(1.260) p⟨x|p⟩ = −iħ∂⟨x|p⟩/∂x", zero(P(pw) - p * pw))
ok("파장 2πħ/p", sp.simplify(pw.subs(x, x + 2 * pi * hb / p) / pw) == 1)
ok("(1.263) ħ = 1 에서 N² 2πħ = 1", sp.simplify((1 / sp.sqrt(2 * pi * hb)) ** 2 * 2 * pi * hb) == 1)
ok("⟨p|x|α⟩ = iħ ∂φ/∂p", zero(I * hb * sp.diff(sp.conjugate(pw), p) - x * sp.conjugate(pw)))

# ---------------------------------------------------------------- Gaussian wave packet
psi = sp.exp(I * k * x - x ** 2 / (2 * d ** 2)) / (pi ** sp.Rational(1, 4) * sp.sqrt(d))
rho = sp.exp(-x ** 2 / d ** 2) / (sp.sqrt(pi) * d)
ok("|ψ|²", zero(sp.simplify(psi * sp.conjugate(psi)) - rho))
ok("normalization", sp.simplify(whole(rho)) == 1)
ok("(1.268) ⟨x⟩ = 0, (1.269) ⟨x²⟩ = d²/2", whole(x * rho) == 0 and zero(whole(x ** 2 * rho) - d ** 2 / 2))
ok("pψ = (ħk + iħx/d²)ψ", zero(sp.simplify(P(psi) / psi) - (hb * k + I * hb * x / d ** 2)))
m1 = whole((hb * k + I * hb * x / d ** 2) * rho)
m2 = whole((hb ** 2 * k ** 2 + hb ** 2 * x ** 2 / d ** 4) * rho)
ok("(1.271a) ⟨p⟩ = ħk", zero(m1 - hb * k))
ok("(1.271b) ⟨p²⟩ = ħ²k² + ħ²/2d²", zero(m2 - hb ** 2 * k ** 2 - hb ** 2 / (2 * d ** 2)))
ok("⟨p²⟩ 를 두 번 미분하여", zero(whole(sp.simplify(sp.conjugate(psi) * P(P(psi)) / rho) * rho) - m2))
ok("(1.273) 곱 = ħ²/4", zero(d ** 2 / 2 * (m2 - m1 ** 2) - hb ** 2 / 4))

# 등호의 조건
C = sp.exp(I * p0 * x / hb - mu * (x - x0) ** 2 / 2)
ok("(p − ⟨p⟩)ψ = iħμ(x − ⟨x⟩)ψ 의 해", zero(sp.simplify((P(C) - p0 * C) / C) - I * hb * mu * (x - x0)))
ok("μ = 1/d², x0 = 0 이면 (1.267)", zero(sp.simplify(sp.log(C.subs({mu: 1 / d ** 2, x0: 0, p0: hb * k}) / sp.exp(I * k * x - x ** 2 / (2 * d ** 2))))))

# ---------------------------------------------------------------- momentum space
q = sp.symbols("q", real=True)
ok("완전제곱", zero(-I * q * x - x ** 2 / (2 * d ** 2) + (x + I * q * d ** 2) ** 2 / (2 * d ** 2) + q ** 2 * d ** 2 / 2))
pref = 1 / sp.sqrt(2 * pi * hb) / (pi ** sp.Rational(1, 4) * sp.sqrt(d)) * sp.sqrt(2 * pi) * d
ok("앞의 상수 √(d/ħ√π)", sp.simplify(pref ** 2 - d / (hb * sp.sqrt(pi))) == 0)
t = np.linspace(-40, 40, 400001)
D, K, H = 1.3, 2.1, 0.7
num = lambda s: (np.exp(-1j * s * t / H + 1j * K * t - t ** 2 / (2 * D ** 2))).sum() * (t[1] - t[0]) / np.sqrt(2 * np.pi * H) / (np.pi ** .25 * np.sqrt(D))
ok("(1.274) 수치 적분과 같다", all(abs(num(s) - np.sqrt(D / (H * np.sqrt(np.pi))) * np.exp(-(s - H * K) ** 2 * D ** 2 / (2 * H ** 2))) < 1e-9
                             for s in (0.0, 1.0, 1.47, 2.5)))
phi2 = d / (hb * sp.sqrt(pi)) * sp.exp(-q ** 2 * d ** 2 / hb ** 2)
ok("∫|φ|² = 1, 운동량의 dispersion = ħ²/2d²", sp.simplify(whole(phi2, q)) == 1 and zero(whole(q ** 2 * phi2, q) - hb ** 2 / (2 * d ** 2)))

# 넓게 퍼지는 쪽은 높이가 0 으로 가고, 유한한 구간 안에서는 평평해진다
ok("d → ∞ 이면 |ψ|² 의 높이 → 0, 유한한 구간의 비 → 1", sp.limit(rho.subs(x, 0), d, sp.oo) == 0 and sp.limit(rho.subs(x, 3) / rho.subs(x, 0), d, sp.oo) == 1)
ok("d → 0 이면 |φ|² 의 높이 → 0, 유한한 구간의 비 → 1", sp.limit(phi2.subs(q, 0), d, 0, "+") == 0 and sp.limit(phi2.subs(q, 3) / phi2.subs(q, 0), d, 0, "+") == 1)

# 극한: 확률 밀도는 넓이가 1, wave function 의 넓이는 √d 에 비례
area = sp.simplify(whole(psi.subs(k, 0)))
ok("k = 0 에서 ψ 의 넓이 = √2 π^¼ √d", sp.simplify(area - sp.sqrt(2) * pi ** sp.Rational(1, 4) * sp.sqrt(d)) == 0)
ok("d → 0 이면 그 넓이는 0", sp.limit(area, d, 0, "+") == 0)
aphi = sp.simplify(whole(sp.sqrt(d / (hb * sp.sqrt(pi))) * sp.exp(-q ** 2 * d ** 2 / (2 * hb ** 2)), q))
ok("d → ∞ 이면 φ 의 넓이도 0", sp.limit(aphi, d, oo) == 0)

# ---------------------------------------------------------------- 3차원과 단위
xs, ps = sp.symbols("x1:4", real=True), sp.symbols("p1:4", real=True)
prod = sp.prod([pw.subs({x: a, p: b}, simultaneous=True) for a, b in zip(xs, ps)])
full = sp.exp(I * sum(a * b for a, b in zip(xs, ps)) / hb) / (2 * pi * hb) ** sp.Rational(3, 2)
ok("(1.282) 세 방향의 곱", sp.simplify(prod / full) == 1)
L, M, S = sp.symbols("L M S", positive=True)                      # 길이, 질량, 시간
ok("⟨x′|p′⟩ 의 단위 = ħ 의 −1/2 제곱", sp.simplify(L ** sp.Rational(-1, 2) * (M * L / S) ** sp.Rational(-1, 2) / (M * L ** 2 / S) ** sp.Rational(-1, 2)) == 1)

print("\n모두 맞다" if not FAILED else "\n틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
