# -*- coding: utf-8 -*-
"""대학원 QM 1-7편 — Position, momentum, translation 의 그림.

    gqm-sum-to-integral   그림 1  이산 spectrum 의 확률과 연속 spectrum 의 확률 밀도
    gqm-position-window   그림 2  폭 Δ 인 검출기를 지나기 전과 후의 wave function
    gqm-translate-wave    그림 3  ψ(x′) 와 ψ(x′ − dx′)
    gqm-order-xT          그림 4  위치를 먼저 읽을 때와 먼저 옮길 때
    gqm-translation-steps 그림 5  (1 − ipΔx′/Nħ)^N 을 작용한 wave function
    (그림 6 은 강의 05 p.12 캡처)

곡선은 모두 식으로 계산한다. 그림 5 는 (1 − (Δx′/N) d/dx′)^N 을 Gaussian 에 작용한 다항식을 직접 구해 그린다.
"""
import numpy as np

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판
G = lambda x, mu, s: math.exp(-(x - mu) ** 2 / (2 * s * s))


def axis_x(f, pn, name, dy=22):
    arr(f, pn, (pn.xmin, 0), (pn.xmax, 0), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(pn.xmax), pn.sy(0) + dy, name, size=FS, anchor="end")


# ---------------------------------------------------------------- 그림 1
def sum_to_integral():
    f = Fig("gqm-sum-to-integral", W, 250)
    rho = lambda x: 0.95 * G(x, -0.75, 0.62) + 0.62 * G(x, 0.95, 0.5)
    for x0, disc in ((14, True), (256, False)):
        pn = Panel(x0, 56, 210, 140, xmin=-2.4, xmax=2.5, ymin=0, ymax=1.05)
        if disc:
            for k in range(-4, 5):
                x = k * 0.5
                line(f, pn, [(x, 0), (x, rho(x))], BLUE, width=5)
            axis_x(f, pn, rich([("a", "i"), "′"], FS))
            T(f, x0 + 105, 20, "discrete", size=FS, weight="700", color=BLUE)
            T(f, x0 + 105, 44, rich(["|⟨", ("a", "i"), "′|", ("α", "i"), "⟩|²"], FS), size=FS)
            T(f, x0 + 105, 240, "sum of heights = 1", size=FS, opacity=0.9)
        else:
            pts = samp(lambda x: (x, rho(x)), -2.3, 2.3, 160)
            a, b = -0.62, -0.38
            line(f, pn, [(a, 0)] + samp(lambda x: (x, rho(x)), a, b, 12) + [(b, 0)], ORANGE, width=1, fill=ORANGE, fill_op=0.75, close=True)
            line(f, pn, pts, BLUE, width=2.4)
            axis_x(f, pn, rich([("ξ", "i"), "′"], FS))
            T(f, pn.sx(-0.5), pn.sy(0) + 22, rich([("dξ", "i"), "′"], FS), size=FS, color=ORANGE, weight="700")
            T(f, x0 + 105, 20, "continuous", size=FS, weight="700", color=BLUE)
            T(f, x0 + 105, 44, rich(["|⟨", ("ξ", "i"), "′|", ("α", "i"), "⟩|²"], FS), size=FS)
            T(f, x0 + 105, 240, "total area = 1", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(1, "이산 spectrum의 확률(왼쪽)과 연속 spectrum의 확률 밀도(오른쪽). 왼쪽에서는 막대의 높이가 확률이다. "
        "오른쪽에서는 폭이 <i>dξ</i>′인 주황색 조각의 넓이가 확률이고, 곡선의 높이는 단위 구간마다의 확률이다."))


