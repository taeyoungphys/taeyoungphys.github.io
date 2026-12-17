# -*- coding: utf-8 -*-
"""대학원 노트의 문제 답과 본문의 주요 식을 계산으로 검산한다.

    python check_answers.py          모두
    python check_answers.py 04 09    편을 골라서 (새 편은 ch1-4, ch1-ex 처럼 쓴다)

문제의 답은 이 파일의 함수로, 본문에 새로 넣은 식은 checks/check_NN.py 로 검산한다 (따로 실행해도 된다).
하나라도 틀리면 끝에 알리고 1 을 돌려준다. numpy, sympy, scipy 가 필요하다. ħ, m, ω 는 따로 적지 않으면 1 이다.
"""
import os
import subprocess
import sys

import numpy as np
import sympy as sp
from numpy.linalg import eigh, matrix_power, norm

FAILED = []
HB, M, E, K, L = sp.symbols("hbar m E k L", positive=True)
XYZ = sp.symbols("x y z", real=True)


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


def expm(A):
    """반에르미트 A = -iH 의 지수."""
    H = 1j * A
    w, v = eigh((H + H.conj().T) / 2)
    return v @ np.diag(np.exp(-1j * w)) @ v.conj().T


def lap(F):
    return sum(sp.diff(F, q, 2) for q in XYZ)


def spin(j):
    """J_x, J_y, J_z, J_+ (ħ = 1, m = j, j−1, …, −j 순서)."""
    ms = np.arange(j, -j - 1, -1)
    Jp = np.diag([np.sqrt((j - q) * (j + q + 1)) for q in ms[1:]], 1).astype(complex)
    return (Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / 2j, np.diag(ms).astype(complex), Jp


S1 = np.array([[0, 1], [1, 0]], complex)
S2 = np.array([[0, -1j], [1j, 0]])
S3 = np.diag([1, -1]).astype(complex)


# ------------------------------------------------------------------ 02편
def n02():
    N, A = 90, 1.3
    a = np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex)
    ad = a.conj().T
    x, p = (a + ad) / np.sqrt(2), -1j * (a - ad) / np.sqrt(2)
    H = np.diag(np.arange(N) + .5).astype(complex)
    g = np.zeros(N, complex)
    g[0] = 1
    s = expm(-1j * p * A) @ g
    U = lambda t: np.diag(np.exp(-1j * np.diag(H) * t))
    ok("2.14 <x>(t) = a cos ωt",
       all(abs((s.conj() @ U(t).conj().T @ x @ U(t) @ s).real - A * np.cos(t)) < 1e-9 for t in (0, .4, 1.1, 2.5, 4)))
    b, x0 = sp.symbols("a x0", positive=True)
    u = lambda y: sp.pi ** sp.Rational(-1, 4) * x0 ** sp.Rational(-1, 2) * sp.exp(-y ** 2 / (2 * x0 ** 2))
    ov = sp.integrate(sp.expand(u(XYZ[0]) * u(XYZ[0] - b)), (XYZ[0], -sp.oo, sp.oo))
    ok("2.15 P0 = exp(−a²/2x0²)", sp.simplify(ov ** 2 - sp.exp(-b ** 2 / (2 * x0 ** 2))) == 0)
    ok("2.15 P0 는 시간에 따라 변하지 않는다",
       all(abs(abs((U(t) @ s)[0]) ** 2 - np.exp(-A ** 2 / 2)) < 1e-9 for t in (0, 1, 3)))


