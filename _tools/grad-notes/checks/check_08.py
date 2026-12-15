# -*- coding: utf-8 -*-
"""08편 본문의 식을 검산한다.

    python check_08.py

하나라도 틀리면 1 을 돌려준다.
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

FAILED = []
rng = np.random.default_rng(8)


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


near = lambda A, B: np.allclose(A, B, atol=1e-10)
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
E2, E3 = np.eye(2), np.eye(3)
# 3×3 generator (ħ = 1): (J_k)_ij = −iε_kij, R = exp(−iJ·n̂φ)
J = [np.array([[-1j * float(sp.LeviCivita(k, i, j)) for j in range(3)] for i in range(3)]) for k in range(3)]
U = lambda n, f: expm(-0.5j * f * sum(a * b for a, b in zip(n, s)))
R = lambda n, f: expm(-1j * f * sum(a * b for a, b in zip(n, J))).real
G = lambda a, b: np.array([[a, b], [-np.conj(b), np.conj(a)]])
dag = lambda A: A.conj().T


def axis():
    v = rng.normal(size=3)
    return v / np.linalg.norm(v)


def su2():
    v = rng.normal(size=4)
    v /= np.linalg.norm(v)
    return complex(v[0], v[1]), complex(v[2], v[3])


def R_of(u):
    """U†σ_kU = Σ_l R_kl σ_l 에서 R"""
    return np.array([[np.trace(dag(u) @ s[k] @ u @ s[l]).real / 2 for l in range(3)] for k in range(3)])


T = range(50)
ax, ang = [axis() for _ in T], rng.uniform(0, 2 * math.pi, 50)

# ---------------------------------------------------------------- SO(3)
ok("R_z(φ) 가 06편의 꼴이고 active 이다", near(R((0, 0, 1), .3) @ [1, 0, 0], [math.cos(.3), math.sin(.3), 0]))
r = [R(n, f) for n, f in zip(ax, ang)]
ok("식 3.71, det R = 1", all(near(q @ q.T, E3) and near(np.linalg.det(q), 1) for q in r))
ok("식 3.72, 3.75", all(near((p @ q) @ (p @ q).T, E3) and near(p.T @ p, E3) for p, q in zip(r, r[1:])))
Q = []
for _ in T:                                   # rotation 공식을 쓰지 않고 만든 det = 1 인 orthogonal matrix
    q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    Q.append(q * np.sign(np.linalg.det(q)))
ok("det(R − 1) = 0 (아무 SO(3) matrix)", all(abs(np.linalg.det(q - E3)) < 1e-10 for q in Q))


def axis_angle(q):
    w, v = np.linalg.eig(q)
    n = v[:, np.argmin(abs(w - 1))].real
    n /= np.linalg.norm(n)
    c = math.acos(max(-1, min(1, (np.trace(q) - 1) / 2)))
    return min(((n, c), (-n, c)), key=lambda z: np.abs(R(*z) - q).sum())


ok("SO(3)의 matrix 는 모두 rotation 이다", all(np.allclose(R(*axis_angle(q)), q, atol=1e-6) for q in Q))
ok("Tr R = 1 + 2cos φ", all(near(np.trace(q), 1 + 2 * math.cos(f)) for q, f in zip(r, ang)))
ok("inversion: 길이를 보존하고 det = −1", near(-E3 @ -E3.T, E3) and near(np.linalg.det(-E3), -1))


def rank(fun, x, h=1e-6):
    """조건식의 미분의 rank = 독립된 조건의 개수"""
    return np.linalg.matrix_rank(np.array([(fun(x + h * e) - fun(x - h * e)) / (2 * h) for e in np.eye(len(x))]), tol=1e-4)


ok("RRᵀ = 1 의 독립된 식은 6개", rank(lambda x: (x.reshape(3, 3) @ x.reshape(3, 3).T).ravel(), Q[0].ravel()) == 6)

# ---------------------------------------------------------------- SU(2)
c22 = lambda x: (x[:4] + 1j * x[4:]).reshape(2, 2)
uni = lambda x: np.concatenate([(dag(c22(x)) @ c22(x)).real.ravel(), (dag(c22(x)) @ c22(x)).imag.ravel()])
u0 = G(*su2())
x0 = np.concatenate([u0.real.ravel(), u0.imag.ravel()])
full = lambda x: np.concatenate([uni(x), [np.linalg.det(c22(x)).real, np.linalg.det(c22(x)).imag]])
ok("U†U = 1 은 4개, det U = 1 을 더하면 5개", rank(uni, x0) == 4 and rank(full, x0) == 5)
f, nx, ny, nz = sp.symbols("phi n_x n_y n_z", real=True)
C, S = sp.cos(f / 2), sp.sin(f / 2)
ok("식 3.63 = 식 3.62", all(near(U(n, q), np.array(
    [[math.cos(q / 2) - 1j * n[2] * math.sin(q / 2), (-1j * n[0] - n[1]) * math.sin(q / 2)],
     [(-1j * n[0] + n[1]) * math.sin(q / 2), math.cos(q / 2) + 1j * n[2] * math.sin(q / 2)]])) for n, q in zip(ax, ang)))
A = [su2() for _ in T]
ok("식 3.79, det U(a,b) = 1", all(near(dag(G(a, b)) @ G(a, b), E2) and near(np.linalg.det(G(a, b)), 1) for a, b in A))
gen = []
for _ in T:                                   # 아무 unitary matrix 를 det = 1 로 맞춘다
    q = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
    gen.append((q, q / np.sqrt(np.linalg.det(q))))
ok("식 3.77, 3.78: 아무 unitary unimodular matrix 의 꼴", all(near(q, G(q[0, 0], q[0, 1])) and near(abs(q[0, 0]) ** 2 + abs(q[0, 1]) ** 2, 1) for _, q in gen))
ok("식 3.84: U(2) = e^{iγ} SU(2)", all(near(np.exp(.5j * np.angle(np.linalg.det(p))) * q, p) or near(-np.exp(.5j * np.angle(np.linalg.det(p))) * q, p) for p, q in gen))
xi, ze, et = rng.uniform(0, 2 * math.pi, 3)
ok("a = e^{iξ}cos η, b = e^{iζ}sin η", near(dag(G(np.exp(1j * xi) * math.cos(et), np.exp(1j * ze) * math.sin(et))) @ G(np.exp(1j * xi) * math.cos(et), np.exp(1j * ze) * math.sin(et)), E2))
ok("식 3.80", all(near([U(n, q)[0, 0].real, U(n, q)[0, 0].imag, U(n, q)[0, 1].real, U(n, q)[0, 1].imag],
                      [math.cos(q / 2), -n[2] * math.sin(q / 2), -n[1] * math.sin(q / 2), -n[0] * math.sin(q / 2)]) for n, q in zip(ax, ang)))


def invert(a, b):
    q = 2 * math.acos(a.real)
    return -np.array([b.imag, b.real, a.imag]) / math.sin(q / 2), q


ok("식 3.80 의 역: 축의 길이 1, 0 ≤ φ ≤ 2π", all(near(np.linalg.norm(invert(a, b)[0]), 1) and near(U(*invert(a, b)), G(a, b)) for a, b in A))

# ---------------------------------------------------------------- 두 group 의 관계
P = list(zip(A, A[1:]))
comp = lambda p, q: (p[0] * q[0] - p[1] * np.conj(q[1]), p[0] * q[1] + np.conj(q[0]) * p[1])
ok("식 3.81", all(near(G(*p) @ G(*q), G(*comp(p, q))) for p, q in P))
ok("교차항과 식 3.82", all(
    near(abs(comp(p, q)[0]) ** 2, abs(p[0] * q[0]) ** 2 + abs(p[1] * q[1]) ** 2 - 2 * (p[0] * q[0] * np.conj(p[1]) * q[1]).real)
    and near(abs(comp(p, q)[1]) ** 2, abs(p[0] * q[1]) ** 2 + abs(q[0] * p[1]) ** 2 + 2 * (p[0] * q[0] * np.conj(p[1]) * q[1]).real)
    and near(sum(abs(z) ** 2 for z in comp(p, q)), 1) for p, q in P))
ok("식 3.83", all(near(np.linalg.inv(G(a, b)), G(np.conj(a), -b)) for a, b in A))
ok("U†σ_kU = ΣR_klσ_l 의 R 은 같은 축과 각의 active rotation", all(near(R_of(U(n, q)), R(n, q)) for n, q in zip(ax, ang)))
ok("오른쪽의 σ_l 만으로 남김없이 쓰인다", all(near(dag(G(*p)) @ s[k] @ G(*p), sum(R_of(G(*p))[k, l] * s[l] for l in range(3))) for p in A for k in range(3)))
ok("U₁U₂ → R₁R₂", all(near(R_of(G(*p) @ G(*q)), R_of(G(*p)) @ R_of(G(*q))) for p, q in P))
ok("U 와 −U 는 같은 R", all(near(R_of(G(a, b)), R_of(G(-a, -b))) for a, b in A))
v = sp.symbols("v0:4")
ps = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
M = v[0] * sp.eye(2) + sum((v[k + 1] * ps[k] for k in range(3)), sp.zeros(2))
com = lambda p, q: p * q - q * p
ok("σ₁ 과 commute 하면 v₂ = v₃ = 0, σ₂ 까지면 v₁ = 0",
   sp.solve(list(com(M, ps[0])), v[2:], dict=True) == [{v[2]: 0, v[3]: 0}]
   and sp.solve(list(com(M, ps[0])) + list(com(M, ps[1])), v[1:], dict=True) == [{v[1]: 0, v[2]: 0, v[3]: 0}])
ok("φ → φ + 2π 이면 U → −U, R 은 그대로", all(near(U(n, q + 2 * math.pi), -U(n, q)) and near(R(n, q + 2 * math.pi), R(n, q)) for n, q in zip(ax, ang)))
ok("2π: 1 과 −1, 4π: 1 과 1", near(R(ax[0], 2 * math.pi), E3) and near(U(ax[0], 2 * math.pi), -E2) and near(R(ax[0], 4 * math.pi), E3) and near(U(ax[0], 4 * math.pi), E2))
ok("축을 뒤집고 2π − φ: U 는 −U, R 은 그대로", all(near(U(-n, 2 * math.pi - q), -U(n, q)) and near(R(-n, 2 * math.pi - q), R(n, q)) for n, q in zip(ax, ang)))
eps = lambda i, j, k: float(sp.LeviCivita(i, j, k))
ok("식 3.20: σ_k/2 와 3×3 J_k", all(near(K[i] @ K[j] - K[j] @ K[i], 1j * sum(eps(i, j, k) * K[k] for k in range(3)))
                                  for K in ([q / 2 for q in s], J) for i in range(3) for j in range(3)))

# ---------------------------------------------------------------- Problem 3.10
X, Y, Z = np.eye(3)
bad = [0] * 7
for _ in range(400):
    a, b, g = rng.uniform(-2 * math.pi, 4 * math.pi), rng.uniform(0, math.pi), rng.uniform(-2 * math.pi, 4 * math.pi)
    D = U(Z, a) @ U(Y, b) @ U(Z, g)
    cb, sb = math.cos(b / 2), math.sin(b / 2)
    bad[0] += not near(D, [[np.exp(-.5j * (a + g)) * cb, -np.exp(-.5j * (a - g)) * sb], [np.exp(.5j * (a - g)) * sb, np.exp(.5j * (a + g)) * cb]])
    c = math.cos((a + g) / 2) * cb
    bad[1] += not near(np.trace(D), 2 * c)
    th = 2 * math.acos(c)
    ns = np.array([-math.sin((a - g) / 2) * sb, math.cos((a - g) / 2) * sb, math.sin((a + g) / 2) * cb])
    n = ns / math.sin(th / 2)
    bad[2] += not (near(np.linalg.norm(n), 1) and near(U(n, th), D) and 0 <= th <= 2 * math.pi)
    r3 = R(Z, a) @ R(Y, b) @ R(Z, g)
    Th = 2 * math.acos(abs(c))
    sg = 1 if c >= 0 else -1
    bad[3] += not (near(R(n, th), r3) and near(R(sg * n, Th), r3) and 0 <= Th <= math.pi and near(U(sg * n, Th), sg * D))
    bad[4] += not (near(np.trace(r3), math.cos(b) + (1 + math.cos(b)) * math.cos(a + g)) and near(np.trace(r3), 4 * c * c - 1))
    bad[5] += not near(np.trace(r3), 1 + 2 * math.cos(Th))
for k, nm in enumerate(("주어진 matrix", "trace", "θ 와 축이 주어진 2×2 matrix 를 준다", "Θ 와 뒤집은 축이 같은 R 을 준다", "Tr R", "Tr R = 1 + 2cosΘ")):
    ok("3.10 " + nm, bad[k] == 0)
ok("3.10 β = 0 과 α = γ = 0", near(2 * math.acos(math.cos(5 / 2)), 5) and near(2 * math.acos(math.cos(2.5 / 2)), 2.5))
th = 2 * math.acos(math.cos(math.pi / 4) ** 2)
n = np.array([0, math.sin(math.pi / 4), math.sin(math.pi / 4) * math.cos(math.pi / 4)]) / math.sin(th / 2)
ok("그림 5: 45°, 90°, 45° → 120°, (0, 0.82, 0.58)", near(th, 2 * math.pi / 3) and near(R(n, th), R(Z, math.pi / 4) @ R(Y, math.pi / 2) @ R(Z, math.pi / 4))
   and [round(q, 2) for q in n] == [0, .82, .58])

print("틀린 것: " + ", ".join(FAILED) if FAILED else "모두 맞다")
sys.exit(1 if FAILED else 0)