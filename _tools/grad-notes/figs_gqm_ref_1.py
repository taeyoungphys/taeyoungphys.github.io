# -*- coding: utf-8 -*-
"""대학원 QM 참고 문제 1 의 그림.

    gqm-r1-3      그림 1  문제 3 풀이 2. xy 평면에서 도는 ⟨S⟩와 두 성분의 시간 변화

곡선은 ⟨S_x⟩ = (ħ/2) cos ωt, ⟨S_y⟩ = (ħ/2) sin ωt 로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판


def mean(i):
    return ["⟨", ("S", "i"), (i, "i_"), "⟩"]


def precession():
    f = Fig("gqm-r1-3", W, 262)
    r, th = 70.0, math.pi / 3
    pl = Panel(12, 48, 3.1 * r, 2.6 * r, xmin=-1.2, xmax=1.9, ymin=-1.3, ymax=1.3)
    arr(f, pl, (-1.2, 0), (1.62, 0), INK, width=1.1, opacity=0.6)
    arr(f, pl, (0, -1.25), (0, 1.3), INK, width=1.1, opacity=0.6)
    T(f, pl.sx(1.34), pl.sy(0) + 22, rich(mean("x"), FS), size=FS)
    T(f, pl.sx(0) - 10, pl.sy(1.3) + 10, rich(mean("y"), FS), size=FS, anchor="end")
    line(f, pl, samp(lambda a: (math.cos(a), math.sin(a)), 0, 2 * math.pi, 90), INK, width=1.3, dash="5 4", opacity=0.7)
    c, s = math.cos(th), math.sin(th)
    line(f, pl, [(c, 0), (c, s)], BLUE, width=1.5, dash="3 4")
    line(f, pl, [(0, s), (c, s)], ORANGE, width=1.5, dash="3 4")
    line(f, pl, [(0, 0), (c, 0)], BLUE, width=4)
    line(f, pl, [(0, 0), (0, s)], ORANGE, width=4)
    arr(f, pl, (0, 0), (c, s), INK, width=2.6)
    line(f, pl, samp(lambda a: (.34 * math.cos(a), .34 * math.sin(a)), 0, th, 24), INK, width=1.3)
    T(f, pl.sx(.47), pl.sy(.17), rich([("ωt", "i")], FS), size=FS, anchor="start")
    T(f, pl.sx(c) + 8, pl.sy(s) - 6, rich(["⟨", ("S", "b"), "⟩"], FS), size=FS, anchor="start", weight="700")

    pn = Panel(276, 62, 168, 2 * r, xmin=0, xmax=2 * math.pi, ymin=-1, ymax=1)
    arr(f, pn, (0, 0), (2 * math.pi * 1.12, 0), INK, width=1.1, opacity=0.7)
    arr(f, pn, (0, -1.1), (0, 1.25), INK, width=1.1, opacity=0.7)
    line(f, pn, samp(lambda a: (a, math.cos(a)), 0, 2 * math.pi, 90), BLUE, width=2.6)
    line(f, pn, samp(lambda a: (a, math.sin(a)), 0, 2 * math.pi, 90), ORANGE, width=2.6)
    for v, name in ((1, "ħ/2"), (-1, "−ħ/2")):
        line(f, PX, [(pn.sx(0) - 4, pn.sy(v)), (pn.sx(0) + 4, pn.sy(v))], INK, width=1.2, opacity=0.8)
        T(f, pn.sx(0) - 8, pn.sy(v) + 5, name, size=FS, anchor="end")
    line(f, PX, [(pn.sx(2 * math.pi), pn.sy(0) - 4), (pn.sx(2 * math.pi), pn.sy(0) + 4)], INK, width=1.2, opacity=0.8)
    T(f, pn.sx(2 * math.pi) + 3, pn.sy(0) + 22, "2π", size=FS, anchor="start")
    T(f, pn.sx(2 * math.pi) + 8, pn.sy(0) - 14, rich([("ωt", "i")], FS), size=FS, anchor="start")
    T(f, pn.sx(5.0), pn.sy(1) - 12, rich(mean("x"), FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(1.75), pn.sy(1) - 12, rich(mean("y"), FS), size=FS, color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(1, "<i>B</i>의 방향(+<i>z</i>)에서 내려다본 ⟨<b>S</b>⟩(왼쪽)와 두 성분의 시간 변화(오른쪽). "
        "⟨<b>S</b>⟩는 +<i>x</i>에서 출발하여 시계 반대 방향으로 돌고, 파란색과 주황색 성분이 각각 cos <i>ωt</i>와 sin <i>ωt</i>를 따른다."))


precession()

if __name__ == "__main__":
    main(FIGS, "ref-1")