# ------------------------------------------------------------------ 03편
def n03():
    t = sp.symbols("t", positive=True)
    u, v, V = [sp.Function(n, real=True)(*XYZ, t) for n in "uvV"]
    ps, pc = u + sp.I * v, u - sp.I * v          # sympy 가 미분의 켤레를 처리하지 못해 손으로 적는다
    d = (-HB ** 2 / (2 * M) * lap(ps) + V * ps) / (sp.I * HB)
    dc = (-HB ** 2 / (2 * M) * lap(pc) + V * pc) / (-sp.I * HB)
    j = [HB / M * (u * sp.diff(v, q) - v * sp.diff(u, q)) for q in XYZ]
    ok("2.24c, 식 2.190  ∂ρ/∂t + ∇·j = 0", zero(pc * d + ps * dc + sum(sp.diff(j[k], XYZ[k]) for k in range(3))))
    ok("2.28 c_n ∝ sin(nπ/2)", [int(sp.sin(n * sp.pi / 2)) for n in range(1, 8)] == [1, 0, -1, 0, 1, 0, -1])
    X, nu = sp.symbols("X nu0", positive=True)
    k = M * nu / HB ** 2
    f = sp.sqrt(k) * sp.exp(-k * X)
    ok("2.29 규격화", sp.simplify(2 * sp.integrate(f ** 2, (X, 0, sp.oo)) - 1) == 0)
    ok("2.29 꺾임 조건", sp.simplify(2 * sp.diff(f, X).subs(X, 0) + 2 * M * nu / HB ** 2 * f.subs(X, 0)) == 0)
    ok("2.29 E = −mν0²/2ħ²", sp.simplify(-HB ** 2 * k ** 2 / (2 * M) + M * nu ** 2 / (2 * HB ** 2)) == 0)
    from sympy.physics.hydrogen import R_nl
    r, th, ph = sp.symbols("r theta phi", positive=True)
    good = True
    for n, l, m in [(1, 0, 0), (2, 1, 1), (2, 1, -1), (3, 2, 1), (3, 2, -2)]:
        Y = sp.Ynm(l, m, th, ph).expand(func=True)
        w, wc = R_nl(n, l, r, 1) * Y, R_nl(n, l, r, 1) * sp.conjugate(Y)
        im = lambda D: sp.simplify((wc * D(w) - w * D(wc)) / (2 * sp.I))
        good &= im(lambda F: sp.diff(F, r)) == 0 and im(lambda F: sp.diff(F, th) / r) == 0
        good &= sp.simplify(im(lambda F: sp.diff(F, ph) / (r * sp.sin(th))) - m * w * wc / (r * sp.sin(th))) == 0
    ok("2.39 j 는 φ 방향이고 크기는 m|ψ|²/(m_e r sinθ)", bool(good))


# ------------------------------------------------------------------ 04편
def lattice(R, dim):
    n = np.arange(-R, R + 1)
    return sum(g ** 2 for g in np.meshgrid(*[n] * dim)).ravel()


