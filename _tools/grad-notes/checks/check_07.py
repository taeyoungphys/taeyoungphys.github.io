# -*- coding: utf-8 -*-
"""07편 본문의 식을 검산한다.

    python check_07.py

ħ 는 기호로 둔다. 하나라도 틀리면 1 을 돌려준다.
"""
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I, half = sp.I, sp.Rational(1, 2)
hb = sp.symbols("hbar", positive=True)
f, al, be, w, t = sp.symbols("phi alpha beta omega t", real=True)
E = sp.eye(2)


def zero(M):
    M = sp.Matrix([M]) if not hasattr(M, "shape") else M
    return all(sp.simplify(sp.expand(q.rewrite(sp.exp), complex=False)) == 0 or sp.simplify(sp.expand_trig(q.rewrite(sp.cos))) == 0
               for q in M)


com = lambda A, B: A * B - B * A
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])
pp, pm, mp, mm = up * up.T, up * dn.T, dn * up.T, dn * dn.T      # |+><+|, |+><-|, |-><+|, |-><-|

# ---------------------------------------------------------------- 1절
Sx, Sy, Sz = hb / 2 * (pm + mp), I * hb / 2 * (-pm + mp), hb / 2 * (pp - mm)
S = [Sx, Sy, Sz]
ok("식 3.25 가 식 3.20 을 만족한다", all(
    zero(com(S[i], S[j]) - I * hb * sum((sp.LeviCivita(i, j, k) * S[k] for k in range(3)), sp.zeros(2))) for i in range(3) for j in range(3)))
ok("S_xS_y = iħS_z/2 = −S_yS_x 와 나머지 곱", all(
    zero(S[i] * S[(i + 1) % 3] - I * hb / 2 * S[(i + 2) % 3]) and zero(S[(i + 1) % 3] * S[i] + I * hb / 2 * S[(i + 2) % 3]) for i in range(3)))
ok("S_yS_z, S_zS_x 의 중간 꼴", zero(Sy * Sz - I * hb ** 2 / 4 * (pm + mp)) and zero(Sz * Sx - hb ** 2 / 4 * (pm - mp)))
Uz = lambda q: sp.diag(sp.exp(-I * q / 2), sp.exp(I * q / 2))
Ud = lambda q: sp.diag(sp.exp(I * q / 2), sp.exp(-I * q / 2))
ok("방법 1: e^{iφ}|+><−| + e^{−iφ}|−><+|", zero(Ud(f) * Sx * Uz(f) - hb / 2 * (sp.exp(I * f) * pm + sp.exp(-I * f) * mp)))
ok("식 3.26", zero(Ud(f) * Sx * Uz(f) - (Sx * sp.cos(f) - Sy * sp.sin(f))))
ok("식 3.27", zero(Ud(f) * Sy * Uz(f) - (Sy * sp.cos(f) + Sx * sp.sin(f))))
ok("식 3.28", zero(Ud(f) * Sz * Uz(f) - Sz))


def lemma(A, N=9):
    out, c = sp.zeros(2), A
    for n in range(N):
        out += (I * f / hb) ** n / sp.factorial(n) * c
        c = com(Sz, c)
    return out


ok("방법 2: 식 2.168 의 급수 (φ⁸ 까지)", zero(lemma(Sx) - (
    Sx * sp.series(sp.cos(f), f, 0, 9).removeO() - Sy * sp.series(sp.sin(f), f, 0, 9).removeO())))
ok("[S_z, [S_z, S_x]] = ħ²S_x, 그다음은 iħ³S_y", zero(com(Sz, com(Sz, Sx)) - hb ** 2 * Sx) and zero(com(Sz, com(Sz, com(Sz, Sx))) - I * hb ** 3 * Sy))

# ---------------------------------------------------------------- 2절
ok("식 3.33, 4π 에서 처음의 ket", Uz(2 * sp.pi) == -E and Uz(4 * sp.pi) == E)
ok("그림 2: φ = 0, π, 2π, 3π, 4π 의 phase 1, −i, −1, i, 1",
   [sp.simplify(Uz(k * sp.pi)[0, 0]) for k in range(5)] == [1, -I, -1, I, 1])

