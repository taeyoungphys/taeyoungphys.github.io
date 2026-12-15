# -*- coding: utf-8 -*-
"""대학원 QM 02편 — Harmonic oscillator의 time development 의 그림.

    gqm-ho-phase-plane   그림 1  (x, p/mω) 평면에서 도는 점과 x(t)
    gqm-ho-eigen-vs-mix  그림 2  energy eigenstate 와 superposition 의 ⟨x⟩(t)
    gqm-ho-coherent      그림 3  coherent state 의 Poisson 분포
    gqm-p2-14            그림 4  Problem 2.14, ±a 사이를 오가는 packet
    gqm-p2-15            그림 5  Problem 2.15, 겹친 두 Gaussian
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI = math.pi


# ---------------------------------------------------------------- 그림 1
def phase_plane():
    f = Fig("gqm-ho-phase-plane", W, 270)
    R, th0 = 1.0, math.radians(52)                            # 처음 점의 각도
    wt = math.radians(80)                                     # 돌아간 각
    pl = Panel(14, 26, 210, 210, xmin=-1.35, xmax=1.35, ymin=-1.35, ymax=1.35)
    arr(f, pl, (-1.35, 0), (1.35, 0), INK, width=1.2, opacity=0.7)
    arr(f, pl, (0, -1.35), (0, 1.35), INK, width=1.2, opacity=0.7)
    line(f, pl, samp(lambda t: (R * math.cos(t), R * math.sin(t)), 0, 2 * PI, 120), BLUE, width=2.0, opacity=0.8, close=True)
    P = lambda t: (R * math.cos(th0 - t), R * math.sin(th0 - t))
    line(f, pl, [(0, 0), P(0)], INK, width=1.5, opacity=0.7)
    line(f, pl, [(0, 0), P(wt)], ORANGE, width=2.2)
    line(f, pl, [P(wt), (P(wt)[0], 0)], ORANGE, width=1.4, dash="4 4")
    arcp = samp(lambda t: (0.42 * math.cos(th0 - t), 0.42 * math.sin(th0 - t)), 0, wt, 40)
    line(f, pl, arcp, AQUA, width=2.0, arrow=True)
    T(f, pl.sx(0.60), pl.sy(0.16), "ωt", size=FS, color=AQUA, weight="700")
    f.dot(pl, *P(0), INK, r=5)
    f.dot(pl, *P(wt), ORANGE, r=5.5)
    T(f, pl.sx(P(0)[0]) + 8, pl.sy(P(0)[1]) - 8, rich([("t", "i"), " = 0"], FS), size=FS, anchor="start")
    T(f, pl.sx(P(wt)[0]) + 6, pl.sy(P(wt)[1]) + 19, rich([("t", "i")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pl.sx(1.35) - 2, pl.sy(0) - 9, rich([("x", "i")], FS), size=FS, anchor="end")
    T(f, pl.sx(0) - 8, pl.sy(1.35) + 10, rich([("p", "i"), "/", ("mω", "i")], FS), size=FS, anchor="end")
    # 오른쪽: x(t)
    pr = Panel(262, 26, 200, 210, xmin=0, xmax=1.32, ymin=-1.35, ymax=1.35)          # 가로축: ωt/2π
    arr(f, pr, (0, 0), (1.32, 0), INK, width=1.2, opacity=0.7)
    arr(f, pr, (0, -1.35), (0, 1.35), INK, width=1.2, opacity=0.7)
    line(f, pr, samp(lambda s: (s, P(2 * PI * s)[0]), 0, 1.22, 160), BLUE, width=2.6)
    s1 = wt / (2 * PI)
    line(f, pr, [(s1, 0), (s1, P(wt)[0])], ORANGE, width=1.4, dash="4 4")
    f.dot(pr, 0, P(0)[0], INK, r=5)
    f.dot(pr, s1, P(wt)[0], ORANGE, r=5.5)
    line(f, pr, [(1, -0.05), (1, 0.05)], INK, width=1.4, opacity=0.8)
    T(f, pr.sx(1) + 14, pr.sy(0) + 22, "2π/ω", size=FS)
    T(f, pr.sx(1.32), pr.sy(0) - 9, rich([("t", "i")], FS), size=FS, anchor="end")
    T(f, pr.sx(0) + 10, pr.sy(1.35) + 10, rich([("x", "i"), "(", ("t", "i"), ")"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    FIGS[f.fid] = f.render(cap(1, "고전 해를 (<i>x</i>, <i>p</i>/<i>mω</i>) 평면에 그린 것. 점은 원점 둘레를 각속도 <i>ω</i>로 "
        "시계 방향으로 돌고, 그 가로 좌표가 오른쪽의 <i>x</i>(<i>t</i>)이다. 양자역학에서는 어떤 state에서든 "
        "(⟨<i>x</i>⟩, ⟨<i>p</i>⟩/<i>mω</i>)가 이와 같이 돈다. ⟨<i>x</i>⟩와 ⟨<i>p</i>⟩가 모두 0이면 원점에 머문다."))


# ---------------------------------------------------------------- 그림 2
def eigen_vs_mix():
    f = Fig("gqm-ho-eigen-vs-mix", W, 372)
    S2 = math.sqrt(2)
    rows = [(rich([("|1⟩", "")], FS), ORANGE, lambda s: 0.0, lambda s: math.sqrt(1.5)),
            (rich(["(|0⟩ + |1⟩)/√2"], FS), BLUE, lambda s: math.cos(2 * PI * s) / S2,
             lambda s: math.sqrt(1 - math.cos(2 * PI * s) ** 2 / 2))]
    for i, (name, col, mean, dev) in enumerate(rows):
        pn = Panel(52, 30 + i * 172, 390, 128, xmin=0, xmax=2.12, ymin=-1.75, ymax=1.75)     # 가로축: ωt/2π
        up = samp(lambda s: (s, mean(s) + dev(s)), 0, 2, 160)
        dn = samp(lambda s: (s, mean(s) - dev(s)), 0, 2, 160)
        area(f, pn, up + dn[::-1], col, op=0.20)
        arr(f, pn, (0, 0), (2.12, 0), INK, width=1.1, opacity=0.6)
        arr(f, pn, (0, -1.75), (0, 1.75), INK, width=1.1, opacity=0.6)
        line(f, pn, samp(lambda s: (s, mean(s)), 0, 2, 200), col, width=3.0)
        for v in (-1, 1):
            line(f, pn, [(-0.012, v), (0.012, v)], INK, width=1.4, opacity=0.8)
            T(f, pn.sx(0) - 9, pn.sy(v) + 5.5, str(v).replace("-", "−"), size=FS, anchor="end", opacity=0.85)
        T(f, pn.sx(0) + 12, pn.sy(1.75) - 6, name, size=FS, anchor="start", color=col, weight="700")
        T(f, pn.sx(0) - 9, pn.sy(1.75) - 6, rich([("x", "i"), "/", ("x", "i"), ("0", "_")], FS), size=FS, anchor="end")
        for s, lb in ((1, "2π/ω"), (2, "4π/ω")):
            line(f, pn, [(s, -0.08), (s, 0.08)], INK, width=1.4, opacity=0.8)
            if i == 1:
                T(f, pn.sx(s), pn.sy(-1.75) + 22, lb, size=FS)
        T(f, pn.sx(2.12) + 6, pn.sy(0) + 5, rich([("t", "i")], FS), size=FS, anchor="start")
    FIGS[f.fid] = f.render(cap(2, "Energy eigenstate |1⟩(위)과 |0⟩, |1⟩의 superposition(아래)에서 ⟨<i>x</i>(<i>t</i>)⟩의 변화. "
        "굵은 선이 ⟨<i>x</i>⟩이고 칠한 띠는 그 위아래로 √⟨(Δ<i>x</i>)<sup>2</sup>⟩만큼의 범위이다. "
        "Energy eigenstate에서는 ⟨<i>x</i>⟩도 띠의 폭도 변하지 않는다. Superposition에서는 ⟨<i>x</i>⟩가 각진동수 <i>ω</i>로 진동한다."))


# ---------------------------------------------------------------- 그림 3
def coherent():
    f = Fig("gqm-ho-coherent", W, 300)
    pn = Panel(50, 26, 410, 216, xmin=-0.7, xmax=20.2, ymin=0, ymax=0.41)
    pois = lambda mu, n: math.exp(-mu) * mu ** n / math.factorial(n)
    for y in (0.1, 0.2, 0.3):
        line(f, pn, [(-0.7, y), (19.6, y)], INK, width=0.9, opacity=0.2)
        T(f, pn.sx(-0.7) - 8, pn.sy(y) + 5.5, "%.1f" % y, size=FS, anchor="end", opacity=0.85)
    for mu, col, off in ((1, ORANGE, -0.21), (9, BLUE, 0.21)):
        for n in range(20):
            v = pois(mu, n)
            if v > 4e-4:
                a = n + off
                line(f, pn, [(a - 0.19, 0), (a - 0.19, v), (a + 0.19, v), (a + 0.19, 0)], col, width=0.8, fill=col,
                     fill_op=0.65, close=True)
    arr(f, pn, (-0.7, 0), (20.2, 0), INK, width=1.2, opacity=0.7)
    for n in (0, 5, 10, 15):
        T(f, pn.sx(n), pn.sy(0) + 21, str(n), size=FS, opacity=0.85)
    T(f, pn.sx(19.6), pn.sy(0) + 23, rich([("n", "i")], FS), size=FS)
    T(f, pn.sx(2.2), pn.sy(0.335), "|λ|² = 1", size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pn.sx(10.2), pn.sy(0.155), "|λ|² = 9", size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(-0.7) - 8, pn.sy(0.41) + 4, rich(["|", ("f", "i"), "|²"], FS), size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(3, "Coherent state에서 에너지를 잴 때 <i>n</i>이 나올 확률 |<i>f</i>(<i>n</i>)|<sup>2</sup>. "
        "평균이 |λ|<sup>2</sup>인 Poisson 분포이고, 표준편차는 |λ|이다. |λ|가 커지면 분포는 넓어지지만 평균에 대한 폭의 비는 1/|λ|로 줄어든다."))


# ---------------------------------------------------------------- 그림 4 (Problem 2.14)
def p2_14():
    f = Fig("gqm-p2-14", W, 300)
    A = 2.6                                                   # 변위 a (x0 단위)
    R = 4.4
    pn = Panel(16, 18, 448, 226, xmin=-R, xmax=R, ymin=0, ymax=6.4)      # 세로축: V/ħω
    top = math.sqrt(2 * 6.2)
    line(f, pn, samp(lambda y: (y, y * y / 2), -top, top, 120), INK, width=1.8, opacity=0.55)
    arr(f, pn, (-R, 0), (R, 0), INK, width=1.2, opacity=0.7)
    e = A * A / 2 + 0.5                                       # ⟨H⟩/ħω
    line(f, pn, [(-4.2, e), (4.2, e)], INK, width=1.0, opacity=0.35)
    for c, col, op, w, dash in ((0, AQUA, 0.10, 1.8, "5 4"), (-A, ORANGE, 0.18, 2.4, None), (A, BLUE, 0.26, 2.8, None)):
        cur = samp(lambda y: (y, e + 1.75 * math.exp(-(y - c) ** 2)), max(-4.2, c - 2.4), min(4.2, c + 2.4), 120)
        area(f, pn, [(cur[0][0], e)] + cur + [(cur[-1][0], e)], col, op=op)
        line(f, pn, cur, col, width=w, dash=dash)
        line(f, pn, [(c, 0), (c, e)], col, width=1.2, dash="3 4", opacity=0.8)
    arr(f, pn, (1.75, e - 0.75), (-1.75, e - 0.75), INK, width=1.8, opacity=0.9)
    arr(f, pn, (-1.75, e - 1.25), (1.75, e - 1.25), INK, width=1.8, opacity=0.9)
    for c, nm, col in ((-A, "−", ORANGE), (A, "", BLUE)):
        T(f, pn.sx(c), pn.sy(0) + 21, rich([nm, ("a", "i")], FS) if nm else rich([("a", "i")], FS), size=FS, color=col, weight="700")
    T(f, pn.sx(0), pn.sy(0) + 21, "0", size=FS)
    T(f, pn.sx(R) - 2, pn.sy(0) + 22, rich([("x′", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(A), pn.sy(0) + 45, rich([("t", "i"), " = 0"], FS), size=FS, color=BLUE)
    T(f, pn.sx(-A), pn.sy(0) + 45, rich([("t", "i"), " = π/ω"], FS), size=FS, color=ORANGE)
    T(f, pn.sx(0), pn.sy(0) + 45, rich([("t", "i"), " = π/2ω"], FS), size=FS, color=AQUA)
    FIGS[f.fid] = f.render(cap(4, "포물선 퍼텐셜 안에서 <i>a</i>와 −<i>a</i> 사이를 오가는 wave packet. <i>a</i> = 2.6<i>x</i><sub>0</sub>일 때 "
        "|<i>ψ</i>(<i>x</i>′, <i>t</i>)|<sup>2</sup>을 그렸고, 가로선의 높이는 ⟨<i>H</i>⟩이다. 중심은 <i>a</i> cos <i>ωt</i>로 움직이고 모양은 변하지 않는다."))


# ---------------------------------------------------------------- 그림 5 (Problem 2.15)
def p2_15():
    f = Fig("gqm-p2-15", W, 262)
    A = 2.0
    u = lambda y: PI ** -0.25 * math.exp(-y * y / 2)
    pn = Panel(16, 34, 448, 178, xmin=-3.5, xmax=5.5, ymin=0, ymax=0.80)
    prod = samp(lambda y: (y, u(y) * u(y - A)), -2.6, 4.6, 160)
    area(f, pn, prod, AQUA, op=0.40)
    line(f, pn, prod, AQUA, width=2.0)
    line(f, pn, samp(lambda y: (y, u(y)), -3.4, 4.4, 160), BLUE, width=2.6)
    line(f, pn, samp(lambda y: (y, u(y - A)), -2.2, 5.3, 160), ORANGE, width=2.6)
    arr(f, pn, (-3.5, 0), (5.5, 0), INK, width=1.2, opacity=0.7)
    for c, nm in ((0, "0"), (A, rich([("a", "i")], FS))):
        line(f, pn, [(c, 0), (c, u(0))], INK, width=1.0, dash="3 4", opacity=0.5)
        T(f, pn.sx(c), pn.sy(0) + 21, nm, size=FS)
    T(f, pn.sx(5.5) - 2, pn.sy(0) + 22, rich([("x′", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(0) - 4, pn.sy(u(0)) - 10, rich(["⟨", ("x′", "i"), "|0⟩"], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(A) + 4, pn.sy(u(0)) - 10, rich(["⟨", ("x′", "i"), " − ", ("a", "i"), "|0⟩"], FS), size=FS, color=ORANGE, weight="700")
    T(f, pn.sx(1), pn.sy(0.07), "product", size=FS, weight="600")
    FIGS[f.fid] = f.render(cap(5, "Ground state의 wave function(파랑)과 이를 <i>a</i>만큼 옮긴 것(주황). <i>a</i> = 2<i>x</i><sub>0</sub>일 때를 그렸다. "
        "초록은 두 함수의 곱이고, 그 넓이가 overlap ⟨0|<i>α</i>⟩이다. <i>a</i>가 커지면 겹치는 부분이 줄어들어 넓이도 작아진다."))


phase_plane()
eigen_vs_mix()
coherent()
p2_14()
p2_15()

if __name__ == "__main__":
    main(FIGS, "02")
