# -*- coding: utf-8 -*-
"""09편 본문의 식 검산.   python check_09.py"""
import sys
import numpy as np
import sympy as sp
from numpy.linalg import matrix_power
from scipy.linalg import expm, block_diag

sys.stdout.reconfigure(encoding="utf-8")
FAILED = []
HB = 0.7


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


def spin(j):
    """(3.193)으로 만든 Jx, Jy, Jz, J+, J-"""
    ms = np.arange(j, -j - 1, -1)
    n = len(ms)
    Jp = np.zeros((n, n), complex)
    for c, m in enumerate(ms):
        if c:
            Jp[c - 1, c] = HB * np.sqrt((j - m) * (j + m + 1))
    Jm = Jp.conj().T
    return (Jp + Jm) / 2, (Jp - Jm) / 2j, np.diag(HB * ms).astype(complex), Jp, Jm, ms


com = lambda A, B: A @ B - B @ A
eq = np.allclose


def n09_body():
    js = (.5, 1, 1.5, 2, 3.5)
    g = dict.fromkeys("abcdefghijk", True)
    for j in js:
        x, y, z, p, q, ms = spin(j)
        J2 = x @ x + y @ y + z @ z
        N = len(ms)
        I = np.eye(N)
        g["a"] &= eq(com(x, y), 1j * HB * z) and eq(com(y, z), 1j * HB * x) and eq(com(z, x), 1j * HB * y)
        g["b"] &= all(eq(com(J2, k), 0) for k in (x, y, z, p, q)) and eq(J2, j * (j + 1) * HB**2 * I)
        g["c"] &= eq(com(p, q), 2 * HB * z) and eq(com(z, p), HB * p) and eq(com(z, q), -HB * q)
        g["d"] &= (eq(J2 - z @ z, (p @ q + q @ p) / 2) and eq(q @ p, J2 - z @ z - HB * z)
                   and eq(p @ q, J2 - z @ z + HB * z))
        for i, m in enumerate(ms):
            v = I[i]
            X2, Y2 = (v @ x @ x @ v).real, (v @ y @ y @ v).real
            g["e"] &= np.isclose(X2, Y2) and np.isclose(X2 + Y2, (j * (j + 1) - m * m) * HB**2) and X2 + Y2 >= j * HB**2 - 1e-12
            g["e"] &= abs(v @ x @ v) < 1e-12 and abs(v @ y @ v) < 1e-12
        g["f"] &= np.isclose((I[0] @ x @ x @ I[0]).real * (I[0] @ y @ y @ I[0]).real, j**2 * HB**4 / 4)
        g["g"] &= eq(expm(-2j * np.pi * z / HB), (-1) ** round(2 * j) * I)
        d = expm(-1j * y * .83 / HB)
        g["h"] &= eq(d.imag, 0) and eq(d @ d.T, I)
        n = np.array([.3, -.5, .8])
        n /= np.linalg.norm(n)
        Jn = n[0] * x + n[1] * y + n[2] * z
        R1 = expm(-.9j * Jn / HB)
        g["i"] &= eq(R1.conj().T @ R1, I) and eq(expm(.9j * Jn / HB), R1.conj().T)
        # irreducible: 세 J_k 와 모두 commute 하는 matrix 는 단위행렬의 상수배뿐이다 (Schur)
        K = np.vstack([np.kron(k, I) - np.kron(I, k.T) for k in (x, y, z)])
        g["j"] &= np.sum(np.linalg.svd(K, compute_uv=False) < 1e-9) == 1
        # c_m 이 0 이 아닌 가장 작은 m0 에서 J+ 를 j - m0 번
        c = np.zeros(N, complex)
        c[:N // 2 + 1] = np.arange(1, N // 2 + 2)
        w = matrix_power(p, N // 2) @ c
        g["k"] &= abs(w[0]) > 1e-6 and eq(w[1:], 0)
    ok("(3.20)  (3.193)으로 만든 matrix", g["a"])
    ok("(3.154), (3.159), (3.186a)", g["b"])
    ok("(3.158a, b)", g["c"])
    ok("(3.166), (3.171), (3.176)", g["d"])
    ok("⟨Jx²⟩ = ⟨Jy²⟩, 합 = [j(j+1) - m²]ħ² ≥ jħ²", g["e"])
    ok("|j,j⟩ 에서 uncertainty relation 의 최솟값", g["f"])
    ok("360° 회전 = (-1)^{2j}", g["g"])
    ok("d^(j)(β) 는 실수이고 직교", g["h"])
    ok("(3.199)", g["i"])
    ok("irreducible (Schur)", g["j"])
    ok("irreducible 증명의 단계: J+ 를 되풀이하면 |j,j⟩ 만 남는다", g["k"])
    a, b = spin(.5), spin(1)
    J = [block_diag(s, t) for s, t in zip(a[:3], b[:3])]
    U = expm(-1.1j * (J[0] + 2 * J[1] - J[2]) / HB)
    ok("(3.196) block-diagonal", eq(U[:2, 2:], 0) and eq(U[2:, :2], 0))
    # ---- j = 1
    x, y, z, p, q, _ = spin(1)
    X, Y = x / HB, y / HB
    ok("Y, Y², Y³ = Y", eq(Y, 1j / 2**.5 * np.array([[0, -1, 0], [1, 0, -1], [0, 1, 0]])) and
       eq(Y @ Y, .5 * np.array([[1, 0, -1], [0, 2, 0], [-1, 0, 1]])) and eq(Y @ Y @ Y, Y))
    ok("X², X³ = X", eq(X @ X, .5 * np.array([[1, 0, 1], [0, 2, 0], [1, 0, 1]])) and eq(X @ X @ X, X))

    def d1(t):
        c, s, r = np.cos(t), np.sin(t), 2**.5
        return np.array([[(1 + c) / 2, -s / r, (1 - c) / 2], [s / r, c, -s / r], [(1 - c) / 2, s / r, (1 + c) / 2]])
    ts = (0, .4, np.pi / 2, 2.2, np.pi, 5, 2 * np.pi)
    ok("(3.208), (3.209)", all(eq(expm(-1j * Y * t), d1(t)) and
       eq(d1(t), np.eye(3) - Y @ Y * (1 - np.cos(t)) - 1j * Y * np.sin(t)) for t in ts))
    ok("d(π), d(2π)", eq(d1(np.pi), [[0, 0, 1], [0, -1, 0], [1, 0, 0]]) and eq(d1(2 * np.pi), np.eye(3)))
    ok("⟨Jz⟩ = ħ cos β", all(np.isclose(d1(t)[:, 0]**2 @ [1, 0, -1], np.cos(t)) for t in ts))
    sy = spin(.5)[1] * 2 / HB
    ok("(3.204)", all(eq(expm(-.5j * sy * t), [[np.cos(t / 2), -np.sin(t / 2)], [np.sin(t / 2), np.cos(t / 2)]]) for t in ts))
    ok("j = 1 의 J+J-, J-J+", eq(p @ q, 2 * HB**2 * np.diag([1, 1, 0])) and eq(q @ p, 2 * HB**2 * np.diag([0, 1, 1])))
    ok("3.6 e^{-iSyβ/ħ} Sz e^{iSyβ/ħ} = Sz cos β + Sx sin β",
       all(eq(expm(-1j * Y * t) @ z @ expm(1j * Y * t), z * np.cos(t) + x * np.sin(t)) for t in ts))
    v = np.diag(np.exp(-.5j * np.pi * np.array([1, 0, -1]))) @ d1(np.pi / 2)[:, 0]
    ok("3.20 두 번 돌려 Jy 의 eigenstate", eq(1j * v, np.array([1, 1j * 2**.5, -1]) / 2) and eq(y @ v, HB * v))
    M, m_, h, j, m = sp.symbols("M m_ hbar j m")
    ok("(3.178) 인수분해", sp.expand(M * (M + h) - m_ * (m_ - h) - (M + m_) * (M - m_ + h)) == 0)
    ok("(3.190), 3.19(b) 인수분해", sp.expand(j * (j + 1) - m * (m + 1) - (j - m) * (j + m + 1)) == 0
       and sp.expand(j * (j + 1) - m * (m - 1) - (j + m) * (j - m + 1)) == 0)
    ok("수치 0.866, 1.414, 1.936, 2.449, 35°",
       eq([np.sqrt(k * (k + 1)) for k in (.5, 1, 1.5, 2)], [.866, 1.414, 1.936, 2.449], atol=6e-4)
       and abs(np.degrees(np.arccos(2 / 6**.5)) - 35.26) < .01)


if __name__ == "__main__":
    print("09편")
    n09_body()
    if FAILED:
        sys.exit("틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
    print("모두 맞다")
