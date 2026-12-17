# -*- coding: utf-8 -*-
"""1-5편 본문의 식을 검산한다.

    python check_ch1-5.py

ħ 는 기호로 두고, 일반적인 observable 은 난수로 만든 Hermitian matrix 로 본다. 하나라도 틀리면 1 을 돌려준다.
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
zero = lambda M: all(sp.simplify(sp.expand(q)) == 0 for q in sp.Matrix(M))
com, anti = lambda A, B: A @ B - B @ A, lambda A, B: A @ B + B @ A
Sx = hb / 2 * sp.Matrix([[0, 1], [1, 0]])
Sy = hb / 2 * sp.Matrix([[0, -I], [I, 0]])
Sz = hb / 2 * sp.diag(1, -1)
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])
kx = lambda s: (up + s * dn) / sp.sqrt(2)                       # (1.110)
ky = lambda s: (up + s * I * dn) / sp.sqrt(2)
kz = lambda s: up if s > 0 else dn
br = lambda a, b: sp.simplify((a.H * b)[0])
prob = lambda a, b: sp.simplify(sp.Abs(br(a, b)) ** 2)

rng = np.random.default_rng(5)
near = lambda a, b=0: np.allclose(a, b, atol=1e-10)


def herm(n):
    M = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return M + M.conj().T


def ket(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)


# ---------------------------------------------------------------- commute 하는 observable
V = np.linalg.eigh(herm(5))[1]
A = V @ np.diag([1., 2, 3, 4, 5]) @ V.conj().T
B = V @ np.diag(rng.normal(size=5)) @ V.conj().T
ok("(1.122) degeneracy 가 없으면 B 는 A basis 에서 대각", near(com(A, B)) and near(V.conj().T @ B @ V - np.diag(np.diag(V.conj().T @ B @ V))))
a = [1., 1, 2, 3, 3]                                             # a' = 1 과 3 이 두 겹
A = V @ np.diag(a) @ V.conj().T
blk = np.zeros((5, 5), complex)
blk[:2, :2], blk[2, 2], blk[3:, 3:] = herm(2), .7, herm(2)
B = V @ blk @ V.conj().T
ok("block 으로 나뉜 B 는 A 와 commute 한다", near(com(A, B)))
X = herm(5)
X = sum(np.outer(V[:, i], V[:, i].conj()) @ X @ np.outer(V[:, j], V[:, j].conj()) for i in range(5) for j in range(5) if a[i] == a[j])
M = V.conj().T @ X @ V
ok("A 와 commute 하는 X 에는 다른 a' 을 잇는 성분이 없다", near(com(A, X)) and all(near(M[i, j]) for i in range(5) for j in range(5) if a[i] != a[j]))
W5 = V.copy()
for s in (slice(0, 2), slice(3, 5)):
    W5[:, s] = V[:, s] @ np.linalg.eigh(blk[s, s])[1]
ok("block 안에서 섞으면 simultaneous eigenket",
   all(near(W5.conj().T @ Q @ W5 - np.diag(np.diag(W5.conj().T @ Q @ W5))) for Q in (A, B)))
ok("⟨+|[S_z, S_x]|−⟩ = ħ²/2 = ħ⟨+|S_x|−⟩", zero(up.T * com(Sz, Sx) * dn - sp.Matrix([hb ** 2 / 2])) and zero(up.T * Sx * dn * hb - sp.Matrix([hb ** 2 / 2])))

# A → B → A 와 순서
psi = ket(5)
Pa = sum(np.outer(W5[:, i], W5[:, i].conj()) for i in (0, 1))      # a' = 1
bj = W5[:, 1]
p1 = np.linalg.norm(Pa @ psi) ** 2
after = Pa @ psi / np.sqrt(p1)
ok("A 다음 B 의 확률 = |⟨a′,b|α⟩|² = B 다음 A 의 확률", near(p1 * abs(bj.conj() @ after) ** 2, abs(bj.conj() @ psi) ** 2))
ok("S_z, S_x 순서에 따라 1/2 과 1/4", prob(up, up) * prob(kx(1), up) == half and prob(kx(1), up) * prob(up, kx(1)) == half ** 2)

# ---------------------------------------------------------------- 중간 측정
def Pab(c, basis, a_):
    amp = [br(c, b) * br(b, a_) for b in basis]
    return sp.simplify(sum(sp.Abs(q) ** 2 for q in amp)), prob(c, a_), [sp.simplify(q) for q in amp]


X2, r = [kx(1), kx(-1)], 2 * sp.sqrt(2)
for name, c, want, amps in (("S_z+", up, (half, 1), (half, half)), ("S_z−", dn, (half, 0), (half, -half)),
                            ("S_y+", ky(1), (half, half), ((1 - I) / r, (1 + I) / r))):
    pa, pb, amp = Pab(c, X2, up)
    ok("표: S_z+ → S_x → %s 의 amplitude, P_a = %s, P_b = %s" % (name, pa, pb), (pa, pb) == want and zero([amp[0] - amps[0], amp[1] - amps[1]]))
ok("반례: S_z± → S_x → S_y± 네 경우 모두 1/2", all(Pab(ky(s), X2, kz(t))[:2] == (half, half) for s in (1, -1) for t in (1, -1)))
ok("반례에서 어느 쪽도 commute 하지 않는다", not zero(com(Sz, Sx)) and not zero(com(Sx, Sy)))
ok("간섭항: 곱은 −i/4", zero([(1 - I) / r * sp.conjugate((1 + I) / r) + I / 4]))
U = [np.linalg.eigh(herm(4))[1] for _ in range(3)]
pa = lambda c, Bk, a_: sum(abs(c.conj() @ b) ** 2 * abs(b.conj() @ a_) ** 2 for b in Bk.T)
pb = lambda c, a_: abs(c.conj() @ a_) ** 2
d = lambda c, Bk, a_: sum((c.conj() @ b) * (b.conj() @ a_) * (a_.conj() @ e) * (e.conj() @ c) for b, e in itertools.permutations(Bk.T, 2))
ok("P_b − P_a = 간섭항 (난수)", near(pb(U[2][:, 0], U[0][:, 1]) - pa(U[2][:, 0], U[1], U[0][:, 1]), d(U[2][:, 0], U[1], U[0][:, 1])))
ok("(1.142) [A, B] = 0 이거나 [B, C] = 0 이면 같다",
   near(pa(U[2][:, 0], U[1], U[1][:, 2]), pb(U[2][:, 0], U[1][:, 2])) and near(pa(U[1][:, 2], U[1], U[0][:, 0]), pb(U[1][:, 2], U[0][:, 0])))
ok("A 가 identity 이면 commute 해도 다를 수 있다", not near(pa(U[2][:, 0], U[1], psi[:4]), pb(U[2][:, 0], psi[:4])))

# ---------------------------------------------------------------- dispersion
ev = lambda Q, v: sp.simplify((v.H * Q * v)[0])
disp = lambda Q, v: sp.simplify(ev(Q * Q, v) - ev(Q, v) ** 2)
ok("(1.145) S_z+ 에서 S_x 의 dispersion 은 ħ²/4, S_z 는 0", disp(Sx, up) == hb ** 2 / 4 and disp(Sz, up) == 0)
th, ph = sp.symbols("theta phi", real=True)
n = (sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th))
v = sp.Matrix([sp.cos(th / 2), sp.exp(I * ph) * sp.sin(th / 2)])
same = lambda e: all(abs(complex(e.subs({th: p, ph: q, hb: 1.3}))) < 1e-12 for p, q in ((.3, 1.1), (1.2, -2.), (2.2, .7), (2.9, 3.)))
D = [(v.H * Q * Q * v)[0] - (v.H * Q * v)[0] ** 2 for Q in (Sx, Sy, Sz)]
ok("⟨(ΔS_i)²⟩ = (ħ²/4)(1 − n_i²), 합은 ħ²/2", all(same(D[i] - hb ** 2 / 4 * (1 - n[i] ** 2)) for i in range(3)) and same(sum(D) - hb ** 2 / 2))

# ---------------------------------------------------------------- 부등식
A, B, v5 = herm(5), herm(5), ket(5)
e = lambda Q: v5.conj() @ Q @ v5
dA, dB = A - e(A).real * np.eye(5), B - e(B).real * np.eye(5)
al, be = dA @ v5, dB @ v5
ip = lambda p, q: p.conj() @ q
lam = -ip(be, al) / ip(be, be)
ok("(1.150) λ 를 넣은 길이", near(ip(al + lam * be, al + lam * be), ip(al, al) - abs(ip(al, be)) ** 2 / ip(be, be)))
ok("이 λ 에서 길이가 가장 짧다", all(np.linalg.norm(al + (lam + z) * be) > np.linalg.norm(al + lam * be) for z in (.1, -.1, .1j, -.1j)))
ok("(1.151)→(1.152) 세 inner product", near(ip(al, al), e(dA @ dA)) and near(ip(al, be), e(dA @ dB)))
ok("(1.154), (1.155) 순허수와 실수", near(e(com(A, B)).real) and near(e(anti(dA, dB)).imag) and near(com(dA, dB), com(A, B)))
ok("(1.156)", near(abs(e(dA @ dB)) ** 2, abs(e(com(A, B))) ** 2 / 4 + abs(e(anti(dA, dB))) ** 2 / 4))
ok("(1.146) 난수 200 번", all((lambda P, Q, w: (w.conj() @ P @ P @ w - (w.conj() @ P @ w) ** 2).real * (w.conj() @ Q @ Q @ w - (w.conj() @ Q @ w) ** 2).real
                               - abs(w.conj() @ com(P, Q) @ w) ** 2 / 4 > -1e-9)(herm(3), herm(3), ket(3)) for _ in range(200)))

# 등호: harmonic oscillator 의 ground state (Gaussian) 는 Δx|⟩ = c Δp|⟩ 이고 c 는 순허수
N = 30
lo = np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex)
x, p, g = (lo + lo.T) / np.sqrt(2), (lo - lo.T) / (1j * np.sqrt(2)), np.eye(N)[0].astype(complex)
c = (x @ g)[1] / (p @ g)[1]
ok("Gaussian 에서 c 가 순허수이고 곱이 ħ²/4", near(x @ g, c * (p @ g)) and near(c.real) and near((g @ x @ x @ g) * (g @ p @ p @ g), .25))

# ---------------------------------------------------------------- spin 에 적용
ok("|±⟩ 에서 등호 ħ⁴/16", all(disp(Sx, k) * disp(Sy, k) == hb ** 4 / 16 == hb ** 2 / 4 * ev(Sz, k) ** 2 for k in (up, dn)))
Z = (v.H * Sz * v)[0]
gap = D[0] * D[1] - hb ** 2 / 4 * Z ** 2
ok("차이 = (ħ⁴/16) n_x² n_y²", same(gap - hb ** 4 / 16 * n[0] ** 2 * n[1] ** 2))
half_anti = (v.H * anti(Sx, Sy) * v)[0] / 2 - (v.H * Sx * v)[0] * (v.H * Sy * v)[0]
ok("차이 = 버린 anticommutator 항", same(gap - half_anti ** 2))
ok("S_x+ 에서 오른쪽은 0, S_y 의 dispersion 은 ħ²/4", ev(Sz, kx(1)) == 0 and disp(Sx, kx(1)) == 0 and disp(Sy, kx(1)) == hb ** 2 / 4)

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
