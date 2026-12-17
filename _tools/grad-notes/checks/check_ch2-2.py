# -*- coding: utf-8 -*-
"""2-2편 본문의 식을 검산한다."""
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


hb, m, hp = sp.symbols("hbar m hbarp", positive=True)
x, y, z, t = sp.symbols("x y z t", real=True)
psi = sp.Function("psi")(x, y, z)
p = lambda f, q=x: -sp.I * hb * sp.diff(f, q)
zero = lambda e: sp.simplify(sp.expand(e)) == 0

# ---------------------------------------------------------------- commutator (wave function 에 작용시켜 확인)
G = sp.Function("G")(x, y, z)
ok("(2.97b)", all(zero(p(G * psi, q) - G * p(psi, q) + sp.I * hb * sp.diff(G, q) * psi) for q in (x, y, z)))


def pn(f, n, q=x):
    for _ in range(n):
        f = p(f, q)
    return f


ok("[x, p^n] = iħ n p^(n−1), [y, p_x^n] = 0",
   all(zero(x * pn(psi, n) - pn(x * psi, n) - sp.I * hb * n * pn(psi, n - 1)) and zero(y * pn(psi, n) - pn(y * psi, n)) for n in range(1, 5)))
ok("(2.97a) p_x² p_y 에서", zero(x * pn(p(psi, y), 2) - pn(p(x * psi, y), 2) - sp.I * hb * 2 * p(p(psi, y))))
ok("½(x²p² + p²x²) − xp²x = −ħ²", zero((x ** 2 * pn(psi, 2) + pn(x ** 2 * psi, 2)) / 2 - x * pn(x * psi, 2) + hb ** 2 * psi))
ok("(2.81) (i/ħ)[p, x]dx' = dx'", zero(sp.I / hb * (p(x * psi) - x * p(psi)) - psi))
ok("ħ' 를 쓰면 dx/dt = (ħ/ħ')p/m", zero((x * pn(psi, 2) - pn(x * psi, 2)) / (2 * m) / (sp.I * hp) - hb / hp * p(psi) / m))
ok("(2.103) [x(t), x(0)] = −iħt/m", zero((p(x * psi) - x * p(psi)) * t / m + sp.I * hb * t / m * psi))
r = sp.sqrt(x ** 2 + y ** 2 + z ** 2)
ok("1/r 에서도 (2.97b)", zero(p(psi / r) - p(psi) / r + sp.I * hb * sp.diff(1 / r, x) * psi))

# ---------------------------------------------------------------- 두 picture (ħ = 1, 무작위 matrix)
rng = np.random.default_rng(5)
herm = lambda n=5: (lambda q: q + q.conj().T)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
com = lambda a, b: a @ b - b @ a
near = lambda a, b, e=1e-9: np.allclose(a, b, atol=e, rtol=0)
H, A, B = herm(), herm(), herm()
U = lambda s: expm(-1j * H * s)
he = lambda M, s: U(s).conj().T @ M @ U(s)
a = rng.normal(size=5) + 1j * rng.normal(size=5)
a /= np.linalg.norm(a)
s, h = .37, 1e-5
ok("(2.88) expectation value", abs((U(s) @ a).conj() @ A @ U(s) @ a - a.conj() @ he(A, s) @ a) < 1e-10)
ok("[A_H, B_H] = U†[A, B]U", near(com(he(A, s), he(B, s)), he(com(A, B), s)))
ok("(2.92), (2.93)", near(he(H, s), H) and near((he(A, s + h) - he(A, s - h)) / (2 * h), com(he(A, s), H) / 1j, 1e-5))
At = lambda q: A + np.sin(q) * B
ok("시간을 직접 포함하는 A", near((he(At(s + h), s + h) - he(At(s - h), s - h)) / (2 * h),
                        com(he(At(s), s), H) / 1j + he(np.cos(s) * B, s), 1e-5))
w, V = np.linalg.eigh(A)
bk = U(s).conj().T @ V
ok("(2.114), (2.117) base ket", near(he(A, s) @ bk, bk * w) and near(bk @ np.diag(w) @ bk.conj().T, he(A, s)))
bd = (U(s + h).conj().T - U(s - h).conj().T) @ V / (2 * h)
ok("(2.116) 부호가 반대인 식", near(1j * bd, -H @ bk, 1e-5))

