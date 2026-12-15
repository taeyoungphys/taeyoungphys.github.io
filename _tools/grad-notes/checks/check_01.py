# -*- coding: utf-8 -*-
"""01편 본문의 식과 수치 검산.

    python check_01.py

operator 식은 두 가지로 확인한다.
  (1) 임의의 시험 함수 f(x) 에 미분 operator 를 작용하는 기호 계산 (ħ, m, ω 를 그대로 둔다)
  (2) 큰 matrix 를 잘라 쓰는 수치 계산 (ħ, m, ω 에 1 이 아닌 값을 넣는다)
"""
import math
import sys

import numpy as np
import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def n01():
    hb, m, w, t = sp.symbols("hbar m omega t", positive=True)
    x, q0, p0 = sp.symbols("x q0 p0", real=True)
    f, V = sp.Function("f")(x), sp.Function("V")(x)
    X = lambda g: x * g
    P = lambda g: -sp.I * hb * sp.diff(g, x)
    s = sp.sqrt(m * w / (2 * hb))
    A = lambda g: s * (X(g) + sp.I * P(g) / (m * w))
    Ad = lambda g: s * (X(g) - sp.I * P(g) / (m * w))
    H = lambda g: P(P(g)) / (2 * m) + m * w**2 * x**2 * g / 2
    N = lambda g: Ad(A(g))
    com = lambda B, C: (lambda g: B(C(g)) - C(B(g)))

    # ---- 1. local minimum 과 고전 해
    xt = q0 * sp.cos(w * t) + p0 / (m * w) * sp.sin(w * t)
    pt = -m * w * q0 * sp.sin(w * t) + p0 * sp.cos(w * t)
    ok("고전 해: dx/dt = p/m, dp/dt = -mω²x", zero(sp.diff(xt, t) - pt / m) and zero(sp.diff(pt, t) + m * w**2 * xt))
    ok("고전 해: 처음 조건", xt.subs(t, 0) == q0 and pt.subs(t, 0) == p0)
    ok("고전 에너지는 시간에 따라 변하지 않는다",
       zero(pt**2 / (2 * m) + m * w**2 * xt**2 / 2 - p0**2 / (2 * m) - m * w**2 * q0**2 / 2))
    ok("손글씨의 p(t) (첫 항 cos) 는 p(0) 과 맞지 않는다",
       not zero((-m * w * q0 * sp.cos(w * t) + p0 * sp.cos(w * t)).subs(t, 0) - p0))

    # ---- 2. a, a†, N
    ok("(2.124) [a, a†] = 1", zero(com(A, Ad)(f) - f))
    ok("(2.126) 첫 줄", zero(N(f) - (m * w / (2 * hb) * (x**2 * f + P(P(f)) / (m * w)**2) + sp.I / (2 * hb) * com(X, P)(f))))
    ok("(2.126) a†a = H/ħω - 1/2", zero(N(f) - H(f) / (hb * w) + f / 2))
    ok("aa† = H/ħω + 1/2", zero(A(Ad(f)) - H(f) / (hb * w) - f / 2))

    # ---- 3. 계단
    ok("(2.131) [N, a] = -a", zero(com(N, A)(f) + A(f)))
    ok("(2.132) [N, a†] = a†", zero(com(N, Ad)(f) - Ad(f)))

    # ---- 5. wave function
    x0 = sp.sqrt(hb / (m * w))
    inf = lambda g: sp.simplify(sp.integrate(sp.expand(g), (x, -sp.oo, sp.oo)))
    ok("⟨x'|a = (x' + x0² d/dx')/√2 x0", zero(A(f) - (x * f + x0**2 * sp.diff(f, x)) / (sp.sqrt(2) * x0)))
    ok("⟨x'|a† = (x' - x0² d/dx')/√2 x0", zero(Ad(f) - (x * f - x0**2 * sp.diff(f, x)) / (sp.sqrt(2) * x0)))
    u0 = sp.pi**sp.Rational(-1, 4) / sp.sqrt(x0) * sp.exp(-(x / x0)**2 / 2)
    ok("(2.149) a u0 = 0", zero(A(u0)))
    ok("(2.151) ∫u0² = 1", zero(inf(u0**2) - 1))
    ok("a† 의 바닥 식의 해는 e^{+x²/2x0²}", zero(Ad(sp.exp((x / x0)**2 / 2))))
    u = [u0]
    for n in range(1, 5):
        u.append(sp.simplify(Ad(u[-1]) / sp.sqrt(n)))
    ok("u1 = √2 (x'/x0) u0", zero(u[1] - sp.sqrt(2) * x / x0 * u0))
    ok("u2 = (1/√2)(2x'²/x0² - 1) u0", zero(u[2] - (2 * x**2 / x0**2 - 1) * u0 / sp.sqrt(2)))
    g = sp.exp(-(x / x0)**2 / 2)
    for n in range(5):
        ok("(2.153) n = %d" % n, zero(u[n] - g / (sp.pi**sp.Rational(1, 4) * sp.sqrt(2**n * sp.factorial(n)) * x0**(n + sp.Rational(1, 2)))))
        g = x * g - x0**2 * sp.diff(g, x)
    for n in range(5):
        ok("H u%d = (%d+1/2)ħω u%d, 짝홀" % (n, n, n),
           zero(H(u[n]) - (n + sp.Rational(1, 2)) * hb * w * u[n]) and zero(u[n].subs(x, -x) - (-1)**n * u[n]))
    ok("orthonormal (n ≤ 3)", all(zero(inf(u[i] * u[j]) - int(i == j)) for i in range(4) for j in range(i, 4)))
    ok("고전 turning point ±√(2n+1) x0",
       all(zero(m * w**2 * (sp.sqrt(2 * n + 1) * x0)**2 / 2 - (n + sp.Rational(1, 2)) * hb * w) for n in range(4)))
    ok("ground state 가 turning point 밖에 있을 확률 0.157", abs(math.erfc(1) - 0.157) < 5e-4)

    # ---- 4, 6. matrix (ħ, m, ω 는 1 이 아닌 값)
    D, h_, m_, w_ = 60, 0.7, 1.9, 2.3
    a = np.diag(np.sqrt(np.arange(1, D)), 1).astype(complex)
    ad = a.conj().T
    xm = math.sqrt(h_ / (2 * m_ * w_)) * (a + ad)                           # (2.145)
    pm = 1j * math.sqrt(m_ * h_ * w_ / 2) * (-a + ad)
    k = D - 4                                                               # 잘린 끝은 빼고 견준다
    same = lambda B, C: np.allclose(B[:k, :k], C[:k, :k])
    I = np.eye(D)
    ok("(2.145) 를 (2.123) 에 다시 넣으면 a", np.allclose(math.sqrt(m_ * w_ / 2 / h_) * (xm + 1j * pm / m_ / w_), a))
    ok("(2.146) 으로 [x, p] = iħ", same(xm @ pm - pm @ xm, 1j * h_ * I))
    Hm = pm @ pm / 2 / m_ + m_ * w_**2 * xm @ xm / 2
    nn = np.arange(D) + 0.5
    ok("(2.143) H 의 대각 성분", same(Hm, np.diag(nn * h_ * w_)))
    ok("(2.154) x²", np.allclose(xm @ xm, h_ / 2 / m_ / w_ * (a @ a + ad @ ad + ad @ a + a @ ad)))
    ok("p² 의 전개", np.allclose(pm @ pm, m_ * h_ * w_ / 2 * (a @ ad + ad @ a - a @ a - ad @ ad)))
    X2, P2 = np.diag(xm @ xm).real[:k], np.diag(pm @ pm).real[:k]
    ok("⟨x²⟩ = (n+1/2)ħ/mω, ⟨p²⟩ = (n+1/2)mħω",
       np.allclose(X2, nn[:k] * h_ / m_ / w_) and np.allclose(P2, nn[:k] * m_ * h_ * w_))
    ok("운동 에너지 = 퍼텐셜 에너지 = E_n/2",
       np.allclose(P2 / 2 / m_, nn[:k] * h_ * w_ / 2) and np.allclose(m_ * w_**2 * X2 / 2, nn[:k] * h_ * w_ / 2))
    ok("(2.161) ΔxΔp = (n+1/2)ħ", np.allclose(np.sqrt(X2 * P2), nn[:k] * h_))
    ok("유한한 matrix 에서는 [a, a†] 의 마지막 대각 성분이 1-D", np.isclose((a @ ad - ad @ a)[-1, -1], 1 - D)
       and np.isclose(np.trace(a @ ad - ad @ a), 0))

    # ---- 6. virial theorem, 최소 uncertainty, zero-point energy
    HV = lambda g: P(P(g)) / (2 * m) + V * g
    XP = lambda g: X(P(g))
    ok("[xp, H] = iħ(p²/m - x dV/dx)", zero(com(XP, HV)(f) - sp.I * hb * (P(P(f)) / m - x * sp.diff(V, x) * f)))
    ok("x u0 = -(i/mω) p u0", zero(X(u0) + sp.I / (m * w) * P(u0)))
    S = sp.symbols("S", positive=True)
    e = hb**2 / (8 * m * S) + m * w**2 * S / 2
    smin = hb / (2 * m * w)
    ok("에너지의 하한: ⟨x²⟩ = ħ/2mω 에서 ħω/2", zero(sp.diff(e, S).subs(S, smin)) and zero(e.subs(S, smin) - hb * w / 2))
    ok("하한의 제곱 꼴", zero(e - hb * w / 2 - m * w**2 / (2 * S) * (S - smin)**2))

    # ---- 본문의 수치
    H_, M_, W_, A_ = 1.054571817e-34, 1e-3, 2 * math.pi, 1e-2
    l0, n_ = math.sqrt(H_ / M_ / W_), 0.5 * M_ * W_**2 * A_**2 / (H_ * W_)
    print("       1 g, 1 Hz: x0 = %.3g m,  진폭 1 cm 의 n = %.3g" % (l0, n_))
    ok("x0 ≈ 1.3e-16 m, n ≈ 3e27", abs(l0 / 1.3e-16 - 1) < 0.02 and abs(n_ / 3e27 - 1) < 0.02)


if __name__ == "__main__":
    print("01편")
    n01()
    if FAILED:
        sys.exit("틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
    print("모두 맞다")
