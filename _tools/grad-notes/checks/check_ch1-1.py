# -*- coding: utf-8 -*-
"""1-1편 본문의 식을 검산한다.

    python check_ch1-1.py

ħ 는 기호로 둔다. 하나라도 틀리면 1 을 돌려준다.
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


I, half, r2 = sp.I, sp.Rational(1, 2), sp.sqrt(2)
hb = sp.symbols("hbar", positive=True)
zero = lambda M: all(sp.simplify(sp.expand(q, complex=True)) == 0 for q in sp.Matrix(M))
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])

# ---------------------------------------------------------------- 힘과 부호
x, y, z, t, w, k, E0, al, th = sp.symbols("x y z t omega k E_0 alpha theta", real=True)
mx, my, mz, b0, g = sp.symbols("mu_x mu_y mu_z B_0 g", real=True)
B = sp.Matrix([-g * x, 0, b0 + g * z])                      # ∇·B = 0, ∇×B = 0 인 가장 단순한 자기장
ok("예로 든 자기장이 ∇·B = 0, ∇×B = 0", sum(sp.diff(B[i], q) for i, q in enumerate((x, y, z))) == 0
   and all(sp.diff(B[i], p) == sp.diff(B[j], q) for (i, q), (j, p) in itertools.combinations(list(enumerate((x, y, z))), 2)))
F = [sp.diff(mx * B[0] + my * B[1] + mz * B[2], q) for q in (x, y, z)]
ok("(1.2) F_z = μ_z ∂B_z/∂z, F_x = −μ_x ∂B_z/∂z", F[2] == mz * g and F[0] == -mx * g)
ph = sp.symbols("phi", real=True)
ok("세차 한 바퀴의 μ_x 평균은 0", sp.integrate(sp.cos(ph), (ph, 0, 2 * sp.pi)) == 0)
z0, c = sp.symbols("z_0 c", positive=True)
Bz = -c / (z0 - z)                                          # 위(z = z0)에 있는 뾰족한 N극. 장은 아래로 향하고 위로 갈수록 세다
ok("그림 1의 자석에서 위가 +z 이면 ∂B_z/∂z < 0", sp.simplify(sp.diff(Bz, z) + c / (z0 - z) ** 2) == 0)

# ---------------------------------------------------------------- 고전 예측
mu = sp.symbols("mu", positive=True)
ok("고른 방향 → dP/dμ_z = 1/2|μ|", sp.simplify(half * sp.sin(th) / (mu * sp.sin(th)) - 1 / (2 * mu)) == 0
   and sp.integrate(1 / (2 * mu), (z, -mu, mu)) == 1)
v = np.random.default_rng(0).normal(size=(200000, 3))
hist = np.histogram(v[:, 2] / np.linalg.norm(v, axis=1), bins=10, range=(-1, 1))[0] / 20000
ok("난수로 본 μ_z 의 분포가 고르다", np.all(abs(hist - 1) < .03))
ok("강의 p.7 그래프의 높이 0.25 = 1/(2·2)", 1 / (2 * 2) == .25)
vals = {sp.simplify((a + b) * hb / 2 / r2) for a in (1, -1) for b in (1, -1)}
ok("화살표라면 (S_x+S_z)/√2 는 ħ/√2, 0, −ħ/√2", vals == {hb / r2, 0, -hb / r2} and not vals & {hb / 2, -hb / 2})
ok("(1.3) 두 단위의 ħ", abs(1.0546e-27 / 1.602177e-12 / 6.5822e-16 - 1) < 1e-4)

# ---------------------------------------------------------------- 편광
X, Y = sp.Matrix([1, 0]), sp.Matrix([0, 1])
Xp, Yp = (X + Y) / r2, (Y - X) / r2
ok("x′, y′ 는 x, y 를 45° 돌린 것", zero(Xp - sp.Matrix([sp.cos(sp.pi / 4), sp.sin(sp.pi / 4)])) and Xp.dot(Yp) == 0
   and sp.Matrix.hstack(Xp, Yp).det() == 1)
ok("필터 셋을 지난 진폭 E0/2, 세기 1/4", sp.simplify(Xp.dot(X) * Y.dot(Xp) - half) == 0)
eps = (X + I * Y) / r2
phase = k * z - w * t
field = (X * sp.cos(phase) + Y * sp.cos(phase + sp.pi / 2)) / r2
ok("(1.10)–(1.12) Re ε = E/E0", zero((eps * sp.exp(I * phase)).applyfunc(sp.re) - field))
ok("원편광은 x, y, x′, y′ 필터와 모든 각의 필터를 반만 지난다",
   all(sp.simplify(sp.Abs(n.dot(eps)) ** 2 - half) == 0 for n in (X, Y, Xp, Yp))
   and sp.simplify(sp.expand((sp.cos(al) + I * sp.sin(al)) * (sp.cos(al) - I * sp.sin(al)) / 2) - half) == 0)
ok("x̂′·ε = (1+i)/2", zero([Xp.dot(eps) - (1 + I) / 2]))
ok("실수 계수로 반씩 나뉘는 각은 45°, 135°", set(sp.solveset(sp.cos(al) ** 2 - half, al, sp.Interval.Ropen(0, sp.pi))) == {sp.pi / 4, 3 * sp.pi / 4})
at = lambda T_: [float(q.subs({z: 0, w: 1, t: T_})) for q in field]
ok("그림 8: 마주 보면 반시계 방향으로 돈다", at(0)[0] > 0 and abs(at(0)[1]) < 1e-12 and at(.1)[1] > 0)
Sxp, Syp = (up + dn) / r2, (up + I * dn) / r2
ok("(1.14) S_y+ 는 S_z 와 S_x 에서 모두 반씩", all(sp.simplify(sp.Abs((b.H * Syp)[0]) ** 2 - half) == 0 for b in (up, dn, Sxp, (up - dn) / r2)))
ok("(1.9b) 와 (1.110) 은 −1 만 다르다", zero((-up + dn) / r2 + (up - dn) / r2))

print("  모두 맞다" if not FAILED else "  틀린 것: " + ", ".join(FAILED))
sys.exit(bool(FAILED))
