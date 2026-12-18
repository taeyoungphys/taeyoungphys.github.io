# -*- coding: utf-8 -*-
"""Chapter 1 연습문제의 답을 검산하고, 영어 지문을 교재 PDF 의 글자와 맞추어 본다.

    python check_ch1-ex.py

하나라도 틀리면 1 을 돌려준다. 지문 대조에는 pdftotext (poppler) 와 교재 PDF 가 필요하다. 수식은 눈으로 대조한다.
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
from scipy.integrate import quad
from scipy.linalg import expm

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


I = sp.I
E = sp.eye(2)
zero = lambda M: all(sp.simplify(sp.expand(q)) == 0 for q in sp.Matrix(M))
X, Y, Z = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.diag(1, -1)

# ---------------------------------------------------------------- 1.12
a = sp.symbols("a", positive=True)
r2 = sp.sqrt(2)
H = a * (Z + X)
for s in (1, -1):
    v = sp.Matrix([1 + s * r2, 1]) / sp.sqrt(4 + s * 2 * r2)
    ok("1.12 E = %+d√2 a" % s, zero(H * v - s * r2 * a * v) and sp.simplify((v.T * v)[0] - 1) == 0)
ok("1.12 H² = 2a²", zero(H * H - 2 * a ** 2 * E))
c2 = (1 + r2) ** 2 / (4 + 2 * r2)
ok("1.12 E+ 에서 |1⟩ 의 확률 = cos²(π/8) = 0.854", sp.simplify(c2 - (2 + r2) / 4) == 0 and abs(float(c2) - np.cos(np.pi / 8) ** 2) < 1e-12)
ok("1.12 tan(π/8) = √2 − 1", abs(np.tan(np.pi / 8) - (np.sqrt(2) - 1)) < 1e-12)
ok("1.12 확률로 구한 ⟨H⟩ (state |1⟩) = a", sp.simplify(r2 * a * c2 - r2 * a * (1 - c2) - a) == 0)

# ---------------------------------------------------------------- 1.15
b = sp.symbols("beta", real=True)
n = sp.Matrix([sp.cos(b / 2), sp.sin(b / 2)])
ok("1.15 S·n̂ 의 eigenket", all(sp.simplify(sp.expand_trig(q.subs(b, 2 * b))) == 0 for q in (Z * sp.cos(b) + X * sp.sin(b)) * n - n))
Pb = n[0] ** 2 * n[1] ** 2
ok("1.15 ¼ sin²β", sp.simplify(Pb - sp.sin(b) ** 2 / 4) == 0)
ok("1.15 β = π/2 에서 최대 1/4", sp.diff(Pb, b).subs(b, sp.pi / 2) == 0 and Pb.subs(b, sp.pi / 2) == sp.Rational(1, 4))
k = sp.symbols("k", positive=True)
ok("1.15 필터 N 장을 고르게 기울이면 cos^{2N}(π/2N) → 1", sp.limit(k * sp.log(sp.cos(sp.pi / (2 * k))), k, sp.oo) == 0)

# ---------------------------------------------------------------- 1.23
x, L = sp.symbols("x L", positive=True)
m = sp.symbols("n", integer=True, positive=True)
u = sp.sqrt(2 / L) * sp.sin(m * sp.pi * x / L)
mean = lambda f: sp.simplify(sp.integrate(sp.expand(f), (x, 0, L)))
x1, x2 = mean(x * u ** 2), mean(x ** 2 * u ** 2)
p1, p2 = mean(u * sp.diff(u, x)), mean(sp.diff(u, x) ** 2)     # ħ = 1
ok("1.23 ⟨x⟩ = a/2, ⟨x²⟩ = a²(1/3 − 1/2n²π²)", sp.simplify(x1 - L / 2) == 0 and sp.simplify(x2 - L ** 2 * (sp.Rational(1, 3) - 1 / (2 * m ** 2 * sp.pi ** 2))) == 0)
ok("1.23 ⟨p⟩ = 0, ⟨p²⟩ = n²π²ħ²/a²", p1 == 0 and sp.simplify(p2 - (m * sp.pi / L) ** 2) == 0)
prod = sp.simplify((x2 - x1 ** 2) * p2)
ok("1.23 곱 = (n²π² − 6)/12", sp.simplify(prod - (m ** 2 * sp.pi ** 2 - 6) / 12) == 0)
val = [float(prod.subs(m, j)) for j in (1, 2, 3)]
ok("1.23 n = 1, 2, 3 의 값 %.3f, %.2f, %.2f" % tuple(val), abs(val[0] - .322) < 1e-3 and abs(val[1] - 2.79) < 5e-3 and abs(val[2] - 6.90) < 5e-3)
num = quad(lambda q: 2 * np.sin(2 * np.pi * q) ** 2 * (q - .5) ** 2, 0, 1)[0] * (2 * np.pi) ** 2
ok("1.23 n = 2 를 수치 적분으로", abs(num - val[1]) < 1e-9)

# ---------------------------------------------------------------- 1.26
sx, sy, sz = (np.array(M.tolist(), complex) for M in (X, Y, Z))
U = (np.eye(2) + 1j * sx) / np.sqrt(2)
ok("1.26(a) exp(−iσ_xφ/2), φ = −π/2", np.allclose(expm(-1j * sx * (-np.pi / 2) / 2), U))
ok("1.26(a) S_z+ 를 S_y+ 로 옮긴다", np.allclose(U @ [1, 0], np.array([1, 1j]) / np.sqrt(2)))
ok("1.26(a) U†σ_yU = σ_z, U†σ_zU = −σ_y, U†σ_xU = σ_x", np.allclose(U.conj().T @ sy @ U, sz) and np.allclose(U.conj().T @ sz @ U, -sy) and np.allclose(U.conj().T @ sx @ U, sx))
ok("1.26(a) 네 번 하면 −1", np.allclose(np.linalg.matrix_power(U, 4), -np.eye(2)))
Yb = np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)
ok("1.26(b) S_y basis 에서 S_z = (ħ/2)(0 1; 1 0), S_y 는 대각", np.allclose(Yb.conj().T @ sz @ Yb, sx) and np.allclose(Yb.conj().T @ sy @ Yb, sz))

# ---------------------------------------------------------------- 1.28
V = sp.Matrix([[1, 1], [1, -1]]) / r2
outer = V[:, 0] * sp.Matrix([[1, 0]]) + V[:, 1] * sp.Matrix([[0, 1]])
ok("1.28 Σ|b⟩⟨a| 와 같다", zero(V - outer))
ok("1.28 U†U = 1, U†S_xU 는 대각", zero(V.H * V - E) and zero(V.H * X * V - Z))
ok("1.28 |+⟩ 의 새 성분은 (1, 1)/√2", zero(V.H * sp.Matrix([1, 0]) - sp.Matrix([1, 1]) / r2))
W = sp.Matrix([[1, -1], [1, 1]]) / r2                           # (1.9b) 의 부호를 쓴 경우
ok("1.28 (1.9b) 의 부호를 쓰면 y축 둘레의 90° 회전", np.allclose(expm(-1j * sy * np.pi / 4), np.array(W.tolist(), float)) and V.det() == -1 and W.det() == 1)

# ---------------------------------------------------------------- 1.32  (격자에서 수치로. ħ = 1)
N, box, l = 512, 40.0, 1.7
q = (np.arange(N) - N // 2) * box / N
p = 2 * np.pi * np.fft.fftfreq(N, box / N)
T = lambda f: np.fft.ifft(np.exp(-1j * p * l) * np.fft.fft(f))
f = (1 + .3j * q) * np.exp(-(q + 1) ** 2 / 2 + .8j * q)
f = f / np.linalg.norm(f)
ok("1.32(a) [x, 𝒯] = l𝒯", np.allclose(q * T(f) - T(q * f), l * T(f), atol=1e-9))
ok("1.32(b) ⟨x⟩ 는 l 만큼 늘고 ⟨p⟩ 는 그대로",
   abs((q * abs(T(f)) ** 2).sum() - (q * abs(f) ** 2).sum() - l) < 1e-9
   and np.allclose(abs(np.fft.fft(T(f))), abs(np.fft.fft(f)), atol=1e-9))

# ---------------------------------------------------------------- 영어 지문
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "documents"))
BOOK = os.path.join(DOCS, "99_materials", "01_QM", "99_sakurai-quantum mechanics 3rd ed.pdf")
PAGE = {"1.12": 56, "1.15": 57, "1.23": 59, "1.26": 59, "1.28": 60, "1.32": 61}
draft = glob.glob(os.path.join(DOCS, "02_대학원_양자역학", "[0-9][0-9]_ch1-ex_*.md"))
words = lambda s: re.findall(r"[A-Za-z]{3,}", s.replace("ﬁ", "fi").replace("ﬂ", "fl"))


def english(part):
    """문제의 영어 지문. 출처 줄이 아닌 인용 블록(>)에 들어 있다."""
    blocks = re.findall(r"^>.*(?:\n>.*)*", part, flags=re.M)
    return "\n\n".join(re.sub(r"^> ?", "", b, flags=re.M) for b in blocks if not b.startswith("> **출처**"))


def plain(tex):
    """지문에서 수식을 지우고 낱말만 남긴다. cases 안의 글자는 살린다."""
    tex = re.sub(r"\\(?:text|textit)\{([^}]*)\}", r" $\1$ ", tex)
    tex = re.sub(r"\$\$.*?\$\$", lambda m: " ".join(re.findall(r" \$([^$]*)\$ ", m.group(0)[1:-1])), tex, flags=re.S)
    return words(re.sub(r"\$[^$\n]*\$", " ", tex))


if not shutil.which("pdftotext") or not os.path.exists(BOOK) or not draft:
    print("  건너뜀: 지문 대조 (pdftotext, 교재 PDF, 원고 가운데 없는 것이 있다)")
else:
    text = io.open(draft[0], encoding="utf-8").read()
    for num, pg in PAGE.items():
        raw = subprocess.run(["pdftotext", "-layout", "-f", str(pg + 23), "-l", str(pg + 24), BOOK, "-"], capture_output=True).stdout.decode()
        body = re.search(r"^ *%s .*?(?=^ *1\.%d )" % (re.escape(num), int(num[2:]) + 1), raw, flags=re.M | re.S).group(0)
        body = re.sub(r"^ *(?:\d+ +(?:Problems|Fundamental Concepts))$", "", body.replace("\f", "\n"), flags=re.M)
        part = re.search(r"^### Problem %s$.*?(?=^#{2,3} |\Z)" % re.escape(num), text, flags=re.M | re.S).group(0)
        mine = english(part)
        book, note = [w for w in words(body) if w != "exp"], plain(mine)      # exp 는 수식 속의 글자이다
        if book != note:
            i = next((i for i, (g, h) in enumerate(zip(book, note)) if g != h), min(len(book), len(note)))
            print("      교재:", book[max(0, i - 3):i + 5], "\n      원고:", note[max(0, i - 3):i + 5])
        ok("%s 영어 지문의 낱말 %d개가 교재와 차례까지 같다" % (num, len(book)), book == note)

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
