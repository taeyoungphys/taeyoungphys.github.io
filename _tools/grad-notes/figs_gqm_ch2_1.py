# -*- coding: utf-8 -*-
"""대학원 QM 2-1편 — Time evolution과 Schrödinger equation 의 그림.

    gqm-u-compose      그림 1  이어 붙인 time evolution
    gqm-exp-steps      그림 2  (1 − iθ/N)^N 이 e^{−iθ} 로 가는 모습
    gqm-dyson-order    그림 3  Dyson series 의 적분 범위
    gqm-shift-taylor   그림 4  Taylor 급수로 옮긴 wave function
    (그림 5 는 강의 07 p.15 캡처)
    gqm-sx-prob        그림 6  S_x± 의 확률
    gqm-correlation    그림 7  에너지의 폭과 |C(t)|

곡선과 점은 모두 본문의 식으로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판
U = lambda a, b: [("𝒰", ""), "("] + a + [", "] + b + [")"]
t_ = lambda k: [("t", "i"), (str(k), "_")]


# ---------------------------------------------------------------- 그림 1
def u_compose():
    f = Fig("gqm-u-compose", W, 232)
    y, xs = 132, (56, 232, 424)
    arr(f, PX, (20, y), (466, y), INK, width=1.3, opacity=0.75)
    T(f, 466, y + 24, rich([("t", "i")], FS), size=FS, anchor="end")
    for k, x in enumerate(xs):
        line(f, PX, [(x, y - 6), (x, y + 6)], INK, width=2)
        T(f, x, y + 27, rich(t_(k), FS), size=FS)
    for a, b, col, seg, h in ((0, 1, BLUE, U(t_(1), t_(0)), 62), (1, 2, ORANGE, U(t_(2), t_(1)), 62)):
        x0, x1 = xs[a] + 5, xs[b] - 5
        arrow(f, "M%d,%d Q%d,%d %d,%d" % (x0, y - 10, (x0 + x1) / 2, y - 10 - h, x1, y - 11), col, width=2.4)
        T(f, (x0 + x1) / 2, y - 14, rich(seg, FS), size=FS, color=col, weight="700")
    arrow(f, "M%d,%d Q%d,%d %d,%d" % (xs[0], y - 14, (xs[0] + xs[2]) / 2, -46, xs[2] - 2, y - 16), AQUA, width=2.4)
    T(f, 240, 18, rich(U(t_(2), t_(0)), FS), size=FS, color=AQUA, weight="700")
    T(f, 96, 208, rich(U(t_(2), t_(0)) + ["  ="], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, 190, 208, rich(U(t_(2), t_(1)), FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, 264, 208, rich(U(t_(1), t_(0)), FS), size=FS, color=BLUE, weight="700", anchor="start")
    T(f, 342, 208, "right to left", size=FS, anchor="start", opacity=0.85)
    FIGS[f.fid] = f.render(cap(1, "Time evolution을 이어 붙이기. 파란 변화가 먼저 일어나므로 식에서는 오른쪽에 놓인다. "
        "한 번에 간 초록색 변화와 결과가 같다."))


# ---------------------------------------------------------------- 그림 2
def exp_steps():
    f = Fig("gqm-exp-steps", W, 356)
    th = math.pi / 2
    s = 190.0                                                  # 두 축의 눈금을 같게 한다
    pn = Panel(60, 30, 2.0 * s, 1.62 * s, xmin=-0.72, xmax=1.28, ymin=-1.62, ymax=0.0)
    arr(f, pn, (-0.72, 0), (1.28, 0), INK, width=1.1, opacity=0.6)
    arr(f, pn, (0, 0.06), (0, -1.62), INK, width=1.1, opacity=0.6)
    line(f, pn, samp(lambda a: (math.cos(a), math.sin(a)), 0, -2.12, 90), INK, width=1.5, dash="5 4", opacity=0.75)
    for n, col in ((1, ORANGE), (2, AQUA), (8, BLUE)):
        pts, z = [(1.0, 0.0)], 1 + 0j
        for _ in range(n):
            z *= 1 - 1j * th / n
            pts.append((z.real, z.imag))
        assert abs(z) > 1
        line(f, pn, pts, col, width=2.2)
        for p in pts[1:]:
            f.dot(pn, p[0], p[1], col, r=3.2 if n == 8 else 4.4)
    z1, z2 = 1 - 1j * th, (1 - 1j * th / 2) ** 2
    T(f, pn.sx(z1.real) - 10, pn.sy(z1.imag) + 5, rich([("N", "i"), " = 1"], FS), size=FS, anchor="end", color=ORANGE, weight="700")
    T(f, pn.sx(z2.real) - 10, pn.sy(z2.imag) + 6, rich([("N", "i"), " = 2"], FS), size=FS, anchor="end", color=AQUA, weight="700")
    T(f, pn.sx(.27), pn.sy(-.80), rich([("N", "i"), " = 8"], FS), size=FS, anchor="middle", color=BLUE, weight="700")
    f.dot(pn, 0, -1, INK, r=5)
    T(f, pn.sx(0) - 12, pn.sy(-1) + 28, rich([("e", "i"), ("−iθ", "i^"), " = −", ("i", "i")], FS), size=FS, anchor="end")
    f.dot(pn, 1, 0, INK, r=5)
    T(f, pn.sx(1) + 4, pn.sy(0) - 11, "1", size=FS)
    T(f, pn.sx(1.28), pn.sy(0) + 22, "Re", size=FS, anchor="end", opacity=0.85)
    T(f, pn.sx(0) - 10, pn.sy(-1.62) + 4, "Im", size=FS, anchor="end", opacity=0.85)
    T(f, 22, pn.sy(0) + 48, rich([("θ", "i"), " = π/2"], FS), size=FS, anchor="start", opacity=0.9)
    FIGS[f.fid] = f.render(cap(2, "<i>θ</i> = π/2일 때 (1 − <i>iθ</i>/<i>N</i>)를 <i>N</i>번 곱하는 과정. 점선은 크기가 1인 원이다. "
        "한 번에 곱하면(주황) 원을 크게 벗어나지만, 잘게 나누어 곱하면(파랑) 원을 따라 <i>e</i><sup>−<i>iθ</i></sup>에 가까워진다."))


# ---------------------------------------------------------------- 그림 3
def dyson_order():
    f = Fig("gqm-dyson-order", W, 306)
    x0, y0, s = 122, 250, 204
    pn = Panel(x0, y0 - s, s, s, xmin=0, xmax=1, ymin=0, ymax=1)
    area(f, pn, [(0, 0), (1, 0), (1, 1)], BLUE, op=0.42)
    area(f, pn, [(0, 0), (0, 1), (1, 1)], INK, op=0.08)
    line(f, pn, [(0, 0), (1, 0), (1, 1), (0, 1)], INK, width=1.2, opacity=0.7, close=True)
    line(f, pn, [(0, 0), (1, 1)], INK, width=1.4, dash="5 4")
    arr(f, pn, (0, 0), (1.22, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 1.2), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(1.24) + 4, y0 + 5, rich(t_(1), FS), size=FS, anchor="start")
    T(f, x0 - 12, pn.sy(1.16), rich(t_(2), FS), size=FS, anchor="end")
    for v, name in ((0, t_(0)), (1, [("t", "i")])):
        T(f, pn.sx(v), y0 + 24, rich(name, FS), size=FS)
        T(f, x0 - 12, pn.sy(v) + 5, rich(name, FS), size=FS, anchor="end")
    H = lambda k: [("H", "i"), "("] + t_(k) + [")"]
    T(f, pn.sx(.66), pn.sy(.28), rich(H(1) + H(2), FS), size=FS, weight="700")
    T(f, pn.sx(.66), pn.sy(.28) + 23, rich(t_(1) + [" > "] + t_(2), FS), size=FS)
    T(f, pn.sx(.33), pn.sy(.76), rich(H(2) + H(1), FS), size=FS, weight="700")
    T(f, pn.sx(.33), pn.sy(.76) + 23, rich(t_(2) + [" > "] + t_(1), FS), size=FS)
    T(f, 346, 112, "later time", size=FS, anchor="start", opacity=0.9)
    T(f, 346, 134, "on the left", size=FS, anchor="start", opacity=0.9)
    FIGS[f.fid] = f.render(cap(3, "Dyson series의 2차 항에서 적분하는 범위(파란 삼각형). 나머지 절반은 두 시각의 이름을 바꾼 것이다. "
        "<i>H</i>가 commute하면 두 절반의 적분이 같아서, 정사각형 전체에서 적분한 값의 ½이 된다."))


# ---------------------------------------------------------------- 그림 4
def shift_taylor():
    f = Fig("gqm-shift-taylor", W, 274)
    pn = Panel(24, 34, 432, 190, xmin=-2.9, xmax=4.0, ymin=-0.18, ymax=1.12)
    d = 0.9
    psi = lambda x: math.exp(-x * x / 2)
    herm = [lambda x: 1.0, lambda x: x, lambda x: x * x - 1, lambda x: x ** 3 - 3 * x]     # ψ⁽ⁿ⁾ = (−1)ⁿ He_n ψ
    part = lambda n: lambda x: sum(d ** k / math.factorial(k) * herm[k](x) for k in range(n + 1)) * psi(x)
    assert all(abs(part(3)(x) - psi(x - d)) < 0.12 for x in (-2, -1, 0, 1, 2, 3))
    arr(f, pn, (-2.9, 0), (4.0, 0), INK, width=1.1, opacity=0.6)
    T(f, pn.sx(4.0), pn.sy(0) + 22, rich([("x", "i")], FS), size=FS, anchor="end")
    g = lambda fn: samp(lambda x: (x, fn(x)), -2.8, 3.8, 140)
    line(f, pn, g(psi), INK, width=1.6, opacity=0.75)
    line(f, pn, g(part(1)), ORANGE, width=2.0, dash="3 4")
    line(f, pn, g(part(3)), AQUA, width=2.2, dash="8 4")
    line(f, pn, g(lambda x: psi(x - d)), BLUE, width=2.6)
    T(f, pn.sx(-0.5) - 22, pn.sy(.93), rich([("ψ", "i"), "(", ("x", "i"), ")"], FS), size=FS, anchor="end")
    T(f, pn.sx(1.75), pn.sy(.86), rich([("ψ", "i"), "(", ("x", "i"), " − Δ", ("x", "i"), "′)"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(2.15), pn.sy(.60), "up to order 3", size=FS, anchor="start", color=AQUA, weight="700")
    T(f, pn.sx(2.45), pn.sy(.38), "up to order 1", size=FS, anchor="start", color=ORANGE, weight="700")
    yb = pn.sy(0) + 14
    for v in (0, d):
        line(f, PX, [(pn.sx(v), yb - 6), (pn.sx(v), yb + 12)], INK, width=1.2, opacity=0.7)
    arr(f, PX, (pn.sx(0), yb + 3), (pn.sx(d), yb + 3), INK, width=1.5)
    T(f, pn.sx(d / 2), yb + 28, rich(["Δ", ("x", "i"), "′"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(4, "가우스 함수 <i>ψ</i>(<i>x</i>)를 오른쪽으로 옮기기. 점선은 exp(−Δ<i>x</i>′ <i>d</i>/<i>dx</i>)의 급수를 "
        "1차 항과 3차 항까지만 더하여 <i>ψ</i>(<i>x</i>)에 작용한 것이다. 항을 더할수록 파란 곡선에 가까워진다."))


# ---------------------------------------------------------------- 그림 6
def sx_prob():
    f = Fig("gqm-sx-prob", W, 270)
    pn = Panel(52, 44, 396, 170, xmin=0, xmax=2 * math.pi, ymin=0, ymax=1)
    arr(f, pn, (0, 0), (2 * math.pi * 1.04, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 1.14), INK, width=1.2, opacity=0.7)
    line(f, pn, [(0, 1), (2 * math.pi, 1)], INK, width=1.1, dash="4 4", opacity=0.6)
    line(f, pn, samp(lambda a: (a, math.cos(a / 2) ** 2), 0, 2 * math.pi, 100), BLUE, width=2.8)
    line(f, pn, samp(lambda a: (a, math.sin(a / 2) ** 2), 0, 2 * math.pi, 100), ORANGE, width=2.8)
    for v, name in ((0, "0"), (math.pi / 2, "π/2"), (math.pi, "π"), (3 * math.pi / 2, "3π/2"), (2 * math.pi, "2π")):
        line(f, PX, [(pn.sx(v), pn.sy(0) - 4), (pn.sx(v), pn.sy(0) + 4)], INK, width=1.2, opacity=0.8)
        T(f, pn.sx(v), pn.sy(0) + 23, name, size=FS)
    T(f, pn.sx(math.pi), pn.sy(0) + 48, rich([("ωt", "i")], FS), size=FS)
    T(f, 42, pn.sy(1) + 5, "1", size=FS, anchor="end")
    T(f, 42, pn.sy(.5) + 5, "½", size=FS, anchor="end")
    line(f, PX, [(48, pn.sy(.5)), (56, pn.sy(.5))], INK, width=1.2, opacity=0.8)
    Sx = lambda s: [("S", "i"), ("x", "i_"), s]
    T(f, pn.sx(.62), pn.sy(.66), rich(Sx("+"), FS), size=FS, color=BLUE, weight="700", anchor="middle")
    T(f, pn.sx(.80), pn.sy(.30), rich(Sx("−"), FS), size=FS, color=ORANGE, weight="700", anchor="middle")
    T(f, 66, 22, "probability", size=FS, anchor="start", opacity=0.9)
    T(f, pn.sx(math.pi), 36, "sum = 1", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(6, "<i>S<sub>x</sub></i>+에서 출발한 spin의 <i>S<sub>x</sub></i>를 시각 <i>t</i>에 잴 때의 확률. "
        "<i>ωt</i> = π이면 spin이 −<i>x</i> 방향이 되어 반드시 <i>S<sub>x</sub></i>−가 나오고, 2π에서 처음으로 돌아온다."))


# ---------------------------------------------------------------- 그림 7
def correlation():
    f = Fig("gqm-correlation", W, 290)
    narrow, wide = 1.0, 2.5                                    # ΔE 의 비
    g = lambda s: lambda e: math.exp(-e * e / (2 * s * s)) / s
    pl = Panel(14, 54, 190, 160, xmin=-6.6, xmax=6.6, ymin=0, ymax=1.05)
    arr(f, pl, (-6.6, 0), (6.9, 0), INK, width=1.2, opacity=0.7)
    for s, col in ((narrow, BLUE), (wide, ORANGE)):
        pts = samp(lambda e: (e, g(s)(e)), -6.4, 6.4, 120)
        area(f, pl, [(-6.4, 0)] + pts + [(6.4, 0)], col, op=0.16)
        line(f, pl, pts, col, width=2.4)
    T(f, pl.sx(0), pl.sy(0) + 22, rich([("E", "i"), ("0", "_")], FS), size=FS)
    T(f, pl.sx(6.6), pl.sy(0) + 22, rich([("E", "i")], FS), size=FS, anchor="end")
    T(f, 14, 24, rich(["|", ("g", "i"), "(", ("E", "i"), ")|", ("2", "^"), " ", ("ρ", "i"), "(", ("E", "i"), ")"], FS), size=FS, anchor="start", opacity=0.95)
    T(f, pl.sx(1.3), pl.sy(.78), "narrow", size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pl.sx(2.9), pl.sy(.34), "wide", size=FS, anchor="start", color=ORANGE, weight="700")
    pr = Panel(262, 54, 194, 160, xmin=0, xmax=3.0, ymin=0, ymax=1.05)
    arr(f, pr, (0, 0), (3.12, 0), INK, width=1.2, opacity=0.7)
    arr(f, pr, (0, 0), (0, 1.16), INK, width=1.2, opacity=0.7)
    for s, col in ((narrow, BLUE), (wide, ORANGE)):
        C = lambda t: math.exp(-(s * t) ** 2 / 2)              # 가우스 분포의 |C(t)|, 시간의 단위는 ħ/ΔE(narrow)
        line(f, pr, samp(lambda t: (t, C(t)), 0, 3, 100), col, width=2.6)
        line(f, pr, [(1 / s, 0), (1 / s, C(1 / s))], col, width=1.5, dash="4 3")
        f.dot(pr, 1 / s, C(1 / s), col, r=4.5)
        assert abs(C(1 / s) - 0.6065) < 1e-3
    T(f, 262, 24, rich(["|", ("C", "i"), "(", ("t", "i"), ")|"], FS), size=FS, anchor="start", opacity=0.95)
    T(f, 252, pr.sy(1) + 5, "1", size=FS, anchor="end")
    T(f, pr.sx(3.0), pr.sy(0) + 22, rich([("t", "i")], FS), size=FS, anchor="end")
    T(f, pr.sx(.4), pr.sy(0) + 44, rich(["ħ/Δ", ("E", "i")], FS), size=FS, color=ORANGE, weight="700", anchor="middle")
    T(f, pr.sx(1.0) + 6, pr.sy(0) + 22, rich(["ħ/Δ", ("E", "i")], FS), size=FS, color=BLUE, weight="700", anchor="middle")
    line(f, PX, [(pr.sx(.4), pr.sy(0) + 5), (pr.sx(.4), pr.sy(0) + 28)], ORANGE, width=1.3, opacity=0.8)
    FIGS[f.fid] = f.render(cap(7, "에너지의 확률분포가 가우스 분포일 때 그 폭(왼쪽)과 |<i>C</i>(<i>t</i>)|(오른쪽). "
        "폭이 넓은 주황색 state가 처음 모습을 더 빨리 잃는다. 점은 <i>t</i> = ħ/Δ<i>E</i>인 곳이고, 여기서 |<i>C</i>|는 약 0.61이다."))


u_compose()
exp_steps()
dyson_order()
shift_taylor()
sx_prob()
correlation()

if __name__ == "__main__":
    main(FIGS, "ch2-1")
