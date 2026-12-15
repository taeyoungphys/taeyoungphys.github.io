# -*- coding: utf-8 -*-
"""10편 본문의 식 검산.   python check_10.py"""
import sys
import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
FAILED = []
HB, I = sp.symbols("hbar", positive=True), sp.I
X = x, y, z = sp.symbols("x y z", real=True)
r, th, ph, d = sp.symbols("r theta phi delta", positive=True)
D, S, C = sp.diff, sp.sin, sp.cos
ct = sp.cot(th)
SPH = {x: r * S(th) * C(ph), y: r * S(th) * S(ph), z: r * C(th)}
eps = sp.LeviCivita


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        FAILED.append(name)


zero = lambda e: sp.simplify(sp.expand(sp.expand_trig(sp.expand(e.doit())))) == 0
p = [lambda G, q=q: -I * HB * D(G, q) for q in X]
xo = [lambda G, q=q: q * G for q in X]
L = [lambda G, i=i: sum(eps(i, k, l) * X[k] * p[l](G) for k in range(3) for l in range(3)) for i in range(3)]
com = lambda A, B, G: A(B(G)) - B(A(G))
# spherical coordinate 로 쓴 결과
Lz = lambda G: -I * HB * D(G, ph)
Lx = lambda G: -I * HB * (-S(ph) * D(G, th) - ct * C(ph) * D(G, ph))
Ly = lambda G: -I * HB * (C(ph) * D(G, th) - ct * S(ph) * D(G, ph))
Lpm = lambda s, G: -I * HB * sp.exp(s * I * ph) * (s * I * D(G, th) - ct * D(G, ph))
L2 = lambda G: -HB**2 * (D(G, ph, 2) / S(th)**2 + D(S(th) * D(G, th), th) / S(th))


