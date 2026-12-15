# -*- coding: utf-8 -*-
"""대학원 QM 10편 — Orbital angular momentum과 spherical coordinate 의 그림.

    gqm-spherical-coords  그림 2  r, θ, φ 와 단위벡터
    gqm-wave-shift        그림 3  ket 을 +δφ 돌리면 wave function 의 좌표는 φ − δφ 가 된다
    gqm-lx-rotation       그림 5  x축, y축 회전에서 변하는 θ 와 φ
    gqm-p3-21             그림 6  Problem 3.21, 돌려도 길이가 같은 벡터
    gqm-p3-22             그림 7  Problem 3.22, spherical coordinate 와 φ 방향의 접선
(그림 1, 4 는 강의 캡처)
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI, C, S = math.pi, math.cos, math.sin
MN = "−"
rad = math.radians
O3 = (0.0, 0.0, 0.0)


def pol(th, ph, r=1.0):
    return (r * S(th) * C(ph), r * S(th) * S(ph), r * C(th))


def ax3(f, pn, V, ext, offs):
    """세 축. ext 는 축의 길이, offs 는 글자를 옮길 양."""
    for nm, v, k, off in zip("xyz", ((1, 0, 0), (0, 1, 0), (0, 0, 1)), ext, offs):
        q = V(tuple(k * c for c in v))
        arr(f, pn, V(O3), q, INK, width=1.2, opacity=0.7)
        p = pn.p(*q)
        T(f, p[0] + off[0], p[1] + off[1], rich([(nm, "i")], FS), size=FS)


def at(f, pn, q, dx, dy, segs, color=INK, anchor="middle", weight="400"):
    p = pn.p(*q)
    T(f, p[0] + dx, p[1] + dy, rich(segs, FS), size=FS, color=color, anchor=anchor, weight=weight)


# ---------------------------------------------------------------- 그림 2
def spherical_coords():
    f = Fig("gqm-spherical-coords", W, 370)
    V = View(az=-112, el=22)
    pn = Panel(48, 8, 384, 352, xmin=-1.2, xmax=1.2, ymin=-0.80, ymax=1.40)
    th, ph = rad(48), rad(58)
    P, F = pol(th, ph), (S(th) * C(ph), S(th) * S(ph), 0.0)
    ax3(f, pn, V, (1.75, 1.15, 1.30), ((-11, 6), (13, 4), (13, 8)))
    # 경선과 위선
    line(f, pn, samp(lambda t: V(pol(t, ph)), 0, PI / 2, 60), INK, width=1.1, opacity=0.35)
    line(f, pn, samp(lambda t: V((S(th) * C(t), S(th) * S(t), C(th))), 0, 2 * PI, 120), INK, width=1.1, opacity=0.35, close=True)
    line(f, pn, [V(O3), V(F), V(P)], INK, width=1.3, opacity=0.7, dash="4 4")
    arr(f, pn, V(O3), V(tuple(.975 * c for c in P)), INK, width=2.6)
    line(f, pn, samp(lambda t: V(pol(t, ph, .42)), 0, th, 30), INK, width=1.8, arrow=True, opacity=0.95)
    line(f, pn, samp(lambda t: V((.45 * C(t), .45 * S(t), 0)), 0, ph, 30), INK, width=1.8, arrow=True, opacity=0.95)
    at(f, pn, V(pol(th / 2, ph, .42)), 4, -9, [("θ", "i")])
    at(f, pn, V((.45 * C(ph / 2), .45 * S(ph / 2), 0)), 2, 20, [("φ", "i")])
    at(f, pn, V(pol(th, ph, .62)), 11, 13, [("r", "i")])
    units = ((P, BLUE, "r", (4, -9)), ((C(th) * C(ph), C(th) * S(ph), -S(th)), ORANGE, "θ", (14, 8)), ((-S(ph), C(ph), 0), AQUA, "φ", (14, -4)))
    for u, col, nm, off in units:
        q = V(tuple(a + .40 * b for a, b in zip(P, u)))
        arr(f, pn, V(P), q, col, width=3.0)
        at(f, pn, q, off[0], off[1], [(nm, "b"), ("ˆ", "h", -0.56 * FS)], color=col)
    f.dot(pn, *V(P), INK, r=4.6)
    FIGS[f.fid] = f.render(cap(2, "Spherical coordinate <i>r</i>, <i>θ</i>, <i>φ</i>와 단위벡터. <i>θ</i>는 +<i>z</i>축에서 잰 각이고, <i>φ</i>는 <i>xy</i>평면에서 +<i>x</i>축으로부터 "
        "+<i>y</i>축 쪽으로 잰 각이다. 색 화살표는 각 좌표만 늘어날 때 점이 움직이는 방향이다. <i>z</i>축 둘레의 rotation은 점을 수평인 원 위에서 움직이므로 <i>φ</i>만 바꾼다."))


# ---------------------------------------------------------------- 그림 3
def wave_shift():
    f = Fig("gqm-wave-shift", W, 252)
    pn = Panel(24, 34, 432, 160, xmin=0, xmax=10, ymin=0, ymax=1.12)
    g = lambda u: math.exp(-(u - 3.9) ** 2 / 2.0) + .28 * math.exp(-(u - 1.9) ** 2 / .5)
    d, ph = 1.7, 6.9
    arr(f, pn, (0, 0), (10, 0), INK, width=1.2, opacity=0.7)
    line(f, pn, samp(lambda u: (u, g(u)), 0, 9.6, 160), BLUE, width=2.8)
    line(f, pn, samp(lambda u: (u, g(u - d)), 0, 9.6, 160), ORANGE, width=2.8, dash="8 5")
    h = g(ph - d)
    for u, col in ((ph - d, BLUE), (ph, ORANGE)):
        line(f, pn, [(u, 0), (u, h)], INK, width=1.2, dash="3 4", opacity=0.7)
    arr(f, pn, (ph - d + .14, h), (ph - .16, h), INK, width=1.8)
    f.dot(pn, ph - d, h, BLUE, r=5)
    f.dot(pn, ph, h, ORANGE, r=5)
    T(f, pn.sx(ph - d / 2), pn.sy(h) - 9, rich(["δ", ("φ", "i")], FS), size=FS)
    T(f, pn.sx(ph - d), pn.sy(0) + 23, rich([("φ", "i"), " " + MN + " δ", ("φ", "i")], FS), size=FS)
    T(f, pn.sx(ph), pn.sy(0) + 23, rich([("φ", "i")], FS), size=FS)
    T(f, pn.sx(3.1) - 6, pn.sy(.86) - 4, "before", size=FS, color=BLUE, weight="700", anchor="end")
    T(f, pn.sx(6.5) + 8, pn.sy(.86) - 4, "after", size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(5), pn.sy(0) + 50, "azimuthal angle", size=FS, opacity=0.85)
    FIGS[f.fid] = f.render(cap(3, "<i>z</i>축 둘레로 δ<i>φ</i>만큼 돌리기 전(파랑)과 돌린 뒤(주황 점선)의 wave function. <i>r</i>과 <i>θ</i>는 정해 두고 <i>φ</i>에 대한 개형만 그렸다. "
        "그래프는 <i>φ</i>가 늘어나는 쪽으로 옮겨지므로, 돌린 뒤 <i>φ</i>에서의 값은 돌리기 전 <i>φ</i> − δ<i>φ</i>에서의 값과 같다. 알아보기 쉽게 δ<i>φ</i>를 크게 그렸다."))


# ---------------------------------------------------------------- 그림 5
def rot(axis, p, a):
    """p 를 axis 축 둘레로 a 만큼 돌린 점 (오른손 방향)."""
    x, y, z = p
    if axis == "x":
        return (x, y * C(a) - z * S(a), z * C(a) + y * S(a))
    return (x * C(a) + z * S(a), y, z * C(a) - x * S(a))


def lx_rotation():
    f = Fig("gqm-lx-rotation", W, 530)
    V = View(az=-128, el=24)
    th, ph = rad(52), rad(48)
    P = pol(th, ph)
    f.raw('<line x1="12" y1="266" x2="468" y2="266" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    for k, axn in enumerate("xy"):
        y0 = 4 + 266 * k
        pl = Panel(2, y0, 242, 254, xmin=-1.36, xmax=1.36, ymin=-1.28, ymax=1.57)
        line(f, pl, samp(lambda t: (C(t), S(t)), 0, 2 * PI, 120), INK, width=1.2, opacity=0.5, close=True)
        line(f, pl, samp(lambda t: V((C(t), S(t), 0)), 0, 2 * PI, 120), INK, width=1.0, opacity=0.3, close=True)
        ax3(f, pl, V, (1.62, 1.50, 1.45), ((-11, 4), (12, 8), (13, 8)))
        q = V(tuple((1.62 if axn == "x" else 1.50) * c for c in ((1, 0, 0) if axn == "x" else (0, 1, 0))))
        arr(f, pl, V(O3), q, AQUA, width=3.0)
        ring = samp(lambda t: V(rot(axn, P, t)), 0, 2 * PI, 120)
        line(f, pl, ring, INK, width=1.0, opacity=0.45, dash="3 4", close=True)
        line(f, pl, samp(lambda t: V(rot(axn, P, t)), 0.06, .62, 24), ORANGE, width=2.4, arrow=True, dash="5 3")
        line(f, pl, samp(lambda t: V(rot(axn, P, -t)), 0.06, .62, 24), BLUE, width=3.0, arrow=True)
        f.dot(pl, *V(P), INK, r=4.6)
        # 오른쪽: P 에서의 접평면. 오른쪽 = φ 가 느는 방향, 아래쪽 = θ 가 느는 방향
        e = 1e-6
        Q = rot(axn, P, -e)
        dth = (math.acos(Q[2]) - th) / e
        dph = (math.atan2(Q[1], Q[0]) - ph) / e
        want = (S(ph), C(th) / S(th) * C(ph)) if axn == "x" else (-C(ph), C(th) / S(th) * S(ph))
        assert abs(dth - want[0]) < 1e-5 and abs(dph - want[1]) < 1e-5
        pr = Panel(264, y0 + 10, 208, 236, xmin=-1.04, xmax=1.04, ymin=-1.18, ymax=1.18)
        a, b = S(th) * dph, -dth                      # 화면의 오른쪽, 위쪽 성분
        for p2, nm, off in (((.98, 0), "φ", (-6, -9 if axn == "x" else 20)), ((0, -1.08), "θ", (-13, 2))):
            arr(f, pr, (-.98 * (p2[0] > 0), 1.0 * (p2[1] < 0)), p2, INK, width=1.1, opacity=0.5)
            at(f, pr, p2, off[0], off[1], [(nm, "i")])
        arr(f, pr, (0, 0), (-a, -b), ORANGE, width=2.2, dash="5 3")
        line(f, pr, [(a, 0), (a, b)], BLUE, width=1.4, dash="4 4", opacity=0.9)
        line(f, pr, [(0, b), (a, b)], BLUE, width=1.4, dash="4 4", opacity=0.9)
        arr(f, pr, (0, 0), (a, b), BLUE, width=3.2)
        f.dot(pr, 0, 0, INK, r=4.6)
        tt = "sin" if axn == "x" else "cos"
        oth = "cos" if axn == "x" else "sin"
        T(f, pr.sx(a) + 7, pr.sy(b / 2) + 5, rich([tt + " ", ("φ", "i")], FS), size=FS, color=BLUE, anchor="start")
        T(f, pr.sx(0) + 8, pr.sy(b) + (20 if b < 0 else -9), rich(["cos ", ("θ", "i"), " " + oth + " ", ("φ", "i")], FS), size=FS, color=BLUE, anchor="start")
    FIGS[f.fid] = f.render(cap(5, "<i>x</i>축 회전(위)과 <i>y</i>축 회전(아래)에서 변하는 <i>θ</i>와 <i>φ</i>. 주황 점선은 ket을 돌릴 때 점이 실제로 움직이는 방향이고, "
        "파란 화살표는 wave function의 좌표가 움직이는 반대 방향이다. 오른쪽은 같은 점을 구의 바깥에서 본 것으로, 오른쪽이 <i>φ</i>가 늘어나는 방향, 아래쪽이 <i>θ</i>가 늘어나는 방향이다. "
        "파란 화살표 옆의 식은 두 방향으로 움직인 거리를 <i>r</i>과 회전각으로 나눈 값이다. 이 점에서 파란 화살표를 따라가면 <i>θ</i>는 <i>x</i>축 회전에서 늘어나고 <i>y</i>축 회전에서 줄어든다."))


# ---------------------------------------------------------------- 그림 6 (Problem 3.21)
def p3_21():
    f = Fig("gqm-p3-21", W, 262)
    a0, d = rad(18), rad(52)
    for k, (nm, R, col, b0) in enumerate((("x", 1.0, BLUE, a0), ("p", .74, ORANGE, rad(68)))):
        pn = Panel(6 + 238 * k, 8, 230, 246, xmin=-1.15, xmax=1.35, ymin=-1.22, ymax=1.45)
        arr(f, pn, (-1.12, 0), (1.24, 0), INK, width=1.1, opacity=0.55)
        arr(f, pn, (0, -1.12), (0, 1.27), INK, width=1.1, opacity=0.55)
        for q, s_, off in (((1.24, 0), "x", (4, 20)), ((0, 1.27), "y", (14, 6))):
            at(f, pn, q, off[0], off[1], [(nm, "i"), (s_, "i_")] if nm == "p" else [(s_, "i")])
        line(f, pn, samp(lambda t: (R * C(t), R * S(t)), 0, 2 * PI, 120), INK, width=1.1, opacity=0.5, dash="4 4", close=True)
        arr(f, pn, (0, 0), (R * C(b0), R * S(b0)), col, width=2.2, dash="6 4", opacity=0.85)
        arr(f, pn, (0, 0), (R * C(b0 + d), R * S(b0 + d)), col, width=3.2)
        line(f, pn, samp(lambda t: (.42 * C(t), .42 * S(t)), b0 + .06, b0 + d - .06, 24), INK, width=1.8, arrow=True)
        m = b0 + d / 2
        at(f, pn, (.60 * C(m), .60 * S(m)), 0, 5, [("φ", "i")])
        at(f, pn, (R * C(b0 + d), R * S(b0 + d)), 2 if k == 0 else -8, -9, [(nm, "b")], color=col, anchor="start" if k == 0 else "end")
    FIGS[f.fid] = f.render(cap(6, "<i>z</i>축 둘레로 돌리기 전(점선)과 돌린 뒤(실선)의 <b>x</b>와 <b>p</b>. <i>z</i>축 위에서 내려다보았다. 두 벡터의 성분은 달라지지만 길이는 그대로이다. "
        "Commutator가 0이라는 결과는 이 사실을 operator로 나타낸 것이다."))


# ---------------------------------------------------------------- 그림 7 (Problem 3.22)
def p3_22():
    f = Fig("gqm-p3-22", W, 282)
    V = View(az=-112, el=22)
    th, ph = rad(52), rad(60)
    P, F = pol(th, ph), (S(th) * C(ph), S(th) * S(ph), 0.0)
    t3 = (-S(ph), C(ph), 0.0)
    pn = Panel(2, 6, 236, 268, xmin=-1.18, xmax=1.18, ymin=-1.0, ymax=1.66)
    ax3(f, pn, V, (1.75, 1.12, 1.35), ((-11, 4), (3, 20), (13, 8)))
    line(f, pn, samp(lambda t: V((S(th) * C(t), S(th) * S(t), C(th))), 0, 2 * PI, 120), INK, width=1.1, opacity=0.5, close=True)
    line(f, pn, [V(O3), V(F), V(P)], INK, width=1.2, opacity=0.65, dash="4 4")
    line(f, pn, [V((0, 0, C(th))), V(P)], AQUA, width=2.2)
    arr(f, pn, V(O3), V(tuple(.97 * c for c in P)), INK, width=2.4)
    arr(f, pn, V(P), V(tuple(a + .55 * b for a, b in zip(P, t3))), ORANGE, width=3.2)
    line(f, pn, samp(lambda t: V((.4 * C(t), .4 * S(t), 0)), 0, ph, 24), INK, width=1.6, arrow=True)
    at(f, pn, V((.4 * C(ph / 2), .4 * S(ph / 2), 0)), 2, 19, [("φ", "i")])
    at(f, pn, V(tuple(.5 * c for c in P)), 13, 12, [("r", "i")])
    at(f, pn, V((0, 0, C(th))), -8, 0, [("r", "i"), " sin ", ("θ", "i")], color=AQUA, anchor="end")
    f.dot(pn, *V(P), INK, r=4.6)
    # 오른쪽: 위에서 내려다본 xy 평면. 접선 (−y′, x′)
    pr = Panel(250, 20, 224, 240, xmin=-.22, xmax=1.46, ymin=-.22, ymax=1.58)
    arr(f, pr, (-.18, 0), (1.38, 0), INK, width=1.2, opacity=0.65)
    arr(f, pr, (0, -.18), (0, 1.48), INK, width=1.2, opacity=0.65)
    at(f, pr, (1.38, 0), 2, 20, [("x", "i")])
    at(f, pr, (0, 1.48), 14, 6, [("y", "i")])
    a = rad(33)
    q = (C(a), S(a))
    line(f, pr, samp(lambda t: (C(t), S(t)), -.16, PI / 2 + .16, 60), INK, width=1.1, opacity=0.5)
    line(f, pr, [(0, 0), q], AQUA, width=2.2)
    k = .85
    e = (q[0] - k * q[1], q[1] + k * q[0])
    line(f, pr, [q, (q[0], e[1]), e], INK, width=1.3, opacity=0.8, dash="4 4")
    arr(f, pr, q, e, ORANGE, width=3.2)
    f.dot(pr, *q, INK, r=4.6)
    at(f, pr, q, 11, 3, ["(", ("x", "i"), "′, ", ("y", "i"), "′)"], anchor="start")
    at(f, pr, (q[0], (q[1] + e[1]) / 2), 7, 5, [("x", "i"), "′"], color=ORANGE, anchor="start")
    at(f, pr, ((q[0] + e[0]) / 2, e[1]), 0, -8, [MN, ("y", "i"), "′"], color=ORANGE)
    FIGS[f.fid] = f.render(cap(7, "<i>r</i>과 <i>θ</i>를 정해 두고 <i>φ</i>만 늘릴 때 점이 움직이는 방향(주황). 왼쪽에서 이 점은 반지름이 <i>r</i> sin <i>θ</i>인 수평인 원을 따라 움직인다. "
        "오른쪽은 <i>z</i>축 위에서 내려다본 것이고, 접선의 <i>x</i> 성분과 <i>y</i> 성분은 −<i>y</i>′과 <i>x</i>′에 비례한다."))


spherical_coords()
wave_shift()
lx_rotation()
p3_21()
p3_22()

if __name__ == "__main__":
    main(FIGS, "10")
