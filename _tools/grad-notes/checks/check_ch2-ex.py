# -*- coding: utf-8 -*-
"""Chapter 2 연습문제의 답과 확인에 쓴 값을 검산하고, 영어 지문을 교재 PDF 의 글자와 맞추어 본다.

    python check_ch2-ex.py

하나라도 틀리면 1 을 돌려준다. 지문 대조에는 pdftotext (poppler) 와 교재 PDF 가 필요하다. 수식은 눈으로 대조한다.
ħ, m, ω 는 따로 적지 않으면 1 이다.
"""
import glob
import io
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.optimize import brentq

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


zero = lambda q: sp.simplify(sp.expand(q)) == 0
close = lambda p, q, tol=1e-9: np.allclose(p, q, atol=tol)

I = sp.I
S1, S2, S3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)

# ---------------------------------------------------------------- 2.1, 2.3
w, t = 1.3, 0.77
Sx, Sy, Sz = S1 / 2, S2 / 2, S3 / 2
heis = lambda S, s: expm(1j * w * Sz * s) @ S @ expm(-1j * w * Sz * s)
ok("2.1 S_x(t), S_y(t), S_z(t)", close(heis(Sx, t), Sx * np.cos(w * t) - Sy * np.sin(w * t))
   and close(heis(Sy, t), Sy * np.cos(w * t) + Sx * np.sin(w * t)) and close(heis(Sz, t), Sz))
ok("2.1 [S_x(t), S_y(t)] = iħS_z", close(heis(Sx, t) @ heis(Sy, t) - heis(Sy, t) @ heis(Sx, t), 1j * Sz))
plus = np.array([1, 1]) / np.sqrt(2)
ev = lambda A, v: (v.conj() @ A @ v)
ok("2.1 S_x+ 에서 (2.61), (2.62a)", close(ev(heis(Sx, t), plus), np.cos(w * t) / 2) and close(ev(heis(Sy, t), plus), np.sin(w * t) / 2))
good = True
for b in (0.0, 0.6, 1.1, np.pi / 2):
    for s in (0.0, 0.4, 2.2):
        v = expm(-1j * w * Sz * s) @ np.array([np.cos(b / 2), np.sin(b / 2)])
        good &= close(abs(plus @ v) ** 2, (1 + np.sin(b) * np.cos(w * s)) / 2) and close(ev(Sx, v), np.sin(b) * np.cos(w * s) / 2) and close(ev(Sz, v), np.cos(b) / 2)
ok("2.3 확률 ½(1 + sin β cos ωt), ⟨S_x⟩ = (ħ/2) sin β cos ωt, ⟨S_z⟩ 는 그대로", good)

# ---------------------------------------------------------------- 2.5, 2.7  (미분 operator 로. 1차원)
x, T, a, k, m, hb, om = sp.symbols("x t a k m hbar omega", positive=True)
f, V = sp.Function("f")(x), sp.Function("V")(x)
p = lambda g: -I * hb * sp.diff(g, x)
ok("2.5 [x + pt/m, x] = −iħt/m", zero((x * x * f + p(x * f) * T / m) - x * (x * f + p(f) * T / m) + I * hb * T / m * f))
Hm = lambda g: p(p(g)) / (2 * m) + V * g
ok("2.6 [[H, x], x] = −ħ²/m", zero(Hm(x * x * f) + x * x * Hm(f) - 2 * x * Hm(x * f) + hb ** 2 / m * f))
ok("2.7 [xp, H] = iħ(p²/m − x V′)", zero(x * p(Hm(f)) - Hm(x * p(f)) - I * hb * (p(p(f)) / m - x * sp.diff(V, x) * f)))
ok("2.7 px = xp − iħ (3차원에서는 −3iħ)", zero(p(x * f) - x * p(f) + I * hb * f))

