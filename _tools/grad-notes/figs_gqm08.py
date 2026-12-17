# -*- coding: utf-8 -*-
"""대학원 QM 08편 — SO(3)와 SU(2) 의 그림.

    (그림 1, 2 는 강의 13 p.3, 그림 3 은 강의 13 p.5 캡처)
    gqm-su2-cover  그림 4  마주 보는 U 와 −U 가 한 R 로 가는 대응

회전은 모두 active rotation 이고, 자리는 matrix 로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}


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


su2_cover()

if __name__ == "__main__":
    main(FIGS, "08")