# ---------------------------------------------------------------- 그림 2
def position_window():
    f = Fig("gqm-position-window", W, 236)
    psi = lambda x: 0.95 * G(x, -0.5, 0.95) + 0.35 * G(x, 1.5, 0.6)
    c, d = 0.1, 0.62
    for x0, after in ((10, False), (262, True)):
        pn = Panel(x0, 44, 206, 138, xmin=-3, xmax=3.1, ymin=0, ymax=1.08)
        if after:
            line(f, pn, [(c - d / 2, 0)] + samp(lambda x: (x, psi(x)), c - d / 2, c + d / 2, 30) + [(c + d / 2, 0)], ORANGE, width=1, fill=ORANGE, fill_op=0.35, close=True)
            line(f, pn, [(-2.9, 0), (c - d / 2, 0), (c - d / 2, psi(c - d / 2))]
                 + samp(lambda x: (x, psi(x)), c - d / 2, c + d / 2, 30)
                 + [(c + d / 2, 0), (2.9, 0)], ORANGE, width=2.6)
            T(f, x0 + 103, 24, "after the count", size=FS, weight="700", color=ORANGE)
        else:
            line(f, pn, samp(lambda x: (x, psi(x)), -2.9, 2.9, 160), BLUE, width=2.6)
            T(f, x0 + 103, 24, "before", size=FS, weight="700", color=BLUE)
        for s in (-1, 1):
            x = c + s * d / 2
            line(f, pn, [(x, 0), (x, 1.05)], INK, width=1.2, dash="4 4", opacity=0.7)
            line(f, pn, [(x, 0), (x, -0.05)], INK, width=1.4)
        axis_x(f, pn, rich([("x", "i"), "″"], FS))
        T(f, pn.sx(c), pn.sy(0) + 22, rich([("x", "i"), "′"], FS), size=FS)
        y = pn.sy(0) + 38
        arr(f, PX, (pn.sx(c), y), (pn.sx(c - d / 2) - 1, y), INK, width=1.2)
        arr(f, PX, (pn.sx(c), y), (pn.sx(c + d / 2) + 1, y), INK, width=1.2)
        T(f, pn.sx(c + d / 2) + 8, y + 6, "Δ", size=FS, anchor="start")
    arrow(f, "M222,112 L252,112", INK, width=2.0)
    FIGS[f.fid] = f.render(cap(2, "폭이 Δ인 검출기가 입자를 검출하기 전(왼쪽)과 후(오른쪽)의 ⟨<i>x</i>″|<i>α</i>⟩. 구간 안의 값은 그대로 남고 "
        "밖의 값은 0이 된다. 오른쪽은 다시 normalize하지 않은 것이다."))