# ---------------------------------------------------------------- spin 예
sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
k = np.array([1, 1]) / 2 ** .5
bl = lambda q: [(q.conj() @ o @ q).real for o in (sx, sy, sz)]
wt = .8
u = expm(-1j * wt * sz / 2)
ok("state 는 +ωt, base ket 은 −ωt", near(bl(u @ k), [np.cos(wt), np.sin(wt), 0]) and near(bl(u.conj().T @ k), [np.cos(wt), -np.sin(wt), 0])
   and near(u.conj().T @ k, np.array([np.exp(1j * wt / 2), np.exp(-1j * wt / 2)]) / 2 ** .5))
ok("|⟨S_x+|U|S_x+⟩|² = cos²(ωt/2)", abs(abs(k @ u @ k) ** 2 - np.cos(wt / 2) ** 2) < 1e-12)

# ---------------------------------------------------------------- 그림 2: 위상이 있는 가우스 wave packet
s0, c, T = sp.symbols("sigma0 c tau", positive=True)
g = sp.exp(-(1 + sp.I * c) * x ** 2 / (4 * s0 ** 2)) / (2 * sp.pi * s0 ** 2) ** sp.Rational(1, 4)
ev = lambda f: sp.simplify(sp.integrate(sp.expand(sp.simplify(f / g)) * sp.exp(-x ** 2 / (2 * s0 ** 2)) / sp.sqrt(2 * sp.pi) / s0, (x, -sp.oo, sp.oo)))
x2, p2, xp = ev(x ** 2 * g), ev(pn(g, 2)), ev(x * p(g) + p(x * g))
ok("⟨x²⟩, ⟨p²⟩, ⟨xp + px⟩", zero(x2 - s0 ** 2) and zero(p2 - hb ** 2 * (1 + c ** 2) / (4 * s0 ** 2)) and zero(xp + hb * c))
tt = 2 * m * s0 ** 2 * T / hb
var = sp.simplify((x2 + tt / m * xp + tt ** 2 / m ** 2 * p2) / s0 ** 2)
ok("폭² = 1 − 2cτ + (1 + c²)τ²", zero(var - (1 - 2 * c * T + (1 + c ** 2) * T ** 2)))
ok("하한과의 차이 = (1 − cτ)² ≥ 0", zero(var - T ** 2 - (1 - c * T) ** 2))
ok("(2.104) 를 이 단위로 쓰면 τ²", zero(hb ** 2 * tt ** 2 / (4 * m ** 2) / s0 ** 4 - T ** 2))

# 폭의 일반식: Schrödinger equation 을 수치로 풀어 확인
n, L = 2048, 60.
X = (np.arange(n) - n // 2) * L / n
K = 2 * np.pi * np.fft.fftfreq(n, L / n)
f0 = np.exp(-(1 + 1j) * X ** 2 / 4).astype(complex)
f0 /= np.linalg.norm(f0)
good = True
for tau in (.5, 1., 2.):
    ft = np.fft.ifft(np.exp(-1j * K ** 2 * 2 * tau / 2) * np.fft.fft(f0))
    good &= abs((X ** 2 * abs(ft) ** 2).sum() - (1 - 2 * tau + 2 * tau ** 2)) < 1e-8
ok("wave packet 을 직접 움직여 구한 폭", good)

# ---------------------------------------------------------------- Ehrenfest
mu, sg = sp.symbols("mu sigma", positive=True)
F = sp.integrate(sp.expand(4 * (mu + sg * x) ** 3) * sp.exp(-x ** 2 / 2) / sp.sqrt(2 * sp.pi), (x, -sp.oo, sp.oo))
ok("⟨4x³⟩ = 4μ³ + 12μσ²", zero(F - 4 * mu ** 3 - 12 * mu * sg ** 2) and F.subs({mu: 1, sg: sp.Rational(1, 2)}) == 7)
ok("V‴/2 항까지면 x⁴ 에서는 정확하다", zero(F - (4 * mu ** 3 + sp.Rational(1, 2) * 24 * mu * sg ** 2)))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
