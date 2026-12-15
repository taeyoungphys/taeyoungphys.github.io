# -*- coding: utf-8 -*-
"""대학원 QM 09편 — Angular momentum의 eigenvalue와 matrix element 의 그림.

    gqm-m-bounds   그림 4   b² ≤ a 에 갇힌 계단의 위끝과 아래끝 (a = 6ħ²)
    gqm-j-blocks   그림 8   j 별로 나뉜 vector space
    gqm-d1-prob    그림 12  β 에 따라 달라지는 m 별 확률 (j = 1)
    gqm-p3-6       그림 13  Problem 3.6, 세 인수가 세 level 을 하나씩 지운다
    gqm-p3-19      그림 14  Problem 3.19, 한 칸 내려갔다 올라오는 계단
    gqm-p3-20      그림 15  Problem 3.20, eigenstate 의 세 성분
(그림 1–3, 5–7, 9–11 은 강의 캡처)
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI = math.pi
MN = "−"


def sg(v):
    return str(v).replace("-", MN)


# ---------------------------------------------------------------- 그림 4
def m_bounds():
    f = Fig("gqm-m-bounds", W, 330)
    pn = Panel(20, 20, 440, 240, xmin=-3.75, xmax=3.75, ymin=0, ymax=10.2)      # 가로 b/ħ, 세로 b²/ħ²
    a, ra = 6.0, math.sqrt(6)
    par = samp(lambda b: (b, b * b), -3.15, 3.15, 120)
    inner = samp(lambda b: (b, b * b), -ra, ra, 100)
    area(f, pn, inner, AQUA, op=0.16)
    line(f, pn, par, INK, width=1.8, opacity=0.65)
    arr(f, pn, (-3.75, 0), (3.75, 0), INK, width=1.2, opacity=0.7)
    line(f, pn, [(-3.4, a), (3.4, a)], INK, width=1.2, opacity=0.45)
    for s in (-1, 1):
        line(f, pn, [(s * ra, 0), (s * ra, a)], INK, width=1.1, dash="3 4", opacity=0.55)
    for b in range(-2, 2):                                    # J+ 로 한 칸씩
        pts = samp(lambda t: (b + 0.08 + 0.84 * t, a + 0.45 + 3.0 * t * (1 - t)), 0, 1, 24)
        line(f, pn, pts, ORANGE, width=2.0, arrow=True)
    T(f, pn.sx(0.0), pn.sy(a + 2.0), rich([("J", "i"), ("+", "_")], FS), size=FS, color=ORANGE, weight="700")
    for b in range(-2, 3):
        line(f, pn, [(b, -0.12), (b, 0.12)], INK, width=1.3, opacity=0.8)
        f.dot(pn, b, a, BLUE, r=6)
        T(f, pn.sx(b), pn.sy(0) + 21, "0" if b == 0 else sg(b).replace("1", "") + "ħ", size=FS)
    for b in (-3, 3):
        cx, cy = pn.sx(b), pn.sy(a)
        f.raw('<circle cx="%.1f" cy="%.1f" r="6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 2.5" opacity="0.8"/>' % (cx, cy))
    T(f, pn.sx(2), pn.sy(0) + 44, rich([("b", "i"), ("max", "_")], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(-2), pn.sy(0) + 44, rich([("b", "i"), ("min", "_")], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(ra) + 4, pn.sy(0) + 44, rich(["√", ("a", "i")], FS), size=FS, anchor="start", opacity=0.9)
    T(f, pn.sx(-ra) - 4, pn.sy(0) + 44, rich([MN + "√", ("a", "i")], FS), size=FS, anchor="end", opacity=0.9)
    T(f, pn.sx(3.75) - 2, pn.sy(0) - 9, rich([("b", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(-3.15) + 10, pn.sy(9.5), rich([("b", "i"), "²"], FS), size=FS, anchor="start")
    T(f, pn.sx(0), pn.sy(a) + 24, rich([("a", "i"), " = 6ħ²"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(4, "<i>a</i> = 6ħ<sup>2</sup>일 때 <i>b</i>가 가질 수 있는 값. 가로축은 <i>b</i>, 곡선은 <i>b</i><sup>2</sup>이다. "
        "<i>a</i> ≥ <i>b</i><sup>2</sup>이어야 하므로 높이가 <i>a</i>인 가로선에서 곡선 안쪽만 허용된다. <i>J</i><sub>+</sub>로 한 칸씩 올라가면 "
        "<i>b</i><sub>max</sub> = 2ħ에서 멈춘다. 한 칸 더 간 점선 동그라미는 곡선 밖에 있다. 아래끝은 0에 대해 대칭인 −2ħ이다."))


# ---------------------------------------------------------------- 그림 8
def j_blocks():
    f = Fig("gqm-j-blocks", W, 318)
    f.raw('<rect x="8" y="8" width="464" height="302" rx="10" fill="none" stroke="currentColor" stroke-width="1.5" opacity="0.7"/>')
    T(f, 22, 32, "vector space", size=FS, anchor="start", opacity=0.9)
    U = Panel(0, 0, W, 318, xmin=0, xmax=W, ymin=318, ymax=0)     # 픽셀 좌표 그대로
    dy, cy = 54, 178
    for x, tw, col in ((84, 1, BLUE), (222, 2, ORANGE), (376, 3, AQUA)):
        n = tw + 1
        h = (n - 1) * dy + 46
        f.raw('<rect x="%g" y="%g" width="116" height="%g" rx="24" fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="1.8"/>'
              % (x - 58, cy - h / 2, h, col, col))
        j = "1/2" if tw == 1 else "1" if tw == 2 else "3/2"
        T(f, x, cy - h / 2 - 10, rich([("j", "i"), " = " + j], FS), size=FS, color=col, weight="700")
        ys = [cy - (n - 1) * dy / 2 + i * dy for i in range(n)]
        for i, y in enumerate(ys):
            m2 = tw - 2 * i
            nm = ("%d" % (abs(m2) // 2) if m2 % 2 == 0 else "%d/2" % abs(m2))
            f.dot(U, x - 22, y, col, r=5)
            T(f, x + 2, y + 5.5, (MN if m2 < 0 else "") + nm, size=FS, anchor="start")
        for y0, y1 in zip(ys, ys[1:]):
            darrow(f, U, (x - 22, y0 + 9), (x - 22, y1 - 9), INK, width=1.6, opacity=0.9)
    f.raw('<g fill="currentColor" opacity="0.8"><circle cx="446" cy="178" r="2"/><circle cx="453" cy="178" r="2"/><circle cx="460" cy="178" r="2"/></g>')
    FIGS[f.fid] = f.render(cap(8, "<i>j</i>로 나뉜 vector space. 점은 |<i>j</i>, <i>m</i>⟩이고 옆의 수는 <i>m</i>이다. "
        "Rotation operator는 같은 칸 안에서 <i>m</i>을 섞기만 하고(화살표) 다른 칸으로 넘어가지 않는다. 강의 14 p.6의 손글씨 그림을 옮겨 그렸다."))


# ---------------------------------------------------------------- 그림 12
def d1_prob():
    f = Fig("gqm-d1-prob", W, 452)
    C, S = math.cos, math.sin
    rows = [("1", [(lambda b: ((1 + C(b)) / 2) ** 2, BLUE, "1", 0.72, 0.80, 0), (lambda b: S(b) ** 2 / 2, AQUA, "0", PI / 2, 0.57, 0),
                   (lambda b: ((1 - C(b)) / 2) ** 2, ORANGE, MN + "1", PI - 0.72, 0.80, 0)]),
            ("0", [(lambda b: S(b) ** 2 / 2, BLUE, "±1", PI / 2, 0.57, 0), (lambda b: C(b) ** 2, AQUA, "0", 0.62, 0.80, 0)])]
    for i, (m, curves) in enumerate(rows):
        pn = Panel(52, 40 + i * 212, 400, 150, xmin=0, xmax=PI * 1.04, ymin=0, ymax=1.08)
        arr(f, pn, (0, 0), (PI * 1.04, 0), INK, width=1.1, opacity=0.65)
        arr(f, pn, (0, 0), (0, 1.12), INK, width=1.1, opacity=0.65)
        for v in (0.5, 1.0):
            line(f, pn, [(0, v), (PI, v)], INK, width=0.8, opacity=0.2)
            T(f, pn.sx(0) - 9, pn.sy(v) + 5.5, "1" if v == 1 else "0.5", size=FS, anchor="end", opacity=0.85)
        T(f, pn.sx(0) - 9, pn.sy(0) + 5.5, "0", size=FS, anchor="end", opacity=0.85)
        for g, col, nm, bx, py, _ in curves:
            line(f, pn, samp(lambda b: (b, g(b)), 0, PI, 160), col, width=2.8)
            T(f, pn.sx(bx) + (10 if bx < 1 else -10 if bx > 2 else 0), pn.sy(py), rich([("m′", "i"), " = " + nm], FS), size=FS, color=col, weight="700",
              anchor="start" if bx < 1 else "end" if bx > 2 else "middle")
        T(f, pn.sx(0) + 12, pn.sy(1.08) - 14, rich([("m", "i"), " = " + m], FS), size=FS, anchor="start", weight="700")
        for b, nm in ((PI / 2, "π/2"), (PI, "π")):
            line(f, pn, [(b, -0.02), (b, 0.02)], INK, width=1.3, opacity=0.8)
            T(f, pn.sx(b), pn.sy(0) + 21, nm, size=FS)
        T(f, pn.sx(PI * 0.75), pn.sy(0) + 21, rich([("β", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(12, "<i>j</i> = 1인 state |1, <i>m</i>⟩을 <i>y</i>축 둘레로 <i>β</i>만큼 돌린 뒤 <i>J</i><sub>z</sub>를 재어 <i>m</i>′ħ를 얻을 확률 "
        "|<i>d</i><sup>(1)</sup><sub><i>m</i>′<i>m</i></sub>(<i>β</i>)|<sup>2</sup>. 위는 <i>m</i> = 1, 아래는 <i>m</i> = 0에서 시작했다. "
        "<i>m</i> = 0에서 시작하면 <i>m</i>′ = 1과 −1의 확률이 같아 곡선이 겹친다. 어느 <i>β</i>에서나 세 확률의 합은 1이다."))


# ---------------------------------------------------------------- 그림 13 (Problem 3.6)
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
    FIGS[f.fid] = f.render(cap(13, "세 인수가 |1, <i>m</i>⟩에 작용할 때 곱해지는 수. 어느 <i>m</i>에서나 세 수 가운데 하나가 0이므로 곱은 0이다."))


# ---------------------------------------------------------------- 그림 14 (Problem 3.19)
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
    FIGS[f.fid] = f.render(cap(14, "<i>J</i><sub>−</sub>로 한 칸 내려갔다가 <i>J</i><sub>+</sub>로 되돌아오면 처음의 state에 |<i>c</i><sub>−</sub>|<sup>2</sup>이 곱해진다. "
        "이 값을 (a)의 식으로 구한다."))


# ---------------------------------------------------------------- 그림 15 (Problem 3.20)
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
    FIGS[f.fid] = f.render(cap(15, "<i>J</i><sub>x</sub>와 <i>J</i><sub>y</sub>의 eigenstate에서 세 성분의 절댓값을 제곱한 것. "
        "두 operator의 막대는 똑같고, 성분의 부호와 <i>i</i>만 다르다."))


m_bounds()
j_blocks()
d1_prob()
p3_6()
p3_19()
p3_20()

if __name__ == "__main__":
    main(FIGS, "09")
