# -*- coding: utf-8 -*-
"""1-4편 본문의 식을 검산한다.

    python check_ch1-4.py

ħ 는 기호로 둔다. 하나라도 틀리면 1 을 돌려준다.
"""
import itertools
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I, half = sp.I, sp.Rational(1, 2)
hb = sp.symbols("hbar", positive=True)
d1, d2, th = sp.symbols("delta1 delta2 theta", real=True)
E = sp.eye(2)
zero = lambda M: all(sp.simplify(sp.expand(q.rewrite(sp.cos), complex=True)) == 0 for q in sp.Matrix(M))
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])
pp, pm, mp, mm = up * up.T, up * dn.T, dn * up.T, dn * dn.T      # |+><+|, |+><-|, |-><+|, |-><-|
com, anti = lambda A, B: A * B - B * A, lambda A, B: A * B + B * A

# ---------------------------------------------------------------- 확률 postulate, expectation value
rng = np.random.default_rng(1)
M = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
w, v = np.linalg.eigh(M + M.conj().T)
a = rng.normal(size=4) + 1j * rng.normal(size=4)
a /= np.linalg.norm(a)
P = abs(v.conj().T @ a) ** 2
ok("확률의 합은 1", abs(P.sum() - 1) < 1e-12)
ok("(1.99) 확률로 구한 평균 = ⟨α|A|α⟩", abs((w * P).sum() - (a.conj() @ (M + M.conj().T) @ a).real) < 1e-12)
ok("⟨S_z⟩ = 0.273ħ 이면 P+ = 0.773", abs((0.773 - 0.227) / 2 - 0.273) < 1e-12)

# ---------------------------------------------------------------- projection
L = np.outer(v[:, 1], v[:, 1].conj())
ok("⟨α|Λ†Λ|α⟩ = 확률", abs(np.linalg.norm(L @ a) ** 2 - P[1]) < 1e-12)
ok("Λ² = Λ, Λ″Λ′ = 0, Λ†Λ ≠ 1",
   np.allclose(L @ L, L) and np.allclose(np.outer(v[:, 2], v[:, 2].conj()) @ L, 0) and not np.allclose(L.conj().T @ L, np.eye(4)))

# ---------------------------------------------------------------- S_x, S_y 의 eigenket
ket = lambda d, s: (up + s * sp.exp(I * d) * dn) / sp.sqrt(2)
out = lambda k: k * k.H
spin = lambda d: hb / 2 * (out(ket(d, 1)) - out(ket(d, -1)))
ok("(1.101) 두 성분의 크기가 1/√2", all(sp.simplify(sp.Abs(q) ** 2) == half for q in ket(d1, 1)))
ok("(1.103) ⟨S_x;+|S_x;−⟩ = 0", zero(ket(d1, 1).H * ket(d1, -1)))
ok("outer product 의 전개",
   all(zero(out(ket(d1, s)) - half * (pp + mm + s * sp.exp(-I * d1) * pm + s * sp.exp(I * d1) * mp)) for s in (1, -1)))
ok("(1.104) S_x", zero(spin(d1) - hb / 2 * (sp.exp(-I * d1) * pm + sp.exp(I * d1) * mp)))

# ---------------------------------------------------------------- δ₂ − δ₁
for s, t in itertools.product((1, -1), repeat=2):
    ov = (ket(d2, s).H * ket(d1, t))[0]
    ok("(1.108) ⟨S_y;%+d|S_x;%+d⟩" % (s, t),
       zero([ov - (1 + s * t * sp.exp(I * (d1 - d2))) / 2]) and zero([ov * sp.conjugate(ov) - (1 + s * t * sp.cos(d1 - d2)) / 2]))