# ---------------------------------------------------------------- 2.6 의 예
ok("2.6 harmonic oscillator 의 합", zero(hb / (2 * m * om) * ((a + 1) - a) * hb * om - hb ** 2 / (2 * m)))
well = lambda n, q: (2 * quad(lambda y: y * np.sin(n * np.pi * y) * np.sin(q * np.pi * y), 0, 1, limit=200)[0]) ** 2 * np.pi ** 2 * (q * q - n * n)
term = lambda n, q: 64 / np.pi ** 2 * n * n * q * q / (q * q - n * n) ** 3 if (n + q) % 2 else 0.0      # ħ²/2m 단위
ok("2.6 두 벽: 항의 식 (적분과 비교)", all(abs(well(n, q) - term(n, q)) < 1e-8 for n in (1, 2, 3) for q in range(1, 9) if q != n))
ok("2.6 두 벽: 0.961, 0.031, 0.005, 합은 1", [round(term(1, q), 3) for q in (2, 4, 6)] == [.961, .031, .005]
   and all(abs(sum(term(n, q) for q in range(1, 3000) if q != n) - 1) < 1e-7 for n in (1, 2, 3, 7)))

# ---------------------------------------------------------------- 격자에서의 Gaussian: 2.7 의 그림, 2.8, 2.14, 2.15
q = np.linspace(-14, 14, 4001)
dq = q[1] - q[0]
it = lambda g: (g * dq).sum()
def packet(A, s):
    """a 만큼 옮긴 ground state 의 시각 s (ω = 1). 중심 A cos s, 운동량 −A sin s."""
    c, P = A * np.cos(s), -A * np.sin(s)
    return np.pi ** -.25 * np.exp(-(q - c) ** 2 / 2 + 1j * P * q)
good = True
for s in (0.0, 0.5, 1.9):
    A = 2.0
    g = packet(A, s)
    d = np.gradient(g, dq, edge_order=2)
    xp = it(g.conj() * q * (-1j) * d)
    good &= abs(it(abs(d) ** 2) - (.5 + A * A * np.sin(s) ** 2)) < 1e-3 and abs(it(q * q * abs(g) ** 2) - (.5 + A * A * np.cos(s) ** 2)) < 1e-6
    good &= abs(xp - (.5j - .5 * A * A * np.sin(2 * s))) < 1e-3
ok("2.7 ⟨p²/m⟩, ⟨x V′⟩, ⟨xp⟩ (a = 2x0)", good)
ok("2.7 ⟨xp⟩ 의 미분 = 차이", zero(sp.diff(-m * om * a ** 2 * sp.sin(2 * om * T) / 2, T) - m * om ** 2 * a ** 2 * (sp.sin(om * T) ** 2 - sp.cos(om * T) ** 2)))

