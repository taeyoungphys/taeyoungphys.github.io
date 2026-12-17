# -*- coding: utf-8 -*-
"""1-6편 본문의 식을 검산한다.

    python check_ch1-6.py

ħ 는 기호로 두고, 일반적인 식은 난수로 만든 matrix 로 확인한다. 하나라도 틀리면 1 을 돌려준다.
"""
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I = sp.I
hb = sp.symbols("hbar", positive=True)
zero = lambda M: all(sp.simplify(sp.expand(q)) == 0 for q in sp.Matrix(M))
Sx = hb / 2 * sp.Matrix([[0, 1], [1, 0]])
Sy = hb / 2 * sp.Matrix([[0, -I], [I, 0]])
Sz = hb / 2 * sp.diag(1, -1)
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])
y = [(up + s * I * dn) / sp.sqrt(2) for s in (1, -1)]           # |S_y;±⟩, (1.110)
E = sp.eye(2)

rng = np.random.default_rng(6)
near = lambda a, b=0: np.allclose(a, b, atol=1e-10)
cm = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
dag = lambda M: M.conj().T

# ---------------------------------------------------------------- U 의 일반적인 성질 (4차원, 난수 basis 두 개)
a, b = (np.linalg.qr(cm(4, 4))[0] for _ in range(2))             # 열이 |a^(k)⟩, |b^(k)⟩
U = sum(np.outer(b[:, k], a[:, k].conj()) for k in range(4))
ok("(1.161), (1.162), (1.159)", near(U @ a, b) and near(dag(U) @ U, np.eye(4)) and near(U @ dag(U), np.eye(4)))
Um = dag(a) @ U @ a                                              # 이전 basis 에서 쓴 matrix
ok("(1.163) 성분은 ⟨a^(k)|b^(l)⟩", near(Um, dag(a) @ b))
v, w, X, Y, Z = cm(4), cm(4), cm(4, 4), cm(4, 4), cm(4, 4)
ok("(1.167) (new) = U†(old)", near(dag(b) @ v, dag(Um) @ (dag(a) @ v)))
ok("(1.169) X′ = U†XU", near(dag(b) @ X @ b, dag(Um) @ (dag(a) @ X @ a) @ Um))
ok("U 의 matrix 는 두 basis 에서 같다", near(dag(b) @ U @ b, Um))
third = np.linalg.qr(cm(4, 4))[0]
ok("제3의 basis 에서 쓴 U 의 matrix 는 다르다", not near(dag(third) @ U @ third, Um))
c, d, Xo = dag(a) @ v, dag(a) @ w, dag(a) @ X @ a
ok("expectation value 와 inner product 는 그대로", near((dag(Um) @ c).conj() @ (dag(Um) @ Xo @ Um) @ (dag(Um) @ c), v.conj() @ X @ v)
   and near((dag(Um) @ d).conj() @ (dag(Um) @ c), w.conj() @ v))

# ---------------------------------------------------------------- S_y 예
Uy = sp.Matrix.hstack(*y)
ok("U = |S_y;+⟩⟨+| + |S_y;−⟩⟨−| 의 matrix", zero(y[0] * up.T + y[1] * dn.T - sp.Matrix([[1, 1], [I, -I]]) / sp.sqrt(2)) and zero(Uy - sp.Matrix([[1, 1], [I, -I]]) / sp.sqrt(2)))
ok("|+⟩ 의 새 성분 (1, 1)/√2, |S_y;+⟩ 의 새 성분 (1, 0)", zero(Uy.H * up - sp.Matrix([1, 1]) / sp.sqrt(2)) and zero(Uy.H * y[0] - up))
ok("transpose 만 쓰면 (0, 1) 이 된다", zero(Uy.T * y[0] - dn))
ok("S_y basis 에서 S_z 와 S_y", zero(Uy.H * Sz * Uy - hb / 2 * sp.Matrix([[0, 1], [1, 0]])) and zero(Uy.H * Sy * Uy - hb / 2 * sp.diag(1, -1)))
lam = sp.symbols("lambda")
ok("det(S_y − λ) = λ² − ħ²/4", sp.expand((Sy - lam * E).det() - lam ** 2 + hb ** 2 / 4) == 0)
ok("eigenvector (1, ±i)/√2", all(zero(Sy * y[k] - (-1) ** k * hb / 2 * y[k]) for k in (0, 1)))
g1, g2 = sp.symbols("gamma1 gamma2", real=True)
V = Uy * sp.diag(sp.exp(I * g1), sp.exp(I * g2))
ok("열마다 phase 를 곱해도 diagonalize 한다", zero(V.H * Sy * V - hb / 2 * sp.diag(1, -1)) and zero(V.H * V - E))