def n10_body():
    F = sp.Function("F")(*X)
    R3 = range(3)
    ok("식 3.211, 3.212 [L_i, L_j] = iħε_ijk L_k", all(zero(com(L[i], L[j], F) - I * HB * sum(eps(i, j, k) * L[k](F) for k in R3))
                                                for i in R3 for j in R3))
    ok("3.21의 1단계 [L_i, p_j], [L_i, x_j]", all(zero(com(L[i], o[j], F) - I * HB * sum(eps(i, j, k) * o[k](F) for k in R3))
                                              for o in (p, xo) for i in R3 for j in R3))
    ok("3.21 확인 [L_i, V(r)] = 0", all(zero(com(Li, lambda G: sp.Function("V")(x**2 + y**2 + z**2) * G, F)) for Li in L))
    # (3.215), (3.219), L_y 의 짝: (1 − iδ L/ħ)F 와 좌표를 옮긴 F 의 1차 항
    moved = {2: (x + y * d, y - x * d, z), 0: (x, y + z * d, z - y * d), 1: (x - z * d, y, z + x * d)}
    g = sp.Function("F")
    names = {2: "식 3.215 (z축)", 0: "식 3.219 (x축)", 1: "y축의 좌표 변화"}
    for i, q in moved.items():
        G = x**3 * y - 2 * y**2 * z + sp.exp(x - z) * y * z**2          # 대칭이 없는 시험 함수
        first = D(G.subs(dict(zip(X, q)), simultaneous=True), d).subs(d, 0)
        ok(names[i], zero(first - (-I / HB * L[i](G))))
    # δθ, δφ : 새 점의 θ, φ 를 미분해서 직접 구한다. 세 식(z′, x′, y′)도 확인
    want = {2: (0, -1), 0: (S(ph), ct * C(ph)), 1: (-C(ph), ct * S(ph))}
    good = True
    for i, q in moved.items():
        for c in R3:
            lhs = D(SPH[X[c]], th) * want[i][0] + D(SPH[X[c]], ph) * want[i][1]
            good &= zero(lhs - D(q[c], d).subs(SPH, simultaneous=True))
    ok("세 축의 δθ, δφ 표", good)
    # 작은 유한 각으로 부호 확인 (그림 5의 점)
    num = {th: 0.9, ph: 0.8, r: 1}
    h = 1e-6
    good = True
    for i in (0, 1):
        q = [complex(e.subs(SPH, simultaneous=True).subs(num).subs(d, h)).real for e in moved[i]]
        t1, p1 = sp.acos(q[2] / sp.sqrt(sum(c * c for c in q))), sp.atan2(q[1], q[0])
        good &= abs((t1 - .9) / h - want[i][0].subs(num)) < 1e-4 and abs((p1 - .8) / h - want[i][1].subs(num)) < 1e-4
    ok("δθ, δφ 의 부호 (θ = 0.9, φ = 0.8)", bool(good))
    ok("움직인 거리 = x축까지의 거리 × 회전각", zero(S(ph)**2 + C(th)**2 * C(ph)**2 - (1 - S(th)**2 * C(ph)**2)))

    P = sp.Function("P")(r, th, ph)
    ok("식 3.222", all(zero((Lpm(s, P) - Lx(P) - s * I * Ly(P)).rewrite(sp.cos)) for s in (1, -1)))
    a, b, c2, e1 = D(P, th, 2), ct * D(P, th), ct**2 * D(P, ph, 2), I * D(P, ph)
    tr = lambda e: sp.simplify(sp.expand(e).rewrite(sp.sin).subs(sp.cot(th), C(th) / S(th)))
    ok("L₊L₋ 전개", tr(Lpm(1, Lpm(-1, P)) + HB**2 * (a + b + c2 + e1)) == 0)
    ok("L₋L₊ 전개", tr(Lpm(-1, Lpm(1, P)) + HB**2 * (a + b + c2 - e1)) == 0)
    ok("식 3.223 → 3.224", tr(Lz(Lz(P)) + (Lpm(1, Lpm(-1, P)) + Lpm(-1, Lpm(1, P))) / 2 - L2(P)) == 0)
    m, f = sp.symbols("m"), sp.Function("f")(th)
    ok("L± e^{imφ} f(θ)", all(zero(Lpm(s, sp.exp(I * m * ph) * f) - HB * sp.exp(I * (m + s) * ph) * (s * D(f, th) - m * ct * f))
                             for s in (1, -1)))
    ok("L² cosθ = 2ħ² cosθ, L_z = 0", zero(L2(C(th)) - 2 * HB**2 * C(th)) and Lz(C(th)) == 0)
    ok("L f(r) = 0", all(op(sp.Function("f")(r)) == 0 for op in (Lx, Ly, Lz)))

    # (참고) 3.225–3.230
    xp = lambda G: sum(X[i] * p[i](G) for i in R3)
    p2 = lambda G: sum(p[i](p[i](G)) for i in R3)
    R2 = x**2 + y**2 + z**2
    L2c = lambda G: sum(Li(Li(G)) for Li in L)
    ok("식 3.225", zero(L2c(F) - (R2 * p2(F) - xp(xp(F)) + I * HB * xp(F))))
    ok("3.226 의 두 항", zero(sum(X[i] * p[j](X[i] * p[j](F)) for i in R3 for j in R3) - (R2 * p2(F) - I * HB * xp(F)))
       and zero(sum(X[i] * p[j](X[j] * p[i](F)) for i in R3 for j in R3) - (xp(xp(F)) - 2 * I * HB * xp(F))))
    rd = lambda G: r * D(G, r)
    g4 = [True] * 4
    for q in (x**2 * z + y**3, x * y * z**2 + z, sp.exp(-R2) * x * z):
        Q = q.subs(SPH, simultaneous=True)
        sub = lambda e: e.subs(SPH, simultaneous=True)
        g4[0] &= zero(sub(xp(q)) + I * HB * rd(Q))
        g4[1] &= zero(sub(xp(xp(q))) + HB**2 * (r**2 * D(Q, r, 2) + rd(Q)))
        g4[2] &= zero(sub(L2c(q)) - (r**2 * sub(p2(q)) + HB**2 * (r**2 * D(Q, r, 2) + 2 * rd(Q))))
        g4[3] &= zero(sub(p2(q)) + HB**2 * (D(Q, r, 2) + 2 / r * D(Q, r) - L2(Q) / (HB**2 * r**2)))
    for n, gg in zip(("식 3.227", "식 3.228", "식 3.229", "식 3.230"), g4):
        ok(n, gg)
    ok("3.22 확인 x′+iy′ 의 eigenvalue ħ", zero(L[2](x + I * y) - HB * (x + I * y)))


if __name__ == "__main__":
    print("10편 본문")
    n10_body()
    print("\n모두 맞다" if not FAILED else "\n틀린 것 %d개: %s" % (len(FAILED), ", ".join(FAILED)))
    sys.exit(bool(FAILED))
