# -*- coding: utf-8 -*-
"""참고 문제 1 의 풀이 2 를 검산하고, 풀이 1 에서 검정색 박스를 친 자리와 치지 않은 자리를 계산으로 확인한다.

    python check_ref-1.py

하나라도 틀리면 1 을 돌려준다. 원고의 박스 수도 센다. numpy, sympy 가 필요하다.
"""
import glob
import io
import os
import sys

import numpy as np
import sympy as sp

FAILED = []


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


def expm(A):
    """반에르미트 A = -iH 의 지수."""
    v, q = np.linalg.eigh(1j * np.asarray(A))
    return q @ np.diag(np.exp(-1j * v)) @ q.conj().T


I, R = sp.I, sp.Rational
E2 = sp.eye(2)
X, Y, Z = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.diag(1, -1)
zero = lambda M: all(sp.simplify(sp.expand(sp.sympify(q).rewrite(sp.exp))) == 0 for q in sp.Matrix(M))
comm = lambda A, B: A * B - B * A

print("문제 1")
x, t, d, k, hb = sp.symbols("x t Delta k hbar", positive=True)
w, phi = sp.symbols("omega phi", real=True)
poly = 3 * x ** 4 - x ** 2 + 5 * x + 2
shift = lambda f, v, s: sum(s ** n / sp.factorial(n) * sp.diff(f, v, n) for n in range(6))
ok("풀이 2 (a) exp(−Δx ∂/∂x)ψ(x) = ψ(x − Δx)", sp.expand(shift(poly, x, -d) - poly.subs(x, x - d)) == 0)
wave = sp.exp(I * k * x)
ok("풀이 1 (a) −i Δx p_x/ħ = −Δx ∂/∂x", sp.simplify(-I * d / hb * (hb / I) * sp.diff(wave, x) + d * sp.diff(wave, x)) == 0)
En = sp.symbols("E", positive=True)
ket = sp.exp(-I * En * t / hb)                              # 에너지 E 인 ket 의 시간 변화
ok("풀이 2 (b) ∂/∂t 는 −iH/ħ 와 같다", sp.simplify(sp.diff(ket, t) + I * En / hb * ket) == 0)
ok("풀이 1 (b) 박스: exp(−Δt ∂/∂t) 는 exp(−iHΔt/ħ) 와 다르다",
   sp.simplify(ket.subs(t, t - d) / ket - sp.exp(-I * En * d / hb)) != 0 and
   sp.simplify(ket.subs(t, t + d) / ket - sp.exp(-I * En * d / hb)) == 0)
n = np.array([2, -1, 2]) / 3.0
num = [np.array(M.tolist(), complex) for M in (X, Y, Z)]
sn = sum(a * M for a, M in zip(n, num))
ok("풀이 2 (c) exp(−iσ·n̂ φ/2) = cos(φ/2) − iσ·n̂ sin(φ/2), unitary",
   all(np.allclose(expm(-.5j * a * sn), np.cos(a / 2) * np.eye(2) - 1j * sn * np.sin(a / 2)) and
       np.allclose(expm(-.5j * a * sn).conj().T @ expm(-.5j * a * sn), np.eye(2)) for a in (.4, 2.1, 5.0)))
ok("풀이 2 (c) S_x+ 를 z축 둘레로 90° 돌리면 S_y+",
   np.allclose(expm(-.25j * np.pi * num[2]) @ np.array([1, 1]) / np.sqrt(2), np.exp(-.25j * np.pi) * np.array([1, 1j]) / np.sqrt(2)))

print("문제 2")
a, r2 = sp.symbols("a", real=True), sp.sqrt(2)
H = a * sp.Matrix([[1, 1], [1, -1]])
vec = {s: sp.Matrix([1 + s * r2, 1]) for s in (1, -1)}
nrm = {s: sp.sqrt(4 + 2 * s * r2) for s in (1, -1)}
for s in (1, -1):
    ok("풀이 2 E = %+d√2 a 와 normalize 된 eigenket" % s,
       zero(H * vec[s] - s * r2 * a * vec[s]) and sp.simplify((vec[s].T * vec[s])[0] / nrm[s] ** 2 - 1) == 0)
ok("풀이 2 직교, 상수의 곱 √8", sp.simplify((vec[1].T * vec[-1])[0]) == 0 and sp.simplify((nrm[1] * nrm[-1]) ** 2 - 8) == 0)
bx = sp.Matrix([[1, 1], [1, -1]]) / r2                       # 열이 |↑x⟩, |↓x⟩
ok("풀이 2 H = a(σ_x + σ_z)", zero(bx * H * bx.T - a * (X + Z)))
ok("풀이 1 박스: λ = ±√2 는 H 의 eigenvalue 가 아니다 (a 가 빠졌다)", zero(sp.Matrix([(H - r2 * E2).det() - (2 - 2 * a ** 2)])))
ok("풀이 1 박스: 1/√(4+2√2) 로는 |ψ−⟩ 의 길이가 1 이 아니다", sp.simplify((vec[-1].T * vec[-1])[0] / nrm[1] ** 2 - 1) != 0)
ok("풀이 1 박스: ⟨ψ+|ψ−⟩ 앞의 상수는 1/√8 이고 1/(4−8), 1/(−2) 가 아니다",
   all(sp.simplify(1 / sp.sqrt(8) - q) != 0 for q in (R(1, 4 - 8), R(1, -2))))