# ---------------------------------------------------------------- 3절
ecgs, mcgs, ccgs, B = 4.80320471e-10, 9.1093837e-28, 2.99792458e10, 1.0e4
om = ecgs * B / (mcgs * ccgs)
print("       ω = %.4g rad/s, 2π/ω = %.2f ps, 4π/ω = %.2f ps, m_μ/m_e = %.1f" % (om, 2e12 * np.pi / om, 4e12 * np.pi / om, 206.768))
ok("ω(1 T) = 1.76e11 rad/s, 36 ps, 71 ps", abs(om / 1.76e11 - 1) < 2e-3 and round(2e12 * np.pi / om) == 36 and round(4e12 * np.pi / om) == 71)
e, me, c, Bz = sp.symbols("e m_e c B", real=True)
s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)
xt = s1 * sp.cos(w * t) - s2 * sp.sin(w * t)
yt = s2 * sp.cos(w * t) + s1 * sp.sin(w * t)
vt = sp.Matrix([xt, yt, s3])
wz = -e * Bz / (me * c)                                                  # e < 0 이면 양수
ok("d⟨S⟩/dt = ω ẑ×⟨S⟩ = ⟨μ⟩×B", zero(sp.diff(vt, t) - sp.Matrix([0, 0, w]).cross(vt)) and zero(
    (sp.diff(vt, t) - (e / (me * c) * vt).cross(sp.Matrix([0, 0, Bz]))).subs(w, wz)))
ok("H = −(e/m_ec) S·B = ωS_z, ω = |e|B/m_ec (e < 0)", sp.simplify(wz.subs(e, -sp.Symbol("q", positive=True)) - sp.Symbol("q", positive=True) * Bz / (me * c)) == 0)
chi0 = np.array([1, 1]) / np.sqrt(2)
s_np = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
ev = lambda x: np.array([(x.conj() @ m @ x).real for m in s_np])
ok("전자: +x 에서 시작하면 ωt = π/2 에서 +y", np.allclose(ev(expm(-.25j * np.pi * s_np[2]) @ chi0), [0, 1, 0]))

# ---------------------------------------------------------------- 4, 5절
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
ok("식 3.50 = 식 3.25 / (ħ/2)", all(zero(S[k] - hb / 2 * s[k]) for k in range(3)))
rng = np.random.default_rng(7)
ch = rng.normal(size=2) + 1j * rng.normal(size=2)
ch /= np.linalg.norm(ch)
z = np.conj(ch[0]) * ch[1]
ok("⟨S_x⟩ = ħRe(c₊*c₋), ⟨S_y⟩ = ħIm(c₊*c₋), ⟨S_z⟩", np.allclose(ev(ch) / 2, [z.real, z.imag, (abs(ch[0]) ** 2 - abs(ch[1]) ** 2) / 2]))
ok("식 3.51–3.55", all(zero(s[i] * s[j] - (sp.KroneckerDelta(i, j) * E + I * sum((sp.LeviCivita(i, j, k) * s[k] for k in range(3)), sp.zeros(2))))
                       for i in range(3) for j in range(3)) and all(m.H == m and m.det() == -1 and m.trace() == 0 for m in s))
a = sp.Matrix(sp.symbols("a1:4", real=True))
b = sp.Matrix(sp.symbols("b1:4", real=True))
dot = lambda v: sum((v[k] * s[k] for k in range(3)), sp.zeros(2))
ok("식 3.56", zero(dot(a) - sp.Matrix([[a[2], a[0] - I * a[1]], [a[0] + I * a[1], -a[2]]])))
ok("식 3.57, 3.59", zero(dot(a) * dot(b) - a.dot(b) * E - I * dot(a.cross(b))) and zero(dot(a) ** 2 - a.dot(a) * E))
# [Π_i, Π_j] = (iħe/c) ε_ijk B_k 이면 (σ·Π)² = Π² − (eħ/c) σ·B
P = sp.symbols("P1:4", commutative=False)
Bv = sp.symbols("B1:4", real=True)
lhs = sp.zeros(2)
for i in range(3):
    for j in range(3):
        if i == j:
            q = P[i] ** 2 * E
        else:                                                           # ½[Π_i,Π_j]σ_iσ_j 만 남는다
            q = half * I * hb * e / c * sum(sp.LeviCivita(i, j, k) * Bv[k] for k in range(3)) * s[i] * s[j]
        lhs += q
ok("(σ·Π)²/2m = Π²/2m − (e/mc) S·B", zero((lhs - sum(p ** 2 for p in P) * E) / (2 * me) + e / (me * c) * hb / 2 * dot(sp.Matrix(Bv))))

