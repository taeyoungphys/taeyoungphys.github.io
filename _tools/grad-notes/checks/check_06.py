# -*- coding: utf-8 -*-
"""06편 본문의 식을 검산한다.

    python check_06.py

ħ 는 기호로 두거나 1 로 둔다. 하나라도 틀리면 1 을 돌려준다.
"""
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


e, f, f1, f2, al = sp.symbols("epsilon phi phi1 phi2 alpha", real=True)
hb = sp.symbols("hbar", positive=True)
c, s = sp.cos, sp.sin


def Rz(t):
    return sp.Matrix([[c(t), -s(t), 0], [s(t), c(t), 0], [0, 0, 1]])


def Rx(t):
    return sp.Matrix([[1, 0, 0], [0, c(t), -s(t)], [0, s(t), c(t)]])


def Ry(t):
    return sp.Matrix([[c(t), 0, s(t)], [0, 1, 0], [-s(t), 0, c(t)]])


def cut(M, n=2):
    """ε 의 n 차까지만 남긴다."""
    return M.applyfunc(lambda q: sp.series(q, e, 0, n + 1).removeO().expand())


def same(A, B):
    return sp.simplify(A - B) == sp.zeros(*A.shape)


one = sp.eye(3)
xh, yh, zh = [one[:, i] for i in range(3)]
half = sp.pi / 2

# ---- 1절
ok("R_x(π/2) R_z(π/2) x̂ = ẑ, R_z(π/2) R_x(π/2) x̂ = ŷ", Rx(half) * Rz(half) * xh == zh and Rz(half) * Rx(half) * xh == yh)
ok("R^T R = R R^T = 1, det R = 1", all(same(R(f).T * R(f), one) and same(R(f) * R(f).T, one)
                                        and sp.simplify(R(f).det()) == 1 for R in (Rx, Ry, Rz)))
ok("같은 축: R_z(φ1) R_z(φ2) = R_z(φ1 + φ2)", same(Rz(f1) * Rz(f2), Rz(f1 + f2)))

# ---- 2절
ok("식 3.3 은 편각 α 를 α + φ 로 바꾼다", same(Rz(f) * sp.Matrix([c(al), s(al), 0]), sp.Matrix([c(al + f), s(al + f), 0])))
P = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])                # x̂→ŷ, ŷ→ẑ, ẑ→x̂
ok("순환 치환으로 R_z → R_x → R_y", same(P * Rz(f) * P.T, Rx(f)) and same(P * Rx(f) * P.T, Ry(f)))
ok("세 축의 방향: R_x ŷ→ẑ, R_y ẑ→x̂, R_z x̂→ŷ", Rx(half) * yh == zh and Ry(half) * zh == xh and Rz(half) * xh == yh)
k = 1 - e ** 2 / 2
X = sp.Matrix([[1, 0, 0], [0, k, -e], [0, e, k]])
Y = sp.Matrix([[k, 0, e], [0, 1, 0], [-e, 0, k]])
Z = sp.Matrix([[k, -e, 0], [e, k, 0], [0, 0, 1]])
ok("식 3.4, 3.5", cut(Rx(e)) == X and cut(Ry(e)) == Y and cut(Rz(e)) == Z)

# ---- 3절
XY = sp.Matrix([[k, 0, e], [e ** 2, k, -e * k], [-e * k, e, k ** 2]])
YX = sp.Matrix([[k, e ** 2, e * k], [0, k, -e], [-e, e * k, k ** 2]])
ok("자르기 전의 곱", same(X * Y, XY) and same(Y * X, YX))
A = sp.Matrix([[k, 0, e], [e ** 2, k, -e], [-e, e, 1 - e ** 2]])
B = sp.Matrix([[k, e ** 2, e], [0, k, -e], [-e, e, 1 - e ** 2]])
ok("식 3.6a, 3.6b", same(cut(X * Y), A) and same(cut(Y * X), B))
D = sp.Matrix([[0, -e ** 2, 0], [e ** 2, 0, 0], [0, 0, 0]])
ok("식 3.7 = R_z(ε²) − 1", same(A - B, D) and cut(Rz(e ** 2) - one) == D)
V = sp.Matrix(sp.symbols("Vx Vy Vz"))
ok("차이는 ε² ẑ×V", same(D * V, e ** 2 * zh.cross(V)))
g = s(e) * (1 - c(e))
ok("정확한 회전의 차이", same(Rx(e) * Ry(e) - Ry(e) * Rx(e), sp.Matrix([[0, -s(e) ** 2, g], [s(e) ** 2, 0, g], [g, g, 0]])))
ok("ε = 0.1: sin²ε = 0.00997, sin ε(1 − cos ε) = 0.0005", round(float((s(e) ** 2).subs(e, .1)), 5) == .00997
   and round(float(g.subs(e, .1)), 4) == .0005)
ok("그림 3: R_yR_x x̂ = (cos ε, 0, −sin ε), R_xR_y x̂ = (cos ε, sin²ε, −sin ε cos ε)",
   same(Ry(e) * Rx(e) * xh, sp.Matrix([c(e), 0, -s(e)])) and same(Rx(e) * Ry(e) * xh, sp.Matrix([c(e), s(e) ** 2, -s(e) * c(e)])))
nn = sp.Matrix(sp.symbols("n_x n_y n_z", real=True))
small = sp.Matrix([[0, -nn[2], nn[1]], [nn[2], 0, -nn[0]], [-nn[1], nn[0], 0]])
ok("1차까지는 순서와 관계없이 1 + ε n̂×",
   all(cut(p, 1) == one + e * small for p in (Rx(nn[0] * e) * Ry(nn[1] * e) * Rz(nn[2] * e), Rz(nn[2] * e) * Ry(nn[1] * e) * Rx(nn[0] * e)))
   and same(small * V, nn.cross(V)))

