# -*- coding: utf-8 -*-
"""2-1편 본문의 식을 검산한다. ħ = 1."""
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


def expm(a):
    """지수함수의 급수. 작게 나누어 더한 뒤 거듭 제곱한다."""
    n = max(0, int(np.ceil(np.log2(max(np.abs(a).sum(), 1e-30)))) + 4)
    a = np.asarray(a, complex) / 2 ** n
    out = term = np.eye(len(a), dtype=complex)
    for k in range(1, 20):
        term = term @ a / k
        out = out + term
    return np.linalg.matrix_power(out, 2 ** n)


def quad(fn, lo, hi, n=200):
    """Gauss–Legendre 적분."""
    u, w = np.polynomial.legendre.leggauss(n)
    return (hi - lo) / 2 * sum(w * fn((hi - lo) / 2 * u + (hi + lo) / 2))


def sol(Hf, T, n=4000):
    """(2.25) 의 수치 해. 짧은 구간마다 가운데 시각의 H 로 움직인다."""
    out = np.eye(2, dtype=complex)
    for k in range(n):
        out = expm(-1j * Hf((k + .5) * T / n) * T / n) @ out
    return out


rng = np.random.default_rng(3)
herm = lambda n: (lambda m: m + m.conj().T)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
com = lambda a, b: a @ b - b @ a
near = lambda a, b, e=1e-9: np.allclose(a, b, atol=e, rtol=0)
sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
one = np.eye(2)
bloch = lambda k: np.array([(k.conj() @ s @ k).real for s in (sx, sy, sz)])
up = np.array([1, 0], complex)

# ---------------------------------------------------------------- unitarity, composition, 급수
H, t = herm(4), .7
U = lambda q: expm(-1j * H * q)
ok("(2.11), (2.12) unitarity 와 composition", near(U(t).conj().T @ U(t), np.eye(4)) and near(U(1.1), U(.4) @ U(.7)))
h = 1e-5
ok("(2.25) iħ dU/dt = HU", near(1j * (U(t + h) - U(t - h)) / (2 * h), H @ U(t), 1e-6))
dt = 1e-5
ok("(2.18) 짧은 시간의 unitarity 는 dt 의 1차까지", np.abs((np.eye(4) + 1j * H * dt) @ (np.eye(4) - 1j * H * dt) - np.eye(4)).max() < 1e-7)
ok("(2.31) 짧은 변화를 이어 붙인 극한",
   np.abs(np.linalg.matrix_power(np.eye(4) - 1j * H * t / 2 ** 22, 2 ** 22) - U(t)).max() < 1e-4)
Ad, Hd = np.diag([1, 1, 2]), np.zeros((3, 3), complex)          # A 에 degeneracy 가 있고 H 가 그 안의 ket 을 섞는다
Hd[0, 1] = Hd[1, 0] = 1
cd = expm(-1j * Hd * t) @ np.array([.6, 0, .8])
ok("[A,H] = 0 이어도 계수는 섞이고, eigenvalue 를 얻을 확률만 그대로",
   near(com(Ad, Hd), 0 * Hd) and abs(abs(cd[0]) - .6) > .1 and abs(abs(cd[0]) ** 2 + abs(cd[1]) ** 2 - .36) < 1e-12 and abs(abs(cd[2]) - .8) < 1e-12)
ok("그림 2: |1 − iθ/N|^N > 1", all(abs((1 - 1j * np.pi / 2 / n) ** n) > 1 for n in (1, 2, 4, 8)))

