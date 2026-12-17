# -*- coding: utf-8 -*-
"""대학원 QM Chapter 1 연습문제의 그림.

    gqm-p1-12   그림 1  Problem 1.12  에너지 준위와 eigenket 의 성분
    gqm-p1-15   그림 2  Problem 1.15  SG 장치 세 개와 ¼ sin²β
    gqm-p1-23   그림 3  Problem 1.23  wave function 과 uncertainty product
    gqm-p1-26   그림 4  Problem 1.26  x축 둘레의 −90° 회전
    gqm-p1-28   그림 5  Problem 1.28  두 basis 와 ket 의 성분
    gqm-p1-32   그림 6  Problem 1.32  옮겨진 wave packet

값은 모두 이 파일에서 계산한다. 같은 값을 checks/check_ch1-ex.py 로 따로 검산한다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)


def rect(f, x, y, w, h, color=INK, op=0.07):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="7" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="1.6"/>'
          % (x, y, w, h, color, op, color))


def bar(f, pn, x, p, color, w=0.3):
    line(f, pn, [(x - w, 0), (x - w, p), (x + w, p), (x + w, 0)], color, width=1.4, fill=color, fill_op=0.5, close=True)


# ---------------------------------------------------------------- 그림 1 (1.12)
def p1_12():
    f = Fig("gqm-p1-12", W, 300)
    r2 = math.sqrt(2)
    pn = Panel(0, 24, W, 250, xmin=0, xmax=W, ymin=-1.75, ymax=1.75)
    T(f, 70, 18, "no coupling", size=FS, opacity=0.9)
    T(f, 226, 18, "with coupling", size=FS, opacity=0.9)
    T(f, 395, 18, "probabilities", size=FS, opacity=0.9)
    for e, nm, lb in ((1, "1", "a"), (-1, "2", "−a")):
        line(f, pn, [(30, e), (110, e)], INK, width=2.2)
        T(f, 70, pn.sy(e) - 8, "|%s⟩" % nm, size=FS)
        T(f, 70, pn.sy(e) + 21, rich([lb.replace("a", ""), ("a", "i")], FS), size=FS)
    for e, col, lb in ((r2, ORANGE, "√2 "), (-r2, BLUE, "−√2 ")):
        line(f, pn, [(186, e), (266, e)], col, width=2.8)
        line(f, pn, [(110, math.copysign(1, e)), (186, e)], INK, width=1.1, dash="4 4", opacity=0.6)
        T(f, 226, pn.sy(e) + (22 if e > 0 else -10), rich([lb, ("a", "i")], FS), size=FS, color=col, weight="700")
        c = (1 + e, 1.0)                                       # (1 ± √2, 1)
        n = c[0] ** 2 + c[1] ** 2
        q = Panel(330, 40 if e > 0 else 164, 130, 84, xmin=-0.6, xmax=1.6, ymin=0, ymax=1.2)
        line(f, q, [(-0.6, 0), (1.6, 0)], INK, width=1.1, opacity=0.7)
        for k in (0, 1):
            bar(f, q, k, c[k] ** 2 / n, col)
            T(f, q.sx(k), q.sy(c[k] ** 2 / n) - 5, "%.3f" % (c[k] ** 2 / n), size=FS, color=col, weight="700")
            T(f, q.sx(k), q.sy(0) + 19, "|%d⟩" % (k + 1), size=FS)
    FIGS[f.fid] = f.render(cap(1, "|1⟩과 |2⟩를 잇는 항이 없을 때(왼쪽)와 있을 때(가운데)의 에너지를 <i>a</i> &gt; 0으로 놓고 그린 것. 오른쪽은 각 eigenket에서 |1⟩과 |2⟩가 "
        "나올 확률이다. 높은 에너지의 state에는 |1⟩이, 낮은 에너지의 state에는 |2⟩가 많이 들어 있다."))


# ---------------------------------------------------------------- 그림 2 (1.15)
def p1_15():
    f = Fig("gqm-p1-15", W, 372)
    y = 62
    xs = (52, 196, 340)
    for x, nm in zip(xs, ([("ẑ", "b")], [("n", "b"), ("ˆ", "hb", -9.9)], [("ẑ", "b")])):
        rect(f, x, 34, 62, 56)
        T(f, x + 31, 68, rich(["SG"] + nm, 18), size=18, weight="600")
    arr(f, PX, (8, y), (50, y), INK, width=2.0)
    for x, up, t in ((114, True, "1"), (258, True, [("cos", ""), ("2", "^"), ("(", ""), ("β", "i"), ("/2)", "")])):
        arr(f, PX, (x, 50), (x + 80, 50), BLUE, width=2.4)
        T(f, x + 40, 24, t if isinstance(t, str) else rich(t, FS), size=FS, color=BLUE, weight="700")
        line(f, PX, [(x, 76), (x + 26, 94)], INK, width=1.8, opacity=0.7)
        line(f, PX, [(x + 20, 104), (x + 32, 84)], ORANGE, width=5)
    line(f, PX, [(402, 50), (428, 32)], INK, width=1.8, opacity=0.7)
    line(f, PX, [(422, 22), (434, 42)], ORANGE, width=5)
    arr(f, PX, (402, 74), (446, 98), AQUA, width=2.6)
    T(f, 472, 122, rich(["¼ sin", ("2", "^"), ("β", "i")], FS), size=FS, color=AQUA, weight="700", anchor="end")
    T(f, 146, 126, "−ħ/2", size=FS, opacity=0.9)
    T(f, 290, 126, "−ħ/2", size=FS, opacity=0.9)
    T(f, 440, 28, "+ħ/2", size=FS, anchor="start", opacity=0.9)
    pn = Panel(66, 166, 350, 160, xmin=0, xmax=math.pi * 1.06, ymin=0, ymax=0.3)
    arr(f, pn, (0, 0), (math.pi * 1.06, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 0.3), INK, width=1.2, opacity=0.7)
    line(f, pn, [(0, .25), (math.pi / 2, .25), (math.pi / 2, 0)], INK, width=1.1, dash="4 4", opacity=0.6)
    line(f, pn, samp(lambda b: (b, (math.cos(b / 2) * math.sin(b / 2)) ** 2), 0, math.pi, 120), AQUA, width=2.8)
    f.dot(pn, math.pi / 2, .25, AQUA, r=5)
    for b, nm in ((0, "0"), (math.pi / 2, "π/2"), (math.pi, "π")):
        T(f, pn.sx(b), pn.sy(0) + 22, nm, size=FS)
    T(f, pn.sx(math.pi * 1.06) + 8, pn.sy(0) + 6, rich([("β", "i")], FS), size=FS, anchor="start")
    T(f, pn.sx(0) - 8, pn.sy(.25) + 6, "1/4", size=FS, anchor="end")
    T(f, pn.sx(0) + 10, pn.sy(.3) + 8, "final intensity", size=FS, anchor="start", opacity=0.9)
    FIGS[f.fid] = f.render(cap(2, "장치 세 개를 지나는 beam(위)과 마지막 <i>S<sub>z</sub></i>− beam의 세기(아래). 위의 파란 글자는 첫 번째 장치를 지난 세기를 1로 했을 때의 값이다. "
        "<i>β</i> = 0과 <i>β</i> = π에서는 아무것도 나오지 않고 가운데인 π/2에서 가장 세다."))


# ---------------------------------------------------------------- 그림 3 (1.23)
def p1_23():
    f = Fig("gqm-p1-23", W, 300)
    T(f, 100, 20, "wave functions", size=FS, opacity=0.9)
    dy = 78
    for k in (1, 2, 3):
        pn = Panel(34, 34 + (3 - k) * dy, 132, dy - 10, xmin=0, xmax=1, ymin=-1.15, ymax=1.15)
        line(f, pn, [(0, 0), (1, 0)], INK, width=1.0, opacity=0.4)
        line(f, pn, samp(lambda x: (x, math.sin(k * math.pi * x)), 0, 1, 100), BLUE, width=2.4)
        T(f, 176, pn.sy(0) + 5, rich([("n", "i"), " = %d" % k], FS), size=FS, anchor="start")
    for x in (34, 166):
        f.raw('<line x1="%d" y1="30" x2="%d" y2="266" stroke="%s" stroke-width="2.4" opacity="0.8"/>' % (x, x, INK))
    T(f, 34, 288, "0", size=FS)
    T(f, 166, 288, rich([("a", "i")], FS), size=FS)
    pn = Panel(282, 40, 180, 226, xmin=0.3, xmax=3.9, ymin=0, ymax=8)
    arr(f, pn, (0.3, 0), (3.9, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0.3, 0), (0.3, 8), INK, width=1.2, opacity=0.7)
    line(f, pn, [(0.3, .25), (3.8, .25)], ORANGE, width=2.0, dash="6 4")
    T(f, pn.sx(3.9), pn.sy(.25) - 9, rich(["1/4"], FS), size=FS, color=ORANGE, weight="700", anchor="end")
    for k in (1, 2, 3):
        v = (k * k * math.pi ** 2 - 6) / 12
        f.dot(pn, k, v, BLUE, r=5.5)
        T(f, pn.sx(k) + (0 if k < 3 else -4), pn.sy(v) - 12, "%.3f" % v if k == 1 else "%.2f" % v, size=FS, color=BLUE, weight="700", anchor="middle")
        T(f, pn.sx(k), pn.sy(0) + 22, str(k), size=FS)
    T(f, pn.sx(3.9), pn.sy(0) + 22, rich([("n", "i")], FS), size=FS, anchor="end")
    T(f, 370, 20, rich(["⟨(Δ", ("x", "i"), ")", ("2", "^"), "⟩⟨(Δ", ("p", "i"), ")", ("2", "^"), "⟩ / ħ", ("2", "^")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(3, "두 벽 사이의 wave function(왼쪽)과 uncertainty product(오른쪽). 주황색 점선은 uncertainty relation이 허용하는 "
        "가장 작은 값 ħ<sup>2</sup>/4이다. Ground state의 값도 이 선보다 조금 위에 있다."))


# ---------------------------------------------------------------- 그림 4 (1.26)
def p1_26():
    f = Fig("gqm-p1-26", W, 292)
    cx, cy, r = 150, 150, 104
    pn = Panel(cx - r, cy - r, 2 * r, 2 * r, xmin=-1, xmax=1, ymin=-1, ymax=1)
    line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120), INK, width=1.1, opacity=0.4, close=True)
    # U 를 |+⟩ 에 작용한 ket 의 ⟨σ⟩ 를 계산해서 그린다
    c = (1 / math.sqrt(2), 1j / math.sqrt(2))
    z = c[0] * c[1]
    sx, sy, sz = 2 * z.real, 2 * z.imag, abs(c[0]) ** 2 - abs(c[1]) ** 2
    assert abs(sx) < 1e-12 and abs(sy - 1) < 1e-12 and abs(sz) < 1e-12
    arr(f, pn, (0, 0), (0, 1), BLUE, width=3)
    arr(f, pn, (0, 0), (sy, sz), ORANGE, width=3)
    line(f, pn, samp(lambda t: (.58 * math.sin(t), .58 * math.cos(t)), 0.1, math.pi / 2 - 0.16, 40), INK, width=1.8, arrow=True)
    T(f, pn.sx(.56), pn.sy(.54) - 4, "90°", size=FS, weight="700")
    f.raw('<circle cx="%d" cy="%d" r="8" fill="none" stroke="%s" stroke-width="1.6"/><circle cx="%d" cy="%d" r="2.6" fill="%s"/>' % (cx, cy, INK, cx, cy, INK))
    T(f, cx - 14, cy + 22, rich([("x", "i")], 18), size=18, anchor="end")
    T(f, cx, cy - r - 14, rich([("z", "i")], 18), size=18, color=BLUE, weight="700")
    T(f, cx + r + 10, cy + 6, rich([("y", "i")], 18), size=18, anchor="start", color=ORANGE, weight="700")
    T(f, 312, 92, "before:", size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 312, 116, rich(["|+⟩"], FS), size=FS, anchor="start", color=BLUE)
    T(f, 312, 166, "after:", size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 312, 190, rich(["(|+⟩ + ", ("i", "i"), "|−⟩)/√2"], FS), size=FS, anchor="start", color=ORANGE)
    T(f, 312, 214, rich(["= |", ("S", "i"), ("y", "i_"), ";+⟩"], FS), size=FS, anchor="start", color=ORANGE)
    T(f, cx, 282, rich(["seen from +", ("x", "i"), ", with ", ("x", "i"), " toward the reader"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(4, "(1 + <i>iσ<sub>x</sub></i>)/√2가 ⟨<b>S</b>⟩를 돌리는 방향. +<i>x</i>에서 원점을 바라보면 +<i>z</i> 방향의 spin이 "
        "시계 방향으로 90° 돌아 +<i>y</i> 방향을 향한다."))


# ---------------------------------------------------------------- 그림 5 (1.28)
def p1_28():
    f = Fig("gqm-p1-28", W, 338)
    pn = Panel(84, 14, 290, 306, xmin=-0.62, xmax=1.18, ymin=-0.84, ymax=1.06)
    h = 1 / math.sqrt(2)
    line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), -1.0, math.pi / 2, 100), INK, width=1.0, opacity=0.35)
    arr(f, pn, (0, 0), (1, 0), BLUE, width=2.8)
    arr(f, pn, (0, 0), (0, 1), BLUE, width=2.8)
    arr(f, pn, (0, 0), (h, h), ORANGE, width=2.8)
    arr(f, pn, (0, 0), (h, -h), ORANGE, width=2.8)
    line(f, pn, [(.5, .5), (1, 0), (.5, -.5)], INK, width=1.3, dash="4 4", opacity=0.8)
    f.dot(pn, .5, .5, INK, r=3.6)
    f.dot(pn, .5, -.5, INK, r=3.6)
    T(f, pn.sx(1) + 8, pn.sy(0) + 6, "|+⟩", size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(0) - 8, pn.sy(1) + 12, "|−⟩", size=FS, anchor="end", color=BLUE, weight="700")
    for s, dy in ((1, 2), (-1, 12)):
        T(f, pn.sx(h) + 10, pn.sy(s * h) + dy, rich(["|", ("S", "i"), ("x", "i_"), ";%s⟩" % ("+" if s > 0 else "−")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
        T(f, pn.sx(.25) + 12, pn.sy(s * .25) + (14 if s > 0 else -3), "1/√2", size=FS, anchor="start")
    FIGS[f.fid] = f.render(cap(5, "성분이 실수인 ket을 평면에 그린 것. |<i>S<sub>x</sub></i>;±⟩는 |±⟩의 축에서 45° 기울어져 있다. "
        "|+⟩에서 두 축에 내린 수선의 발까지의 길이가 새 basis에서의 성분이고, 둘 다 1/√2이다. 이 평면의 각은 공간에서 spin이 향하는 방향과 다르다."))


# ---------------------------------------------------------------- 그림 6 (1.32)
def p1_32():
    f = Fig("gqm-p1-32", W, 246)
    pn = Panel(16, 20, 448, 180, xmin=-3.2, xmax=6.2, ymin=0, ymax=1.25)
    g = lambda x: math.exp(-x * x / 1.3) * (1 + .35 * math.tanh(1.6 * x))      # 좌우가 다른 봉우리
    l = 3.1
    n = 4000
    xs = [-6 + 12 * (j + .5) / n for j in range(n)]
    m = sum(x * g(x) for x in xs) / sum(g(x) for x in xs)
    arr(f, pn, (-3.2, 0), (6.2, 0), INK, width=1.2, opacity=0.7)
    for s, col in ((0, BLUE), (l, ORANGE)):
        pts = samp(lambda x: (x + s, g(x)), -3 if s == 0 else -3, 3, 160)
        area(f, pn, pts, col, op=0.2)
        line(f, pn, pts, col, width=2.6)
        line(f, pn, [(m + s, 0), (m + s, 1.16)], col, width=1.5, dash="5 4")
    darrow(f, pn, (m + .02, 1.13), (m + l - .02, 1.13), INK, width=1.6)
    T(f, pn.sx(m + l / 2), pn.sy(1.13) - 8, rich([("l", "i")], 18), size=18, weight="700")
    T(f, pn.sx(m) - 4, pn.sy(0) + 24, rich(["⟨", ("x", "i"), "⟩"], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(m + l) + 4, pn.sy(0) + 24, rich(["⟨", ("x", "i"), "⟩ + ", ("l", "i")], FS), size=FS, color=ORANGE, weight="700")
    T(f, pn.sx(-1.1), pn.sy(.86), "before", size=FS, anchor="end", color=BLUE, weight="700")
    T(f, pn.sx(l + 1.35), pn.sy(.86), "after", size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pn.sx(6.2), pn.sy(0) + 24, rich([("x", "i")], FS), size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(6, "Translation operator를 작용하기 전(파랑)과 후(주황)의 확률 밀도. 봉우리의 모양은 그대로이고 전체가 <i>l</i>만큼 옮겨지므로 "
        "⟨<i>x</i>⟩도 <i>l</i>만큼 커진다."))


p1_12()
p1_15()
p1_23()
p1_26()
p1_28()
p1_32()

if __name__ == "__main__":
    main(FIGS, "ch1-ex")
