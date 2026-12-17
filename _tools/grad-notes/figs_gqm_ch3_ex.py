# -*- coding: utf-8 -*-
"""대학원 QM Chapter 3 연습문제의 그림.

    gqm-p3-2    그림 1  Problem 3.2   Bloch sphere 와 y 성분
    gqm-p3-6    그림 2  Problem 3.6   세 인수가 세 level 을 하나씩 지운다
    gqm-p3-10   그림 3  Problem 3.10  차례로 돌린 rotation 과 한 번에 돌린 rotation
    gqm-p3-19   그림 4  Problem 3.19  한 칸 내려갔다 올라오는 계단
    gqm-p3-20   그림 5  Problem 3.20  eigenstate 의 세 성분
    gqm-p3-21   그림 6  Problem 3.21  돌려도 길이가 같은 벡터
    gqm-p3-22   그림 7  Problem 3.22  spherical coordinate 와 φ 방향의 접선

모두 figs_gqm07 … 10.py 에 있던 것을 번호만 바꾸어 옮겼다. 회전은 모두 active rotation 이다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI, C, S = math.pi, math.cos, math.sin
MN = "−"
rad = math.radians
O3 = (0.0, 0.0, 0.0)


def spin_dir(cp, cm):
    """spinor (c₊, c₋) 의 ⟨σ⟩."""
    z = cp.conjugate() * cm
    return (2 * z.real, 2 * z.imag, abs(cp) ** 2 - abs(cm) ** 2)


def up(beta, alpha):
    """식 (3.70)."""
    return (math.cos(beta / 2) * cmath.exp(-0.5j * alpha), math.sin(beta / 2) * cmath.exp(0.5j * alpha))


def sph(V, f, pl, circles=True):
    """단위구의 윤곽과, 보이는 쪽의 큰 원 두 개."""
    n = (-V.sa * V.ce, -V.ca * V.ce, V.se)
    circ = samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120)
    area(f, pl, circ, INK, op=0.06)
    line(f, pl, circ, INK, width=1.1, opacity=0.4, close=True)
    for fn in (lambda t: (math.cos(t), math.sin(t), 0), lambda t: (0, math.cos(t), math.sin(t))):
        run = []
        for p in samp(fn, -math.pi, math.pi, 240) + [None]:
            if p and sum(a * b for a, b in zip(p, n)) > 0:
                run.append(V(p))
            else:
                if len(run) > 1:
                    line(f, pl, run, INK, width=1.0, opacity=0.35)
                run = []


def turn(n, t, p):
    """단위벡터 n 둘레로 오른손 방향으로 t 만큼 돌린 벡터 (Rodrigues)."""
    c, s = math.cos(t), math.sin(t)
    nxp = (n[1] * p[2] - n[2] * p[1], n[2] * p[0] - n[0] * p[2], n[0] * p[1] - n[1] * p[0])
    d = sum(a * b for a, b in zip(n, p))
    return tuple(c * p[k] + s * nxp[k] + (1 - c) * d * n[k] for k in range(3))


def sg(v):
    return str(v).replace("-", MN)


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


# ---------------------------------------------------------------- 그림 1 (Problem 3.2)
def p3_2():
    f = Fig("gqm-p3-2", W, 340)
    b, a = math.pi / 3, math.pi / 3
    n = spin_dir(*up(b, a))
    assert abs(n[1] - 0.75) < 1e-12
    V = View(az=-118, el=20)
    pl = Panel(4, 32, 224, 224, xmin=-1.30, xmax=1.42, ymin=-1.30, ymax=1.42)
    sph(V, f, pl)
    O = V((0, 0, 0))
    line(f, pl, [V((0, -1, 0)), O], INK, width=1.1, opacity=0.45, dash="4 4")
    for nm, v, k, off in (("x", (1, 0, 0), 1.7, (-9, 12)), ("y", (0, 1, 0), 1.42, (2, -10)), ("z", (0, 0, 1), 1.36, (13, 8))):
        q = V(tuple(k * c for c in v))
        line(f, pl, [O, V(v)], INK, width=1.0, opacity=0.4, dash="4 4")
        arr(f, pl, V(v), q, INK, width=1.2, opacity=0.75)
        p = pl.p(*q)
        T(f, p[0] + off[0], p[1] + off[1], rich([(nm, "i")], FS), size=FS)
    line(f, pl, [V(n), V((0, n[1], 0))], INK, width=1.3, opacity=0.8, dash="4 4")
    arr(f, pl, O, V((0, n[1], 0)), ORANGE, width=3.0)
    arr(f, pl, O, V(tuple(0.98 * c for c in n)), BLUE, width=3.0)
    p = pl.p(*V(n))
    T(f, p[0] + 12, p[1] - 8, rich([("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, color=BLUE)
    for s_, off in ((1, (0, 0)), (-1, (0, 0))):
        f.dot(pl, *V((0, s_, 0)), AQUA, r=4.6)

    # 오른쪽: y 축과 n̂ 을 포함하는 평면
    R = 84
    pr = Panel(264, 52, 2.3 * R, 2.3 * R, xmin=-1.15, xmax=1.15, ymin=-1.15, ymax=1.15)
    f.raw('<line x1="246" y1="30" x2="246" y2="326" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    th = math.acos(n[1])
    q = (math.cos(th), math.sin(th))
    line(f, pr, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120), INK, width=1.1, opacity=0.45, close=True)
    line(f, pr, [(-1, 0), (1, 0)], INK, width=1.1, opacity=0.6)
    line(f, pr, [q, (q[0], 0)], INK, width=1.3, opacity=0.8, dash="4 4")
    arr(f, pr, (0, 0), (q[0], 0), ORANGE, width=3.0)
    arr(f, pr, (0, 0), (0.98 * q[0], 0.98 * q[1]), BLUE, width=3.0)
    line(f, pr, samp(lambda t: (0.34 * math.cos(t), 0.34 * math.sin(t)), 0, th, 20), INK, width=1.3)
    T(f, pr.sx(0.46), pr.sy(0.15), rich([("θ", "i")], FS), size=FS)
    T(f, pr.sx(q[0]) + 12, pr.sy(q[1]) - 6, rich([("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, color=BLUE)
    T(f, pr.sx(q[0] / 2), pr.sy(0) + 20, rich(sub("n", "y"), FS), size=FS, color=ORANGE, weight="700")
    for s_ in (1, -1):
        f.dot(pr, s_, 0, AQUA, r=4.6)
    # 확률 눈금
    yr = 284
    f.raw('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (pr.sx(-1), yr, pr.sx(1), yr, INK))
    for u, nm in ((-1, "0"), (0, "½"), (1, "1")):
        f.raw('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (pr.sx(u), yr - 5, pr.sx(u), yr + 5, INK))
        T(f, pr.sx(u), yr + 23, nm, size=FS)
    f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.6"/>'
          % (pr.sx(q[0]), pr.sy(0) + 6, pr.sx(q[0]), yr, ORANGE))
    f.raw('<circle cx="%.1f" cy="%d" r="5" fill="%s"/>' % (pr.sx(q[0]), yr, ORANGE))
    T(f, pr.sx(0), yr + 46, rich([("P", "i"), " = (1 + ", ("n", "i"), ("y", "i_"), ") / 2"], FS), size=FS, color=ORANGE, weight="700")
    T(f, 112, 290, rich(["● ", ("±y", "i"), ":  (1, ±", ("i", "i"), ") / √2"], FS), size=FS, color=AQUA, weight="700")
    T(f, 112, 330, "Bloch sphere", size=FS, opacity=0.9)
    T(f, pr.sx(0), 30, rich(["plane of ", ("y", "i"), " and ", ("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(1, "Problem 3.2의 확률을 Bloch sphere에서 읽는 방법. 왼쪽의 초록 점은 <i>σ<sub>y</sub></i>의 두 eigenvector가 놓인 "
        "+<i>y</i>와 −<i>y</i>이다. 오른쪽은 <i>y</i>축과 <b>n̂</b>을 포함하는 평면이다. <b>n̂</b>을 <i>y</i>축에 내린 자리가 −1에서 1까지 "
        "움직일 때 확률은 0에서 1까지 고르게 커진다. 그림의 <b>n̂</b>에서는 <i>n<sub>y</sub></i> = 0.75이고 <i>P</i> = 0.875이다."))


# ---------------------------------------------------------------- 그림 2 (Problem 3.6)
def p3_6():
    f = Fig("gqm-p3-6", W, 236)
    xs, ys = (150, 258, 376), (74, 128, 182)
    Sz = [("S", "i"), ("z", "i_")]
    for x, nm in zip(xs, (Sz, Sz + [" + ħ"], Sz + [" " + MN + " ħ"])):
        T(f, x, 32, rich(nm, FS), size=FS, weight="700")
    f.raw('<line x1="20" y1="44" x2="460" y2="44" stroke="currentColor" opacity="0.45"/>')
    vals = {1: ("ħ", "2ħ", "0"), 0: ("0", "ħ", MN + "ħ"), -1: (MN + "ħ", "0", MN + "2ħ")}
    for m, y in zip((1, 0, -1), ys):
        T(f, 58, y + 5.5, rich([("m", "i"), " = " + sg(m)], FS), size=FS)
        for x, v in zip(xs, vals[m]):
            z = v == "0"
            f.raw('<rect x="%g" y="%g" width="72" height="38" rx="7" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="1.3" stroke-opacity="%s"/>'
                  % (x - 36, y - 19, ORANGE if z else "none", "0.28" if z else "0", ORANGE if z else "currentColor", "1" if z else "0.4"))
            T(f, x, y + 5.5, v, size=FS, weight="700" if z else "500")
        for x in (204, 317):
            T(f, x, y + 5.5, "×", size=FS, opacity=0.8)
        T(f, 448, y + 5.5, "= 0", size=FS)
    FIGS[f.fid] = f.render(cap(2, "세 인수가 |1, <i>m</i>⟩에 작용할 때 곱해지는 수. 어느 <i>m</i>에서나 세 수 가운데 하나가 0이므로 곱은 0이다."))


# ---------------------------------------------------------------- 그림 3 (Problem 3.10)
AZ, EL, TH, PH = -144, 20, 60, 30   # 세 호와 한 호가 모두 앞면에 놓이는 방향과 출발점


def p3_10():
    f = Fig("gqm-p3-10", W, 340)
    al, be, ga = (math.radians(q) for q in (45, 90, 45))
    th = 2 * math.acos(math.cos((al + ga) / 2) * math.cos(be / 2))
    s = math.sin(th / 2)
    n = (-math.sin((al - ga) / 2) * math.sin(be / 2) / s, math.cos((al - ga) / 2) * math.sin(be / 2) / s,
         math.sin((al + ga) / 2) * math.cos(be / 2) / s)
    ez, ey = (0, 0, 1), (0, 1, 0)
    t0, p0 = math.radians(TH), math.radians(PH)
    A = (math.sin(t0) * math.cos(p0), math.sin(t0) * math.sin(p0), math.cos(t0))
    P1 = turn(ez, ga, A)
    P2 = turn(ey, be, P1)
    B = turn(ez, al, P2)
    assert abs(th - 2 * math.pi / 3) < 1e-12 and max(abs(a - b) for a, b in zip(B, turn(n, th, A))) < 1e-12
    V = View(az=AZ, el=EL)
    nv = (-V.sa * V.ce, -V.ca * V.ce, V.se)
    vis = lambda p: sum(a * b for a, b in zip(p, nv))
    f.raw('<line x1="240" y1="20" x2="240" y2="316" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    for x0, left in ((2, True), (244, False)):
        pl = Panel(x0, 30, 234, 234, xmin=-1.30, xmax=1.36, ymin=-1.26, ymax=1.40)
        circ = samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120)
        area(f, pl, circ, INK, op=0.06)
        line(f, pl, circ, INK, width=1.1, opacity=0.4, close=True)
        run = []
        for p in samp(lambda t: (math.cos(t), math.sin(t), 0), -math.pi, math.pi, 240) + [None]:
            if p and vis(p) > 0:
                run.append(V(p))
            else:
                if len(run) > 1:
                    line(f, pl, run, INK, width=1.0, opacity=0.3)
                run = []
        for nm, v, k, off in (("x", (1, 0, 0), 1.42, (-8, 12)), ("y", (0, 1, 0), 1.50, (8, 12)), ("z", (0, 0, 1), 1.38, (13, 8))):
            q = V(tuple(k * c for c in v))
            line(f, pl, [V((0, 0, 0)), V(v)], INK, width=1.0, opacity=0.3, dash="4 4")
            arr(f, pl, V(v), q, INK, width=1.2, opacity=0.7)
            p = pl.p(*q)
            T(f, p[0] + off[0], p[1] + off[1], rich([(nm, "i")], FS), size=FS)
        if left:
            for ax, t, p, col in ((ez, ga, A, BLUE), (ey, be, P1, ORANGE), (ez, al, P2, AQUA)):
                pts = samp(lambda u: turn(ax, u, p), 0, t, 60)
                assert min(map(vis, pts)) > 0
                line(f, pl, [V(q) for q in (pts[:-5] if col == AQUA else pts)], col, width=2.6, arrow=True)
        else:
            pts = samp(lambda u: turn(n, u, A), 0, th, 80)
            assert min(map(vis, pts)) > 0
            line(f, pl, [V(q) for q in pts[:-4]], INK, width=2.6, arrow=True)
            arr(f, pl, V((0, 0, 0)), V(tuple(1.36 * c for c in n)), INK, width=2.2, dash="6 4")
            p = pl.p(*V(tuple(1.36 * c for c in n)))
            T(f, p[0] + 12, p[1] + 2, rich([("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS)
        for q, nm in ((A, "A"), (B, "B")):
            f.dot(pl, *V(q), INK, r=5)
            LAB = {"A": (-14, 5), "B": (-2, 23)}[nm]
            p = pl.p(*V(q))
            T(f, p[0] + LAB[0], p[1] + LAB[1], nm, size=FS, weight="700")
    y = 290
    T(f, 14, y, rich(["1. ", ("γ", "i"), " = 45° about ", ("z", "i")], FS), size=FS, color=BLUE, weight="700", anchor="start")
    T(f, 14, y + 20, rich(["2. ", ("β", "i"), " = 90° about ", ("y", "i")], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, 14, y + 40, rich(["3. ", ("α", "i"), " = 45° about ", ("z", "i")], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, 361, y + 20, rich([("θ", "i"), " = 120° about ", ("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, weight="700")
    FIGS[f.fid] = f.render(cap(3, "<i>α</i> = <i>γ</i> = 45°, <i>β</i> = 90°인 rotation이 구면 위의 점 A를 옮기는 길. 왼쪽은 <i>z</i>축, <i>y</i>축, "
        "<i>z</i>축 둘레로 차례로 돌린 것이고, 오른쪽은 <b>n̂</b> 둘레로 120°만큼 한 번에 돌린 것이다. 지나는 길은 다르지만 도착하는 점 B는 같다."))


# ---------------------------------------------------------------- 그림 4 (Problem 3.19)
def p3_19():
    f = Fig("gqm-p3-19", W, 190)
    U = Panel(0, 0, W, 190, xmin=0, xmax=W, ymin=190, ymax=0)
    for y, parts in ((42, ["|", ("j", "i"), ", ", ("m", "i"), "⟩"]), (150, ["|", ("j", "i"), ", ", ("m", "i"), " " + MN + " 1⟩"])):
        line(f, U, [(110, y), (360, y)], INK, width=2.8)
        T(f, 372, y + 5.5, rich(parts, FS), size=FS, anchor="start")
    arr(f, U, (170, 49), (170, 142), BLUE, width=2.4)
    arr(f, U, (300, 143), (300, 50), ORANGE, width=2.4)
    T(f, 158, 101, rich([("J", "i"), (MN, "_")], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, 182, 101, rich([("c", "i"), (MN, "_")], FS), size=FS, color=BLUE, anchor="start")
    T(f, 288, 101, rich([("c", "i"), (MN, "_"), "*"], FS), size=FS, color=ORANGE, anchor="end")
    T(f, 312, 101, rich([("J", "i"), ("+", "_")], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    FIGS[f.fid] = f.render(cap(4, "<i>J</i><sub>−</sub>로 한 칸 내려갔다가 <i>J</i><sub>+</sub>로 되돌아오면 처음의 state에 |<i>c</i><sub>−</sub>|<sup>2</sup>이 곱해진다. "
        "이 값을 (a)의 식으로 구한다."))


# ---------------------------------------------------------------- 그림 5 (Problem 3.20)
def p3_20():
    f = Fig("gqm-p3-20", W, 250)
    for k, (title, vals, col) in enumerate(((["eigenvalue ±ħ"], (0.25, 0.5, 0.25), BLUE), (["eigenvalue 0"], (0.5, 0, 0.5), ORANGE))):
        pn = Panel(52 + k * 218, 44, 190, 150, xmin=-0.6, xmax=2.6, ymin=0, ymax=0.58)
        for v, nm in ((0.25, "1/4"), (0.5, "1/2")):
            line(f, pn, [(-0.6, v), (2.6, v)], INK, width=0.8, opacity=0.25)
            if k == 0:
                T(f, pn.sx(-0.6) - 8, pn.sy(v) + 5.5, nm, size=FS, anchor="end", opacity=0.85)
        for i, v in enumerate(vals):
            if v:
                line(f, pn, [(i - .3, 0), (i - .3, v), (i + .3, v), (i + .3, 0)], col, width=1.4, fill=col, fill_op=0.5, close=True)
            else:
                T(f, pn.sx(i), pn.sy(0) - 8, "0", size=FS, color=col, weight="700")
            T(f, pn.sx(i), pn.sy(0) + 22, ("|+⟩", "|0⟩", "|" + MN + "⟩")[i], size=FS)
        line(f, pn, [(-0.6, 0), (2.6, 0)], INK, width=1.3, opacity=0.75)
        T(f, pn.sx(1), 26, title[0], size=FS, color=col, weight="700")
    FIGS[f.fid] = f.render(cap(5, "<i>J</i><sub>x</sub>와 <i>J</i><sub>y</sub>의 eigenstate에서 세 성분의 절댓값을 제곱한 것. "
        "두 operator의 막대는 똑같고, 성분의 부호와 <i>i</i>만 다르다."))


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


for fn in (p3_2, p3_6, p3_10, p3_19, p3_20, p3_21, p3_22):
    fn()

if __name__ == "__main__":
    main(FIGS, "ch3-ex")