def n04():
    x, y, z = XYZ
    kx, ky, kz = sp.symbols("k_x k_y k_z", real=True)
    w = sp.exp(sp.I * (kx * x + ky * y + kz * z))
    ok("식 2.205, 2.209 plane wave 가 해이다", zero(lap(w) + (kx ** 2 + ky ** 2 + kz ** 2) * w))
    gr = lambda n: np.mean(np.exp(2j * np.pi * n * np.arange(64) / 64))
    ok("서로 다른 k 는 직교한다", abs(gr(0) - 1) < 1e-12 and all(abs(gr(n)) < 1e-12 for n in (-5, -1, 1, 2, 7)))

    kE = sp.sqrt(2 * M * E) / HB
    dkdE = sp.diff(kE, E)
    ref = M ** sp.Rational(3, 2) * sp.sqrt(E) * L ** 3 / (sp.sqrt(2) * sp.pi ** 2 * HB ** 3)
    ok("식 2.214 격자점 세기: dN/dE = mL³k/2π²ħ²", sp.simplify(M * L ** 3 * kE / (2 * sp.pi ** 2 * HB ** 2) - ref) == 0
       and sp.simplify(4 * sp.pi * (L * kE / (2 * sp.pi)) ** 2 * L / (2 * sp.pi) * dkdE - ref) == 0)
    ok("식 2.214 손글씨의 방법", sp.simplify(4 * sp.pi * kE ** 2 / (2 * sp.pi) ** 3 * dkdE * L ** 3 - ref) == 0
       and sp.simplify(1 / (2 * sp.pi ** 2) * (2 * M * E / HB ** 2) * sp.sqrt(M / (2 * HB ** 2 * E)) * L ** 3 - ref) == 0)
    ok("dE = √(2ħ²E/m) dk", sp.simplify(1 / dkdE - sp.sqrt(2 * HB ** 2 * E / M)) == 0)
    E1 = HB ** 2 / (2 * M) * (2 * sp.pi / L) ** 2
    ok("E1 단위로 쓰면 2π√(E/E1)", sp.simplify(ref * E1 - 2 * sp.pi * sp.sqrt(E / E1)) == 0)

    n3, n2 = lattice(32, 3), lattice(32, 2)
    ok("degeneracy 표 (n² = 0 … 9)", list(np.bincount(n3)[:10]) == [1, 6, 12, 8, 6, 24, 24, 0, 12, 30])
    c = lambda a, R: int((a <= R * R).sum())
    ok("3차원 격자점 n ≤ 10: 4169 (부피 4189), n ≤ 30: 113081 (113097)",
       (c(n3, 10), c(n3, 30)) == (4169, 113081)
       and (round(4 / 3 * np.pi * 1e3), round(4 / 3 * np.pi * 27e3)) == (4189, 113097))
    ok("2차원 격자점 n ≤ 10: 317 (넓이 314.2), n ≤ 30: 2821 (2827.4)",
       (c(n2, 10), c(n2, 30)) == (317, 2821) and (round(np.pi * 100, 1), round(np.pi * 900, 1)) == (314.2, 2827.4))

    h, me, eV, box = 1.054571817e-34, 9.1093837015e-31, 1.602176634e-19, 1e-2
    ok("1 cm 상자 속 전자 E1 ≈ 1.5e-14 eV", abs(h ** 2 / (2 * me) * (2 * np.pi / box) ** 2 / eV / 1.5e-14 - 1) < .01)
    dos = me ** 1.5 * np.sqrt(eV) * box ** 3 / (np.sqrt(2) * np.pi ** 2 * h ** 3) * eV
    ok("1 cm 상자 속 전자 dN/dE(1 eV) ≈ 3.4e21 /eV", abs(dos / 3.4e21 - 1) < .01)

    walls = 4 * sp.pi * K ** 2 / 8 / (sp.pi / L) ** 3
    ok("벽이 있는 상자에서도 state 수가 같다", sp.simplify(walls - 4 * sp.pi * K ** 2 / (2 * sp.pi / L) ** 3) == 0)
    om, cc = sp.symbols("omega c", positive=True)
    ok("식 5.349 photon", sp.simplify(4 * sp.pi * (om * L / (2 * sp.pi * cc)) ** 2 * L / (2 * sp.pi * HB * cc)
                                     - om ** 2 * L ** 3 / (2 * sp.pi ** 2 * HB * cc ** 3)) == 0)
    f, fc = w / L ** sp.Rational(3, 2), sp.exp(-sp.I * (kx * x + ky * y + kz * z)) / L ** sp.Rational(3, 2)
    jx = HB / M * (fc * sp.diff(f, x) - f * sp.diff(fc, x)) / (2 * sp.I)
    ok("식 2.216 j = vρ", zero(jx - HB * kx / M / L ** 3))

    two = sp.diff(sp.pi * (L * kE / (2 * sp.pi)) ** 2, E)
    one = sp.diff(2 * L * kE / (2 * sp.pi), E)
    ok("2.35 dN/dE = mL²/2πħ²", sp.simplify(two - M * L ** 2 / (2 * sp.pi * HB ** 2)) == 0)
    ok("2.35 1차원 dN/dE = (L/πħ)√(m/2E)", sp.simplify(one - L / (sp.pi * HB) * sp.sqrt(M / (2 * E))) == 0)


# ------------------------------------------------------------------ 05편
def n05():
    q, c, B = sp.symbols("e c B", real=True)
    F = sp.Function("F")(*XYZ)
    for nm, Ax, Ay in [("대칭", -B * XYZ[1] / 2, B * XYZ[0] / 2), ("Landau", 0, B * XYZ[0])]:
        Px = lambda G: -sp.I * HB * sp.diff(G, XYZ[0]) - q * Ax / c * G
        Py = lambda G: -sp.I * HB * sp.diff(G, XYZ[1]) - q * Ay / c * G
        ok("2.49a [Π_x, Π_y] = iħeB/c (%s gauge)" % nm, zero(Px(Py(F)) - Py(Px(F)) - sp.I * HB * q * B / c * F))
    N, eB = 200, -1.7                                            # e < 0
    b = np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex)
    Q, P = (b + b.conj().T) / np.sqrt(2), -1j * (b - b.conj().T) / np.sqrt(2)
    X, Y = P * np.sqrt(abs(eB)), -np.sign(eB) * Q * np.sqrt(abs(eB))
    ev = eigh((X @ X + Y @ Y) / 2)[0][:5]
    ok("2.49b E = (|eB|ħ/mc)(n + 1/2)", np.allclose((X @ Y - Y @ X)[:50, :50], 1j * eB * np.eye(50))
       and np.allclose(ev, abs(eB) * (np.arange(5) + .5)))


# ------------------------------------------------------------------ 06편
def n06():
    e = 1e-3
    Rx = np.array([[1, 0, 0], [0, 1 - e * e / 2, -e], [0, e, 1 - e * e / 2]])
    Ry = np.array([[1 - e * e / 2, 0, e], [0, 1, 0], [-e, 0, 1 - e * e / 2]])
    ok("식 3.7 R_x R_y − R_y R_x = R_z(ε²) − 1",
       np.allclose(Rx @ Ry - Ry @ Rx, [[0, -e * e, 0], [e * e, 0, 0], [0, 0, 0]], atol=2e-9))


