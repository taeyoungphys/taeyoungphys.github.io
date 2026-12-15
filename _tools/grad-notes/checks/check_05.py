# -*- coding: utf-8 -*-
"""대학원 QM 05편 — 본문과 풀이의 식을 검산한다. Gaussian 단위, 전하 e 의 부호는 정하지 않고 계산한 뒤 e < 0 을 넣는다."""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import jv, yv

BAD = []
I, pi = sp.I, sp.pi
hb, m, c = sp.symbols("hbar m c", positive=True)
e, B, t, t0 = sp.symbols("e B t t0", real=True)
x, y, z = X = sp.symbols("x y z", real=True)
lc = sp.LeviCivita


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        BAD.append(name)


zero = lambda q: sp.simplify(sp.expand(q)) == 0
A = [sp.Function("A%s" % q, real=True)(*X) for q in "xyz"]
phi = sp.Function("phi", real=True)(*X)
Lam = sp.Function("Lambda", real=True)(*X)
F = sp.Function("F")(*X)
curl = lambda v: [sum(lc(i, j, k) * sp.diff(v[k], X[j]) for j in range(3) for k in range(3)) for i in range(3)]
grad = lambda f: [sp.diff(f, q) for q in X]
div = lambda v: sum(sp.diff(v[i], X[i]) for i in range(3))
Bf, Ef = curl(A), [-g for g in grad(phi)]
p = lambda i: (lambda f: -I * hb * sp.diff(f, X[i]))
Pi = lambda i, a=A: (lambda f: -I * hb * sp.diff(f, X[i]) - e * a[i] / c * f)
com = lambda P, Q, f=F: P(Q(f)) - Q(P(f))


def H(f, a=A):
    return sum(Pi(i, a)(Pi(i, a)(f)) for i in range(3)) / (2 * m) + e * phi * f


print("1~3절")
V0 = sp.Function("V0", real=True)(t)
psi = sp.Function("psi")(x, t)
V = sp.Function("V", real=True)(x, t)
h1 = lambda f: -hb**2 / (2 * m) * sp.diff(f, x, 2) + V * f
th = sp.Integral(V0.subs(t, sp.Symbol("u")), (sp.Symbol("u"), t0, t)) / hb
new = sp.exp(-I * th) * psi
res = I * hb * sp.diff(new, t).doit() - h1(new) - V0 * new - sp.exp(-I * th) * (I * hb * sp.diff(psi, t) - h1(psi))
ok("(2.327) 새 ψ 가 V + V0(t) 의 식을 만족한다", zero(res))
ok("(2.329) 예: 1 μeV, 1 ns → 1.52 rad", abs(1e-6 * 1e-9 / 6.582119569e-16 - 1.52) < .005)

print("4절")
for i in range(3):
    ok("(2.342) [x_%d, H]/iħ" % i, zero(com(lambda f: X[i] * f, H) / (I * hb) - Pi(i)(F) / m))
ok("(2.341)", zero(sum(Pi(i)(Pi(i)(F)) for i in range(3)) - (sum(p(i)(p(i)(F)) - e / c * (p(i)(A[i] * F) + A[i] * p(i)(F)) + (e / c)**2 * A[i]**2 * F for i in range(3)))))
ok("(2.345)", all(zero(com(Pi(i), Pi(j)) - I * hb * e / c * sum(lc(i, j, k) * Bf[k] for k in range(3)) * F) for i in range(3) for j in range(3)))
for i in range(3):
    lhs = com(Pi(i), H) / (I * hb)
    rhs = e * Ef[i] * F + e / (2 * m * c) * sum(lc(i, j, k) * (Pi(j)(Bf[k] * F) - Bf[j] * Pi(k)(F)) for j in range(3) for k in range(3))
    ok("(2.347) 성분 %d" % i, zero(lhs - rhs))

print("5절")
R, S = sp.Function("R", real=True)(*X), sp.Function("S", real=True)(*X)
w = R * sp.exp(I * S / hb)
wc = R * sp.exp(-I * S / hb)
Hw = H(w)
Hc = sum((I * hb * sp.diff(I * hb * sp.diff(wc, q) - e * a / c * wc, q) - e * a / c * (I * hb * sp.diff(wc, q) - e * a / c * wc)) for q, a in zip(X, A)) / (2 * m) + e * phi * wc
dr = (wc * Hw - w * Hc) / (I * hb)
j = [sp.simplify((hb / (2 * I * m)) * (wc * sp.diff(w, q) - w * sp.diff(wc, q)) - e / (m * c) * a * w * wc) for q, a in zip(X, A)]
ok("(2.350) ∂ρ/∂t = −∇·j, j 는 (2.351)", zero(dr + div(j)))
ok("(2.353) j = (ρ/m)(∇S − eA/c)", all(zero(j[i] - R**2 / m * (sp.diff(S, X[i]) - e * A[i] / c)) for i in range(3)))
ok("(2.349) 전개", zero(sum(Pi(i)(Pi(i)(F)) for i in range(3)) - (-hb**2 * div(grad(F)) + I * hb * e / c * (2 * sum(A[i] * sp.diff(F, X[i]) for i in range(3)) + div(A) * F) + e**2 / c**2 * sum(a * a for a in A) * F)))