print("문제 3")
S = [hb / 2 * M for M in (X, Y, Z)]
U = sp.diag(sp.exp(-I * w * t / 2), sp.exp(I * w * t / 2))
Ud = sp.diag(sp.exp(I * w * t / 2), sp.exp(-I * w * t / 2))
St = [Ud * M * U for M in S]
ok("풀이 2 (a) 운동방정식", zero(sp.diff(St[0], t) + w * St[1]) and zero(sp.diff(St[1], t) - w * St[0]) and zero(sp.diff(St[2], t)))
ok("풀이 2 (a) 같은 시각의 commutator", zero(comm(St[0], St[2]) + I * hb * St[1]) and zero(comm(St[1], St[2]) - I * hb * St[0]))
c, s_ = sp.cos(w * t), sp.sin(w * t)
ok("풀이 2 (b) S_x(t), S_y(t), S_z(t)",
   zero(St[0] - (S[0] * c - S[1] * s_)) and zero(St[1] - (S[1] * c + S[0] * s_)) and zero(St[2] - S[2]))
ok("풀이 2 (b) S_±(t) = e^{±iωt} S_±", all(zero(St[0] + q * I * St[1] - sp.exp(q * I * w * t) * (S[0] + q * I * S[1])) for q in (1, -1)))
up = sp.Matrix([1, 1]) / r2
mean = lambda M: (up.T * M * up)[0]
ok("풀이 2 (c) ⟨S_x⟩ = (ħ/2)cos ωt, ⟨S_y⟩ = (ħ/2)sin ωt, ⟨S_z⟩ = 0",
   zero([mean(St[0]) - hb / 2 * c, mean(St[1]) - hb / 2 * s_, mean(St[2])]))
ok("풀이 2 S_x(t)² = ħ²/4", zero(St[0] ** 2 - hb ** 2 / 4 * E2))
ok("풀이 1 박스: S_x cos ωt, S_x sin ωt", not zero(St[0] - S[0] * c) and not zero(St[1] - S[0] * s_))
# 처음 틀린 곳과 틀린 결론에만 친다. 앞의 식을 그대로 미분하여 이어서 틀린 줄에는 치지 않는다
ok("풀이 1 박스 없음: −ωS_x sin ωt 는 S_x cos ωt 를 미분한 것이다",
   not zero(sp.diff(St[0], t) + w * S[0] * s_) and zero(sp.diff(S[0] * c, t) + w * S[0] * s_))
ok("풀이 1 박스: B = 0 이 아니라 B = −S_y", zero(sp.diff(St[0], t).subs(t, 0) / w + S[1]) and not zero(S[1]))
ok("풀이 1 (a), (b) 의 나머지: [σ_z, σ_x(t)] = 2iσ_y(t), [σ_z, σ_y(t)] = −2iσ_x(t)",
   zero(comm(Z, Ud * X * U) - 2 * I * Ud * Y * U) and zero(comm(Z, Ud * Y * U) + 2 * I * Ud * X * U))
e, m, B = sp.symbols("e m B", positive=True)
ok("풀이 1 (a) 의 계수 (i/ħ)(eBħ/2m)(ħ/2) = ieħB/4m", sp.simplify(I / hb * e * B * hb / (2 * m) * hb / 2 - I * e * hb * B / (4 * m)) == 0)
th = e * hb / (2 * m) * B * t
row = sp.Matrix([[sp.exp(I * th / hb), sp.exp(-I * th / hb)]])
good, bad = (sp.Matrix([sp.exp(I * th / q), sp.exp(-I * th / q)]) for q in (hb, 1))
want = hb / 2 * sp.cos(e * B * t / m)
ok("풀이 1 박스: 지수의 /ħ 가 빠진 열벡터로는 (ħ/2)cos(eBt/m) 이 되지 않는다",
   zero([hb / 4 * (row * good)[0] - want]) and not zero([hb / 4 * (row * bad)[0] - want]))

path = glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "documents", "02_대학원_양자역학", "[0-9][0-9]_ref-1_*.md"))[0]
text = io.open(path, encoding="utf-8").read()
part = text.split("<summary>풀이 1</summary>")[1:]
boxes = [q.split("</details>")[0].count(r"\bbox[#000,") + q.split("</details>")[0].count('class="sol-wrong"') for q in part]
ok("풀이 1 의 검정색 박스 수 1, 6, 4: %s" % boxes, boxes == [1, 6, 4])
ok("풀이 2 에는 검정색 박스가 없다", all("#000" not in q and "sol-wrong" not in q for q in
                                (z.split("</details>")[0] for z in text.split("<summary>풀이 2</summary>")[1:])))

print("모두 맞다" if not FAILED else "틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
sys.exit(bool(FAILED))