# ------------------------------------------------------------------ 07편
def n07():
    rng = np.random.default_rng(3)
    chi = rng.normal(size=2) + 1j * rng.normal(size=2)
    al, be = chi = chi / norm(chi)
    yp = np.array([1, 1j]) / np.sqrt(2)
    pr = abs(yp.conj() @ chi) ** 2
    ok("3.2 S_y 의 고유벡터와 확률", np.allclose(S2 @ yp, yp) and np.isclose(pr, .5 * abs(al - 1j * be) ** 2)
       and np.isclose(pr, .5 + (np.conj(al) * be).imag))
    n = rng.normal(size=3)
    n /= norm(n)
    sn, f = n[0] * S1 + n[1] * S2 + n[2] * S3, 2.2
    c, s = np.cos(f / 2), np.sin(f / 2)
    ok("식 3.62, 3.63", np.allclose(expm(-.5j * sn * f), c * np.eye(2) - 1j * s * sn) and np.allclose(
        expm(-.5j * sn * f), [[c - 1j * n[2] * s, (-1j * n[0] - n[1]) * s], [(-1j * n[0] + n[1]) * s, c + 1j * n[2] * s]]))
    a, b = .6, 1.1
    v = np.array([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)])
    ch = np.array([np.cos(b / 2) * np.exp(-.5j * a), np.sin(b / 2) * np.exp(.5j * a)])
    ok("식 3.70 σ·n̂ 의 eigenspinor", np.allclose((v[0] * S1 + v[1] * S2 + v[2] * S3) @ ch, ch))


# ------------------------------------------------------------------ 08편
def n08():
    rng = np.random.default_rng(3)
    good = True
    for a, b, g in rng.uniform(0, 2 * np.pi, (200, 3)):
        D = expm(-.5j * S3 * a) @ expm(-.5j * S2 * b) @ expm(-.5j * S3 * g)
        good &= abs(np.trace(D) / 2 - np.cos((a + g) / 2) * np.cos(b / 2)) < 1e-12
    ok("3.10 cos(θ/2) = cos((α+γ)/2) cos(β/2)", good)
    U = lambda a, b: np.array([[a, b], [-np.conj(b), np.conj(a)]])
    q = rng.normal(size=8)
    z = q[:4] + 1j * q[4:]
    z[:2] /= norm(z[:2])
    z[2:] /= norm(z[2:])
    ok("식 3.81 U(a1,b1) U(a2,b2)", np.allclose(
        U(z[0], z[1]) @ U(z[2], z[3]), U(z[0] * z[2] - z[1] * np.conj(z[3]), z[0] * z[3] + np.conj(z[2]) * z[1])))


# ------------------------------------------------------------------ 09편
def n09():
    Jx, Jy, Jz, _ = spin(1)
    I, r2 = np.eye(3), np.sqrt(2)
    ok("3.6 두 곱이 모두 0", norm(Jz @ (Jz + I) @ (Jz - I)) < 1e-12 and norm(Jx @ (Jx + I) @ (Jx - I)) < 1e-12)
    good = True
    for j in (.5, 1, 1.5, 2, 3.5):
        a, b, c, p = spin(j)
        m_ = p.conj().T
        good &= np.allclose(a @ a + b @ b + c @ c, c @ c + p @ m_ - c) and np.allclose(a @ b - b @ a, 1j * c)
        good &= all(np.isclose(m_[i + 1, i], np.sqrt((j + q) * (j - q + 1))) for i, q in enumerate(np.arange(j, -j, -1)))
    ok("3.19 (a) 항등식, (b) c₋ = ħ√((j+m)(j−m+1))", bool(good))
    vx = {1: np.array([1, r2, 1]) / 2, 0: np.array([1, 0, -1]) / r2, -1: np.array([1, -r2, 1]) / 2}
    vy = {1: np.array([1, 1j * r2, -1]) / 2, 0: np.array([1, 0, 1]) / r2, -1: np.array([1, -1j * r2, -1]) / 2}
    ok("3.20 J_x, J_y 의 고유벡터", all(np.allclose(J @ v[q], q * v[q]) and np.isclose(norm(v[q]), 1)
                                       for J, v in ((Jx, vx), (Jy, vy)) for q in v))
    b = .83
    c, s = np.cos(b), np.sin(b)
    d1 = np.array([[(1 + c) / 2, -s / r2, (1 - c) / 2], [s / r2, c, -s / r2], [(1 - c) / 2, s / r2, (1 + c) / 2]])
    ok("식 3.207 J_y³ = ħ²J_y, 식 3.209 d^(1)(β)",
       np.allclose(matrix_power(Jy, 3), Jy) and np.allclose(expm(-1j * Jy * b), d1))


