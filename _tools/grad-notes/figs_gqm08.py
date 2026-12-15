# -*- coding: utf-8 -*-
"""대학원 QM 08편 — SO(3)와 SU(2) 의 그림.

    (그림 1, 2 는 강의 13 p.3, 그림 3 은 강의 13 p.5 캡처)
    gqm-su2-cover  그림 4  마주 보는 U 와 −U 가 한 R 로 가는 대응
    gqm-p3-10      그림 5  Problem 3.10 — 차례로 돌린 rotation 과 한 번에 돌린 rotation

회전은 모두 active rotation 이고, 자리는 matrix 로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}


def turn(n, t, p):
    """단위벡터 n 둘레로 오른손 방향으로 t 만큼 돌린 벡터 (Rodrigues)."""
    c, s = math.cos(t), math.sin(t)
    nxp = (n[1] * p[2] - n[2] * p[1], n[2] * p[0] - n[0] * p[2], n[0] * p[1] - n[1] * p[0])
    d = sum(a * b for a, b in zip(n, p))
    return tuple(c * p[k] + s * nxp[k] + (1 - c) * d * n[k] for k in range(3))


# ---------------------------------------------------------------- 그림 4
def su2_cover():
    f = Fig("gqm-su2-cover", W, 330)
    r = 84
    circ = lambda R, a, b, n=80: samp(lambda t: (R * math.cos(t), R * math.sin(t)), a, b, n)
    L = Panel(118 - 1.3 * r, 166 - 1.3 * r, 2.6 * r, 2.6 * r, xmin=-1.3, xmax=1.3, ymin=-1.3, ymax=1.3)
    Rr = Panel(366 - 1.3 * r, 166 - 1.3 * r, 2.6 * r, 2.6 * r, xmin=-1.3, xmax=1.3, ymin=-1.3, ymax=1.3)
    pi = math.pi
    for pn in (L, Rr):
        line(f, pn, [(-1.12, 0), (1.12, 0)], INK, width=1.0, opacity=0.3)
        line(f, pn, [(0, -1.12), (0, 1.12)], INK, width=1.0, opacity=0.3)
    # 왼쪽: U = cos(φ/2) − iσ·n̂ sin(φ/2) 를 (cos(φ/2), sin(φ/2)) 에 찍는다
    line(f, L, circ(1, 0, pi), BLUE, width=3.0)
    line(f, L, circ(1, pi, 2 * pi), ORANGE, width=3.0)
    # 오른쪽: 회전각 φ. 두 바퀴를 조금 벌려 그린다
    line(f, Rr, circ(1.035, 0, 2 * pi), BLUE, width=2.8)
    line(f, Rr, circ(0.965, 0, 2 * pi), ORANGE, width=2.8)
    for pn, R, a, col in ((L, 1, 0.80 * pi, BLUE), (L, 1, 1.80 * pi, ORANGE), (Rr, 1.035, 1.45 * pi, BLUE), (Rr, 0.965, 1.62 * pi, ORANGE)):
        line(f, pn, circ(R, a - 0.05, a, 4), col, width=2.8, arrow=True)
    phi = math.radians(110)
    u = (math.cos(phi / 2), math.sin(phi / 2))
    v = (math.cos(phi / 2 + pi), math.sin(phi / 2 + pi))       # φ + 2π
    q = (math.cos(phi), math.sin(phi))
    assert abs(u[0] + v[0]) < 1e-12 and abs(math.cos(phi + 2 * pi) - q[0]) < 1e-12
    line(f, L, [u, v], INK, width=1.3, opacity=0.8, dash="5 4")
    P = lambda pn, p: (pn.sx(p[0]), pn.sy(p[1]))
    (x1, y1), (x2, y2), (x3, y3) = P(L, u), P(L, v), P(Rr, q)
    arrow(f, "M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" % (x1 + 8, y1 - 4, x1 + 60, y1 - 34, x3 - 70, y3 - 34, x3 - 8, y3 - 6), INK, width=1.6, opacity=0.9)
    arrow(f, "M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" % (x2 + 9, y2 - 2, x2 + 90, y2 - 10, x3 - 100, y3 + 84, x3 - 9, y3 + 5), INK, width=1.6, opacity=0.9)
    f.dot(L, *u, BLUE, r=6)
    f.dot(L, *v, ORANGE, r=6)
    f.dot(Rr, *q, AQUA, r=7)
    f.dot(L, 1, 0, INK, r=4)
    f.dot(L, -1, 0, INK, r=4)
    f.dot(Rr, 1, 0, INK, r=4)
    T(f, x1 - 15, y1 + 14, rich([("U", "i")], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, x2 - 8, y2 + 20, rich(["−", ("U", "i")], FS), size=FS, color=ORANGE, weight="700", anchor="end")
    T(f, x3 + 14, y3 + 24, rich([("R", "i")], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, L.sx(1) + 8, L.sy(0) - 8, "1", size=FS, anchor="start")
    T(f, L.sx(-1) - 6, L.sy(0) - 8, "−1", size=FS, anchor="end")
    T(f, Rr.sx(1) + 10, Rr.sy(0) - 8, "1", size=FS, anchor="start")
    T(f, 118, 26, "SU(2)", size=FS, weight="700")
    T(f, 366, 26, "SO(3)", size=FS, weight="700")
    T(f, 118, 292, rich(["angle ", ("φ", "i"), "/2"], FS), size=FS, opacity=0.9)
    T(f, 366, 292, rich(["angle ", ("φ", "i")], FS), size=FS, opacity=0.9)
    T(f, 150, 320, rich([("φ", "i"), ": 0 → 2π"], FS), size=FS, color=BLUE, weight="700")
    T(f, 330, 320, rich([("φ", "i"), ": 2π → 4π"], FS), size=FS, color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(4, "축 <b>n̂</b>을 정해 놓고 회전각 <i>φ</i>를 0에서 4π까지 늘릴 때의 두 matrix. 왼쪽은 "
        "<i>U</i> = cos(<i>φ</i>/2) − <i>i</i><b>σ</b>·<b>n̂</b> sin(<i>φ</i>/2)를 점 (cos(<i>φ</i>/2), sin(<i>φ</i>/2))로, 오른쪽은 <i>R</i>을 "
        "점 (cos <i>φ</i>, sin <i>φ</i>)로 나타냈다. 왼쪽에서 한 바퀴 도는 동안 오른쪽에서는 두 바퀴를 돈다. 오른쪽의 두 원은 같은 원인데 "
        "구별하려고 조금 벌려 그렸다. 마주 보는 <i>U</i>와 −<i>U</i>는 같은 <i>R</i>로 간다."))


# ---------------------------------------------------------------- 그림 5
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
    FIGS[f.fid] = f.render(cap(5, "<i>α</i> = <i>γ</i> = 45°, <i>β</i> = 90°인 rotation이 구면 위의 점 A를 옮기는 길. 왼쪽은 <i>z</i>축, <i>y</i>축, "
        "<i>z</i>축 둘레로 차례로 돌린 것이고, 오른쪽은 <b>n̂</b> 둘레로 120°만큼 한 번에 돌린 것이다. 지나는 길은 다르지만 도착하는 점 B는 같다."))


su2_cover()
p3_10()

if __name__ == "__main__":
    main(FIGS, "08")