# ---------------------------------------------------------------- 시간에 따라 변하는 H
f = lambda q: 1 + .6 * np.sin(2 * q)
ok("(2.32) commute 하는 H(t)", near(sol(lambda q: f(q) * sx, 1.3), expm(-1j * quad(f, 0, 1.3) * sx), 1e-6))
Hg = lambda q: .3 * (np.cos(q) * sx + np.sin(2 * q) * sy)      # commute 하지 않는 H(t)
n, T = 2000, 1.0
g = (np.arange(n) + .5) * T / n
Hs = [Hg(q) for q in g]
d = T / n
terms, inner = [np.eye(2, dtype=complex)], [np.eye(2, dtype=complex)] * n
for _ in range(5):                                            # 안쪽 적분부터 차례로 쌓는다
    cum, new = np.zeros((2, 2), complex), []
    for k in range(n):
        s = -1j * Hs[k] @ inner[k] * d
        new.append(cum + s / 2)
        cum = cum + s
    inner = new
    terms.append(cum)
ok("(2.33) Dyson series 를 5차까지 더한 것 = 수치 해", near(sum(terms), sol(Hg, T), 1e-5))
plain = expm(-1j * sum(Hs) * d)
ok("commute 하지 않으면 (2.32) 는 다르다", np.abs(plain - sol(Hg, T)).max() > 1e-3)
R = expm(-1j * sy * np.pi / 4) @ expm(-1j * sx * np.pi / 4)
ok("x축 90° 뒤 ⟨σ⟩ = −y, y축 90° 뒤에도 −y",
   near(bloch(expm(-1j * sx * np.pi / 4) @ up), [0, -1, 0]) and near(bloch(R @ up), [0, -1, 0]))
W = bloch(expm(-1j * (sx + sy) * np.pi / 4) @ up)
ok("순서를 무시하면 ⟨σ_z⟩ = cos(π/√2) ≈ −0.61", abs(W[2] - np.cos(np.pi / 2 ** .5)) < 1e-12 and round(W[2], 2) == -.61)

# ---------------------------------------------------------------- e^A e^B
A, B = herm(3), herm(3)
e = 1e-3
ok("e^A e^B − e^(A+B) 의 2차 항은 [A,B]/2",
   near((expm(e * A) @ expm(e * B) - expm(e * (A + B))) / e ** 2, com(A, B) / 2, 1e-1))
p2 = 2 * sp.pi * sp.I
a, b = sp.Matrix([[0, 0], [0, p2]]), sp.Matrix([[0, 1], [0, p2]])
ok("반례 1: [A,B]", sp.simplify(a * b - b * a - sp.Matrix([[0, -p2], [0, 0]])) == sp.zeros(2))
ok("반례 1: e^A = e^B = e^(A+B) = 1", all(sp.simplify(m.exp() - sp.eye(2)) == sp.zeros(2) for m in (a, b, a + b)))
a, b = -3j * np.pi * sx, -4j * np.pi * sy
ok("반례 2: σ_x, σ_y 와 3² + 4² = 5²", near(expm(a), -one) and near(expm(b), one) and near(expm(a + b), -one)
   and not near(com(a, b), 0 * one))
x, y = .02 * A, .02 * B
Z = x + y + com(x, y) / 2 + com(x, com(x, y)) / 12 - com(y, com(x, y)) / 12
ok("BCH formula 3차까지", np.abs(expm(x) @ expm(y) - expm(Z)).max() < 1e-4 * np.abs(com(x, com(x, y))).max() + 1e-5
   and np.abs(expm(x) @ expm(y) - expm(Z)).max() < .1 * np.abs(expm(x) @ expm(y) - expm(x + y + com(x, y) / 2)).max())

# ---------------------------------------------------------------- translation, rotation
q, dx = sp.symbols("q dx", real=True)
poly = 3 * q ** 4 - 2 * q ** 3 + q
ok("exp(−Δx d/dx) ψ(x) = ψ(x − Δx)",
   sp.expand(sum((-dx) ** k * sp.diff(poly, q, k) / sp.factorial(k) for k in range(5)) - poly.subs(q, q - dx)) == 0)