N, box = 4096, 400.0
g = (np.arange(N) - N // 2) * box / N
kk = 2 * np.pi * np.fft.fftfreq(N, box / N)
v0, s = 0.7, 2.3
f0 = np.exp(-g ** 2 / (4 * v0))
f1 = np.fft.ifft(np.exp(-1j * kk ** 2 * s / 2) * np.fft.fft(f0))
var = (g ** 2 * abs(f1) ** 2).sum() / (abs(f1) ** 2).sum()
ok("2.8 퍼진 분산 = v0 + t²/4v0 (Schrödinger equation 을 직접 풀어 비교)", abs(var - (v0 + s * s / (4 * v0))) < 1e-8)
tau = 2 * 9.1094e-31 * 1e-20 / 1.0546e-34
ok("2.8 전자, 1 Å: 두 배가 되는 시간 %.2e s" % tau, abs(tau - 1.7e-16) < .05e-16)
# 힌트의 성질: ⟨x²⟩⟨p²⟩ − ħ²/4 = ¼⟨{x,p}⟩² + (남는 ket 의 norm)² ≥ 0 을 아무 state 로 확인
rng = np.random.default_rng(1)
c = rng.normal(size=12) + 1j * rng.normal(size=12)
M = 40
A_ = np.diag(np.sqrt(np.arange(1, M)), 1)
X_, P_ = (A_ + A_.T) / np.sqrt(2), (A_ - A_.T) / (1j * np.sqrt(2))
ket = np.zeros(M, complex); ket[:12] = c / np.linalg.norm(c)
x2, p2, xp = ev(X_ @ X_, ket).real, ev(P_ @ P_, ket).real, ev(X_ @ P_, ket)
anti = ev(X_ @ P_ + P_ @ X_, ket).real
ok("2.8 |⟨xp⟩|² = ħ²/4 + ¼⟨{x,p}⟩², Schwarz", abs(abs(xp) ** 2 - .25 - anti ** 2 / 4) < 1e-10 and x2 * p2 >= abs(xp) ** 2)
e0 = np.zeros(M, complex); e0[0] = 1
lam = -1j / (2 * ev(P_ @ P_, e0).real)
ok("2.8 x|α⟩ = λp|α⟩, λ = −iħ/2⟨p²⟩", close(X_ @ e0, lam * (P_ @ e0)))

# ---------------------------------------------------------------- 2.9
A2 = 1 / sp.integrate((a ** 2 - x ** 2) ** 4, (x, -a, a))
F = (a ** 2 - x ** 2) ** 2
ok("2.9 A² = 315/256a⁹, A = (3/16)√(35/a⁹)", zero(A2 - sp.Rational(315, 256) / a ** 9) and sp.Rational(9 * 35, 256) == sp.Rational(315, 256))
x2 = sp.integrate(A2 * x ** 2 * F ** 2, (x, -a, a))
psi = F * sp.exp(I * k * x)
p1 = sp.integrate(sp.expand(A2 * F * (-I) * sp.simplify(sp.diff(psi, x) * sp.exp(-I * k * x))), (x, -a, a))
p2 = sp.integrate(sp.expand(-A2 * F * sp.simplify(sp.diff(psi, x, 2) * sp.exp(-I * k * x))), (x, -a, a))
ok("2.9 ⟨x²⟩ = a²/11, ⟨p⟩ = ħk, ⟨p²⟩ = ħ²k² + 3ħ²/a²", zero(x2 - a ** 2 / 11) and zero(p1 - k) and zero(p2 - k ** 2 - 3 / a ** 2))
ok("2.9 적분의 값 256/315, 256/3465, 16/105", zero(sp.integrate(F ** 2, (x, -a, a)) - sp.Rational(256, 315) * a ** 9)
   and zero(sp.integrate(x ** 2 * F ** 2, (x, -a, a)) - sp.Rational(256, 3465) * a ** 11) and zero(sp.integrate(x ** 2 * (a ** 2 - x ** 2) ** 2, (x, -a, a)) - sp.Rational(16, 105) * a ** 7))
ok("2.9 괄호 안의 두 합", 2 * (1 - sp.Rational(4, 3) + sp.Rational(6, 5) - sp.Rational(4, 7) + sp.Rational(1, 9)) == sp.Rational(256, 315)
   and 2 * (sp.Rational(1, 3) - sp.Rational(4, 5) + sp.Rational(6, 7) - sp.Rational(4, 9) + sp.Rational(1, 11)) == sp.Rational(256, 3465))
ok("2.9 곱 3/11 = 0.273 = (12/11)(1/4)", sp.Rational(3, 11) == sp.Rational(12, 11) / 4 and round(3 / 11, 3) == .273)

# ---------------------------------------------------------------- 2.10
d, s = 0.6, 1.4
v = expm(-1j * d * S1 * s) @ [1, 0]
ok("2.10 cos|a′⟩ − i sin|a″⟩, 확률 sin²(δt/ħ)", close(v, [np.cos(d * s), -1j * np.sin(d * s)]))
ok("2.10 E = ±δ, ⟨H⟩ = 0, t = πħ/2δ 에서 모두 옮겨간다", close(np.linalg.eigvalsh(d * S1), [-d, d]) and close(ev(d * S1, v), 0)
   and close(abs((expm(-1j * d * S1 * np.pi / (2 * d)) @ [1, 0])[1]), 1))

# ---------------------------------------------------------------- 2.14, 2.15
good = all(abs(it(q * abs(packet(1.3, s)) ** 2) - 1.3 * np.cos(s)) < 1e-9 for s in (0, .7, 2.5))
Dsp = expm(-1j * 1.3 * P_) @ e0
Hh = np.diag(np.arange(M) + .5)
good &= all(abs(ev(X_, expm(-1j * Hh * s) @ Dsp) - 1.3 * np.cos(s)) < 1e-8 for s in (0, .7, 2.5))
ok("2.14 ⟨x⟩ = a cos ωt, ⟨H⟩ = ½ħω + ½mω²a²", good and abs(ev(Hh, Dsp) - .5 - 1.3 ** 2 / 2) < 1e-8)
ok("2.15 확률 exp(−a²/2x0²) (t 에 관계없다)", all(abs(abs(it(packet(1.3, 0) * 0 + packet(0, 0).real * packet(1.3, s))) ** 2 - np.exp(-1.3 ** 2 / 2)) < 1e-9 for s in (0, .9, np.pi / 2)))
ok("2.15 a = x0, 2x0, 3x0: 0.607, 0.135, 0.011", [round(np.exp(-A * A / 2), 3) for A in (1, 2, 3)] == [.607, .135, .011])

# ---------------------------------------------------------------- 2.24 의 확인, 2.28, 2.29
y = sp.symbols("y", real=True)
u = lambda n: sp.sqrt(2) * sp.sin(n * sp.pi * y)                               # L = 1
h = sp.Rational(1, 2)
W = 3 * sp.pi ** 2 / 2
ok("2.24 왼쪽 절반의 적분 ½, ½, 4/3π", sp.integrate(u(1) ** 2, (y, 0, h)) == h and sp.integrate(u(2) ** 2, (y, 0, h)) == h and zero(sp.integrate(sp.expand(u(1) * u(2)), (y, 0, h)) - 4 / (3 * sp.pi)))
jmid = ((u(2) * sp.diff(u(1), y) - u(1) * sp.diff(u(2), y)) / 2).subs(y, h)
ok("2.24 j(L/2) = (2πħ/mL²) sin ωt, 확률이 줄어드는 빠르기와 같다", zero(jmid - 2 * sp.pi) and zero(4 * W / (3 * sp.pi) - 2 * sp.pi) and round(.5 + 4 / 3 / np.pi, 2) == .92)
cn = [quad(lambda z: np.sin(n * np.pi * z) * np.exp(-(z - .5) ** 2 / (2 * .02 ** 2)), .3, .7)[0] ** 2 for n in range(1, 8)]
ok("2.28 폭 0.02L 인 Gaussian: 1, 0, 0.969, 0, 0.910, 0, 0.827", [round(abs(c / cn[0]), 3) for c in cn] == [1, 0, .969, 0, .910, 0, .827])
ok("2.28 홀수 n 에서 n² − 1 은 8 의 배수", all((n * n - 1) % 8 == 0 for n in range(1, 99, 2)))
def delta_like(b):
    """폭 2b, 깊이 1/2b 인 우물의 짝함수 ground state (ħ = m = ν0 = 1)."""
    g = lambda e: np.sqrt(2 * (1 / (2 * b) - e)) * np.tan(np.sqrt(2 * (1 / (2 * b) - e)) * b) - np.sqrt(2 * e)
    return -brentq(g, 1e-9, 1 / (2 * b) * (1 - 1e-12))
got = [delta_like(b) for b in (.5, .1, .01, .001)]
ok("2.29 좁은 우물의 극한 " + ", ".join("%.4f" % e for e in got), close(got, [-.308, -.442, -.4934, -.4993], 6e-4))
K, nu = sp.symbols("kappa nu", positive=True)
ok("2.29 normalization, ⟨T⟩ + ⟨V⟩ = −mν0²/2ħ², 2⟨T⟩ = −⟨V⟩", sp.integrate(2 * K * sp.exp(-2 * K * a), (a, 0, sp.oo)) == 1 and zero((K ** 2 / 2 - nu * K).subs(K, nu) + nu ** 2 / 2) and zero((K ** 2 - nu * K).subs(K, nu)))

# ---------------------------------------------------------------- 2.35
cnt = lambda R: sum(1 for i in range(-R, R + 1) for j in range(-R, R + 1) if i * i + j * j <= R * R)
ok("2.35 격자점 317, 2821 (πn² = 314.2, 2827.4)", (cnt(10), cnt(30)) == (317, 2821) and round(np.pi * 100, 1) == 314.2 and round(np.pi * 900, 1) == 2827.4)
E, L = sp.symbols("E L", positive=True)
R = lambda Nk: sp.simplify(sp.diff(Nk, E))
kE = sp.sqrt(2 * m * E) / hb
ok("2.35 1, 2, 3차원의 dN/dE", zero(R(2 * kE * L / (2 * sp.pi)) - L / (sp.pi * hb) * sp.sqrt(m / (2 * E))) and zero(R(sp.pi * kE ** 2 * L ** 2 / (4 * sp.pi ** 2)) - m * L ** 2 / (2 * sp.pi * hb ** 2))
   and zero(R(sp.Rational(4, 3) * sp.pi * kE ** 3 * L ** 3 / (8 * sp.pi ** 3)) - m ** sp.Rational(3, 2) * sp.sqrt(E) * L ** 3 / (sp.sqrt(2) * sp.pi ** 2 * hb ** 3)))

# ---------------------------------------------------------------- 2.39
r, th, ph = sp.symbols("r theta phi", positive=True)
psi = r * sp.exp(-r / 2) * sp.sin(th) * sp.exp(I * ph) / (8 * sp.sqrt(sp.pi))   # a0 = 1
rho = sp.simplify(psi * sp.conjugate(psi))
jphi = sp.simplify(sp.im(sp.simplify(sp.conjugate(psi) * sp.diff(psi, ph))) / (r * sp.sin(th)))
ok("2.39 2p 의 j_φ = r e^{−r} sin θ/64π", zero(jphi - r * sp.exp(-r) * sp.sin(th) / (64 * sp.pi)))
ok("2.39 normalization 1, 각운동량 m_l ħ", sp.integrate(rho * r ** 2 * sp.sin(th), (r, 0, sp.oo), (th, 0, sp.pi), (ph, 0, 2 * sp.pi)) == 1
   and sp.integrate(r * sp.sin(th) * jphi * r ** 2 * sp.sin(th), (r, 0, sp.oo), (th, 0, sp.pi), (ph, 0, 2 * sp.pi)) == 1)

# ---------------------------------------------------------------- 2.49  (Gaussian 단위)
ex, cc, B = sp.symbols("e c B", real=True, nonzero=True)
xy = sp.symbols("X Y", real=True)
G = sp.Function("G")(*xy)
for Ax, Ay, nm in ((-B * xy[1] / 2, B * xy[0] / 2, "(2.360)"), (-B * xy[1], 0, "(2.361)")):
    PX = lambda g, A=Ax: -I * hb * sp.diff(g, xy[0]) - ex * A / cc * g
    PY = lambda g, A=Ay: -I * hb * sp.diff(g, xy[1]) - ex * A / cc * g
    ok("2.49(a) [Π_x, Π_y] = iħeB/c, gauge " + nm, zero(PX(PY(G)) - PY(PX(G)) - I * hb * ex * B / cc * G))
hw = 1.0546e-27 * 4.8032e-10 * 1e4 / (9.1094e-28 * 2.9979e10) / 1.6022e-12
ok("2.49 B = 10⁴ G: ħω = %.3e eV, %.2f K" % (hw, hw / 8.6173e-5), abs(hw - 1.16e-4) < .005e-4 and abs(hw / 8.6173e-5 - 1.3) < .06)
A_ = A_.astype(complex)                                                          # eB < 0: Π_x = (a + a†)/√2, Π_y = i(a − a†)/√2
Px, Py = (A_ + A_.conj().T) / np.sqrt(2), 1j * (A_ - A_.conj().T) / np.sqrt(2)
cm = (Px @ Py - Py @ Px)[:-1, :-1]
ok("2.49(b) eB < 0 의 부호와 (Π_x² + Π_y²)/2 = n + ½", close(cm, -1j * np.eye(M - 1)) and close(((Px @ Px + Py @ Py) / 2)[:-1, :-1], np.diag(np.arange(M - 1) + .5)) and close((Px - 1j * Py) / np.sqrt(2), A_))

# ---------------------------------------------------------------- 영어 지문
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "documents"))
BOOK = os.path.join(DOCS, "99_materials", "01_QM", "99_sakurai-quantum mechanics 3rd ed.pdf")
PAGE = {"2.1": 138, "2.3": 138, "2.5": 138, "2.6": 138, "2.7": 139, "2.8": 139, "2.9": 139, "2.10": 139,
        "2.14": 141, "2.15": 141, "2.24": 143, "2.28": 144, "2.29": 144, "2.35": 146, "2.39": 146, "2.49": 148}
