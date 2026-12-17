# -*- coding: utf-8 -*-
"""1-3편 본문의 식을 검산한다.

    python check_ch1-3.py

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


I, half, r2 = sp.I, sp.Rational(1, 2), sp.sqrt(2)
hb = sp.symbols("hbar", positive=True)
zero = lambda M: all(sp.simplify(sp.expand(q, complex=True)) == 0 for q in sp.Matrix(M))
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])

rng = np.random.default_rng(4)
N = 4
cm = lambda: rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
cv = lambda: rng.normal(size=N) + 1j * rng.normal(size=N)
dag, eq = (lambda M: M.conj().T), np.allclose
M, X, Y = cm(), cm(), cm()
A = M + dag(M)
lam, V = np.linalg.eig(A)                                  # Hermitian 이라고 알려 주지 않고 구한다
V = V / np.linalg.norm(V, axis=0)
ok("정리: eigenvalue 는 실수, eigenket 은 직교", eq(lam.imag, 0) and eq(dag(V) @ V, np.eye(N)))
ok("Hermitian 이 아니면 둘 다 성립하지 않는다", not eq(np.linalg.eigvals(X).imag, 0))
ok("(1.56) ⟨a″|A = a″*⟨a″|", all(eq(V[:, i].conj() @ A, lam[i].conj() * V[:, i].conj()) for i in range(N)))
al, be = cv(), cv()
al /= np.linalg.norm(al)
c = dag(V) @ al
ok("(1.62), (1.63) c = ⟨a′|α⟩", eq(sum(c[i] * V[:, i] for i in range(N)), al))
L = [np.outer(V[:, i], V[:, i].conj()) for i in range(N)]
ok("(1.65) ΣΛ = 1, (1.67) Σ|c|² = 1", eq(sum(L), np.eye(N)) and eq((abs(c) ** 2).sum(), 1))
ok("Λ″Λ′ = δΛ′, Λ† = Λ", all(eq(L[i] @ L[j], (i == j) * L[j]) and eq(L[i], dag(L[i])) for i in range(N) for j in range(N)))
ok("그림 1: 0.8² + 0.6² = 1", abs(.8 ** 2 + .6 ** 2 - 1) < 1e-12)
rep = lambda O: dag(V) @ O @ V                             # ⟨a″|O|a′⟩
ok("(1.71)", eq(sum(V[:, [i]] @ dag(V[:, [j]]) * rep(X)[i, j] for i in range(N) for j in range(N)), X))
ok("(1.74) X† 의 matrix 는 켤레 전치", eq(rep(dag(X)), dag(rep(X))))
ok("(1.77) 곱, (1.79) ket", eq(rep(X @ Y), rep(X) @ rep(Y)) and eq(dag(V) @ (X @ al), rep(X) @ c))
d = dag(V) @ be
ok("(1.84), (1.85)", eq(be.conj() @ al, d.conj() @ c) and eq(rep(np.outer(be, al.conj())), np.outer(d, c.conj())))
ok("(1.87), (1.88)", eq(rep(A), np.diag(lam)) and eq(sum(lam[i] * L[i] for i in range(N)), A))

# ---------------------------------------------------------------- spin 1/2
pp, pm, mp, mm = up * up.T, up * dn.T, dn * up.T, dn * dn.T
Sz, Sp, Sm = hb / 2 * (pp - mm), hb * pm, hb * mp
ok("(1.89), (1.91)", pp + mm == sp.eye(2) and zero(Sz * up - hb / 2 * up) and zero(Sz * dn + hb / 2 * dn))
ok("(1.92) S± 가 하는 일", Sp * dn == hb * up and zero(Sp * up) and Sm * up == hb * dn and zero(Sm * dn))
ok("S_zS₊ = (ħ/2)S₊, S₊S_z = −(ħ/2)S₊, [S_z, S±] = ±ħS±",
   zero(Sz * Sp - hb / 2 * Sp) and zero(Sp * Sz + hb / 2 * Sp) and zero(Sz * Sp - Sp * Sz - hb * Sp) and zero(Sz * Sm - Sm * Sz + hb * Sm))
ok("S₊S₋ − S₋S₊ = 2ħS_z", zero(Sp * Sm - Sm * Sp - 2 * hb * Sz))
ok("S₊† = S₋ ≠ S₊", Sp.H == Sm and Sp != Sm)
ok("(1.93b)", Sz == hb / 2 * sp.Matrix([[1, 0], [0, -1]]) and Sp == hb * sp.Matrix([[0, 1], [0, 0]]) and Sm == hb * sp.Matrix([[0, 0], [1, 0]]))
ok("⟨S_y;−|S_y;+⟩ = 0", zero(sp.Matrix([[1, I]]) * sp.Matrix([1, I]) / 2))
Xp, Xm = (up + dn) / r2, (up - dn) / r2
ok("S_z|S_x;±⟩ = (ħ/2)|S_x;∓⟩", zero(Sz * Xp - hb / 2 * Xm) and zero(Sz * Xm - hb / 2 * Xp))
U = sp.Matrix.hstack(Xp, Xm)
ok("S_x basis 에서 S_z 의 matrix 와 eigenvalue", zero(U.H * Sz * U - hb / 2 * sp.Matrix([[0, 1], [1, 0]]))
   and set((U.H * Sz * U).applyfunc(sp.simplify).eigenvals()) == {hb / 2, -hb / 2})
Sx = (Sp + Sm) / 2
ok("(1.21) S_x|S_x;±⟩ = ±(ħ/2)|S_x;±⟩", zero(Sx * Xp - hb / 2 * Xp) and zero(Sx * Xm + hb / 2 * Xm))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
