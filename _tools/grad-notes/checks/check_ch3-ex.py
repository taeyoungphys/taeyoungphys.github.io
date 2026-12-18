# -*- coding: utf-8 -*-
"""Chapter 3 연습문제의 답과 확인에 쓴 값을 검산하고, 영어 지문을 교재 PDF 의 글자와 맞추어 본다.

    python check_ch3-ex.py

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

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


zero = lambda q: sp.simplify(sp.expand(q)) == 0
close = lambda p, q, tol=1e-9: np.allclose(p, q, atol=tol)

S1, S2, S3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)


def spin(j):
    """J_x, J_y, J_z, J_+ (m = j, j − 1, …, −j 순서)."""
    ms = np.arange(j, -j - 1, -1)
    Jp = np.diag([np.sqrt((j - q) * (j + q + 1)) for q in ms[1:]], 1).astype(complex)
    return (Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / 2j, np.diag(ms).astype(complex), Jp


rng = np.random.default_rng(3)

# ---------------------------------------------------------------- 3.2
for s in (1, -1):
    v = np.array([1, s * 1j]) / np.sqrt(2)
    ok("3.2 σ_y 의 eigenvector, λ = %+d" % s, close(S2 @ v, s * v))
good = True
for _ in range(20):
    c = rng.normal(size=2) + 1j * rng.normal(size=2)
    c /= np.linalg.norm(c)
    P = abs(np.array([1, -1j]) @ c) ** 2 / 2
    ny = (c.conj() @ S2 @ c).real
    good &= close(P, abs(c[0] - 1j * c[1]) ** 2 / 2) and close(P, .5 + (c[0].conj() * c[1]).imag) and close(P, (1 + ny) / 2)
ok("3.2 P = ½|α − iβ|² = ½ + Im(α*β) = (1 + n_y)/2", good)

# ---------------------------------------------------------------- 3.6, 3.20
Jx, Jy, Jz, Jp = spin(1)
E3 = np.eye(3)
cube = lambda S: S @ (S + E3) @ (S - E3)
ok("3.6 S_z, S_x, S_y 의 세 곱이 모두 0", all(close(cube(S), 0) for S in (Jz, Jx, Jy)))
ok("3.6 spin 1/2 에서는 0 이 아니다", not close(S3 / 2 @ (S3 / 2 + np.eye(2)) @ (S3 / 2 - np.eye(2)), 0))
b = .83
ok("3.6 e^{−iS_yβ} S_z e^{iS_yβ} = S_z cos β + S_x sin β", close(expm(-1j * Jy * b) @ Jz @ expm(1j * Jy * b), Jz * np.cos(b) + Jx * np.sin(b)))
r = np.sqrt(2)
ok("3.20 matrix", close(Jx, np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / r) and close(Jy, np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]) / r))
vx = {1: np.array([1, r, 1]) / 2, 0: np.array([1, 0, -1]) / r, -1: np.array([1, -r, 1]) / 2}
vy = {1: np.array([1, 1j * r, -1]) / 2, 0: np.array([1, 0, 1]) / r, -1: np.array([1, -1j * r, -1]) / 2}
ok("3.20 J_x, J_y 의 eigenstate", all(close(Jx @ v, l * v) for l, v in vx.items()) and all(close(Jy @ v, l * v) for l, v in vy.items()))
ok("3.20 rotation 으로 확인", close(expm(-1j * Jy * np.pi / 2)[:, 0], vx[1]) and close(1j * expm(-1j * Jz * np.pi / 2) @ vx[1], vy[1]))

# ---------------------------------------------------------------- 3.10
Rz = lambda q: np.array([[np.cos(q), -np.sin(q), 0], [np.sin(q), np.cos(q), 0], [0, 0, 1]])
Ry = lambda q: np.array([[np.cos(q), 0, np.sin(q)], [0, 1, 0], [-np.sin(q), 0, np.cos(q)]])
good = True
for al, be, ga in list(rng.uniform(0, 2 * np.pi, (30, 3))) + [(np.pi / 4, np.pi / 2, np.pi / 4)]:
    be = be / 2 if be > np.pi else be
    U = expm(-.5j * S3 * al) @ expm(-.5j * S2 * be) @ expm(-.5j * S3 * ga)
    D = np.array([[np.exp(-.5j * (al + ga)) * np.cos(be / 2), -np.exp(-.5j * (al - ga)) * np.sin(be / 2)],
                  [np.exp(.5j * (al - ga)) * np.sin(be / 2), np.exp(.5j * (al + ga)) * np.cos(be / 2)]])
    c = np.cos((al + ga) / 2) * np.cos(be / 2)
    th = 2 * np.arccos(c)
    ns = np.array([-np.sin((al - ga) / 2) * np.sin(be / 2), np.cos((al - ga) / 2) * np.sin(be / 2), np.sin((al + ga) / 2) * np.cos(be / 2)])
    good &= close(U, D) and close(U, np.cos(th / 2) * np.eye(2) - 1j * (ns[0] * S1 + ns[1] * S2 + ns[2] * S3)) and close(ns @ ns, np.sin(th / 2) ** 2)
    R = Rz(al) @ Ry(be) @ Rz(ga)
    good &= close(np.trace(R), 4 * c * c - 1) and close(np.trace(R), 1 + 2 * np.cos(2 * np.arccos(abs(c))))
ok("3.10 matrix, 각, 축, Tr R (세 각을 바꾸어 31번)", good)
ok("3.10 α = γ = 45°, β = 90°: θ = 120°, n̂ = (0, 0.82, 0.58)", close(np.degrees(th), 120) and close(ns / np.sin(th / 2), [0, .82, .58], 5e-3))

# ---------------------------------------------------------------- 3.19
good = True
for j in (.5, 1, 1.5, 2, 3.5):
    X, Y, Z, Pl = spin(j)
    Mi, ms = Pl.conj().T, np.arange(j, -j - 1, -1)
    J2 = X @ X + Y @ Y + Z @ Z
    good &= close(J2, Z @ Z + Pl @ Mi - Z) and close(J2, j * (j + 1) * np.eye(len(ms))) and close(X @ Y - Y @ X, 1j * Z)
    good &= close(np.diag(Mi, -1), [np.sqrt((j + q) * (j - q + 1)) for q in ms[:-1]]) and close((Pl @ Mi)[0, 0], 2 * j)
ok("3.19 J² = J_z² + J_+J_− − ħJ_z, c_− = ħ√((j+m)(j−m+1)), J_+J_−|j,j⟩ = 2jħ²|j,j⟩", good)

# ---------------------------------------------------------------- 3.21, 3.22
q = sp.symbols("x y z", real=True)
F = sp.Function("F")(*q)
p = lambda f, i: -sp.I * sp.diff(f, q[i])
Lop = lambda f, i: q[(i + 1) % 3] * p(f, (i + 2) % 3) - q[(i + 2) % 3] * p(f, (i + 1) % 3)
p2 = lambda f: -sum(sp.diff(f, s, 2) for s in q)
x2 = sum(s * s for s in q)
ok("3.21 [L_i, p²] = [L_i, x²] = 0", all(zero(Lop(p2(F), i) - p2(Lop(F, i))) and zero(Lop(x2 * F, i) - x2 * Lop(F, i)) for i in range(3)))
eps = lambda i, j, k: sp.LeviCivita(i, j, k)
ok("3.21 [L_i, p_j] = iħ ε_ijk p_k, [L_i, x_j] = iħ ε_ijk x_k", all(
    zero(Lop(p(F, j), i) - p(Lop(F, i), j) - sp.I * sum(eps(i, j, k) * p(F, k) for k in range(3)))
    and zero(Lop(q[j] * F, i) - q[j] * Lop(F, i) - sp.I * sum(eps(i, j, k) * q[k] * F for k in range(3))) for i in range(3) for j in range(3)))
rr, t, f = sp.symbols("r theta phi", positive=True)
sph = dict(zip(q, (rr * sp.cos(f) * sp.sin(t), rr * sp.sin(f) * sp.sin(t), rr * sp.cos(t))))
G = q[0] ** 3 * q[1] + sp.exp(q[2]) * q[0] * q[1] ** 2 + q[1]
ok("3.22 L_z = −iħ ∂/∂φ", zero(Lop(G, 2).subs(sph) + sp.I * sp.diff(G.subs(sph), f)) and zero(Lop(q[0] + sp.I * q[1], 2) - q[0] - sp.I * q[1]))

# ---------------------------------------------------------------- 영어 지문
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "documents"))
BOOK = os.path.join(DOCS, "99_materials", "01_QM", "99_sakurai-quantum mechanics 3rd ed.pdf")
PAGE = {"3.2": 240, "3.6": 241, "3.10": 241, "3.19": 242, "3.20": 243, "3.21": 243, "3.22": 243}
MATH = {"exp", "cos", "sin", "iJy"}                              # 수식 속의 글자
draft = glob.glob(os.path.join(DOCS, "02_대학원_양자역학", "[0-9][0-9]_ch3-ex_*.md"))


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
        body = re.sub(r"^ *(?:\d+ +(?:Problems|Chapter.*)|(?:Problems|Chapter.*) +\d+|\d+ +Theory of Angular Momentum|Theory of Angular Momentum +\d+) *$", "", body.replace("\f", "\n"), flags=re.M)
        part = re.search(r"^### Problem %s$.*?(?=^#{2,3} |\Z)" % re.escape(num), text, flags=re.M | re.S).group(0)
        mine = english(part)
        book, note = [w for w in words(body) if w not in MATH], plain(mine)
        if book != note:
            i = next((i for i, (g, h) in enumerate(zip(book, note)) if g != h), min(len(book), len(note)))
            print("      교재:", book[max(0, i - 3):i + 6], "\n      원고:", note[max(0, i - 3):i + 6])
        ok("%s 영어 지문의 낱말 %d개가 교재와 차례까지 같다" % (num, len(book)), book == note)

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