# ---------------------------------------------------------------- 6절
th, ph = sp.symbols("theta varphi", real=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
U = lambda v, q: sp.cos(q / 2) * E - I * sp.sin(q / 2) * dot(v)
v = rng.normal(size=3)
v /= np.linalg.norm(v)
sv = sum(v[k] * s_np[k] for k in range(3))
F = 1.37
Un = expm(-.5j * F * sv)
cc, ss = np.cos(F / 2), np.sin(F / 2)
ok("식 3.61, 3.62", np.allclose(sv @ sv, np.eye(2)) and np.allclose(Un, cc * np.eye(2) - 1j * ss * sv))
ok("식 3.63", np.allclose(Un, [[cc - 1j * v[2] * ss, (-1j * v[0] - v[1]) * ss], [(-1j * v[0] + v[1]) * ss, cc + 1j * v[2] * ss]]))
ok("식 3.66", zero((sp.cos(f / 2) * E + I * sp.sin(f / 2) * s[2]) * s[0] * (sp.cos(f / 2) * E - I * sp.sin(f / 2) * s[2]) - s[0] * sp.cos(f) + s[1] * sp.sin(f)))
ok("식 3.67", np.allclose(expm(-1j * np.pi * sv), -np.eye(2)))
K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
R = expm(F * K)                                                        # 오른손 방향 active rotation
ok("식 3.65 (임의의 축)", np.allclose(ev(Un @ ch), R @ ev(ch)))
A = rng.normal(size=3)
An = sum(A[k] * s_np[k] for k in range(3))
d = lambda q: sum(q[k] * s_np[k] for k in range(3))
ok("[N, A] = 2iσ·(n̂×a), NAN = 2(a·n̂)N − A", np.allclose(sv @ An - An @ sv, 2j * d(np.cross(v, A))) and np.allclose(sv @ An @ sv, 2 * (A @ v) * sv - An))
q = A * np.cos(F) - np.cross(v, A) * np.sin(F) + (1 - np.cos(F)) * (A @ v) * v
ok("U†(σ·a)U = σ·(R⁻¹a)", np.allclose(Un.conj().T @ An @ Un, d(q)) and np.allclose(q, R.T @ A))

# ---------------------------------------------------------------- 7절
nb = sp.Matrix([sp.sin(be) * sp.cos(al), sp.sin(be) * sp.sin(al), sp.cos(be)])
M = U(sp.Matrix([0, 0, 1]), al) * U(sp.Matrix([0, 1, 0]), be)
up_, dn_ = sp.Matrix([sp.cos(be / 2) * sp.exp(-I * al / 2), sp.sin(be / 2) * sp.exp(I * al / 2)]), sp.Matrix(
    [-sp.sin(be / 2) * sp.exp(-I * al / 2), sp.cos(be / 2) * sp.exp(I * al / 2)])
num = lambda X: np.array(X.subs({al: 0.83, be: 1.21}).evalf(), complex)
ok("식 3.70 = 두 rotation 의 곱, 둘째 열은 eigenvalue −1", np.allclose(num(M * up), num(up_)) and np.allclose(num(M * dn), num(dn_)))
ok("식 3.68", np.allclose(num(dot(nb) * up_), num(up_)) and np.allclose(num(dot(nb) * dn_), -num(dn_)))
ok("⟨S⟩ = ħn̂/2", np.allclose(ev(num(up_).ravel()), num(nb).ravel().real))
good = True
for bb, aa, want in ((90, 0, (1, 1)), (90, 180, (1, -1)), (90, 90, (1, 1j)), (90, 270, (1, -1j)), (180, 0, (0, 1))):
    x = np.array([np.cos(np.radians(bb) / 2) * np.exp(-.5j * np.radians(aa)), np.sin(np.radians(bb) / 2) * np.exp(.5j * np.radians(aa))])
    y = np.array(want, complex) / np.linalg.norm(want)
    good &= abs(abs(y.conj() @ x) - 1) < 1e-12
ok("표의 다섯 방향", good)

# ---------------------------------------------------------------- Problem 3.2
x = rng.normal(size=2) + 1j * rng.normal(size=2)
x /= np.linalg.norm(x)
Pr = abs(np.array([1, -1j]) / np.sqrt(2) @ x) ** 2
ok("3.2 P = ½|α − iβ|² = ½ + Im(α*β) = (1 + n_y)/2 = cos²(θ/2)", np.isclose(Pr, abs(x[0] - 1j * x[1]) ** 2 / 2) and np.isclose(
    Pr, .5 + (np.conj(x[0]) * x[1]).imag) and np.isclose(Pr, (1 + ev(x)[1]) / 2) and np.isclose(Pr, np.cos(np.arccos(ev(x)[1]) / 2) ** 2))
ok("3.2 eigenvector", np.allclose(s_np[1] @ [1, 1j], [1, 1j]) and np.allclose(s_np[1] @ [1, -1j], [-1, 1j]))

print("\n" + ("틀린 것: " + ", ".join(FAILED) if FAILED else "모두 맞다"))
sys.exit(bool(FAILED))