v = rng.normal(size=3)
v /= np.linalg.norm(v)
S, th = v[0] * sx + v[1] * sy + v[2] * sz, 1.23
ok("σ·n̂ 의 성분과 (σ·n̂)² = 1",
   near(S, [[v[2], v[0] - 1j * v[1]], [v[0] + 1j * v[1], -v[2]]]) and near(S @ S, one))
ok("(3.62)", near(expm(-1j * S * th / 2), np.cos(th / 2) * one - 1j * S * np.sin(th / 2)))

# ---------------------------------------------------------------- energy eigenket, Bohr frequency
w, V = np.linalg.eigh(H)
ok("(2.36) spectral 식", near(V @ np.diag(np.exp(-1j * w * t)) @ V.conj().T, U(t)))
c = rng.normal(size=4) + 1j * rng.normal(size=4)
c /= np.linalg.norm(c)
psi, Bm = V @ c, herm(4)
BE = V.conj().T @ Bm @ V
lhs = ((U(t) @ psi).conj() @ Bm @ (U(t) @ psi)).real
rhs = sum(c[i].conj() * c[j] * BE[i, j] * np.exp(-1j * (w[j] - w[i]) * t) for i in range(4) for j in range(4))
ok("(2.47)", abs(lhs - rhs) < 1e-10)
ok("(2.45) stationary state", abs((U(t) @ V[:, 1]).conj() @ Bm @ (U(t) @ V[:, 1]) - V[:, 1].conj() @ Bm @ V[:, 1]) < 1e-10)
c2 = np.array([.6, .8j])
z = c2[0].conj() * c2[1] * BE[0, 1]
two = abs(c2[0]) ** 2 * BE[0, 0] + abs(c2[1]) ** 2 * BE[1, 1] + 2 * abs(z) * np.cos((w[1] - w[0]) * t - np.angle(z))
k2 = U(t) @ (V[:, :2] @ c2)
ok("두 state 의 cosine 식", abs(two - k2.conj() @ Bm @ k2) < 1e-10)
ok("⟨a'|[B,H]|a''⟩ = (E''−E')⟨a'|B|a''⟩", near(V.conj().T @ com(Bm, H) @ V, (w[None, :] - w[:, None]) * BE))

# ---------------------------------------------------------------- spin precession, C(t)
good = True
for wt in (0, .4, 1.7, 3.9):
    k = np.array([np.exp(-1j * wt / 2), np.exp(1j * wt / 2)]) / 2 ** .5
    good &= near(k, expm(-1j * wt * sz / 2) @ np.array([1, 1]) / 2 ** .5)
    good &= abs(abs(np.array([1, 1]) @ k / 2 ** .5) ** 2 - np.cos(wt / 2) ** 2) < 1e-12
    good &= abs(abs(np.array([1, -1]) @ k / 2 ** .5) ** 2 - np.sin(wt / 2) ** 2) < 1e-12
    good &= near(bloch(k), [np.cos(wt), np.sin(wt), 0])
    cc = k[0].conj() * k[1]
    good &= near([2 * cc.real, 2 * cc.imag], [np.cos(wt), np.sin(wt)])
ok("(2.56), (2.60)–(2.62)", good)
ee, mm = -1.0, 1.0
ok("e < 0 이면 −(eB/mc)S_z = +|e|B/mc S_z", -ee / mm == abs(ee) / mm)
m1, m2 = (psi.conj() @ H @ psi).real, (psi.conj() @ H @ H @ psi).real
s = 1e-3
ok("|C|² ≈ 1 − (ΔE t)²", abs((1 - abs(psi.conj() @ U(s) @ psi) ** 2) / s ** 2 - (m2 - m1 ** 2)) < 1e-3)
gs = lambda x: np.exp(-x * x / 2) / (2 * np.pi) ** .5
ok("그림 7: 가우스 분포의 |C| = exp(−(ΔE t)²/2)",
   all(abs(quad(lambda x: gs(x) * np.cos(x * r), -12, 12) - np.exp(-r * r / 2)) < 1e-10 for r in (0, 1, 2.5)))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