# ---- 4절: 고전역학의 generator (식 1.230 의 Poisson bracket)
q, p = sp.symbols("x y z", real=True), sp.symbols("p_x p_y p_z", real=True)
Lz = q[0] * p[1] - q[1] * p[0]
pb = lambda a, b: sum(sp.diff(a, q[i]) * sp.diff(b, p[i]) - sp.diff(a, p[i]) * sp.diff(b, q[i]) for i in range(3))
ok("[x, L_z] = −y, [y, L_z] = x, [z, L_z] = 0 (Poisson bracket)", [pb(a, Lz) for a in q] == [-q[1], q[0], 0])

# ---- 5절
for n in (1, 3, 12):
    t = np.pi / 2 / n
    v = np.linalg.matrix_power(np.array([[1, -t], [t, 1]]), n) @ [1, 0]
    print("       N = %2d: 길이 %.3f, 각도 %.1f°" % (n, np.hypot(*v), np.degrees(np.arctan2(v[1], v[0]))))
N = sp.symbols("N", positive=True)
bx = sp.symbols("b", real=True)
ok("lim (1 − ibφ/Nħ)^N = exp(−ibφ/ħ)", sp.simplify(sp.limit((1 - sp.I * bx * f / (N * hb)) ** N, N, sp.oo) - sp.exp(-sp.I * bx * f / hb)) == 0)


def spin(j):
    ms = np.arange(j, -j - 1, -1)
    Jp = np.diag([np.sqrt((j - m) * (j + m + 1)) for m in ms[1:]], 1).astype(complex)
    return (Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / 2j, np.diag(ms).astype(complex)


def U(J, t):
    w, v = np.linalg.eigh(J)
    return v @ np.diag(np.exp(-1j * w * t)) @ v.conj().T


# ---- 6절
good = [True] * 5
for j in (.5, 1, 1.5, 2):
    J = spin(j)
    I = np.eye(int(2 * j + 1))
    n_ = 10 ** 6
    good[0] &= np.allclose(np.linalg.matrix_power(I - 1j * J[2] * .9 / n_, n_), U(J[2], .9), atol=1e-5)
    for a, b, d in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        good[1] &= np.allclose(J[a] @ J[b] - J[b] @ J[a], 1j * J[d])
    r = []
    for x in (1e-2, 5e-3):
        lhs = U(J[0], x) @ U(J[1], x) - U(J[1], x) @ U(J[0], x)
        r.append(np.abs(lhs - (U(J[2], x * x) - I)).max())
        good[2] &= r[-1] < 10 * j ** 3 * x ** 3 + 1e-12
    good[2] &= r[0] / r[1] > 7.9                                 # ε 을 반으로 줄이면 1/8 (j = 1/2 는 ε⁴ 이라 1/16)
    t = 1.1
    Dz = U(J[2], t)
    Q = [Dz.conj().T @ M @ Dz for M in J]
    good[3] &= np.allclose(Q[0], J[0] * np.cos(t) - J[1] * np.sin(t)) and np.allclose(Q[1], J[1] * np.cos(t) + J[0] * np.sin(t)) \
        and np.allclose(Q[2], J[2])
    cm = lambda a, b: a @ b - b @ a
    C1 = cm(J[2], J[0])
    C2 = cm(J[2], C1)
    good[4] &= np.allclose(C1, 1j * J[1]) and np.allclose(C2, J[0]) and np.allclose(cm(J[2], C2), 1j * J[1])
for nm, g_ in zip(("식 3.16 의 극한", "식 3.20 (j = 1/2, 1, 3/2, 2)", "식 3.18 의 양변은 ε² 까지 같다 (남는 것은 ε³ 이상)",
                   "식 3.24 와 J_y, J_z", "식 3.24 의 겹친 commutator"), good):
    ok(nm, bool(g_))

Jx, Jy = sp.symbols("J_x J_y", commutative=False)
E = lambda J: 1 - sp.I * J * e / hb - J ** 2 * e ** 2 / (2 * hb ** 2)
L = sp.expand(E(Jx) * E(Jy) - E(Jy) * E(Jx))
ok("식 3.18 왼쪽의 ε⁰, ε¹, ε² 계수", L.coeff(e, 0) == 0 and sp.expand(L.coeff(e, 1)) == 0
   and sp.expand(L.coeff(e, 2) + (Jx * Jy - Jy * Jx) / hb ** 2) == 0)

rem = cut(Rx(e) * Ry(e) - Rz(e ** 2) * Ry(e) * Rx(e))
ok("R_x R_y = R_z(ε²) R_y R_x (ε² 까지)", rem == sp.zeros(3, 3))

M3 = [(sp.I * hb * sp.diff(R(f), f).subs(f, 0)) for R in (Rx, Ry, Rz)]
ok("3×3 generator", M3[0] == hb * sp.Matrix([[0, 0, 0], [0, 0, -sp.I], [0, sp.I, 0]])
   and M3[1] == hb * sp.Matrix([[0, 0, sp.I], [0, 0, 0], [-sp.I, 0, 0]])
   and M3[2] == hb * sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]]))
ok("3×3 generator 도 식 3.20 을 만족한다", all(same(M3[a] * M3[b] - M3[b] * M3[a], sp.I * hb * M3[d])
                                          for a, b, d in ((0, 1, 2), (1, 2, 0), (2, 0, 1))))

print("\n모두 맞다" if not FAILED else "\n틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
sys.exit(bool(FAILED))
