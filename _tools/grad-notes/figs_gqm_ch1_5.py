# -*- coding: utf-8 -*-
"""대학원 QM 1-5편 — Compatible observable과 uncertainty relation 의 그림. 강의 04 p.7–14 에는 그림이 없어 모두 새로 그린다.

    gqm-ab-blocks         그림 1  A 의 eigenket 을 basis 로 쓴 B 의 matrix (degeneracy 가 없을 때와 있을 때)
    gqm-l-ml-grid         그림 2  (l, m_l) 로 정해지는 state
    gqm-aba-chain         그림 3  A → B → A (강의 04 p.9 의 그림은 글자가 빠져 있다)
    gqm-three-filters     그림 4  B filter 가 있을 때와 없을 때
    gqm-path-amplitudes   그림 5  두 경로의 amplitude 를 더하기
    gqm-spin-dispersion   그림 6  spin 방향에 따른 세 dispersion
    gqm-schwarz           그림 7  Schwarz inequality 의 λ
    gqm-spin-product      그림 8  S_x, S_y 의 uncertainty product 와 하한

amplitude 와 dispersion 은 손으로 정하지 않고 2×2 matrix 로 계산한다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판
KET = lambda *s: ["|"] + list(s) + ["⟩"]
I_ = lambda s: (s, "i")
R2 = math.sqrt(2)
SX = ((0, .5), (.5, 0))                                          # ħ = 1
SY = ((0, -.5j), (.5j, 0))
SZ = ((.5, 0), (0, -.5))


def rect(f, x, y, w, h, color=INK, op=0.07, rx=7, width=1.6):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"/>'
          % (x, y, w, h, rx, color, op, color, width))


def stats(M, v):
    """(평균, dispersion)"""
    Mv = [sum(M[i][j] * v[j] for j in (0, 1)) for i in (0, 1)]
    mean = sum(complex(v[i]).conjugate() * Mv[i] for i in (0, 1)).real
    return mean, sum(abs(q) ** 2 for q in Mv) - mean ** 2


def spinor(th, ph=0.0):
    return (math.cos(th / 2), cmath.exp(1j * ph) * math.sin(th / 2))


# ---------------------------------------------------------------- 그림 1
def ab_blocks():
    f = Fig("gqm-ab-blocks", W, 268)
    n, c, y0 = 5, 33, 62
    for x0, sizes, title in ((30, (1, 1, 1, 1, 1), "nondegenerate"), (285, (2, 1, 2), "degenerate")):
        T(f, x0 + n * c / 2, 24, title, size=FS, weight="700")
        starts, s = [], 0
        for k in sizes:
            starts.append((s, k))
            s += k
        for i in range(n):
            for j in range(n):
                if any(a <= i < a + k and a <= j < a + k for a, k in starts):
                    continue
                T(f, x0 + (j + .5) * c, y0 + (i + .5) * c + 5, "0", size=FS, opacity=0.45)
        for a, k in starts:
            rect(f, x0 + a * c + 2, y0 + a * c + 2, k * c - 4, k * c - 4, BLUE if k == 1 else ORANGE, 0.32, rx=4)
        h = n * c
        for x, d in ((x0 - 6, 8), (x0 + h + 6, -8)):             # matrix 의 괄호
            line(f, PX, [(x + d, y0 - 4), (x, y0 - 4), (x, y0 + h + 4), (x + d, y0 + h + 4)], INK, width=1.6, opacity=0.8)
        T(f, x0 + h / 2, y0 + h + 32, rich([("a", "i"), ("1", "_"), ", …, ", ("a", "i"), ("5", "_"), " all different"], FS)
          if len(sizes) == n else rich([("a", "i"), ("1", "_"), " (×2),  ", ("a", "i"), ("2", "_"), ",  ", ("a", "i"), ("3", "_"), " (×2)"], FS),
          size=FS, opacity=0.9)
    T(f, 240, y0 + n * c / 2 + 5, rich([("B", "i")], 20), size=20, weight="700")
    FIGS[f.fid] = f.render(cap(1, "<i>A</i>와 commute하는 <i>B</i>의 matrix를 <i>A</i>의 eigenket을 basis로 하여 쓴 것. Degeneracy가 없으면(왼쪽) "
        "대각선에만 값이 있다. Degeneracy가 있으면(오른쪽) 같은 eigenvalue에 속하는 ket끼리 block을 이루고, 색칠한 block 안에서는 "
        "대각선 밖에도 값이 있을 수 있다."))


# ---------------------------------------------------------------- 그림 2
def l_ml_grid():
    f = Fig("gqm-l-ml-grid", W, 300)
    X = lambda m: 228 + 46 * m
    Y = lambda l: 222 - 54 * l
    rect(f, X(-1) - 22, Y(1) - 17, 2 * 46 + 44, 34, BLUE, 0.14, rx=17, width=1.8)
    rect(f, X(1) - 17, Y(3) - 26, 34, Y(1) - Y(3) + 48, ORANGE, 0.12, rx=17, width=1.8)
    for l in range(4):
        T(f, 14, Y(l) + 6, rich([("l", "i"), " = %d" % l], FS), size=FS, anchor="start",
          color=BLUE if l == 1 else INK, weight="700" if l == 1 else "400")
        for m in range(-l, l + 1):
            both = l == 1 and m == 1
            f.raw('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/>' % (X(m), Y(l), 8 if both else 5, AQUA if both else INK))
    for m in range(-3, 4):
        T(f, X(m), 264, ("−%d" % -m) if m < 0 else str(m), size=FS, color=ORANGE if m == 1 else INK, weight="700" if m == 1 else "400")
    T(f, 228, 290, rich([("m", "i"), ("l", "i_")], FS), size=FS)
    T(f, 462, Y(1) + 6, rich(KET(("l", "i"), " = 1, ", ("m", "i"), ("l", "i_"), " = 1"), FS), size=FS, color=AQUA, weight="700", anchor="end")
    line(f, PX, [(X(1) + 12, Y(1)), (X(1) + 60, Y(1))], AQUA, width=1.4, dash="3 3")
    T(f, X(1), Y(3) - 38, rich([("m", "i"), ("l", "i_"), " = 1"], FS), size=FS, color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(2, "<i>l</i>과 <i>m<sub>l</sub></i>로 구별되는 state를 <i>l</i> = 3까지 나타낸 것. 점 하나가 state 하나이다. "
        "<i>l</i> = 1만 말하면 파란 테두리 안의 세 state가, <i>m<sub>l</sub></i> = 1만 말하면 주황색 테두리 안의 state와 그 위로 계속되는 state가 모두 남는다. "
        "둘을 함께 말하면 초록색 점 하나로 정해진다."))


# ---------------------------------------------------------------- 그림 3
def aba_chain():
    f = Fig("gqm-aba-chain", W, 250)
    y = 84
    for x, s, col in ((70, "A", BLUE), (218, "B", ORANGE), (366, "A", BLUE)):
        rect(f, x, y - 30, 54, 60, col, 0.14)
        T(f, x + 27, y + 7, rich([("B" if s == "B" else "A", "i")], 20), size=20, weight="700")
    for x0, x1 in ((14, 66), (126, 214), (274, 362), (422, 470)):
        arr(f, PX, (x0, y), (x1, y), INK, width=2.0)
    T(f, 34, y - 14, rich(KET(I_("α")), FS), size=FS)
    for x, s, i, col in ((97, "a", "", BLUE), (245, "b", "(j)", ORANGE), (393, "a", "", BLUE)):
        T(f, x, 26, rich([(s, "i"), "′" if s == "a" else (i, "i^")], FS + 1), size=FS + 1, color=col, weight="700")
        line(f, PX, [(x, 50), (x, 34)], col, width=1.4)
    T(f, 14, 26, "result", size=FS, anchor="start", opacity=0.85)
    # 각 구간의 state
    for x in (170, 318, 446):
        line(f, PX, [(x, y + 8), (x, y + 62)], INK, width=1.0, dash="3 3", opacity=0.6)
    T(f, 150, y + 84, rich(["∑", ("i", "i_"), " ", ("c", "i"), ("i", "i_"), " |", I_("a"), "′, ", I_("b"), ("(i)", "i^"), "⟩"], FS), size=FS)
    T(f, 318, y + 84, rich(KET(I_("a"), "′, ", I_("b"), ("(j)", "i^")), FS), size=FS)
    T(f, 432, y + 84, rich(KET(I_("a"), "′, ", I_("b"), ("(j)", "i^")), FS), size=FS)
    T(f, 14, y + 126, rich(["every state after the first ", I_("A"), " has ", I_("A"), " = ", I_("a"), "′"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 14, y + 152, rich(["measuring ", I_("B"), " only picks one ", I_("b"), ("(j)", "i^")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(3, "<i>A</i>, <i>B</i>, <i>A</i>를 차례로 잴 때의 결과(위)와 state(아래). <i>B</i>를 재면 여러 ket이 섞인 state에서 하나만 남지만, "
        "남은 ket도 <i>A</i>의 eigenvalue는 <i>a</i>′이다. 그래서 마지막 측정에서도 <i>a</i>′이 나온다."))


# ---------------------------------------------------------------- 그림 4
def three_filters():
    f = Fig("gqm-three-filters", W, 304)

    def filt(x, y, s, col):
        rect(f, x, y - 30, 50, 60, col, 0.14)
        T(f, x + 25, y + 7, rich([(s, "i")], 20), size=20, weight="700")

    def blocked(x, y):                                           # 막힌 beam
        for k in range(3):
            line(f, PX, [(x, y + 10 + 7 * k), (x + 17, y + 10 + 7 * k)], INK, width=1.3, opacity=0.6)
        line(f, PX, [(x + 19, y + 5), (x + 19, y + 29)], ORANGE, width=4)

    for y, boxes in ((84, "ABC"), (232, "AC")):
        xs = {"A": 72, "B": 210, "C": 348}
        arr(f, PX, (20, y), (68, y), INK, width=2.0)
        for s in boxes:
            filt(xs[s], y, s, AQUA if s == "B" else BLUE)
            blocked(xs[s] + 50, y)
    for p, q, y in ((122, 206, 74), (260, 344, 74), (398, 462, 74), (122, 344, 222), (398, 462, 222)):
        arr(f, PX, (p, y), (q, y), BLUE, width=2.4)
    for x, y, s in ((168, 62, "a"), (304, 62, "b"), (432, 62, "c"), (432, 210, "c")):
        T(f, x, y, rich(KET(I_(s), "′"), FS), size=FS, color=BLUE, weight="700")
    T(f, 234, 208, rich(["|", I_("a"), "′⟩ = ∑ |", I_("b"), "′⟩⟨", I_("b"), "′|", I_("a"), "′⟩"], FS), size=FS, color=BLUE, weight="700")
    T(f, 20, 24, rich(["(a) ", I_("B"), " is measured"], FS), size=FS, anchor="start", weight="700")
    T(f, 20, 172, rich(["(b) ", I_("B"), " is not measured"], FS), size=FS, anchor="start", weight="700")
    T(f, 20, 290, "orange bar: blocked beams", size=FS, anchor="start", opacity=0.85)
    FIGS[f.fid] = f.render(cap(4, "위에서는 <i>b</i>′을 고르는 filter를 지나고, <i>b</i>′을 하나씩 바꾸어가며 얻은 확률을 모두 더한다. 아래에서는 이 filter를 치우고 "
        "|<i>a</i>′⟩를 바로 마지막 filter에 넣는다. 아래의 |<i>a</i>′⟩도 여러 |<i>b</i>′⟩를 더한 것으로 쓸 수 있지만 두 확률은 일반적으로 다르다."))


# ---------------------------------------------------------------- 그림 5
def path_amplitudes():
    f = Fig("gqm-path-amplitudes", W, 290)
    up = (1, 0)
    xp, xm = (1 / R2, 1 / R2), (1 / R2, -1 / R2)
    br = lambda a, b: sum(complex(p).conjugate() * q for p, q in zip(a, b))
    S = 112.0                                                     # amplitude 1 의 길이
    for cx, c, name, txt in ((26, (1, 0), [("S", "i"), ("z", "i_"), "+"], "1"), (236, (0, 1), [("S", "i"), ("z", "i_"), "−"], "0"),
                             (364, (1 / R2, 1j / R2), [("S", "i"), ("y", "i_"), "+"], "1/2")):
        cy = 150
        a1, a2 = br(c, xp) * br(xp, up), br(c, xm) * br(xm, up)
        assert abs(abs(a1) - .5) < 1e-12 and abs(abs(a2) - .5) < 1e-12
        tot = a1 + a2
        assert abs(tot - br(c, up)) < 1e-12
        pt = lambda z: (cx + S * z.real, cy - S * z.imag)
        mid = cx + (56 if c == (1, 0) else 28 if c == (0, 1) else 40)
        line(f, PX, [(mid - 62, cy), (mid + 62, cy)], INK, width=1.0, opacity=0.4)
        line(f, PX, [(cx, cy - 62), (cx, cy + 62)], INK, width=1.0, opacity=0.4)
        off = 0 if abs(a1.imag) > 1e-9 else 9                     # 실수축 위의 화살표는 겹치지 않게 아래위로 조금 띄운다
        o = complex(0, 0)
        if c == (0, 1):
            arr(f, PX, (cx, cy - off), (pt(a1)[0], cy - off), BLUE, width=2.5)
            arr(f, PX, (pt(a1)[0], cy + off), (pt(a1 + a2)[0], cy + off), ORANGE, width=2.5)
        else:
            arr(f, PX, (pt(o)[0], pt(o)[1] - off), (pt(a1)[0], pt(a1)[1] - off), BLUE, width=2.5)
            arr(f, PX, (pt(a1)[0], pt(a1)[1] - off), (pt(tot)[0], pt(tot)[1] - off), ORANGE, width=2.5)
        if abs(tot) > 1e-9:
            arr(f, PX, (cx, cy + off), (pt(tot)[0], cy + off), AQUA, width=2.5)
        else:
            f.dot(PX, cx, cy, AQUA, r=6)
        if c[1] == 1j / R2:                                       # 직각 표시
            u, v = -a1 / abs(a1), a2 / abs(a2)
            assert abs((u * v.conjugate()).real) < 1e-12
            q = [a1 + .1 * u, a1 + .1 * u + .1 * v, a1 + .1 * v]
            line(f, PX, [pt(z) for z in q], INK, width=1.2)
        T(f, mid, 50, rich(name, 18), size=18, weight="700")
        T(f, mid, 240, rich([("P", "i"), ("(b)", "_"), " = " + txt], FS), size=FS, color=AQUA, weight="700")
    T(f, 240, 22, rich(["amplitudes ", "through ", ("S", "i"), ("x", "i_"), "+ (blue) and ", ("S", "i"), ("x", "i_"), "− (orange)"], FS), size=FS, opacity=0.9)
    T(f, 240, 274, rich([("P", "i"), ("(a)", "_"), " = 1/4 + 1/4 = 1/2 in all three cases"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(5, "<i>S<sub>z</sub></i>+ beam이 <i>S<sub>x</sub></i>±를 거쳐 마지막 filter에 이르는 두 amplitude를 복소평면에서 더한 것. "
        "초록색은 두 amplitude의 합이고, 그 길이의 제곱이 <i>S<sub>x</sub></i>를 재지 않을 때의 확률이다. 마지막이 <i>S<sub>y</sub></i>+이면 두 amplitude가 "
        "수직이어서 길이의 제곱이 그대로 더해지고, <i>S<sub>x</sub></i>를 쟀을 때와 확률이 같아진다."))


# ---------------------------------------------------------------- 그림 6
def spin_dispersion():
    f = Fig("gqm-spin-dispersion", W, 300)
    pn = Panel(66, 44, 390, 176, xmin=0, xmax=math.pi, ymin=0, ymax=0.28)
    arr(f, pn, (0, 0), (math.pi * 1.03, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 0.285), INK, width=1.2, opacity=0.7)
    for t, s in ((0, "0"), (math.pi / 2, "π/2"), (math.pi, "π")):
        line(f, pn, [(t, 0), (t, 0.25)], INK, width=1.0, dash="3 4", opacity=0.35)
        T(f, pn.sx(t), pn.sy(0) + 24, s, size=FS)
    for M, col, dash in ((SY, AQUA, "7 5"), (SZ, BLUE, None), (SX, ORANGE, None)):
        line(f, pn, samp(lambda t: (t, stats(M, spinor(t))[1]), 0, math.pi, 120), col, width=2.6, dash=dash)
    for t in (0.3, 1.1, 2.0):
        assert abs(sum(stats(M, spinor(t))[1] for M in (SX, SY, SZ)) - .5) < 1e-12
    T(f, 60, pn.sy(0.25) + 6, "ħ²/4", size=FS, anchor="end")
    T(f, 56, pn.sy(0) + 5, "0", size=FS, anchor="end")
    T(f, pn.sx(math.pi * .75) + 6, pn.sy(0.25) - 10, rich([("S", "i"), ("y", "i_")], FS + 1), size=FS + 1, color=AQUA, weight="700")
    T(f, pn.sx(1.2), pn.sy(0.155), rich([("S", "i"), ("z", "i_")], FS + 1), size=FS + 1, color=BLUE, weight="700")
    T(f, pn.sx(0.42), pn.sy(0.155), rich([("S", "i"), ("x", "i_")], FS + 1), size=FS + 1, color=ORANGE, weight="700")
    T(f, 8, 22, "dispersion", size=FS, anchor="start", opacity=0.9)
    T(f, 261, 276, rich(["spin direction in the ", ("xz", "i"), "-plane: angle ", ("β", "i"), " from ", ("z", "i")], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(6, "<i>xz</i>평면에서 <i>z</i>축과 각 <i>β</i>를 이루는 방향의 state에서 구한 세 성분의 dispersion. <i>S<sub>z</sub></i>의 dispersion이 "
        "0인 곳에서 <i>S<sub>x</sub></i>의 dispersion은 가장 크다. 세 값의 합은 <i>β</i>에 관계없이 ħ<sup>2</sup>/2이다."))


# ---------------------------------------------------------------- 그림 7
def schwarz():
    f = Fig("gqm-schwarz", W, 270)
    pn = Panel(40, 20, 400, 220, xmin=-0.3, xmax=3.7, ymin=-0.5, ymax=1.7)
    a, b = (2.0, 1.4), (3.2, 0.0)
    lam = -(a[0] * b[0] + a[1] * b[1]) / (b[0] ** 2 + b[1] ** 2)
    foot = (-lam * b[0], -lam * b[1])
    res = (a[0] + lam * b[0], a[1] + lam * b[1])
    assert abs(res[0] * b[0] + res[1] * b[1]) < 1e-12
    arr(f, pn, (0, 0), b, ORANGE, width=2.8)
    arr(f, pn, (0, 0), a, BLUE, width=2.8)
    line(f, pn, [(0, -0.0), foot], ORANGE, width=6, opacity=0.35)
    arr(f, pn, foot, (foot[0] + res[0], foot[1] + res[1] - .02), AQUA, width=2.8)
    s = 0.13
    line(f, pn, [(foot[0] + s, 0), (foot[0] + s, s), (foot[0], s)], INK, width=1.2)
    for x in (0.9, 2.9):                                          # 다른 λ 를 고르면 길이가 더 길다
        line(f, pn, [(x, 0), a], INK, width=1.3, dash="4 4", opacity=0.6)
        assert math.hypot(a[0] - x, a[1]) > math.hypot(*res)
    f.dot(pn, 0, 0, INK, r=3.5)
    T(f, pn.sx(0.95) - 12, pn.sy(0.82), rich(KET(I_("α")), 18), size=18, color=BLUE, weight="700", anchor="end")
    T(f, pn.sx(3.2) + 6, pn.sy(0) + 28, rich(KET(I_("β")), 18), size=18, color=ORANGE, weight="700", anchor="middle")
    T(f, pn.sx(1.0), pn.sy(0) + 28, rich(["−", I_("λ"), " |", I_("β"), "⟩"], FS), size=FS, color=ORANGE, weight="700")
    T(f, pn.sx(2.0) + 72, pn.sy(1.05), rich(["|", I_("α"), "⟩ + ", I_("λ"), " |", I_("β"), "⟩"], 18), size=18, color=AQUA, weight="700", anchor="start")
    line(f, PX, [(pn.sx(2.0) + 68, pn.sy(1.0)), (pn.sx(2.0) + 6, pn.sy(0.78))], AQUA, width=1.2, dash="3 3")
    FIGS[f.fid] = f.render(cap(7, "Schwarz inequality의 증명에서 고른 <i>λ</i>의 뜻을 실수 벡터로 그린 것. |<i>α</i>⟩에서 |<i>β</i>⟩ 방향의 성분을 빼면 "
        "|<i>β</i>⟩에 수직인 초록색 벡터가 남는다. 다른 <i>λ</i>를 고르면 회색 점선처럼 남는 벡터가 더 길다."))


# ---------------------------------------------------------------- 그림 8
def spin_product():
    f = Fig("gqm-spin-product", W, 306)
    pn = Panel(66, 44, 390, 180, xmin=0, xmax=math.pi, ymin=0, ymax=1.12)
    arr(f, pn, (0, 0), (math.pi * 1.03, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 1.14), INK, width=1.2, opacity=0.7)
    for t, s in ((0, "0"), (math.pi / 2, "π/2"), (math.pi, "π")):
        line(f, pn, [(t, 0), (t, 0.12 if s == "π/2" else 1)], INK, width=1.0, dash="3 4", opacity=0.35)
        T(f, pn.sx(t), pn.sy(0) + 24, s, size=FS)
    prod = lambda t, ph: 16 * stats(SX, spinor(t, ph))[1] * stats(SY, spinor(t, ph))[1]
    low = lambda t: 4 * stats(SZ, spinor(t))[0] ** 2
    for t in (0.2, 0.9, 1.4, 2.5):
        assert abs(prod(t, 0) - low(t)) < 1e-12 and abs(prod(t, math.pi / 2) - low(t)) < 1e-12
        assert abs(prod(t, math.pi / 4) - low(t) - math.sin(t) ** 4 / 4) < 1e-12
    up_, lo_ = samp(lambda t: (t, prod(t, math.pi / 4)), 0, math.pi, 120), samp(lambda t: (t, low(t)), 0, math.pi, 120)
    area(f, pn, up_ + lo_[::-1], BLUE, 0.16)
    line(f, pn, up_, BLUE, width=2.6)
    line(f, pn, lo_, ORANGE, width=2.6)
    T(f, 60, pn.sy(1) + 6, "ħ⁴/16", size=FS, anchor="end")
    T(f, 56, pn.sy(0) + 5, "0", size=FS, anchor="end")
    T(f, pn.sx(math.pi / 2), pn.sy(0.25) - 12, rich([("φ", "i"), " = 45°"], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(math.pi / 2), pn.sy(0.80), rich(["lower bound, ", ("φ", "i"), " = 0° or 90°"], FS), size=FS, color=ORANGE, weight="700")
    line(f, PX, [(pn.sx(math.pi / 2) + 60, pn.sy(0.76)), (pn.sx(2.42) - 2, pn.sy(low(2.42)) - 2)], ORANGE, width=1.2, dash="3 3")
    T(f, 8, 22, "product of two dispersions", size=FS, anchor="start", opacity=0.9)
    T(f, 261, 282, rich(["spin direction: polar angle ", ("θ", "i")], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(8, "<i>S<sub>x</sub></i>와 <i>S<sub>y</sub></i>의 dispersion의 곱(파랑)과 하한 ħ<sup>2</sup>⟨<i>S<sub>z</sub></i>⟩<sup>2</sup>/4(주황). "
        "<i>θ</i>와 <i>φ</i>는 spin 방향의 polar angle과 azimuthal angle이다. 방향이 <i>xz</i>평면이나 <i>yz</i>평면에 있으면 곱이 하한과 같고, "
        "그 사이의 45° 방향에서 가장 많이 벌어진다."))


for draw in (ab_blocks, l_ml_grid, aba_chain, three_filters, path_amplitudes, spin_dispersion, schwarz, spin_product):
    draw()

if __name__ == "__main__":
    main(FIGS, "ch1-5")