print("6절")
At = [a + g for a, g in zip(A, grad(Lam))]
G = sp.exp(I * e * Lam / (hb * c))
ok("(2.370)", all(zero(sp.exp(-I * e * Lam / (hb * c)) * p(i)(G * F) - p(i)(F) - e / c * sp.diff(Lam, X[i]) * F) for i in range(3)))
ok("(2.374)", zero(sp.expand(sp.exp(-I * e * Lam / (hb * c)) * sum(Pi(i, At)(Pi(i, At)(G * F)) for i in range(3))) - sum(Pi(i)(Pi(i)(F)) for i in range(3))))
Lt = sp.Function("L", real=True)(*X, t)
Ft = sp.Function("F")(*X, t)
Gt = sp.exp(I * e * Lt / (hb * c))
pt = phi - sp.diff(Lt, t) / c
At2 = [a + sp.diff(Lt, q) for a, q in zip(A, X)]
D2 = lambda a, f: sum(Pi(i, a)(Pi(i, a)(f)) for i in range(3)) / (2 * m)
lhs = I * hb * sp.diff(Gt * Ft, t) - D2(At2, Gt * Ft) - e * pt * Gt * Ft
ok("시간에 의존하는 Λ 에서도 ψ → e^{ieΛ/ħc}ψ", zero(sp.expand(lhs / Gt) - (I * hb * sp.diff(Ft, t) - D2(A, Ft) - e * phi * Ft)))
s1, s2 = [-B * y / 2, B * x / 2, 0], [-B * y, 0, 0]
ok("(2.360), (2.361) 의 B", curl(s1) == [0, 0, B] and curl(s2) == [0, 0, B])
ok("(2.362)", all(zero(s1[i] - sp.diff(B * x * y / 2, X[i]) - s2[i]) for i in range(3)))
Hs = lambda a: lambda f: sum(Pi(i, a)(Pi(i, a)(f)) for i in range(3)) / (2 * m)
ok("p_x 는 (2.361) 에서만 보존", zero(com(p(0), Hs(s2))) and not zero(com(p(0), Hs(s1))))
R0, a0, b0, ta = sp.symbols("R a b tau", real=True)
o = -1                                                          # e = −1, B = 1, m = c = 1 → 반시계 방향, ω = 1
pos = [a0 + R0 * sp.cos(ta), b0 + R0 * sp.sin(ta)]
v = [sp.diff(q, ta) for q in pos]
ok("궤도: dv/dt = (e/c) v×B, 전자는 반시계 방향", zero(sp.diff(v[0], ta) - o * v[1]) and zero(sp.diff(v[1], ta) + o * v[0]))
pl = [v[0] + o * (-pos[1]), v[1]]
ok("그림의 p: (2.361) 에서 p_x = b 로 일정", zero(pl[0] - b0))

print("7절")
rr, th_, al = sp.symbols("rho theta alpha", positive=True)
ok("(2.382) 바깥에서 B = 0, 둘레 적분 = πρ_a²B", sp.diff(rr * B * 1 / (2 * rr), rr) == 0 and sp.simplify(2 * pi * rr * B / (2 * rr) - pi * B) == 0)
Phi = sp.Symbol("Phi", real=True)
f = sp.Function("R")(rr) * sp.exp(I * sp.Symbol("n", integer=True) * th_)
n = sp.Symbol("n", integer=True)
Dt = lambda g: sp.diff(g, th_) - I * e * Phi / (2 * pi * hb * c) * g
ok("(2.383) m → m − eΦ/2πħc", zero(Dt(Dt(f)) + (n - e * Phi / (2 * pi * hb * c))**2 * f))
Ac = [-Phi * y / (2 * pi * (x * x + y * y)), Phi * x / (2 * pi * (x * x + y * y)), 0]
ok("A = ∇(Φθ/2π), 바깥에서 ∇×A = 0", all(zero(q) for q in curl(Ac)) and all(zero(Ac[i] - sp.diff(Phi * sp.atan2(y, x) / (2 * pi), X[i])) for i in range(3)))


def k1(nu, b=1.5):
    g = lambda k: jv(nu, k * b) * yv(nu, k) - yv(nu, k * b) * jv(nu, k)
    ks = np.linspace(.5, 14, 2000)
    v_ = [g(q) for q in ks]
    i = next(i for i in range(len(ks) - 1) if v_[i] * v_[i + 1] < 0)
    return brentq(g, ks[i], ks[i + 1])


