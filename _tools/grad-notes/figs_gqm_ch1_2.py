# -*- coding: utf-8 -*-
"""대학원 QM 1-2편 — Ket, bra, operator 의 그림. 강의 02 의 이 범위에는 그림이 없어 모두 새로 그린다.

    gqm-ket-ray    그림 1  같은 ray 위의 ket 은 같은 state 이다
    gqm-dual       그림 2  ket space 와 bra space 의 dual correspondence
    gqm-outer      그림 3  outer product |β⟩⟨α| 가 하는 일
    gqm-reverse    그림 4  ⟨β|XY|α⟩ 의 켤레를 구할 때 순서를 뒤집기
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)
KET = lambda *s: ["|"] + list(s) + ["⟩"]
BRA = lambda *s: ["⟨"] + list(s) + ["|"]
GA, GB, GG = ("α", "i"), ("β", "i"), ("γ", "i")


def rect(f, x, y, w, h, color=INK, op=0.07, width=1.6):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="7" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"/>'
          % (x, y, w, h, color, op, color, width))


# ---------------------------------------------------------------- 그림 1
def ket_ray():
    f = Fig("gqm-ket-ray", W, 330)
    pn = Panel(85, 10, 310, 310, xmin=-1.55, xmax=1.55, ymin=-1.55, ymax=1.55)
    arr(f, pn, (-1.5, 0), (1.5, 0), INK, width=1.1, opacity=0.6)
    arr(f, pn, (0, -1.5), (0, 1.5), INK, width=1.1, opacity=0.6)
    T(f, pn.sx(1.5) + 8, pn.sy(0) + 6, rich(["|+⟩"], FS), size=FS, anchor="start")
    T(f, pn.sx(0) + 10, pn.sy(1.5) + 10, rich(["|−⟩"], FS), size=FS, anchor="start")
    r = 1 / math.sqrt(2)
    line(f, pn, [(-1.45, -1.45), (1.45, 1.45)], BLUE, width=1.6, dash="6 5", opacity=0.8)
    line(f, pn, [(-1.45, 1.45), (1.45, -1.45)], ORANGE, width=1.6, dash="6 5", opacity=0.8)
    arr(f, pn, (0, 0), (1.6 * r, 1.6 * r), BLUE, width=2.0)
    arr(f, pn, (0, 0), (r, r), BLUE, width=3.4)
    arr(f, pn, (0, 0), (-r, -r), BLUE, width=3.0)
    arr(f, pn, (0, 0), (r, -r), ORANGE, width=3.4)
    X = lambda s: [("S", "i"), ("x", "i_"), ";" + s]
    T(f, pn.sx(r) + 14, pn.sy(r) + 14, rich(KET(*X("+")), FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(1.6 * r) + 14, pn.sy(1.6 * r) + 10, rich([("c", "i")] + KET(*X("+")), FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(-r) - 12, pn.sy(-r) - 4, rich(["−"] + KET(*X("+")), FS), size=FS, anchor="end", color=BLUE, weight="700")
    T(f, pn.sx(r) + 14, pn.sy(-r) - 4, rich(KET(*X("−")), FS), size=FS, anchor="start", color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(1, "계수가 실수인 ket만 평면에 그린 것. 파란 점선 위의 ket은 길이와 부호가 달라도 모두 같은 state이다. "
        "반대쪽 spin인 |<i>S<sub>x</sub></i>;−⟩는 파란 점선과 수직인 다른 ray에 있다. 이 평면은 원자가 움직이는 공간과 다르다."))


# ---------------------------------------------------------------- 그림 2
def dual():
    f = Fig("gqm-dual", W, 286)
    for x, t, c in ((8, "ket space", BLUE), (282, "bra space", ORANGE)):
        rect(f, x, 36, 190, 240, c, 0.07)
        T(f, x + 95, 24, t, size=FS, color=c, weight="700")
    rows = [(KET(GA), BRA(GA)),
            ([("c", "i")] + KET(GA), [("c", "i"), ("∗", "^")] + BRA(GA)),
            (KET(GA) + [" + "] + KET(GB), BRA(GA) + [" + "] + BRA(GB)),
            ([("X", "i")] + KET(GA), BRA(GA) + [("X", "i"), ("†", "^")])]
    for i, (k, b) in enumerate(rows):
        y = 74 + 56 * i
        T(f, 103, y, rich(k, 19), size=19)
        T(f, 377, y, rich(b, 19), size=19)
        arr(f, PX, (240, y - 6), (204, y - 6), INK, width=1.8, opacity=0.9)
        arr(f, PX, (240, y - 6), (276, y - 6), INK, width=1.8, opacity=0.9)
        T(f, 240, y - 14, "DC", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(2, "Dual correspondence. Ket 하나에 bra 하나가 대응한다. 수가 붙어 있으면 켤레로 바꾸고, 왼쪽에서 작용하던 operator는 "
        "dagger를 붙여 오른쪽으로 옮긴다. 마지막 줄은 「Operator와 adjoint」에서 정의한다."))


# ---------------------------------------------------------------- 그림 3
def outer():
    f = Fig("gqm-outer", W, 316)
    pn = Panel(40, 14, 400, 290, xmin=-0.35, xmax=1.45, ymin=-0.16, ymax=1.145)
    u = lambda d, r=1.0: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
    a, b, g = u(8), u(82), u(52, 0.95)
    amp = a[0] * g[0] + a[1] * g[1]                       # ⟨α|γ⟩
    foot, res = (a[0] * amp, a[1] * amp), (b[0] * amp, b[1] * amp)
    for d, c, e in ((a, BLUE, 1.0), (b, ORANGE, 1.12)):   # 파란 점선은 이름표 |α⟩ 앞에서 끝낸다
        line(f, pn, [(-.22 * d[0], -.22 * d[1]), (e * d[0], e * d[1])], c, width=1.2, dash="5 5", opacity=0.7)
    line(f, pn, samp(lambda t: u(t, amp), 8, 82, 50), INK, width=1.2, dash="3 4", opacity=0.6)
    line(f, pn, [g, foot], INK, width=1.4, dash="5 4", opacity=0.8)
    arr(f, pn, (0, 0), g, AQUA, width=3.0)
    arr(f, pn, (0, 0), a, BLUE, width=3.0)
    arr(f, pn, (0, 0), b, ORANGE, width=3.0)
    f.dot(pn, *foot, INK, r=4)
    f.dot(pn, *res, ORANGE, r=6)
    T(f, pn.sx(g[0]) + 10, pn.sy(g[1]) + 2, rich(KET(GG), 19), size=19, anchor="start", color=AQUA, weight="700")
    T(f, pn.sx(a[0]) + 14, pn.sy(a[1]) + 6, rich(KET(GA), 19), size=19, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(b[0]) - 14, pn.sy(b[1]) + 6, rich(KET(GB), 19), size=19, anchor="end", color=ORANGE, weight="700")
    T(f, pn.sx(res[0]) - 14, pn.sy(res[1]) + 18, rich(KET(GB) + BRA(GA) + [GG, "⟩"], FS), size=FS, anchor="end", color=ORANGE, weight="700")
    T(f, pn.sx(foot[0]) - 60, pn.sy(foot[1]) + 34, rich(["length ⟨", GA, "|", GG, "⟩"], FS), size=FS, opacity=0.95)
    FIGS[f.fid] = f.render(cap(3, "모든 성분이 실수이고 |<i>α</i>⟩와 |<i>β</i>⟩의 길이가 1일 때 |<i>β</i>⟩⟨<i>α</i>|가 하는 일. 먼저 |<i>γ</i>⟩에서 |<i>α</i>⟩ 방향의 성분 ⟨<i>α</i>|<i>γ</i>⟩를 구하고, "
        "그 길이를 가진 ket을 |<i>β</i>⟩ 방향으로 놓는다. 주황색 점이 결과의 끝이다."))


# ---------------------------------------------------------------- 그림 4
def reverse():
    f = Fig("gqm-reverse", W, 232)
    xs = [84, 188, 292, 396]
    top = [(BRA(GB), ORANGE), ([("X", "i")], INK), ([("Y", "i")], INK), (KET(GA), BLUE)]
    bot = [(BRA(GA), BLUE), ([("Y", "i"), ("†", "^")], INK), ([("X", "i"), ("†", "^")], INK), (KET(GB), ORANGE)]
    for y, row in ((14, top), (174, bot)):
        for x, (s, c) in zip(xs, row):
            rect(f, x - 38, y, 76, 44, c, 0.10)
            T(f, x, y + 29, rich(s, 19), size=19, color=c, weight="600")
    for i in range(4):
        c = top[i][1]
        arr(f, PX, (xs[i], 64), (xs[3 - i], 168), c, width=1.8, opacity=0.9)
    T(f, 20, 42, "(", size=26)
    T(f, 452, 42, rich([")", ("∗", "^")], 26), size=26)
    T(f, 20, 202, "=", size=20)
    FIGS[f.fid] = f.render(cap(4, "⟨<i>β</i>|<i>XY</i>|<i>α</i>⟩의 켤레를 구하는 방법. 늘어선 순서를 거꾸로 하고, bra와 ket을 서로 바꾸고, operator마다 dagger를 붙인다."))


ket_ray()
dual()
outer()
reverse()

if __name__ == "__main__":
    main(FIGS, "ch1-2")