# ---------------------------------------------------------------- 그림 3
def translate_wave():
    f = Fig("gqm-translate-wave", W, 262)
    psi = lambda x: G(x, -0.9, 0.62) + 0.45 * G(x, 0.35, 0.5)
    s, p = 1.15, 1.95
    pn = Panel(20, 34, 440, 164, xmin=-3, xmax=3.6, ymin=0, ymax=1.12)
    line(f, pn, samp(lambda x: (x, psi(x)), -2.9, 3.4, 200), BLUE, width=2.4)
    line(f, pn, samp(lambda x: (x, psi(x - s)), -2.9, 3.4, 200), ORANGE, width=2.4)
    axis_x(f, pn, "position")
    h = psi(p - s)
    for x, col in ((p - s, BLUE), (p, ORANGE)):
        line(f, pn, [(x, 0), (x, h)], INK, width=1.2, dash="4 4", opacity=0.7)
        f.dot(pn, x, h, col, r=5)
    arr(f, pn, (p - s + .08, h), (p - .08, h), INK, width=2.0)
    T(f, pn.sx(p - s / 2), pn.sy(h) - 10, rich([("d", "i"), ("x", "b"), "′"], FS), size=FS, weight="700")
    T(f, pn.sx(p - s), pn.sy(0) + 22, rich([("x", "b"), "′ − ", ("d", "i"), ("x", "b"), "′"], FS), size=FS)
    T(f, pn.sx(p), pn.sy(0) + 22, rich([("x", "b"), "′"], FS), size=FS)
    T(f, pn.sx(-1.55), pn.sy(0.86), rich(["⟨", ("x", "b"), "′|", ("α", "i"), "⟩"], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, pn.sx(0.75), pn.sy(0.97), rich(["⟨", ("x", "b"), "′ − ", ("d", "i"), ("x", "b"), "′|", ("α", "i"), "⟩"], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, 240, 250, rich(["new value at ", ("x", "b"), "′ = old value at ", ("x", "b"), "′ − ", ("d", "i"), ("x", "b"), "′"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(3, "Translation을 하기 전(파랑)과 후(주황)의 wave function. 옮긴 뒤 <b>x</b>′에 있는 값은 옮기기 전에 "
        "<b>x</b>′ − <i>d</i><b>x</b>′에 있던 값이다. 잘 보이도록 <i>d</i><b>x</b>′을 크게 그렸다."))


# ---------------------------------------------------------------- 그림 4
def order_xt():
    f = Fig("gqm-order-xT", W, 252)
    xa, xb = 70, 250
    for y, first, col in ((84, "T", ORANGE), (196, "x", BLUE)):
        line(f, PX, [(24, y), (312, y)], INK, width=1.2, opacity=0.6)
        for x in (xa, xb):
            line(f, PX, [(x, y - 5), (x, y + 5)], INK, width=1.4)
        arrow(f, "M%d,%d Q%d,%d %d,%d" % (xa, y - 10, (xa + xb) / 2, y - 50, xb - 4, y - 12), INK, width=1.8)
        T(f, (xa + xb) / 2, y - 36, rich([("𝒯", ""), "(", ("d", "i"), ("x", "b"), "′)"], FS), size=FS)
        f.dot(PX, xa, y, INK if first == "T" else col, r=5)
        f.dot(PX, xb, y, INK if first == "x" else col, r=5)
        T(f, xa, y + 26, rich([("x", "b"), "′"], FS), size=FS, color=col if first == "x" else INK, weight="700")
        T(f, xb, y + 26, rich([("x", "b"), "′ + ", ("d", "i"), ("x", "b"), "′"], FS), size=FS, color=col if first == "T" else INK, weight="700")
        read = xb if first == "T" else xa
        f.raw('<circle cx="%d" cy="%d" r="11" fill="none" stroke="%s" stroke-width="2"/>' % (read, y, col))
    T(f, 10, 24, rich([("x", "b"), " ", ("𝒯", ""), "(", ("d", "i"), ("x", "b"), "′) : move, then read"], FS), size=FS, anchor="start", weight="700", color=ORANGE)
    T(f, 10, 138, rich([("𝒯", ""), "(", ("d", "i"), ("x", "b"), "′) ", ("x", "b"), " : read, then move"], FS), size=FS, anchor="start", weight="700", color=BLUE)
    T(f, 330, 78, "value read", size=FS, anchor="start", opacity=0.85)
    T(f, 330, 100, rich([("x", "b"), "′ + ", ("d", "i"), ("x", "b"), "′"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 330, 190, "value read", size=FS, anchor="start", opacity=0.85)
    T(f, 330, 212, rich([("x", "b"), "′"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 440, 146, rich(["difference ", ("d", "i"), ("x", "b"), "′"], FS), size=FS, anchor="end", weight="700")
    FIGS[f.fid] = f.render(cap(4, "|<b>x</b>′⟩에 두 operator를 순서를 바꾸어 작용할 때. 동그라미를 두른 점이 위치 operator가 eigenvalue를 "
        "읽는 자리이다. 먼저 옮기면 <i>d</i><b>x</b>′만큼 큰 값을 읽는다."))


# ---------------------------------------------------------------- 그림 5
def steps(N, s):
    """(1 − (s/N) d/dx)^N e^{−x²/2} = P(x) e^{−x²/2} 의 P. 미분은 P′ − xP 로 한다."""
    X = np.polynomial.Polynomial([0, 1])
    P = np.polynomial.Polynomial([1.0])
    for _ in range(N):
        P = P - (s / N) * (P.deriv() - X * P)
    return lambda x: float(P(x)) * math.exp(-x * x / 2)


def translation_steps():
    f = Fig("gqm-translation-steps", W, 372)
    s = 2.0
    for row, (N, col) in enumerate(((1, ORANGE), (4, AQUA), (20, BLUE))):
        pn = Panel(96, 22 + 108 * row, 366, 88, xmin=-3.2, xmax=6, ymin=-0.35, ymax=1.75)
        line(f, pn, [(-3.2, 0), (6, 0)], INK, width=1.0, opacity=0.5)
        g = steps(N, s)
        line(f, pn, samp(lambda x: (x, G(x, 0, 1)), -3.2, 6, 160), INK, width=1.4, dash="2 4", opacity=0.75)
        line(f, pn, samp(lambda x: (x, G(x, s, 1)), -3.2, 6, 160), INK, width=1.6, opacity=0.85)
        line(f, pn, samp(lambda x: (x, g(x)), -3.2, 6, 220), col, width=2.6)
        T(f, 8, pn.sy(0.45), rich([("N", "i"), " = %d" % N], 17), size=17, anchor="start", color=col, weight="700")
    for x, name in ((0, "0"), (s, rich([("Δx", "i"), "′"], FS))):
        line(f, pn, [(x, 0), (x, -0.12)], INK, width=1.4)
        T(f, pn.sx(x), pn.sy(0) + 26, name, size=FS)
    T(f, pn.sx(6), pn.sy(0) + 26, rich([("x", "i"), "′"], FS), size=FS, anchor="end")
    T(f, 240, 364, "dotted: start,  thin line: exact translation", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(5, "Gaussian인 wave function에 1 − <i>ip</i><sub><i>x</i></sub>Δ<i>x</i>′/<i>N</i>ħ를 <i>N</i>번 작용한 결과. "
        "Δ<i>x</i>′은 Gaussian의 표준편차의 두 배로 잡았다. 점선은 처음의 함수이고 가는 실선은 모양을 바꾸지 않고 Δ<i>x</i>′만큼 옮긴 함수이다. "
        "한 번에 옮기면 모양이 일그러지지만 잘게 나눌수록 가는 실선에 가까워진다."))


sum_to_integral()
position_window()
translate_wave()
order_xt()
translation_steps()

if __name__ == "__main__":
    main(FIGS, "ch1-7")