ks = [k1(nu) for nu in (0, .25, .5, 1, 2)]
ok("shell 의 k 는 |m − α| 와 함께 커진다 %s" % np.round(ks, 4), all(np.diff(ks) > 0))
low = lambda a: min(k1(abs(q - a)) for q in range(-4, 5))
ok("바닥 에너지는 α 가 정수일 때만 처음 값", abs(low(1) - ks[0]) < 1e-9 and abs(low(2) - ks[0]) < 1e-9 and low(.5) > ks[0] and low(.3) > ks[0])


def k1thin(nu, b=1.02):
    g = lambda k: jv(nu, k * b) * yv(nu, k) - yv(nu, k * b) * jv(nu, k)
    return brentq(g, 150, 165)


r0 = 1.01
ok("얇은 shell: k² 차이 ≃ ν²/ρ²", all(abs((k1thin(q)**2 - k1thin(0)**2) * r0**2 / q**2 - 1) < 2e-3 for q in (1, 1.5, 2)))
hc = 6.62607015e-27 * 2.99792458e10
e_esu = 4.80320471e-10
F0 = hc / e_esu
ok("(2.391) %.4e G·cm²" % F0, abs(F0 - 4.135e-7) < 1.5e-10)
ok("반지름 1 μm 이면 13.2 G", abs(F0 / (np.pi * 1e-8) - 13.2) < .05)
# 부호: 위 경로에서 아래 경로를 뺀 닫힌 길은 시계 방향. B 가 종이 안쪽(−z)이면 ∮A·ds = +|B|πa²
s = np.linspace(0, np.pi, 4001)
up = np.c_[-3 * np.cos(s), np.sin(s) * 1.4]                      # 왼쪽 → 오른쪽
dn = up * [1, -1]


def lint(P, Bz, a=.5):
    M = (P[1:] + P[:-1]) / 2
    d = np.diff(P, axis=0)
    r2 = (M**2).sum(1)
    return (Bz * a * a / 2 * (-M[:, 1] * d[:, 0] + M[:, 0] * d[:, 1]) / r2).sum()


ok("(2.390) B 가 종이 안쪽이면 위 − 아래 = +Φ_B", abs(lint(up, -1.) - lint(dn, -1.) - np.pi * .25) < 1e-5)
ok("무늬가 옮겨 가는 쪽 = Lorentz force 의 쪽 (전자, B 안쪽 → 아래)", np.sign(-1 * 1) == np.sign(-1 * np.cross([1, 0, 0], [0, 0, -1])[1]))

print("2.49")
N = 60
a = np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex)
for eB in (-1.7, 1.3):                                            # ħ = m = c = 1
    q = abs(eB)
    X_ = np.sqrt(q / 2) * (a + a.conj().T)                         # a = (Π_x + i s Π_y)/√(2|eB|)
    s_ = np.sign(eB)
    Y_ = s_ * np.sqrt(q / 2) * (a - a.conj().T) / 1j
    C = (X_ @ Y_ - Y_ @ X_)[:40, :40]
    ok("[Π_x, Π_y] = iħeB/c, eB = %.1f" % eB, np.allclose(C, 1j * eB * np.eye(40)))
    ok("a = (Π_x + i sgn(eB) Π_y)/√(2ħ|eB|/c)", np.allclose((X_ + 1j * s_ * Y_) / np.sqrt(2 * q), a))
    ev = np.sort(np.linalg.eigvalsh(((X_ @ X_ + Y_ @ Y_) / 2)[:40, :40]))[:5]
    ok("E = |eB|ħ/mc (n + 1/2)", np.allclose(ev, q * (np.arange(5) + .5)))
# (2.361) 로 직접: H = (p_x + eBy/c)²/2m + p_y²/2m = p_y²/2m + ½mω²(y − y0)², y0 = −c p_x/eB
px, Y = sp.symbols("p_x Y", real=True)
ok("(2.361) 의 H 는 y0 = −c p_x/eB 를 중심으로 하는 oscillator", zero((px + e * B * Y / c)**2 / (2 * m) - m * (e * B / (m * c))**2 * (Y + c * px / (e * B))**2 / 2))
hw = 4.80320471e-10 * 1e4 * 1.054571817e-27 / (9.1093837e-28 * 2.99792458e10) / 1.602176634e-12
ok("1 T 에서 ħω = %.3e eV = k_B × %.2f K" % (hw, hw / 8.617333e-5), abs(hw - 1.158e-4) < 1e-7)
om = 4.80320471e-10 * 1e4 / (9.1093837e-28 * 2.99792458e10)
ok("1 T 에서 ω = %.3e rad/s" % om, abs(om - 1.759e11) < 1e8)
vv = 1e8
ok("v = 10^8 cm/s 의 반지름 %.3e cm" % (vv / om), abs(vv / om - 5.69e-4) < 1e-6)

print("\n모두 맞다" if not BAD else "\n틀린 것 %d개: %s" % (len(BAD), ", ".join(BAD)))
sys.exit(bool(BAD))
