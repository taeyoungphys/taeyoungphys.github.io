# -*- coding: utf-8 -*-
"""1-2편 본문의 식을 검산한다.

    python check_ch1-2.py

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

rng = np.random.default_rng(2)
cv = lambda: rng.normal(size=3) + 1j * rng.normal(size=3)
cm = lambda: rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
a, b, g, X, Y, ca, cb = cv(), cv(), cv(), cm(), cm(), 1.2 - .7j, -.4 + 2j
dag = lambda M: M.conj().T
br = lambda u, v_: u.conj() @ v_                           # ⟨u|v⟩
eq = np.allclose

ok("(1.24) 짝을 구하면 계수가 켤레가 된다", eq((ca * a + cb * b).conj(), np.conj(ca) * a.conj() + np.conj(cb) * b.conj()))
ok("켤레를 빠뜨리면 c = i 에서 길이의 제곱이 음수", (1j) ** 2 == -1 and abs(1j) ** 2 == 1)
ok("(1.26), (1.27)", eq(br(b, a), np.conj(br(a, b))) and br(a, a).real > 0 and abs(br(a, a).imag) < 1e-12)
ok("(1.30), (1.31)", eq(br(a, a), np.linalg.norm(a) ** 2) and eq(np.linalg.norm(a / np.sqrt(br(a, a).real)), 1))
Yp, Ym = (up + I * dn) / r2, (up - I * dn) / r2
ok("⟨S_y;−|S_y;+⟩ = 0, 켤레를 빠뜨리면 1", zero(Ym.H * Yp) and zero(Ym.T * Yp - sp.ones(1, 1)))
q = up + 2 * I * dn
ok("|+⟩ + 2i|−⟩ 의 길이의 제곱은 5", zero(q.H * q - sp.Matrix([5])))
ok("(1.39) X|α⟩ 의 bra 는 ⟨α|X†, 일반적으로 ⟨α|X 와 다르다", eq((X @ a).conj(), a.conj() @ dag(X)) and not eq((X @ a).conj(), a.conj() @ X))
ok("(cX)† = c*X†, (X+Y)† = X†+Y†", eq(dag(ca * X), np.conj(ca) * dag(X)) and eq(dag(X + Y), dag(X) + dag(Y)))
ok("(1.41), (1.44) (XY)† = Y†X†", eq(dag(X @ Y), dag(Y) @ dag(X)) and not eq(X @ Y, Y @ X))
A, B = X + dag(X), Y + dag(Y)
ok("Hermitian 의 곱 (AB)† = BA ≠ AB", eq(dag(A @ B), B @ A) and not eq(A @ B, B @ A))
O = np.outer(b, a.conj())
ok("(|β⟩⟨α|)|γ⟩ = |β⟩⟨α|γ⟩", eq(O @ g, b * br(a, g)))
ok("(1.50) (|β⟩⟨α|)† = |α⟩⟨β|", eq(dag(O), np.outer(a, b.conj())))
pm, mp = up * dn.T, dn * up.T
ok("XY = |+⟩⟨+|, YX = |−⟩⟨−|", pm * mp == up * up.T and mp * pm == dn * dn.T)
ok("(1.53) ⟨β|X|α⟩ = ⟨α|X†|β⟩*", eq(b.conj() @ X @ a, np.conj(a.conj() @ dag(X) @ b)))
ok("(1.54) Hermitian 이면 dagger 를 뗀다, ⟨α|A|α⟩ 는 실수",
   eq(b.conj() @ A @ a, np.conj(a.conj() @ A @ b)) and abs((a.conj() @ A @ a).imag) < 1e-12)
ok("(c X|α⟩⟨β|Y)† = c* Y†|β⟩⟨α|X†", eq(dag(ca * X @ np.outer(a, b.conj()) @ Y), np.conj(ca) * dag(Y) @ np.outer(b, a.conj()) @ dag(X)))
ok("그림 4 ⟨β|XY|α⟩* = ⟨α|Y†X†|β⟩", eq(np.conj(b.conj() @ X @ Y @ a), a.conj() @ dag(Y) @ dag(X) @ b))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