# ------------------------------------------------------------------ 10편
def n10():
    x, y, z = XYZ
    F = sp.Function("F")(*XYZ)
    p = [lambda G, q=q: -sp.I * HB * sp.diff(G, q) for q in XYZ]
    Lc = [lambda G: y * p[2](G) - z * p[1](G), lambda G: z * p[0](G) - x * p[2](G), lambda G: x * p[1](G) - y * p[0](G)]
    p2, x2 = (lambda G: -HB ** 2 * lap(G)), (lambda G: (x ** 2 + y ** 2 + z ** 2) * G)
    ok("3.21 [L, p²] = [L, x²] = 0", all(zero(Li(op(F)) - op(Li(F))) for Li in Lc for op in (p2, x2)))
    r, th, ph = sp.symbols("r theta phi", positive=True)
    sph = {x: r * sp.sin(th) * sp.cos(ph), y: r * sp.sin(th) * sp.sin(ph), z: r * sp.cos(th)}
    D = sp.diff
    Lz = lambda G: -sp.I * HB * D(G, ph)
    Lx = lambda G: -sp.I * HB * (-sp.sin(ph) * D(G, th) - sp.cot(th) * sp.cos(ph) * D(G, ph))
    Ly = lambda G: -sp.I * HB * (sp.cos(ph) * D(G, th) - sp.cot(th) * sp.sin(ph) * D(G, ph))
    Lpm = lambda s, G: -sp.I * HB * sp.exp(s * sp.I * ph) * (s * sp.I * D(G, th) - sp.cot(th) * D(G, ph))
    L2 = lambda G: -HB ** 2 * (D(G, ph, 2) / sp.sin(th) ** 2 + D(sp.sin(th) * D(G, th), th) / sp.sin(th))
    num = {r: 1.3, th: .7, ph: 1.9, HB: 1.0}
    z0 = lambda e_: abs(complex(sp.N(e_.subs(num)))) < 1e-9
    g = [True] * 4
    for q in (x ** 2 * z + y ** 3, sp.exp(-x) * y * z ** 2, x * y * z + z ** 4):
        S = q.subs(sph)
        g[0] &= z0(Lc[2](q).subs(sph) - Lz(S))
        g[1] &= z0(Lc[0](q).subs(sph) - Lx(S)) and z0(Lc[1](q).subs(sph) - Ly(S))
        g[2] &= all(z0(Lpm(s, S) - (Lx(S) + s * sp.I * Ly(S))) for s in (1, -1))
        g[3] &= z0(sum(Li(Li(q)) for Li in Lc).subs(sph) - L2(S))
    for name, good in zip(("3.22, 식 3.218 L_z", "식 3.220, 3.221 L_x, L_y", "식 3.222 L_±", "식 3.224 L²"), g):
        ok(name, good)


def body(num):
    """checks/check_NN.py 를 실행한다. 편마다 기호의 뜻이 달라서 따로 둔다."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks", "check_%s.py" % num)
    if os.path.exists(path):
        sys.stdout.flush()
        if subprocess.run([sys.executable, path], env=dict(os.environ, PYTHONUTF8="1")).returncode:
            FAILED.append("checks/check_%s.py" % num)


NOTES = {"01": lambda: None, "02": n02, "03": n03, "04": n04, "05": n05, "06": n06, "07": n07, "08": n08, "09": n09, "10": n10,
         # 아래 편의 검산은 모두 checks/ 에 있다. 참고 문제 2 는 풀이가 없어 검산할 식도 없다
         **{k: lambda: None for k in ("ch1-1", "ch1-2", "ch1-3", "ch1-4", "ch1-5", "ch1-6", "ch1-7", "ch1-8", "ch1-ex",
                                      "ch2-1", "ch2-2", "ch2-ex", "ch3-ex", "ref-1")}}

if __name__ == "__main__":
    for num in [a.zfill(2) for a in sys.argv[1:]] or NOTES:
        if num not in NOTES:
            sys.exit("검산할 식이 없는 편: " + num)
        print(num + "편")
        NOTES[num]()
        body(num)
    print("\n모두 맞다" if not FAILED else "\n틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
    sys.exit(bool(FAILED))