MATH = {"exp", "eikx", "ipa", "eAx", "eAy"}                                            # 수식 속의 글자
draft = glob.glob(os.path.join(DOCS, "02_대학원_양자역학", "[0-9][0-9]_ch2-ex_*.md"))


def words(s):
    """세 글자 이상의 낱말. 이은 글자를 풀고, 붙임표와 ö 의 두 점은 지운다 (교재 PDF 에서는 줄 끝과 글자 밖에 있다)."""
    s = re.sub(r"Schr\S{1,3}\s?dinger", "Schrodinger", s.replace("ﬁ", "fi").replace("ﬂ", "fl"))
    return re.findall(r"[A-Za-z]{3,}", re.sub(r"(?<=[a-z]{3})-\s*(?=[a-z])", "", s))



def english(part):
    """문제의 영어 지문. 출처 줄이 아닌 인용 블록(>)에 들어 있다."""
    blocks = re.findall(r"^>.*(?:\n>.*)*", part, flags=re.M)
    return "\n\n".join(re.sub(r"^> ?", "", b, flags=re.M) for b in blocks if not b.startswith("> **출처**"))


def plain(tex):
    """지문에서 수식을 지우고 낱말만 남긴다. 수식 안에 \\text 로 적은 글자는 살린다."""
    keep = lambda m: " " + " ".join(re.findall(r"\\text\{([^}]*)\}", m.group(0))) + " "
    tex = re.sub(r"\$\$.*?\$\$", keep, tex, flags=re.S)
    return words(re.sub(r"\$[^$\n]*\$", " ", tex))


