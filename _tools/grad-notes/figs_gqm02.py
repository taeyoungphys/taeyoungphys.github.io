# -*- coding: utf-8 -*-
"""대학원 QM 02편 — Harmonic oscillator의 time development 의 그림.

    gqm-ho-phase-plane   그림 1  (x, p/mω) 평면에서 도는 점과 x(t)
    gqm-ho-eigen-vs-mix  그림 2  energy eigenstate 와 superposition 의 ⟨x⟩(t)
    gqm-ho-coherent      그림 3  coherent state 의 Poisson 분포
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


phase_plane()
eigen_vs_mix()
coherent()

if __name__ == "__main__":
    main(FIGS, "02")