ok("|1 + e^{iθ}| = √2 인 θ 는 ±π/2", sp.solveset(2 + 2 * sp.cos(th) - 2, th, sp.Interval.Lopen(-sp.pi, sp.pi)) == sp.FiniteSet(-sp.pi / 2, sp.pi / 2))
ok("1 + e^{iθ} 의 끝점이 1 ± i", all(abs(1 + np.exp(1j * s * np.pi / 2) - (1 + s * 1j)) < 1e-12 for s in (1, -1)))
new = sp.Matrix([[1, 0], [0, sp.exp(I * d1)]])               # |−⟩ 를 e^{iδ₁}|−⟩ 로 다시 정한다
ok("|−⟩ 를 다시 정하면 phase 차이만 남는다",
   zero(new.H * ket(d1, 1) - ket(0, 1)) and zero(new.H * ket(d2, 1) - ket(d2 - d1, 1)))
rot = sp.diag(sp.exp(-I * sp.pi / 4), sp.exp(I * sp.pi / 4))  # z축 둘레로 +90°
ok("S_x+ 를 z축 둘레로 90° 돌리면 δ = +π/2 인 ket", zero(sp.exp(I * sp.pi / 4) * rot * ket(0, 1) - ket(sp.pi / 2, 1)))

# ---------------------------------------------------------------- 곱, commutator, S±
Sx, Sy, Sz = spin(0), spin(sp.pi / 2), hb / 2 * (pp - mm)
S = [Sx, Sy, Sz]
ok("(1.111)", zero(Sx - hb / 2 * (pm + mp)) and zero(Sy - hb / 2 * (-I * pm + I * mp)))
ok("(1.112) S± = S_x ± iS_y", zero(Sx + I * Sy - hb * pm) and zero(Sx - I * Sy - hb * mp))
ok("S+|−⟩ = ħ|+⟩, S+|+⟩ = 0", zero((Sx + I * Sy) * dn - hb * up) and zero((Sx + I * Sy) * up))
eps = sp.LeviCivita
R = range(3)
ok("S_iS_j = (ħ²/4)δ_ij + (iħ/2)ε_ijk S_k",
   all(zero(S[i] * S[j] - hb ** 2 / 4 * int(i == j) * E - I * hb / 2 * sum((eps(i, j, k) * S[k] for k in R), sp.zeros(2))) for i in R for j in R))
ok("(1.113), (1.114)",
   all(zero(com(S[i], S[j]) - I * hb * sum((eps(i, j, k) * S[k] for k in R), sp.zeros(2)))
       and zero(anti(S[i], S[j]) - hb ** 2 / 2 * int(i == j) * E) for i in R for j in R))
S2 = sum((q * q for q in S), sp.zeros(2))
ok("(1.117), (1.118)", zero(S2 - sp.Rational(3, 4) * hb ** 2 * E) and all(zero(com(S2, q)) for q in S))
ok("S_xS_yS_z = iħ³/8", zero(Sx * Sy * Sz - I * hb ** 3 / 8 * E))
ok("δ₂ = −π/2 이면 [S_x, S_y] = −iħS_z", zero(com(Sx, spin(-sp.pi / 2)) + I * hb * Sz))

# spin 1: S² 은 상수이지만 S_x² 은 상수가 아니다
r = 1 / sp.sqrt(2)
Jp = sp.sqrt(2) * hb * sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
Jx, Jy, Jz = (Jp + Jp.T) / 2, (Jp - Jp.T) / (2 * I), hb * sp.diag(1, 0, -1)
ok("spin 1 에서 S² = 2ħ²", zero(Jx ** 2 + Jy ** 2 + Jz ** 2 - 2 * hb ** 2 * sp.eye(3)))
ok("spin 1 에서 S_z² = diag(ħ², 0, ħ²), {S_x, S_y} ≠ 0", zero(Jz ** 2 - hb ** 2 * sp.diag(1, 0, 1)) and not zero(anti(Jx, Jy)))

# 이어 붙인 SG
amp = lambda k, b: abs(complex((k.H * b)[0])) ** 2
Xp, Yp = ket(0, 1), ket(sp.pi / 2, 1)
ok("S_z+ → S_x+ → S_z− 의 비율은 1/4", abs(amp(dn, Xp) * amp(Xp, up) - .25) < 1e-12)

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