if not shutil.which("pdftotext") or not os.path.exists(BOOK) or not draft:
    print("  건너뜀: 지문 대조 (pdftotext, 교재 PDF, 원고 가운데 없는 것이 있다)")
else:
    text = io.open(draft[0], encoding="utf-8").read()
    for num, pg in PAGE.items():
        ch, k = num.split(".")
        raw = subprocess.run(["pdftotext", "-layout", "-f", str(pg + 23), "-l", str(pg + 24), BOOK, "-"], capture_output=True).stdout.decode()
        body = re.search(r"^ *%s .*?(?=^ *%s\.%d )" % (re.escape(num), ch, int(k) + 1), raw + "\n %s.%d \n" % (ch, int(k) + 1), flags=re.M | re.S).group(0)
        body = re.sub(r"^ *(?:\d+ +(?:Problems|Chapter.*)|(?:Problems|Chapter.*) +\d+|\d+ +Quantum Dynamics|Quantum Dynamics +\d+) *$", "", body.replace("\f", "\n"), flags=re.M)
        part = re.search(r"^### Problem %s$.*?(?=^#{2,3} |\Z)" % re.escape(num), text, flags=re.M | re.S).group(0)
        mine = english(part)
        book, note = [w for w in words(body) if w not in MATH], plain(mine)
        if book != note:
            i = next((i for i, (g, h) in enumerate(zip(book, note)) if g != h), min(len(book), len(note)))
            print("      교재:", book[max(0, i - 3):i + 6], "\n      원고:", note[max(0, i - 3):i + 6])
        ok("%s 영어 지문의 낱말 %d개가 교재와 차례까지 같다" % (num, len(book)), book == note)

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
