# -*- coding: utf-8 -*-
"""대학원 QM 1-8편 — Position space와 momentum space의 wave function 의 그림.

강의 06 에는 식만 있고 그림이 없으므로 모두 새로 그린다.

    gqm-overlap-product   그림 1  두 wave function 의 곱과 overlap
    gqm-shift-slope       그림 2  조금 옮겼을 때 한 자리의 값이 바뀌는 양
    gqm-momentum-wave     그림 3  ⟨x′|p′⟩ 의 실수부와 허수부
    gqm-gaussian-packet   그림 4  Gaussian wave packet 과 확률 밀도
    gqm-gaussian-widths   그림 5  d 를 바꿀 때 위치와 운동량의 확률 밀도

곡선은 모두 본문의 식으로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판


def axis_x(f, pn, name, dy=22):
    arr(f, pn, (pn.xmin, 0), (pn.xmax, 0), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(pn.xmax), pn.sy(0) + dy, name, size=FS, anchor="end")


XP = rich([("x", "i"), "′"], FS)
PP = rich([("p", "i"), "′"], FS)


# ---------------------------------------------------------------- 그림 1
def overlap_product():
    f = Fig("gqm-overlap-product", W, 288)
    c = math.pi ** -0.25
    g = lambda x: c * math.exp(-x * x / 2)
    u1 = lambda x: math.sqrt(2) * x * g(x)                        # g 와 직교하는 홀함수
    for x0, a, b, title in ((10, g, lambda x: g(x - 1.2), "overlap ≠ 0"), (256, g, u1, "overlap = 0")):
        h = 20 / 4000
        s = sum(a(-10 + k * h) * b(-10 + k * h) for k in range(4001)) * h
        assert abs(s - (math.exp(-0.36) if x0 == 10 else 0)) < 1e-9
        T(f, x0 + 107, 20, title, size=FS, weight="700")
        pn = Panel(x0, 34, 214, 110, xmin=-3.4, xmax=3.8, ymin=-0.72, ymax=0.82)
        line(f, pn, samp(lambda x: (x, a(x)), -3.3, 3.6, 140), BLUE, width=2.3)
        line(f, pn, samp(lambda x: (x, b(x)), -3.3, 3.6, 140), ORANGE, width=2.3)
        arr(f, pn, (pn.xmin, 0), (pn.xmax, 0), INK, width=1.1, opacity=0.6)
        q = Panel(x0, 162, 214, 92, xmin=-3.4, xmax=3.8, ymin=-0.5, ymax=0.56)
        pts = samp(lambda x: (x, a(x) * b(x)), -3.3, 3.6, 140)
        line(f, q, [(-3.3, 0)] + pts + [(3.6, 0)], AQUA, width=1, fill=AQUA, fill_op=0.45, close=True)
        line(f, q, pts, AQUA, width=2.0)
        axis_x(f, q, XP)
        if x0 > 100:
            T(f, q.sx(1.0), q.sy(0.12) + 2, "+", size=18, weight="700")
            T(f, q.sx(-1.0), q.sy(-0.2) + 4, "−", size=18, weight="700")
    T(f, 16, 64, rich([("ψ", "i"), ("β", "i_")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 190, 64, rich([("ψ", "i"), ("α", "i_")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 262, 64, rich([("ψ", "i"), ("β", "i_")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 436, 64, rich([("ψ", "i"), ("α", "i_")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 12, 182, "product", size=FS, anchor="start", color=AQUA, weight="700")
    T(f, 240, 280, "overlap = signed area under the product", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(1, "실수인 두 wave function과 그 곱. 곱의 넓이를 부호까지 생각하여 더한 것이 ⟨<i>β</i>|<i>α</i>⟩이다. "
        "왼쪽은 같은 모양을 조금 옮긴 것이어서 많이 겹친다. 오른쪽은 짝함수와 홀함수여서 양의 넓이와 음의 넓이가 지워지고, 두 state는 직교한다."))


# ---------------------------------------------------------------- 그림 2
def shift_slope():
    f = Fig("gqm-shift-slope", W, 276)
    psi = lambda x: math.exp(-x * x / 2)
    d, p = 0.5, 1.25
    pn = Panel(16, 22, 446, 206, xmin=-2.6, xmax=3.6, ymin=0, ymax=1.06)
    line(f, pn, samp(lambda x: (x, psi(x)), -2.5, 3.4, 180), BLUE, width=2.4)
    line(f, pn, samp(lambda x: (x, psi(x - d)), -2.5, 3.4, 180), ORANGE, width=2.4)
    axis_x(f, pn, "position")
    line(f, pn, [(p, 0), (p, psi(p))], INK, width=1.2, dash="4 4", opacity=0.7)
    arr(f, pn, (p, psi(p) + 0.015), (p, psi(p - d) - 0.015), AQUA, width=2.6)
    f.dot(pn, p, psi(p), BLUE, r=5)
    f.dot(pn, p, psi(p - d), ORANGE, r=5)
    arr(f, pn, (0.0, 0.0 + psi(0) + 0.0), (d, psi(0)), INK, width=1.8)
    T(f, pn.sx(d / 2), pn.sy(1) - 8, rich([("Δx", "i"), "′"], FS), size=FS, weight="700")
    T(f, pn.sx(p), pn.sy(0) + 22, XP, size=FS)
    T(f, pn.sx(-1.05), pn.sy(0.74), rich([("ψ", "i"), "(", ("x", "i"), "′)"], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, pn.sx(1.45), pn.sy(0.80), rich([("ψ", "i"), "(", ("x", "i"), "′ − ", ("Δx", "i"), "′)"], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(1.95), pn.sy(0.55), rich(["≈ −", ("Δx", "i"), "′ ∂", ("ψ", "i"), "/∂", ("x", "i"), "′"], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, 240, 268, "where the slope is negative, the value goes up", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(2, "Wave function을 오른쪽으로 Δ<i>x</i>′만큼 옮길 때 한 자리 <i>x</i>′에서 값이 바뀌는 양(초록 화살표). "
        "변화는 기울기에 비례하고 부호는 반대이다. 잘 보이도록 Δ<i>x</i>′을 크게 그렸다."))


# ---------------------------------------------------------------- 그림 3
def momentum_wave():
    f = Fig("gqm-momentum-wave", W, 236)
    pn = Panel(16, 50, 446, 130, xmin=-0.05, xmax=2.6, ymin=-1.15, ymax=1.15)
    arr(f, pn, (-0.05, 0), (2.6, 0), INK, width=1.2, opacity=0.6)
    for s in (1, -1):
        line(f, pn, [(0, s), (2.5, s)], INK, width=1.2, dash="5 4", opacity=0.55)
    line(f, pn, samp(lambda x: (x, math.cos(2 * math.pi * x)), 0, 2.5, 220), BLUE, width=2.4)
    line(f, pn, samp(lambda x: (x, math.sin(2 * math.pi * x)), 0, 2.5, 220), ORANGE, width=2.4)
    darrow(f, PX, (pn.sx(0), 198), (pn.sx(1), 198))
    for x in (0, 1):
        line(f, PX, [(pn.sx(x), 190), (pn.sx(x), 206)], INK, width=1.2)
    T(f, pn.sx(0.5), 224, rich([("λ", "i"), " = 2πħ/", ("p", "i"), "′"], FS), size=FS, weight="700")
    T(f, 462, 204, XP, size=FS, anchor="end")
    T(f, 16, 22, rich(["Re ⟨", ("x", "i"), "′|", ("p", "i"), "′⟩"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 132, 22, rich(["Im ⟨", ("x", "i"), "′|", ("p", "i"), "′⟩"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 462, 22, "dashed: modulus 1/√(2πħ)", size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(3, "운동량이 <i>p</i>′ &gt; 0으로 정해진 state의 wave function. 실수부와 허수부는 파장 2πħ/<i>p</i>′으로 진동하지만 "
        "크기는 어디에서나 같다. 그래서 입자가 어느 자리에서 발견될 확률 밀도도 모두 같다."))


# ---------------------------------------------------------------- 그림 4
def gaussian_packet():
    f = Fig("gqm-gaussian-packet", W, 330)
    k = 6.0                                                       # d = 1 로 놓은 kd
    a = math.pi ** -0.25
    env = lambda x: a * math.exp(-x * x / 2)
    pn = Panel(16, 34, 446, 136, xmin=-3.4, xmax=3.6, ymin=-0.8, ymax=0.8)
    arr(f, pn, (-3.4, 0), (3.6, 0), INK, width=1.1, opacity=0.6)
    for s in (1, -1):
        line(f, pn, samp(lambda x: (x, s * env(x)), -3.3, 3.4, 120), INK, width=1.4, dash="5 4", opacity=0.75)
    line(f, pn, samp(lambda x: (x, env(x) * math.cos(k * x)), -3.3, 3.4, 420), BLUE, width=2.2)
    T(f, 16, 24, rich(["Re ⟨", ("x", "i"), "′|", ("α", "i"), "⟩"], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 462, 24, "dashed: Gaussian profile", size=FS, anchor="end")
    q = Panel(16, 196, 446, 92, xmin=-3.4, xmax=3.6, ymin=0, ymax=0.64)
    rho = lambda x: env(x) ** 2
    s = 1 / math.sqrt(2)
    line(f, q, [(-s, 0)] + samp(lambda x: (x, rho(x)), -s, s, 40) + [(s, 0)], ORANGE, width=1, fill=ORANGE, fill_op=0.35, close=True)
    line(f, q, samp(lambda x: (x, rho(x)), -3.3, 3.4, 160), ORANGE, width=2.4)
    axis_x(f, q, XP)
    T(f, 16, 206, rich(["|⟨", ("x", "i"), "′|", ("α", "i"), "⟩|²"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    for x, nm in ((-s, rich(["−", ("d", "i"), "/√2"], FS)), (s, rich([("d", "i"), "/√2"], FS))):
        line(f, q, [(x, 0), (x, -0.05)], INK, width=1.4)
        T(f, q.sx(x) + (-8 if x < 0 else 8), q.sy(0) + 24, nm, size=FS)
    FIGS[f.fid] = f.render(cap(4, "<i>kd</i> = 6인 Gaussian wave packet의 실수부(위)와 확률 밀도(아래). <i>k</i>는 빠르게 진동하는 정도를, "
        "<i>d</i>는 퍼진 폭을 정한다. 확률 밀도에는 진동이 남지 않는다. 색칠한 곳은 평균에서 표준편차 <i>d</i>/√2 안쪽이다."))


# ---------------------------------------------------------------- 그림 5
def gaussian_widths():
    f = Fig("gqm-gaussian-widths", W, 330)
    T(f, 130, 20, "position space", size=FS, weight="700", color=ORANGE)
    T(f, 365, 20, "momentum space", size=FS, weight="700", color=BLUE)
    top = 0.6 / 0.5 * 1.06
    for y, d in ((40, 0.5), (186, 2.0)):                          # 길이는 d₀, 운동량은 ħ/d₀ 를 단위로 한다
        a = Panel(14, y, 220, 92, xmin=-4.2, xmax=4.4, ymin=0, ymax=top)
        b = Panel(250, y, 220, 92, xmin=-4.2, xmax=4.4, ymin=0, ymax=top)
        rx = lambda x: math.exp(-(x / d) ** 2) / (math.sqrt(math.pi) * d)
        rp = lambda p: d * math.exp(-(p * d) ** 2) / math.sqrt(math.pi)      # p 는 ħk 에서 잰 값
        for pn, r, col in ((a, rx, ORANGE), (b, rp, BLUE)):
            h = 24 / 4000
            assert abs(sum(r(-12 + j * h) for j in range(4001)) * h - 1) < 1e-6
            line(f, pn, [(-4.1, 0)] + samp(lambda x: (x, r(x)), -4.1, 4.2, 200) + [(4.2, 0)], col, width=1, fill=col, fill_op=0.3, close=True)
            line(f, pn, samp(lambda x: (x, r(x)), -4.1, 4.2, 200), col, width=2.3)
            arr(f, pn, (-4.2, 0), (4.4, 0), INK, width=1.1, opacity=0.6)
        line(f, a, [(0, 0), (0, -0.06)], INK, width=1.4)
        line(f, b, [(0, 0), (0, -0.06)], INK, width=1.4)
        T(f, a.sx(0), a.sy(0) + 22, "0", size=FS)
        T(f, b.sx(0), b.sy(0) + 22, rich(["ħ", ("k", "i")], FS), size=FS)
        T(f, a.sx(4.4), a.sy(0) + 22, XP, size=FS, anchor="end")
        T(f, b.sx(4.4), b.sy(0) + 22, PP, size=FS, anchor="end")
        T(f, 16, y + 20, rich(["small " if d < 1 else "large ", ("d", "i")], FS), size=FS, anchor="start")
    T(f, 240, 322, "every shaded area is 1", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(5, "<i>d</i>를 네 배로 늘렸을 때 위치(왼쪽)와 운동량(오른쪽)의 확률 밀도. 위아래 그림의 눈금은 같다. "
        "위치의 폭은 네 배로 넓어지고 운동량의 폭은 네 배로 좁아지므로 두 폭의 곱은 변하지 않는다."))


overlap_product()
shift_slope()
momentum_wave()
gaussian_packet()
gaussian_widths()

if __name__ == "__main__":
    main(FIGS, "ch1-8")
