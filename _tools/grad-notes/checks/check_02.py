# -*- coding: utf-8 -*-
"""02편 본문과 문제 2.14, 2.15 의 식 검산. n02_body() 를 check_answers.py 의 n02() 에 합칠 수 있다.

    python check_02.py

(1) 시험 함수에 미분 operator 를 작용하는 기호 계산  (2) ħ, m, ω 에 1 이 아닌 값을 넣은 수치 matrix 계산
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


def expi(H, s):
    """exp(i s H), H 는 Hermitian."""
    w, v = np.linalg.eigh(H)
    return (v * np.exp(1j * s * w)) @ v.conj().T


def n02_body():
    hb, m, w, t = sp.symbols("hbar m omega t", positive=True)
    x = sp.symbols("x", real=True)
    f = sp.Function("f")(x)
    X = lambda g: x * g
    P = lambda g: -sp.I * hb * sp.diff(g, x)
    H = lambda g: P(P(g)) / (2 * m) + m * w**2 * x**2 * g / 2
    com = lambda B, C: (lambda g: B(C(g)) - C(B(g)))
    ok("[x, p²] = 2iħp", zero(com(X, lambda g: P(P(g)))(f) - 2 * sp.I * hb * P(f)))
    ok("[p, x²] = -2iħx", zero(com(P, lambda g: x**2 * g)(f) + 2 * sp.I * hb * x * f))
    ok("(2.162b) [x, H] = iħp/m", zero(com(X, H)(f) - sp.I * hb * P(f) / m))
    ok("(2.162a) [p, H] = -iħmω²x", zero(com(P, H)(f) + sp.I * hb * m * w**2 * x * f))
    c1 = com(H, X)
    ok("[H,[H,x]] = (ħω)² x", zero(com(H, c1)(f) - (hb * w)**2 * x * f))
    # 급수를 모으는 계산: k 번째 짝수 항과 홀수 항
    for k in range(4):
        e = (sp.I * t / hb)**(2 * k) / sp.factorial(2 * k) * (hb * w)**(2 * k)
        o = (sp.I * t / hb)**(2 * k + 1) / sp.factorial(2 * k + 1) * (hb * w)**(2 * k) * (-sp.I * hb / m)
        ok("(2.171) k = %d" % k, zero(e - (-1)**k * (w * t)**(2 * k) / sp.factorial(2 * k))
           and zero(o - (-1)**k * (w * t)**(2 * k + 1) / sp.factorial(2 * k + 1) / (m * w)))

    # ---- matrix
    D, h_, m_, w_ = 110, 0.7, 1.9, 2.3
    a = np.diag(np.sqrt(np.arange(1, D)), 1).astype(complex)
    ad = a.conj().T
    x0 = math.sqrt(h_ / m_ / w_)
    xm, pm = x0 / math.sqrt(2) * (a + ad), 1j * math.sqrt(m_ * h_ * w_ / 2) * (-a + ad)
    Hd = (np.arange(D) + .5) * h_ * w_
    U = lambda s: np.diag(np.exp(-1j * Hd * s / h_))
    ts = (0, .31, .9, 1.7, 2.6)
    heis = lambda A, s: U(s).conj().T @ A @ U(s)
    ok("(2.164) a(t) = a(0)e^{-iωt}", all(np.allclose(heis(a, s), a * np.exp(-1j * w_ * s)) for s in ts))
    ok("(2.166a, b)", all(
        np.allclose(heis(xm, s), xm * np.cos(w_ * s) + pm / m_ / w_ * np.sin(w_ * s)) and
        np.allclose(heis(pm, s), -m_ * w_ * xm * np.sin(w_ * s) + pm * np.cos(w_ * s)) for s in ts))
    k = D - 4
    cut = lambda M: M[:k, :k]
    ok("[x(t), x(0)] = -(iħ/mω) sin ωt", all(np.allclose(
        cut(heis(xm, s) @ xm - xm @ heis(xm, s)), -1j * h_ / m_ / w_ * np.sin(w_ * s) * np.eye(k)) for s in ts))
    ok("ω → 0 에서 (2.103) -iħt/m", sp.limit(-sp.I * hb / (m * w) * sp.sin(w * t), w, 0) == -sp.I * hb * t / m)

    # Baker-Hausdorff lemma: 아무 matrix 로
    rng = np.random.default_rng(1)
    G = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5)); G = (G + G.conj().T) / 4
    A = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
    lam, S, C, c = 0.8, A.copy(), A.copy(), 1.0
    for n in range(1, 60):
        C = G @ C - C @ G
        c = c * 1j * lam / n
        S = S + c * C
    ok("(2.168) Baker–Hausdorff lemma", np.allclose(expi(G, lam) @ A @ expi(G, -lam), S))

    # superposition
    ev = lambda A, s: (s.conj() @ A @ s).real
    c0, c1_ = 0.6 * np.exp(.4j), 0.8 * np.exp(-1.1j)
    s = np.zeros(D, complex); s[0], s[1] = c0, c1_
    dl = np.angle(np.conj(c0) * c1_)
    ok("(2.172) ⟨x(t)⟩, ⟨p(t)⟩", all(
        np.isclose(ev(heis(xm, q), s), math.sqrt(2) * x0 * abs(c0 * c1_) * np.cos(w_ * q - dl)) and
        np.isclose(ev(heis(pm, q), s), -m_ * w_ * math.sqrt(2) * x0 * abs(c0 * c1_) * np.sin(w_ * q - dl)) for q in ts))
    s = np.zeros(D, complex); s[0] = s[1] = 1 / math.sqrt(2)
    ok("c0 = c1: 진폭 x0/√2, (Δx)² = x0²(1 - cos²ωt/2)", all(
        np.isclose(ev(heis(xm, q), s), x0 / math.sqrt(2) * np.cos(w_ * q)) and
        np.isclose(ev(heis(xm @ xm, q), s) - ev(heis(xm, q), s)**2, x0**2 * (1 - np.cos(w_ * q)**2 / 2)) for q in ts))
    s = np.zeros(D, complex); s[0] = s[2] = 1 / math.sqrt(2)
    ok("|0⟩ 과 |2⟩ 만 섞으면 ⟨x(t)⟩ = 0", all(abs(ev(heis(xm, q), s)) < 1e-12 for q in ts))

    # coherent state
    def coh(z):
        return np.array([math.exp(-abs(z)**2 / 2) * z**n / math.sqrt(math.factorial(n)) for n in range(D)])
    z = 1.7 * np.exp(.6j)
    s = coh(z)
    pn = np.abs(s)**2
    nn = np.arange(D)
    ok("(2.173) a|λ⟩ = λ|λ⟩, norm 1", np.allclose(a @ s, z * s) and np.isclose(pn.sum(), 1))
    ok("(2.175) 평균과 분산이 |λ|²", np.isclose(pn @ nn, abs(z)**2) and np.isclose(pn @ nn**2 - (pn @ nn)**2, abs(z)**2))
    ok("e^{-iHt/ħ}|λ⟩ = e^{-iωt/2}|λe^{-iωt}⟩",
       all(np.allclose(U(q) @ s, np.exp(-1j * w_ * q / 2) * coh(z * np.exp(-1j * w_ * q))) for q in ts))
    ok("⟨x(t)⟩ = √2 x0|λ| cos(ωt - δ)",
       all(np.isclose(ev(heis(xm, q), s), math.sqrt(2) * x0 * abs(z) * np.cos(w_ * q - .6)) for q in ts))
    ok("퍼짐은 늘 ground state 와 같다", all(
        np.isclose(ev(heis(xm @ xm, q), s) - ev(heis(xm, q), s)**2, x0**2 / 2) and
        np.isclose(ev(heis(pm @ pm, q), s) - ev(heis(pm, q), s)**2, m_ * h_ * w_ / 2) for q in ts))
    ok("⟨H⟩ = (|λ|²+1/2)ħω = 고전 에너지 + ħω/2",
       np.isclose(pn @ Hd, (abs(z)**2 + .5) * h_ * w_) and
       np.isclose(m_ * w_**2 * (math.sqrt(2) * x0 * abs(z))**2 / 2, abs(z)**2 * h_ * w_))
    l_ = 1.3 * x0
    g = np.zeros(D, complex); g[0] = 1
    T = expi(pm, -l_ / h_)
    ok("e^{-ipl/ħ}|0⟩ = |λ = l/√2x0⟩ (phase 까지)", np.allclose(T @ g, coh(l_ / math.sqrt(2) / x0)))

    # ---- 문제
    s = T @ g
    ok("2.14 ⟨x⟩ = a cos ωt, ⟨p⟩ = -mωa sin ωt", all(
        np.isclose(ev(heis(xm, q), s), l_ * np.cos(w_ * q)) and
        np.isclose(ev(heis(pm, q), s), -m_ * w_ * l_ * np.sin(w_ * q)) for q in ts))
    ok("2.14 ⟨H⟩ = ħω/2 + mω²a²/2", np.isclose(np.abs(s)**2 @ Hd, h_ * w_ / 2 + m_ * w_**2 * l_**2 / 2))
    b, X0 = sp.symbols("b x_0", positive=True)
    u = lambda y: sp.pi**sp.Rational(-1, 4) / sp.sqrt(X0) * sp.exp(-(y / X0)**2 / 2)
    ov = sp.simplify(sp.integrate(sp.expand(u(x) * u(x - b)), (x, -sp.oo, sp.oo)))
    ok("2.15 overlap = exp(-a²/4x0²)", zero(ov - sp.exp(-b**2 / (4 * X0**2))))
    ok("2.15 지수의 완전제곱", zero(x**2 + (x - b)**2 - 2 * (x - b / 2)**2 - b**2 / 2))
    ok("2.15 확률은 시간에 따라 변하지 않는다",
       all(np.isclose(abs((U(q) @ s)[0])**2, math.exp(-(l_ / x0)**2 / 2)) for q in ts))
    ok("2.15 수치: a = x0 이면 0.607, 2x0 이면 0.135, 3x0 이면 0.011",
       abs(math.exp(-.5) - .607) < 5e-4 and abs(math.exp(-2) - .135) < 5e-4 and abs(math.exp(-4.5) - .011) < 5e-4)
    # 본문 수치: 1 g, 1 Hz, 진폭 1 cm
    H_ = 1.054571817e-34; nb = .5 * 1e-3 * (2 * math.pi)**2 * 1e-4 / (H_ * 2 * math.pi)
    print("       n̄ = %.3g, 상대적인 퍼짐 1/√n̄ = %.2g" % (nb, nb**-.5))
    ok("1/√n̄ ≈ 2e-14", abs(nb**-.5 / 2e-14 - 1) < .1)


if __name__ == "__main__":
    print("02편")
    n02_body()
    if FAILED:
        sys.exit("틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
    print("모두 맞다")
