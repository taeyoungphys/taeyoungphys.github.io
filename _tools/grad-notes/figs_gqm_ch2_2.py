# -*- coding: utf-8 -*-
"""대학원 QM 2-2편 — Schrödinger picture와 Heisenberg picture 의 그림.

    gqm-two-approaches    그림 1  ket 을 옮기는 것과 위치 operator 를 바꾸는 것
    gqm-free-spread       그림 2  free particle 의 폭과 (2.104) 의 하한
    gqm-ehrenfest-force   그림 3  한 점의 V′ 와 평균한 V′
    gqm-two-pictures      그림 4  state ket 과 base ket 의 움직임
    (그림 5 는 강의 08 p.11 캡처)
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판


# ---------------------------------------------------------------- 그림 1
def two_approaches():
    f = Fig("gqm-two-approaches", W, 372)
    X0, u = 60, 72                                             # x = 0 의 화면 좌표, 눈금 하나의 길이
    sh, mu = 1.0, 2.0                                          # 옮긴 거리, 처음 ⟨x⟩ (눈금 단위)
    pk = lambda c: samp(lambda x: (X0 + u * x, 66 * math.exp(-(x - c) ** 2 / (2 * .42 ** 2))), c - 1.5, c + 1.5, 70)

    def row(y, shift_ruler, ghost, real, col):
        for c, o in ((ghost, .45), (real, 1.0)):
            if c is None:
                continue
            pts = [(a, y - b) for a, b in pk(c)]
            if o == 1.0:
                area(f, PX, pts, col, op=0.2)
            line(f, PX, pts, col if o == 1.0 else INK, width=2.6 if o == 1.0 else 1.6, dash=None if o == 1.0 else "4 4", opacity=o if o < 1 else 1.0)
        off = -shift_ruler * u
        line(f, PX, [(14, y), (466, y)], INK, width=1.3, opacity=0.75)
        for k in range(0, 8):
            x = X0 + u * k + off
            if 14 < x < 466:
                line(f, PX, [(x, y - 4), (x, y + 5)], INK, width=1.4, opacity=0.85)
                T(f, x, y + 23, str(k), size=FS)
        xr = X0 + u * real
        line(f, PX, [(xr, y - 66), (xr, y)], col, width=1.6, dash="3 3")

    y1, y2 = 132, 302
    T(f, 10, 24, rich(["approach 1 : move the ket, ", ("x", "b"), " fixed"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    row(y1, 0, mu, mu + sh, BLUE)
    arr(f, PX, (X0 + u * mu, y1 - 78), (X0 + u * (mu + sh), y1 - 78), BLUE, width=2)
    T(f, X0 + u * (mu + sh) + 48, y1 - 74, rich(["⟨", ("x", "i"), "⟩ = 3"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 10, 194, rich(["approach 2 : ket fixed, ", ("x", "b"), " → ", ("x", "b"), " + ", ("d", "i"), ("x", "b"), "′"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    row(y2, sh, None, mu, ORANGE)
    T(f, X0 + u * mu + 48, y2 - 60, rich(["⟨", ("x", "i"), "⟩ = 3"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    arr(f, PX, (X0 + u * 1.0, y2 + 42), (X0, y2 + 42), ORANGE, width=2)
    T(f, X0 + u * 1.0 + 12, y2 + 47, "the scale moves backward", size=FS, anchor="start", opacity=0.9)
    FIGS[f.fid] = f.render(cap(1, "눈금 1만큼 옮기는 translation을 보는 두 방법. 위에서는 wave packet을 오른쪽으로 옮기고, 아래에서는 wave packet을 "
        "그대로 두고 눈금을 왼쪽으로 옮긴다. 처음에 2이던 ⟨<i>x</i>⟩는 두 방법에서 모두 3이 된다."))


# ---------------------------------------------------------------- 그림 2
def free_spread():
    f = Fig("gqm-free-spread", W, 356)
    pn = Panel(54, 46, 396, 250, xmin=0, xmax=2.0, ymin=0, ymax=4.4)
    c = 1.0
    a = lambda t: 1 - 2 * c * t + (1 + c * c) * t * t          # 안쪽으로 모이도록 준비한 wave packet
    b = lambda t: 1 + t * t                                    # 위치와 운동량의 상관이 없는 wave packet
    low = lambda t: t * t                                      # (2.104) 의 하한
    clip = lambda fn, t1: samp(lambda t: (t, fn(t)), 0, t1, 100)
    area(f, pn, clip(low, 2.0) + [(2.0, 0)], INK, op=0.10)
    arr(f, pn, (0, 0), (2.08, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 4.7), INK, width=1.2, opacity=0.7)
    line(f, pn, clip(low, 2.0), INK, width=1.8, dash="5 4", opacity=0.85)
    line(f, pn, clip(b, 1.84), BLUE, width=2.6)
    line(f, pn, clip(a, 1.89), ORANGE, width=2.6)
    f.dot(pn, 1, a(1), ORANGE, r=4.6)
    assert abs(a(1) - low(1)) < 1e-12 and all(a(t / 50) >= low(t / 50) - 1e-12 for t in range(101))
    T(f, 44, pn.sy(1) + 5, "1", size=FS, anchor="end")
    T(f, 44, pn.sy(0) + 5, "0", size=FS, anchor="end")
    for v in (1, 2):
        line(f, PX, [(pn.sx(v), pn.sy(0) - 4), (pn.sx(v), pn.sy(0) + 4)], INK, width=1.2, opacity=0.8)
        T(f, pn.sx(v), pn.sy(0) + 23, str(v), size=FS)
    T(f, 10, 24, rich(["⟨(Δ", ("x", "i"), ")", ("2", "^"), "⟩", ("t", "i_", 1), " / ⟨(Δ", ("x", "i"), ")", ("2", "^"), "⟩", ("0", "_", 1)], FS), size=FS, anchor="start", opacity=0.95)
    T(f, pn.sx(1), pn.sy(0) + 48, rich(["ħ", ("t", "i"), " / 2", ("m", "i"), "⟨(Δ", ("x", "i"), ")", ("2", "^"), "⟩", ("0", "_", 1)], FS), size=FS)
    T(f, pn.sx(.82), pn.sy(2.15), "no correlation", size=FS, anchor="end", color=BLUE, weight="700")
    T(f, pn.sx(.55), pn.sy(.79), "first focusing", size=FS, anchor="middle", color=ORANGE, weight="700")
    T(f, pn.sx(1.52), pn.sy(1.0), "lower bound", size=FS, anchor="start", opacity=0.95)
    FIGS[f.fid] = f.render(cap(2, "Free particle wave packet의 폭의 제곱. 점선은 (2.104)가 주는 하한이다. 주황색은 안쪽으로 모이도록 준비한 wave packet이어서 "
        "처음에는 좁아진다. 점으로 나타낸 순간에 하한과 닿지만 아래로 내려가지는 않는다."))


# ---------------------------------------------------------------- 그림 3
def ehrenfest_force():
    f = Fig("gqm-ehrenfest-force", W, 330)
    sg = 0.5
    F = lambda x: 4 * x ** 3
    mean = sum(F(1 + sg * u) * math.exp(-u * u / 2) for u in [k * .01 for k in range(-800, 801)]) * .01 / math.sqrt(2 * math.pi)
    assert abs(mean - 7) < 1e-6
    pn = Panel(62, 40, 380, 230, xmin=-0.6, xmax=2.5, ymin=0, ymax=16)
    arr(f, pn, (-0.6, 0), (2.56, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (-0.6, 0), (-0.6, 17), INK, width=1.2, opacity=0.7)
    pts = samp(lambda x: (x, 6.0 * math.exp(-(x - 1) ** 2 / (2 * sg * sg))), -0.6, 2.5, 100)
    area(f, pn, [(-0.6, 0)] + pts + [(2.5, 0)], BLUE, op=0.2)
    line(f, pn, pts, BLUE, width=1.8)
    line(f, pn, samp(lambda x: (x, F(x)), 0, 16 ** (1 / 3.) / 4 ** (1 / 3.), 80), INK, width=2.4)
    line(f, pn, [(1, 0), (1, 4)], AQUA, width=1.8, dash="4 3")
    line(f, pn, [(-0.6, 4), (1, 4)], AQUA, width=1.8, dash="4 3")
    line(f, pn, [(-0.6, 7), (2.5, 7)], ORANGE, width=2.2, dash="7 4")
    f.dot(pn, 1, 4, AQUA, r=5)
    for v, col in ((4, AQUA), (7, ORANGE)):
        T(f, 52, pn.sy(v) + 5, str(v), size=FS, anchor="end", color=col, weight="700")
    T(f, pn.sx(1), pn.sy(0) + 23, rich(["⟨", ("x", "i"), "⟩ = 1"], FS), size=FS)
    T(f, pn.sx(2.5), pn.sy(0) + 23, rich([("x", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(1.42) - 8, pn.sy(13.2), rich([("V", "i"), "′(", ("x", "i"), ") = 4", ("x", "i"), ("3", "^")], FS), size=FS, anchor="end")
    T(f, pn.sx(2.5), pn.sy(7) - 10, rich(["⟨", ("V", "i"), "′(", ("x", "i"), ")⟩"], FS), size=FS, anchor="end", color=ORANGE, weight="700")
    T(f, pn.sx(-.52), pn.sy(4) + 23, rich([("V", "i"), "′(⟨", ("x", "i"), "⟩)"], FS), size=FS, anchor="start", color=AQUA, weight="700")
    T(f, pn.sx(1.80), pn.sy(2.4), rich(["|", ("ψ", "i"), "|", ("2", "^")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    FIGS[f.fid] = f.render(cap(3, "<i>V</i> = <i>x</i><sup>4</sup>이고 wave packet의 폭이 0.5일 때. <i>V</i>′의 곡선이 위로 휘어 있어서, "
        "wave packet 전체에서 평균한 값 7이 가운데 한 점에서의 값 4보다 크다."))


# ---------------------------------------------------------------- 그림 4
def two_pictures():
    f = Fig("gqm-two-pictures", W, 330)
    R, a0, wt = 128, 18, 48                                    # 화살표 길이, t = 0 의 사잇각, 움직인 각 (도)
    for cx, col, title in ((34, BLUE, "Schrödinger"), (276, ORANGE, "Heisenberg")):
        S = title[0] == "S"
        cy = 178 if S else 178
        pn = Panel(cx, cy - R, R, R, xmin=0, xmax=1, ymin=0, ymax=1)
        pt = lambda a, r=1.0: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
        T(f, cx + 84, 26, title, size=FS + 1, color=col, weight="700")
        st, bs = (a0 + wt, 0) if S else (a0, -wt)
        # t = 0 의 자리 (움직인 것만)
        arr(f, pn, (0, 0), pt(a0 if S else 0), INK, width=1.6, dash="4 4", opacity=0.5)
        arr(f, pn, (0, 0), pt(bs), INK, width=2.4)
        arr(f, pn, (0, 0), pt(st), col, width=3.0)
        assert abs((st - bs) - (a0 + wt)) < 1e-12              # 사잇각은 두 picture 에서 같다
        line(f, pn, samp(lambda a: pt(a, .30), bs, st, 30), AQUA, width=2.4)
        m = pt((bs + st) / 2, .44)
        T(f, pn.sx(m[0]), pn.sy(m[1]) + 6, rich([("θ", "i")], FS), size=FS, color=AQUA, weight="700")
        b0, b1 = (a0 + 4, a0 + wt - 5) if S else (-4, -wt + 5)
        f.arc_arrow(cx, cy, R * .80, b0, b1, col if S else INK, width=1.8)
        x, y = pt(st, 1.05)
        T(f, pn.sx(x) + 4, pn.sy(y) + 2, rich(([("𝒰", "")] if S else []) + ["|", ("α", "i"), "⟩"], FS), size=FS, anchor="start", color=col, weight="700")
        x, y = pt(bs, 1.05)
        if S:
            T(f, pn.sx(x) + 2, pn.sy(y) + 6, rich(["|", ("a", "i"), "′⟩"], FS), size=FS, anchor="start")
        else:
            T(f, pn.sx(x) - 4, pn.sy(y) + 20, rich([("𝒰", ""), ("†", "^"), "|", ("a", "i"), "′⟩"], FS), size=FS, anchor="start")
        T(f, cx + 84, 316, "state moves" if S else "base ket moves", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(4, "State ket(색 있는 화살표)과 base ket(밝은 화살표)을 평면의 화살표에 빗댄 것. 점선은 움직이기 전의 자리이다. "
        "왼쪽에서는 state ket이 시계 반대 방향으로, 오른쪽에서는 base ket이 시계 방향으로 같은 각만큼 돈다. 사잇각 <i>θ</i>가 같으므로 전개 계수도 같다."))


two_approaches()
free_spread()
ehrenfest_force()
two_pictures()

if __name__ == "__main__":
    main(FIGS, "ch2-2")