# ---------------------------------------------------------------- trace
tr = np.trace
ok("(1.171), (1.172a), (1.172b)", near(tr(dag(b) @ X @ b), tr(X)) and near(tr(X @ Y), tr(Y @ X)) and near(tr(dag(U) @ X @ U), tr(X)))
ok("(1.172c), (1.172d)", near(tr(np.outer(a[:, 0], a[:, 1].conj()))) and near(tr(np.outer(a[:, 0], a[:, 0].conj())), 1)
   and near(tr(np.outer(b[:, 2], a[:, 1].conj())), a[:, 1].conj() @ b[:, 2]))
ok("tr(XYZ) = tr(ZXY) ≠ tr(XZY)", near(tr(X @ Y @ Z), tr(Z @ X @ Y)) and not near(tr(X @ Y @ Z), tr(X @ Z @ Y)))
ok("tr(S_xS_yS_z) = iħ³/4, tr(S_xS_zS_y) = −iħ³/4", zero([(Sx * Sy * Sz).trace() - I * hb ** 3 / 4, (Sx * Sz * Sy).trace() + I * hb ** 3 / 4]))
ok("유한한 matrix 의 commutator 는 trace 가 0", near(tr(X @ Y - Y @ X)))

# ---------------------------------------------------------------- 2×2 와 일반적인 diagonalization
e1, e2, p, q = sp.symbols("e1 e2 p q", real=True)
vv = p + I * q
B2 = sp.Matrix([[e1, vv], [sp.conjugate(vv), e2]])
root = sp.sqrt(((e1 - e2) / 2) ** 2 + p ** 2 + q ** 2)
ls = [(e1 + e2) / 2 + s * root for s in (1, -1)]
ok("λ± 가 characteristic equation 의 근", all(sp.simplify(sp.expand((B2 - l * E).det())) == 0 for l in ls))
ok("λ± 의 합 = trace, 곱 = determinant", zero([sum(ls) - B2.trace(), ls[0] * ls[1] - B2.det()]))
H = X + dag(X)
b1 = np.linalg.eigh(H)[1][:, 0]
u = w - b1 * (b1.conj() @ w)
ok("Hermitian 이면 직교하는 공간을 벗어나지 않는다", near(b1.conj() @ H @ u))
a1, a2, bb = sp.symbols("a1 a2 b", real=True, nonzero=True)
A3, B3 = sp.diag(a1, a1, a2), bb * sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
ks = [(sp.Matrix([1, 1, 0]) / sp.sqrt(2), a1, bb), (sp.Matrix([1, -1, 0]) / sp.sqrt(2), a1, -bb), (sp.Matrix([0, 0, 1]), a2, bb)]
ok("3×3 예: [A, B] = 0 과 simultaneous eigenket", zero(A3 * B3 - B3 * A3) and all(zero(A3 * k - x * k) and zero(B3 * k - z * k) for k, x, z in ks))
ok("3×3 예: characteristic equation", sp.expand((B3 - lam * sp.eye(3)).det() - (bb - lam) * (lam ** 2 - bb ** 2)) == 0)
one = sp.Matrix([1, 1, 1])
ok("|1⟩+|2⟩+|3⟩ 은 B 의 eigenket 이지만 A 의 eigenket 이 아니다", zero(B3 * one - bb * one) and (A3 * one).cross(one) != sp.zeros(3, 1))

# ---------------------------------------------------------------- S₊
Sp = hb * sp.Matrix([[0, 1], [0, 0]])
ok("S₊ 의 eigenvalue 는 0 뿐이고 eigenket 은 |+⟩ 하나", sp.expand((Sp - lam * E).det()) == lam ** 2 and Sp.nullspace() == [up])
ok("S₊|−⟩ = ħ|+⟩", zero(Sp * dn - hb * up))
ok("S₊S₊† 와 S₊†S₊", zero(Sp * Sp.H - hb ** 2 * up * up.T) and zero(Sp.H * Sp - hb ** 2 * dn * dn.T))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
