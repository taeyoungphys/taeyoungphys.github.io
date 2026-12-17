# -*- coding: utf-8 -*-
"""대학원 QM Chapter 2 연습문제의 그림.

    gqm-p2-1        그림 1   Problem 2.1   두 picture 에서 본 spin precession
    gqm-p2-3        그림 2   Problem 2.3   S_x+ 일 확률
    gqm-p2-5        그림 3   Problem 2.5   commutator 와 평행사변형의 넓이
    gqm-p2-6        그림 4   Problem 2.6   sum rule 에 들어가는 항
    gqm-p2-7        그림 5   Problem 2.7   움직이는 wave packet 의 ⟨x·p⟩
    gqm-p2-8        그림 6   Problem 2.8   퍼지는 wave packet 의 폭
    gqm-p2-9        그림 7   Problem 2.9   확률 밀도와 uncertainty product
    gqm-p2-10       그림 8   Problem 2.10  에너지 준위와 확률
    gqm-p2-14       그림 9   Problem 2.14  ±a 사이를 오가는 packet
    gqm-p2-15       그림 10  Problem 2.15  겹친 두 Gaussian
    gqm-p2-24       그림 11  Problem 2.24  영역의 경계면을 지나는 flux
    gqm-p2-28       그림 12  Problem 2.28  가운데에 놓인 입자
    gqm-p2-29       그림 13  Problem 2.29  δ 퍼텐셜의 bound state
    gqm-p2-35       그림 14  Problem 2.35  2차원 k-space 의 고리
    gqm-p2-35-dims  그림 15  Problem 2.35  차원에 따른 density of states
    gqm-p2-39       그림 16  Problem 2.39  z축 둘레의 flux
    gqm-p2-49       그림 17  Problem 2.49  원운동 궤도와 Landau level

그림 9 부터는 figs_gqm02 … 05.py 에 있던 것을 번호만 바꾸어 옮겼다.
값은 모두 이 파일에서 계산한다. 같은 값을 checks/check_ch2-ex.py 로 따로 검산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI = math.pi


def circ(cx, cy, r, t0=0.0, t1=2 * PI, n=80, ry=None):
    ry = r if ry is None else ry
    return samp(lambda t: (cx + r * math.cos(t), cy + ry * math.sin(t)), t0, t1, n)


def out_of_page(f, x, y, r=8, color=INK):
    f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.6"/>'
          '<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s"/>' % (x, y, r, color, x, y, color))


def axes(f, pn, x1, y1, x0=0.0, y0=0.0):
    """그래프의 두 축."""
    arr(f, pn, (x0, 0), (x1, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, y0), (0, y1), INK, width=1.2, opacity=0.7)


# ---------------------------------------------------------------- 그림 1 (Problem 2.1)
def p2_1():
    f = Fig("gqm-p2-1", W, 300)
    w = math.radians(50)                                       # ωt
    f.raw('<line x1="240" y1="40" x2="240" y2="290" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    for x0, name, spin, ax in ((6, "Schrödinger picture", w, 0.0), (246, "Heisenberg picture", 0.0, -w)):
        T(f, x0 + 114, 20, name, size=FS, weight="700")
        pn = Panel(x0, 34, 228, 250, xmin=-1.02, xmax=1.42, ymin=-1.22, ymax=1.46)
        line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * PI, 120), INK, width=1.0, opacity=0.3, close=True)
        ex, ey = (math.cos(ax), math.sin(ax)), (-math.sin(ax), math.cos(ax))
        if ax:
            for q in ((1.18, 0), (0, 1.22)):
                line(f, pn, [(0, 0), q], INK, width=1.0, opacity=0.35, dash="4 4")
        for e, nm in ((ex, "x"), (ey, "y")):
            arr(f, pn, (0, 0), (1.24 * e[0], 1.24 * e[1]), ORANGE, width=2.0)
            p = pn.p(1.24 * e[0], 1.24 * e[1])
            dx, dy = {("x", 0): (2, 22), ("y", 0): (12, 4), ("x", 1): (4, 20), ("y", 1): (4, -9)}[(nm, int(ax != 0))]
            T(f, p[0] + dx, p[1] + dy, rich(sub("S", nm) + ([("(", ""), ("t", "i"), (")", "")] if ax else []), FS), size=FS, color=ORANGE,
              weight="700", anchor="start" if nm == "y" and not ax else "middle")
        s = (math.cos(spin), math.sin(spin))
        c = s[0] * ex[0] + s[1] * ex[1]                         # S_x 축에 내린 길이는 두 그림에서 같다
        assert abs(c - math.cos(w)) < 1e-12
        line(f, pn, [s, (c * ex[0], c * ex[1])], INK, width=1.3, opacity=0.85, dash="4 4")
        arr(f, pn, (0, 0), s, BLUE, width=3.2)
        arc = samp(lambda t: (.36 * math.cos(t), .36 * math.sin(t)), 0.0, (w if spin else -w) * .88, 24)
        line(f, pn, arc, INK, width=1.6, arrow=True)
        m = (w if spin else -w) / 2
        T(f, pn.sx(.56 * math.cos(m)), pn.sy(.56 * math.sin(m)) + 6, rich([("ωt", "i")], FS), size=FS)
        p = pn.p(*s) if spin else pn.p(.62, 0)
        T(f, p[0] + (8 if spin else 0), p[1] - 10, "⟨<tspan font-weight=\"700\">S</tspan>⟩" if spin else "state", size=FS, color=BLUE, weight="700", anchor="start" if spin else "middle")
    FIGS[f.fid] = f.render(cap(1, "<i>S<sub>x</sub></i>+에서 출발한 spin을 +<i>z</i>에서 내려다본 것. 왼쪽에서는 state가 변하여 ⟨<b>S</b>⟩가 반시계 방향으로 돌고, 오른쪽에서는 "
        "state가 그대로이고 <i>S<sub>x</sub></i>(<i>t</i>)와 <i>S<sub>y</sub></i>(<i>t</i>)가 가리키는 방향이 시계 방향으로 돈다. 파란 화살표의 끝에서 <i>S<sub>x</sub></i> 축에 점선을 내렸을 때, 원점에서 점선이 축과 만나는 곳까지의 길이가 ⟨<i>S<sub>x</sub></i>⟩이고 두 그림에서 같다."))


# ---------------------------------------------------------------- 그림 2 (Problem 2.3)
def p2_3():
    f = Fig("gqm-p2-3", W, 262)
    pn = Panel(46, 34, 330, 178, xmin=0, xmax=4 * PI * 1.03, ymin=0, ymax=1.1)
    axes(f, pn, 4 * PI * 1.03, 1.1)
    line(f, pn, [(0, 1), (4 * PI, 1)], INK, width=0.9, opacity=0.25)
    for b, col in ((0.0, INK), (PI / 4, AQUA), (PI / 2, ORANGE)):
        line(f, pn, samp(lambda t: (t, (1 + math.sin(b) * math.cos(t)) / 2), 0, 4 * PI, 240), col, width=2.6)
    for v, nm in ((0, "0"), (.5, "1/2"), (1, "1")):
        T(f, 38, pn.sy(v) + 5.5, nm, size=FS, anchor="end")
    for k in (1, 2, 3, 4):
        line(f, pn, [(k * PI, -.02), (k * PI, .02)], INK, width=1.3, opacity=0.8)
        T(f, pn.sx(k * PI), pn.sy(0) + 22, "π" if k == 1 else "%dπ" % k, size=FS)
    T(f, pn.sx(4 * PI * 1.03) + 12, pn.sy(0) + 6, rich([("ωt", "i")], FS), size=FS, anchor="start")
    T(f, 52, 20, rich(["probability of ", ("S", "i"), ("x", "i_"), " = +ħ/2"], FS), size=FS, anchor="start", opacity=0.9)
    x = pn.sx(4 * PI) + 14
    for v, col, nm in ((1.0, ORANGE, "π/2"), ((1 + math.sin(PI / 4)) / 2, AQUA, "π/4"), (.5, INK, "0")):
        T(f, x, pn.sy(v) + 6, rich([("β", "i"), " = " + nm], FS), size=FS, color=col, weight="700", anchor="start")
    FIGS[f.fid] = f.render(cap(2, "<i>S<sub>x</sub></i>를 재어 +ħ/2를 얻을 확률. 언제나 1/2을 가운데로 진동하고, 진폭은 sin <i>β</i>의 절반이다. "
        "처음 spin이 자기장과 나란하면(<i>β</i> = 0) 변하지 않고, 수직이면(<i>β</i> = π/2) 0과 1 사이를 오간다."))


# ---------------------------------------------------------------- 그림 3 (Problem 2.5)
def p2_5():
    f = Fig("gqm-p2-5", W, 262)
    pn = Panel(40, 20, 420, 200, xmin=-0.12, xmax=2.5, ymin=-0.12, ymax=1.2)
    k = 0.82                                                   # t/m
    A, B = (1, 0), (1, k)
    assert abs((B[0] * A[1] - B[1] * A[0]) + k) < 1e-12        # ad − bc = −t/m
    line(f, pn, [(0, 0), A, (2, k), B], AQUA, width=1.3, fill=AQUA, fill_op=0.22, close=True)
    arr(f, pn, (-.1, 0), (2.5, 0), INK, width=1.2, opacity=0.6)
    arr(f, pn, (0, -.1), (0, 1.2), INK, width=1.2, opacity=0.6)
    arr(f, pn, (0, 0), A, BLUE, width=3.4)
    arr(f, pn, (0, 0), B, ORANGE, width=3.4)
    line(f, pn, [(0, k), B], INK, width=1.1, opacity=0.6, dash="4 4")
    T(f, pn.sx(0) - 8, pn.sy(k) + 6, rich([("t", "i"), "/", ("m", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(1), pn.sy(0) + 24, rich([("x", "i"), "(0)"], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(1) - 4, pn.sy(k) - 12, rich([("x", "i"), "(", ("t", "i"), ")"], FS), size=FS, color=ORANGE, weight="700")
    T(f, pn.sx(1.13), pn.sy(k / 2) + 6, rich(["area = ", ("t", "i"), "/", ("m", "i")], FS), size=FS, color=AQUA, weight="700")
    T(f, pn.sx(2.5), pn.sy(0) + 24, rich(["coefficient of ", ("x", "i"), "(0)"], FS), size=FS, anchor="end")
    T(f, pn.sx(0) + 12, pn.sy(1.2) + 8, rich(["coefficient of ", ("p", "i"), "(0)"], FS), size=FS, anchor="start")
    FIGS[f.fid] = f.render(cap(3, "<i>x</i>(0)과 <i>p</i>(0)의 계수를 가로와 세로로 나타낸 것. Commutator의 크기는 두 화살표가 만드는 평행사변형의 넓이에 ħ를 곱한 값이다. "
        "시간이 흐르면 <i>x</i>(<i>t</i>)의 화살표가 위로 올라가 넓이가 <i>t</i>에 비례하여 커진다."))


# ---------------------------------------------------------------- 그림 4 (Problem 2.6)
def p2_6():
    f = Fig("gqm-p2-6", W, 302)
    well = lambda n, k: 64 / PI ** 2 * n * n * k * k / (k * k - n * n) ** 3 if (k - n) % 2 else 0.0   # ħ²/2m 단위
    up = {n: sum(well(n, k) for k in range(n + 1, 400)) for n in (1, 2, 3)}
    dn = {n: sum(well(n, k) for k in range(1, n)) for n in (1, 2, 3)}
    assert all(abs(up[n] + dn[n] - 1) < 1e-6 for n in up)
    for x0, title, data in ((34, "harmonic oscillator", [(str(n), n + 1.0, -float(n)) for n in range(4)]),
                            (278, "two rigid walls", [(str(n), up[n], dn[n]) for n in (1, 2, 3)])):
        N = len(data)
        pn = Panel(x0, 40, 196, 206, xmin=-.6, xmax=N - .4, ymin=-3.4, ymax=4.4)
        T(f, x0 + 98, 20, title, size=FS, weight="700")
        line(f, pn, [(-.6, 1), (N - .4, 1)], INK, width=1.4, dash="5 4", opacity=0.75)
        for i, (nm, a, b) in enumerate(data):
            line(f, pn, [(i - .28, 0), (i - .28, a), (i + .28, a), (i + .28, 0)], BLUE, width=1.4, fill=BLUE, fill_op=0.5, close=True)
            if b < 0:
                line(f, pn, [(i - .28, 0), (i - .28, b), (i + .28, b), (i + .28, 0)], ORANGE, width=1.4, fill=ORANGE, fill_op=0.5, close=True)
            T(f, pn.sx(i), 266, nm, size=FS)
        line(f, pn, [(-.6, 0), (N - .4, 0)], INK, width=1.3, opacity=0.8)
        for v in (0, 1) if x0 < 100 else ():
            T(f, x0 - 6, pn.sy(v) + 5.5, str(v), size=FS, anchor="end")
        T(f, x0 + 98, 286, rich([("n", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(4, "Energy eigenstate <i>n</i>에서 본 합을 ħ<sup>2</sup>/2<i>m</i>으로 나눈 것. 파랑은 에너지가 더 높은 state들의 항, 주황은 더 낮은 state들의 항을 더한 값이다. "
        "Ground state에는 주황이 없고, 다른 state에서는 둘이 함께 커진다. 어느 경우에나 둘을 더하면 점선의 값 1이 된다."))


# ---------------------------------------------------------------- 그림 5 (Problem 2.7)
def p2_7():
    f = Fig("gqm-p2-7", W, 372)
    A = 2.0                                                    # ⟨x⟩ = a cos ωt, a = 2x0. 에너지는 ħω, ⟨x·p⟩ 는 ħ 단위
    kin = lambda t: .5 + A * A * math.sin(t) ** 2
    pot = lambda t: .5 + A * A * math.cos(t) ** 2
    xp = lambda t: -.5 * A * A * math.sin(2 * t)
    end = 2 * PI
    pn = Panel(40, 40, 300, 140, xmin=0, xmax=end * 1.05, ymin=0, ymax=5.0)
    axes(f, pn, end * 1.05, 5.0)
    line(f, pn, [(0, .5 + A * A / 2), (end, .5 + A * A / 2)], INK, width=1.3, dash="5 4", opacity=0.75)
    line(f, pn, samp(lambda t: (t, kin(t)), 0, end, 160), BLUE, width=2.6)
    line(f, pn, samp(lambda t: (t, pot(t)), 0, end, 160), ORANGE, width=2.6)
    T(f, 352, pn.sy(pot(end)) + 10, rich(["⟨", ("x", "i"), " ", ("dV", "i"), "/", ("dx", "i"), "⟩"], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, 352, pn.sy(.5 + A * A / 2) + 6, "time average", size=FS, anchor="start")
    T(f, 352, pn.sy(kin(end)) + 4, rich(["⟨", ("p", "i"), ("2", "^"), "/", ("m", "i"), "⟩"], FS), size=FS, color=BLUE, weight="700", anchor="start")
    T(f, 40, 24, rich(["units of ħ", ("ω", "i")], FS), size=FS, anchor="start", opacity=0.9)
    pb = Panel(40, 224, 300, 110, xmin=0, xmax=end * 1.05, ymin=-2.3, ymax=2.3)
    axes(f, pb, end * 1.05, 2.3, y0=-2.3)
    line(f, pb, samp(lambda t: (t, xp(t)), 0, end, 160), AQUA, width=2.6)
    T(f, 352, pb.sy(0) - 14, rich(["Re ⟨", ("xp", "i"), "⟩"], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, 352, pb.sy(0) + 12, "(units of ħ)", size=FS, anchor="start", opacity=0.9)
    for k, nm in ((1, "π"), (2, "2π")):
        for q in (pn, pb):
            line(f, q, [(k * PI, 0), (k * PI, .12 * (1 if q is pb else 1.1))], INK, width=1.3, opacity=0.8)
        T(f, pb.sx(k * PI), 358, nm, size=FS)
    T(f, pb.sx(1.5 * PI), 358, rich([("ωt", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(5, "Harmonic oscillator 안에서 ⟨<i>x</i>⟩ = <i>a</i> cos <i>ωt</i>로 움직이는 wave packet (<i>a</i> = 2<i>x</i><sub>0</sub>). "
        "아래 곡선의 기울기는 위의 파란 값에서 주황 값을 뺀 것과 같다. 두 값은 매 순간 다르지만 한 주기 동안 평균하면 같다."))


# ---------------------------------------------------------------- 그림 6 (Problem 2.8)
def p2_8():
    f = Fig("gqm-p2-8", W, 300)
    sg = lambda s0, t: math.sqrt(s0 ** 2 + t * t / (4 * s0 ** 2))      # ħ/m = 1
    s1, s2, end = 1.0, 0.4, 3.0
    pn = Panel(20, 14, 380, 250, xmin=-.1, xmax=end * 1.06, ymin=-3.9, ymax=3.9)
    for s0, col in ((s2, ORANGE), (s1, BLUE)):
        up = samp(lambda t: (t, sg(s0, t)), 0, end, 120)
        dn = [(t, -y) for t, y in up]
        area(f, pn, up + dn[::-1], col, op=0.20)
        line(f, pn, up, col, width=2.6)
        line(f, pn, dn, col, width=2.6)
    arr(f, pn, (0, 0), (end * 1.06, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, -3.9), (0, 3.9), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(0) + 12, 26, rich([("x", "i")], FS), size=FS, anchor="start")
    T(f, pn.sx(end * 1.06) + 8, pn.sy(0) + 6, rich([("t", "i")], FS), size=FS, anchor="start")
    T(f, pn.sx(end) + 8, pn.sy(sg(s2, end)) + 6, "narrow", size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(end) + 8, pn.sy(sg(s1, end)) + 2, "wide", size=FS, color=BLUE, weight="700", anchor="start")
    T(f, pn.sx(0) + 6, 290, rich([("t", "i"), " = 0"], FS), size=FS, anchor="start")
    FIGS[f.fid] = f.render(cap(6, "처음 폭이 다른 두 free wave packet에서 ±√⟨(Δ<i>x</i>)<sup>2</sup>⟩<sub><i>t</i></sub>의 범위. 처음 폭의 비는 1 : 2.5이다. "
        "좁게 시작한 쪽(주황)이 운동량은 더 넓게 퍼져 있으므로 빠르게 퍼져서 넓게 시작한 쪽(파랑)을 앞지른다."))


# ---------------------------------------------------------------- 그림 7 (Problem 2.9)
def p2_9():
    f = Fig("gqm-p2-9", W, 272)
    rho = lambda x: 315 / 256 * (1 - x * x) ** 4               # a = 1
    v = 1 / 11
    g = lambda x: math.exp(-x * x / (2 * v)) / math.sqrt(2 * PI * v)
    pn = Panel(14, 40, 282, 200, xmin=-1.25, xmax=1.25, ymin=0, ymax=1.45)
    T(f, 155, 20, "probability density", size=FS, weight="700")
    cur = samp(lambda x: (x, rho(x)), -1, 1, 160)
    area(f, pn, cur, BLUE, op=0.2)
    line(f, pn, samp(lambda x: (x, g(x)), -1.22, 1.22, 160), ORANGE, width=2.2, dash="6 4")
    line(f, pn, cur, BLUE, width=2.8)
    arr(f, pn, (-1.25, 0), (1.25, 0), INK, width=1.2, opacity=0.7)
    for x, nm in ((-1, rich(["−", ("a", "i")], FS)), (0, "0"), (1, rich([("a", "i")], FS))):
        line(f, pn, [(x, -.015), (x, .03)], INK, width=1.3, opacity=0.8)
        T(f, pn.sx(x), pn.sy(0) + 22, nm, size=FS)
    T(f, pn.sx(1.25), pn.sy(0) - 10, rich([("x′", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(.34), pn.sy(1.06), "Gaussian", size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(-.46), pn.sy(.86), "given", size=FS, color=BLUE, weight="700", anchor="end")
    pr = Panel(338, 40, 132, 200, xmin=-.6, xmax=1.6, ymin=0, ymax=.335)
    T(f, 400, 20, rich(["product / ħ", ("2", "^")], FS), size=FS, weight="700")
    for i, (y, col, nm) in enumerate(((3 / 11, BLUE, "3/11"), (.25, ORANGE, "1/4"))):
        line(f, pr, [(i - .3, 0), (i - .3, y), (i + .3, y), (i + .3, 0)], col, width=1.4, fill=col, fill_op=0.45, close=True)
        T(f, pr.sx(i), pr.sy(y) - 8, nm, size=FS, color=col, weight="700")
    line(f, pr, [(-.6, 0), (1.6, 0)], INK, width=1.3, opacity=0.8)
    T(f, pr.sx(0), pr.sy(0) + 22, "given", size=FS)
    T(f, pr.sx(1) + 6, pr.sy(0) + 22, "Gaussian", size=FS)
    FIGS[f.fid] = f.render(cap(7, "주어진 state의 확률 밀도(파랑)와 ⟨(Δ<i>x</i>)<sup>2</sup>⟩이 같은 Gaussian(주황 점선). 모양이 비슷해서 uncertainty product도 "
        "Gaussian의 12/11배로 조금 클 뿐이다."))


# ---------------------------------------------------------------- 그림 8 (Problem 2.10)
def p2_10():
    f = Fig("gqm-p2-10", W, 262)
    pl = Panel(6, 34, 200, 180, xmin=0, xmax=200, ymin=-1.5, ymax=1.5)
    T(f, 106, 20, "energy", size=FS, weight="700")
    line(f, pl, [(8, .045), (66, .045)], INK, width=2.4)
    line(f, pl, [(8, -.045), (66, -.045)], INK, width=2.4)
    T(f, pl.sx(37), pl.sy(0) - 14, "|<tspan font-style=\"italic\">a′</tspan>⟩, |<tspan font-style=\"italic\">a″</tspan>⟩", size=FS)
    for s, col, nm in ((1, ORANGE, "+"), (-1, BLUE, "−")):
        line(f, pl, [(66, 0), (112, s)], INK, width=1.1, dash="4 4", opacity=0.6)
        line(f, pl, [(112, s), (172, s)], col, width=3.0)
        T(f, pl.sx(142), pl.sy(s) + (-10 if s > 0 else 22), rich([nm, ("δ", "i")], FS), size=FS, color=col, weight="700")
    pn = Panel(252, 44, 200, 170, xmin=0, xmax=PI * 1.08, ymin=0, ymax=1.12)
    axes(f, pn, PI * 1.08, 1.12)
    T(f, 352, 20, "probability", size=FS, weight="700")
    line(f, pn, samp(lambda t: (t, math.cos(t) ** 2), 0, PI, 120), INK, width=2.4, opacity=0.8)
    line(f, pn, samp(lambda t: (t, math.sin(t) ** 2), 0, PI, 120), AQUA, width=2.8)
    T(f, pn.sx(PI / 2), pn.sy(1) - 9, rich(["|", ("a″", "i"), "⟩"], FS), size=FS, color=AQUA, weight="700")
    T(f, pn.sx(.36), pn.sy(.97), rich(["|", ("a′", "i"), "⟩"], FS), size=FS, weight="700", anchor="start")
    for v in (0, 1):
        T(f, pn.sx(0) - 8, pn.sy(v) + 5.5, str(v), size=FS, anchor="end")
    for x, nm in ((PI / 2, "π/2"), (PI, "π")):
        line(f, pn, [(x, -.02), (x, .02)], INK, width=1.3, opacity=0.8)
        T(f, pn.sx(x), pn.sy(0) + 22, nm, size=FS)
    T(f, pn.sx(PI / 2), 258, rich([("δt", "i"), "/ħ"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(8, "<i>δ</i> &gt; 0일 때의 에너지(왼쪽)와, |<i>a</i>′⟩에서 출발한 계가 |<i>a</i>′⟩과 |<i>a</i>″⟩에서 발견될 확률(오른쪽). "
        "<i>δ</i>가 0이면 두 state의 에너지가 같고, <i>δ</i>가 둘을 이으면 준위가 ±<i>δ</i>로 갈라진다. 확률은 두 state 사이를 완전히 오간다."))


# ---------------------------------------------------------------- 그림 9 (Problem 2.14)
def p2_14():
    f = Fig("gqm-p2-14", W, 300)
    A = 2.6                                                   # 변위 a (x0 단위)
    R = 4.4
    pn = Panel(16, 18, 448, 226, xmin=-R, xmax=R, ymin=0, ymax=6.4)      # 세로축: V/ħω
    top = math.sqrt(2 * 6.2)
    line(f, pn, samp(lambda y: (y, y * y / 2), -top, top, 120), INK, width=1.8, opacity=0.55)
    arr(f, pn, (-R, 0), (R, 0), INK, width=1.2, opacity=0.7)
    e = A * A / 2 + 0.5                                       # ⟨H⟩/ħω
    line(f, pn, [(-4.2, e), (4.2, e)], INK, width=1.0, opacity=0.35)
    for c, col, op, w, dash in ((0, AQUA, 0.10, 1.8, "5 4"), (-A, ORANGE, 0.18, 2.4, None), (A, BLUE, 0.26, 2.8, None)):
        cur = samp(lambda y: (y, e + 1.75 * math.exp(-(y - c) ** 2)), max(-4.2, c - 2.4), min(4.2, c + 2.4), 120)
        area(f, pn, [(cur[0][0], e)] + cur + [(cur[-1][0], e)], col, op=op)
        line(f, pn, cur, col, width=w, dash=dash)
        line(f, pn, [(c, 0), (c, e)], col, width=1.2, dash="3 4", opacity=0.8)
    arr(f, pn, (1.75, e - 0.75), (-1.75, e - 0.75), INK, width=1.8, opacity=0.9)
    arr(f, pn, (-1.75, e - 1.25), (1.75, e - 1.25), INK, width=1.8, opacity=0.9)
    for c, nm, col in ((-A, "−", ORANGE), (A, "", BLUE)):
        T(f, pn.sx(c), pn.sy(0) + 21, rich([nm, ("a", "i")], FS) if nm else rich([("a", "i")], FS), size=FS, color=col, weight="700")
    T(f, pn.sx(0), pn.sy(0) + 21, "0", size=FS)
    T(f, pn.sx(R) - 2, pn.sy(0) + 22, rich([("x′", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(A), pn.sy(0) + 45, rich([("t", "i"), " = 0"], FS), size=FS, color=BLUE)
    T(f, pn.sx(-A), pn.sy(0) + 45, rich([("t", "i"), " = π/ω"], FS), size=FS, color=ORANGE)
    T(f, pn.sx(0), pn.sy(0) + 45, rich([("t", "i"), " = π/2ω"], FS), size=FS, color=AQUA)
    FIGS[f.fid] = f.render(cap(9, "포물선 퍼텐셜 안에서 <i>a</i>와 −<i>a</i> 사이를 오가는 wave packet. <i>a</i> = 2.6<i>x</i><sub>0</sub>일 때 "
        "|<i>ψ</i>(<i>x</i>′, <i>t</i>)|<sup>2</sup>을 그렸고, 가로선의 높이는 ⟨<i>H</i>⟩이다. 중심은 <i>a</i> cos <i>ωt</i>로 움직이고 모양은 변하지 않는다."))


# ---------------------------------------------------------------- 그림 10 (Problem 2.15)
def p2_15():
    f = Fig("gqm-p2-15", W, 262)
    A = 2.0
    u = lambda y: PI ** -0.25 * math.exp(-y * y / 2)
    pn = Panel(16, 34, 448, 178, xmin=-3.5, xmax=5.5, ymin=0, ymax=0.80)
    prod = samp(lambda y: (y, u(y) * u(y - A)), -2.6, 4.6, 160)
    area(f, pn, prod, AQUA, op=0.40)
    line(f, pn, prod, AQUA, width=2.0)
    line(f, pn, samp(lambda y: (y, u(y)), -3.4, 4.4, 160), BLUE, width=2.6)
    line(f, pn, samp(lambda y: (y, u(y - A)), -2.2, 5.3, 160), ORANGE, width=2.6)
    arr(f, pn, (-3.5, 0), (5.5, 0), INK, width=1.2, opacity=0.7)
    for c, nm in ((0, "0"), (A, rich([("a", "i")], FS))):
        line(f, pn, [(c, 0), (c, u(0))], INK, width=1.0, dash="3 4", opacity=0.5)
        T(f, pn.sx(c), pn.sy(0) + 21, nm, size=FS)
    T(f, pn.sx(5.5) - 2, pn.sy(0) + 22, rich([("x′", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(0) - 4, pn.sy(u(0)) - 10, rich(["⟨", ("x′", "i"), "|0⟩"], FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(A) + 4, pn.sy(u(0)) - 10, rich(["⟨", ("x′", "i"), " − ", ("a", "i"), "|0⟩"], FS), size=FS, color=ORANGE, weight="700")
    T(f, pn.sx(1), pn.sy(0.07), "product", size=FS, weight="600")
    FIGS[f.fid] = f.render(cap(10, "Ground state의 wave function(파랑)과 이를 <i>a</i>만큼 옮긴 것(주황). <i>a</i> = 2<i>x</i><sub>0</sub>일 때를 그렸다. "
        "초록은 두 함수의 곱이고, 그 넓이가 overlap ⟨0|<i>α</i>⟩이다. <i>a</i>가 커지면 겹치는 부분이 줄어들어 넓이도 작아진다."))


# ---------------------------------------------------------------- 그림 11 (Problem 2.24)
def p2_24():
    f = Fig("gqm-p2-24", W, 280)
    pn = Panel(20, 14, 440, 252, xmin=-4.4, xmax=4.4, ymin=-2.52, ymax=2.52)
    R = lambda t: 1.55 + 0.16 * math.cos(2 * t + 0.5) + 0.10 * math.cos(3 * t)
    P = lambda t: (1.22 * R(t) * math.cos(t), R(t) * math.sin(t))

    def N(t):
        a, b = P(t - 1e-4), P(t + 1e-4)
        d = (b[1] - a[1], -(b[0] - a[0]))
        s = math.hypot(*d)
        return d[0] / s, d[1] / s
    line(f, pn, samp(P, 0, 2 * PI, 160), AQUA, width=2.4, fill=AQUA, fill_op=0.18, close=True)
    for deg in (205, 160, 250):                                # 들어오는 흐름
        t = math.radians(deg)
        p, nn = P(t), (math.cos(math.radians(deg - 8)), math.sin(math.radians(deg - 8)))
        arr(f, pn, (p[0] + 0.95 * nn[0], p[1] + 0.95 * nn[1]), (p[0] - 0.25 * nn[0], p[1] - 0.25 * nn[1]), ORANGE, width=2.6)
    for deg, g in ((28, 1.15), (-32, 1.0), (75, 0.8), (112, 0.6)):   # 나가는 흐름
        t = math.radians(deg)
        p, nn = P(t), (math.cos(math.radians(deg - 16)), math.sin(math.radians(deg - 16)))
        arr(f, pn, (p[0] - 0.22 * nn[0], p[1] - 0.22 * nn[1]), (p[0] + g * nn[0], p[1] + g * nn[1]), ORANGE, width=2.6)
    t = math.radians(-3)
    p, nn = P(t), N(t)
    arr(f, pn, p, (p[0] + 0.85 * nn[0], p[1] + 0.85 * nn[1]), INK, width=2.0)
    x, y = pn.p(p[0] + 0.85 * nn[0], p[1] + 0.85 * nn[1])
    T(f, x + 8, y + 5, rich([("n", "b")], FS), size=FS, anchor="start")
    f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5"/>'
          % (*pn.p(*P(math.radians(-10))), *pn.p(*P(math.radians(4))), INK))
    x, y = pn.p(*P(math.radians(-3)))
    T(f, x - 10, y + 5, rich([("da", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(-0.55), pn.sy(0.25), rich([("Q", "i"), " = ∫", ("ρ", "i"), " ", ("d", "i"), ("3", "^", 1.5), ("x", "i", 1)], FS), size=FS, weight="600")
    x, y = pn.p(3.05, 1.45)
    T(f, x, y - 4, rich([("j", "b")], 18), size=18, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(-0.5), pn.sy(-0.95), rich([("R", "i")], FS), size=FS, color=AQUA, weight="700")
    FIGS[f.fid] = f.render(cap(11, "영역 <i>R</i>의 경계면을 지나는 흐름. <i>R</i> 안의 양 <i>Q</i>는 경계면을 지나는 <b>j</b>로만 변한다. "
        "바깥쪽 법선 <b>n</b>에 대해 <b>j</b>·<b>n</b>이 양수인 곳에서는 나가고 음수인 곳에서는 들어온다. 개형만 그렸다."))


# ---------------------------------------------------------------- 그림 12 (Problem 2.28)
def p2_28():
    f = Fig("gqm-p2-28", W, 282)
    pl = Panel(16, 34, 214, 200, xmin=-0.08, xmax=1.08, ymin=0, ymax=11.2)
    T(f, 123, 20, rich([("t", "i"), " = 0"], FS), size=FS, weight="700")
    for a, b in ((-0.08, 0), (1, 1.08)):
        area(f, pl, [(a, 0), (b, 0), (b, 11.2), (a, 11.2)], INK, op=0.16)
    for x in (0, 1):
        line(f, pl, [(x, 0), (x, 11.2)], INK, width=2.2, opacity=0.85)
    line(f, pl, [(0, 0), (1, 0)], INK, width=1.2, opacity=0.7)
    # 홀수 n 을 N 개 더한 것. |ψ|² 를 1 로 normalize 하면 c_n² = 1/N
    for N, col, wd in ((2, AQUA, 1.8), (10, BLUE, 2.5)):
        psi = lambda x: sum((-1) ** k * math.sqrt(2.0 / N) * math.sin((2 * k + 1) * PI * x) for k in range(N))
        scale = 10.4 / 20.0
        line(f, pl, samp(lambda x: (x, scale * psi(x) ** 2), 0, 1, 400), col, width=wd)
    T(f, pl.sx(0.565), pl.sy(9.6), "10 terms", size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pl.sx(0.98), pl.sy(2.6), "2 terms", size=FS, anchor="end", color=AQUA, weight="700")
    for x, s in ((0, "0"), (0.5, rich([("L", "i"), "/2"], FS)), (1, rich([("L", "i")], FS))):
        T(f, pl.sx(x), pl.sy(0) + 22, s, size=FS)
    pr = Panel(272, 34, 196, 200, xmin=0.3, xmax=9.7, ymin=0, ymax=1.18)
    T(f, 370, 20, "relative probability", size=FS, weight="700")
    line(f, pr, [(0.3, 0), (9.7, 0)], INK, width=1.2, opacity=0.7)
    line(f, pr, [(0.3, 1), (9.7, 1)], INK, width=1.0, dash="4 4", opacity=0.4)
    for n in range(1, 10):
        if n % 2:
            line(f, pr, [(n - 0.34, 0), (n - 0.34, 1), (n + 0.34, 1), (n + 0.34, 0)], ORANGE, width=1.2, fill=ORANGE, fill_op=0.55, close=True)
        else:
            f.dot(pr, n, 0, ORANGE, r=3.4)
        T(f, pr.sx(n), pr.sy(0) + 22, str(n), size=FS, opacity=0.9)
    T(f, 370, 276, rich([("n", "i")], FS), size=FS)
    T(f, 264, pr.sy(1) + 5, "1", size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(12, "왼쪽은 홀수 <i>n</i>의 eigenfunction을 작은 <i>n</i>부터 같은 크기로 더해 normalize한 |<i>ψ</i>|<sup>2</sup>이다. "
        "더하는 항이 많을수록 <i>L</i>/2에 모인다. 오른쪽은 energy eigenstate <i>n</i>에서 발견될 상대 확률이다."))


# ---------------------------------------------------------------- 그림 13 (Problem 2.29)
def p2_29():
    f = Fig("gqm-p2-29", W, 286)
    pn = Panel(20, 18, 440, 232, xmin=-3.3, xmax=3.3, ymin=-1.0, ymax=1.28)
    arr(f, pn, (-3.3, 0), (3.3, 0), INK, width=1.2, opacity=0.7)
    u = lambda x: math.exp(-abs(x))
    line(f, pn, samp(lambda x: (x, u(x)), -3.1, 0, 90) + samp(lambda x: (x, u(x)), 0, 3.1, 90), BLUE, width=2.8)
    arr(f, pn, (0, 0), (0, -0.92), ORANGE, width=3.4)
    T(f, pn.sx(0) + 12, pn.sy(-0.62), rich([("V", "i"), " = −", ("ν", "i"), ("0", "_"), ("δ", "i"), "(", ("x", "i"), ")"], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    # 꺾인 자리의 두 접선
    for s in (-1, 1):
        line(f, pn, [(0, 1), (s * 0.92, 0.08)], INK, width=1.3, dash="5 4", opacity=0.75)
    T(f, pn.sx(-0.30), pn.sy(1.06), rich(["slope +", ("κu", "i"), "(0)"], FS), size=FS, anchor="end")
    T(f, pn.sx(0.30), pn.sy(1.06), rich(["slope −", ("κu", "i"), "(0)"], FS), size=FS, anchor="start")
    # 1/κ 눈금
    line(f, pn, [(1, 0), (1, u(1))], INK, width=1.2, dash="3 3", opacity=0.7)
    T(f, pn.sx(1), pn.sy(0) + 21, rich(["1/", ("κ", "i")], FS), size=FS)
    T(f, pn.sx(1.55), pn.sy(0.36), rich([("e", "i"), ("−κ|x|", "i^")], 18), size=18, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(3.25), pn.sy(0) + 21, rich([("x", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(13, "<i>δ</i>-function 퍼텐셜의 bound state. 원점 밖에서는 지수함수로 줄어들고 원점에서 기울기가 꺾인다. "
        "기울기가 꺾이는 크기 2<i>κu</i>(0)이 퍼텐셜의 세기 <i>ν</i><sub>0</sub>으로 정해지므로 <i>κ</i>는 한 값뿐이다."))


# ---------------------------------------------------------------- 그림 14 (Problem 2.35)
def p2_35():
    f = Fig("gqm-p2-35", W, 330)
    R = 7.5
    pn = Panel(10, 16, 304, 304, xmin=-R, xmax=R, ymin=-R, ymax=R)
    r1, r2 = 4.0, 5.0
    circ = lambda r: samp(lambda t: (r * math.cos(t), r * math.sin(t)), 0, 2 * math.pi, 120)
    f.raw('<path d="M%s Z M%s Z" fill="%s" fill-opacity="0.22" fill-rule="evenodd"/>'
          % (" L".join("%.1f,%.1f" % pn.p(*q) for q in circ(r2)),
             " L".join("%.1f,%.1f" % pn.p(*q) for q in circ(r1)), ORANGE))
    line(f, pn, circ(r1), ORANGE, width=1.8, close=True)
    line(f, pn, circ(r2), ORANGE, width=1.8, close=True)
    arr(f, pn, (-R, 0), (R, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, -R), (0, R), INK, width=1.2, opacity=0.7)
    cell = [(-2, -2), (-1, -2), (-1, -1), (-2, -1)]
    line(f, pn, cell, AQUA, width=1.8, fill=AQUA, fill_op=0.45, close=True)
    for a in range(-6, 7):
        for b in range(-6, 7):
            r = math.hypot(a, b)
            if r < 6.4:
                inside = r1 <= r < r2
                f.dot(pn, a, b, ORANGE if inside else BLUE, r=3.8 if inside else 2.8)
    t = math.radians(58)
    arr(f, pn, (0, 0), (r1 * math.cos(t), r1 * math.sin(t)), INK, width=1.6, opacity=0.95)
    T(f, pn.sx(0.62), pn.sy(2.12), rich([("k", "i")], FS), size=FS, weight="700", anchor="middle")
    T(f, pn.sx(R) - 2, pn.sy(0) + 22, rich(sub("k", "x"), FS), size=FS, anchor="end")
    T(f, pn.sx(0) + 10, pn.sy(R) + 13, rich(sub("k", "y"), FS), size=FS, anchor="start")
    x = 330
    T(f, x, 96, "ring", size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, x, 119, rich(["area 2π", ("k", "i"), " ", ("dk", "i")], FS), size=FS, anchor="start", color=ORANGE)
    T(f, x, 172, "cell", size=FS, anchor="start", color=AQUA, weight="700")
    T(f, x, 195, rich(["area (2π/", ("L", "i"), ")", ("2", "^")], FS), size=FS, anchor="start", color=AQUA)
    FIGS[f.fid] = f.render(cap(14, "2차원 <i>k</i>-space의 격자점과 고리. 반지름이 <i>k</i>와 <i>k</i> + <i>dk</i>인 두 원 사이의 넓이를 "
        "state 하나가 차지하는 넓이 (2π/<i>L</i>)<sup>2</sup>으로 나누면 고리 안의 state 수가 된다."))


# ---------------------------------------------------------------- 그림 15 (Problem 2.35)
def p2_35_dims():
    f = Fig("gqm-p2-35-dims", W, 268)
    pn = Panel(40, 20, 330, 200, xmin=0, xmax=3.0, ymin=0, ymax=2.3)
    lo = 1 / 2.3 ** 2
    line(f, pn, samp(lambda e: (e, e ** -0.5), lo, 2.9, 140), BLUE, width=2.6)
    line(f, pn, [(0, 1), (2.9, 1)], ORANGE, width=2.8)
    line(f, pn, samp(lambda s: (2.9 * s * s, math.sqrt(2.9) * s), 0, 1, 120), AQUA, width=2.6)
    arr(f, pn, (0, 0), (3.0, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 2.3), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(3.0), pn.sy(0) + 22, rich([("E", "i")], FS), size=FS, anchor="end")
    T(f, pn.sx(0.62), pn.sy(2.1), rich([("dN", "i"), "/", ("dE", "i")], FS), size=FS, anchor="start")
    xr = pn.sx(2.9) + 10
    T(f, xr, pn.sy(math.sqrt(2.9)) + 5, rich(["3D  ", ("E", "i"), ("1/2", "^")], FS), size=FS, anchor="start", color=AQUA, weight="700")
    T(f, xr, pn.sy(1) + 1, "2D  const.", size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, xr, pn.sy(2.9 ** -0.5) + 12, rich(["1D  ", ("E", "i"), ("−1/2", "^")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    FIGS[f.fid] = f.render(cap(15, "차원에 따른 density of states의 모양. 세 곡선을 한 점에서 만나도록 크기를 맞추어 그렸으므로 "
        "곡선의 모양만 비교한다."))


# ---------------------------------------------------------------- 그림 16 (Problem 2.39)
def p2_39():
    f = Fig("gqm-p2-39", W, 296)
    jm = lambda r: r * math.exp(-r)                            # n=2, l=1, |m_l|=1, θ=π/2. r 의 단위는 a0
    for left, sg, col, name in ((10, 1, BLUE, "+1"), (256, -1, ORANGE, "−1")):
        pn = Panel(left, 36, 214, 214, xmin=-3.9, xmax=3.9, ymin=-3.9, ymax=3.9)
        T(f, left + 107, 20, rich([("m", "i"), ("l", "i_"), " = " + name], 17), size=17, weight="700", color=col)
        arr(f, pn, (-3.9, 0), (3.9, 0), INK, width=1.0, opacity=0.45)
        arr(f, pn, (0, -3.9), (0, 3.9), INK, width=1.0, opacity=0.45)
        for r, cnt, off in ((1.0, 5, 18), (2.0, 8, 22.5), (3.0, 12, 15)):
            line(f, pn, samp(lambda t: (r * math.cos(t), r * math.sin(t)), 0, 2 * PI, 90), INK, width=0.9, opacity=0.25, close=True)
            for i in range(cnt):
                t = math.radians(off + 360.0 * i / cnt)
                h = 1.2 * jm(r) / jm(1.0) / 2
                c, d = (r * math.cos(t), r * math.sin(t)), (-sg * math.sin(t), sg * math.cos(t))
                arr(f, pn, (c[0] - h * d[0], c[1] - h * d[1]), (c[0] + h * d[0], c[1] + h * d[1]), col, width=2.1)
        f.raw('<circle cx="%.1f" cy="%.1f" r="5" fill="none" stroke="%s" stroke-width="1.5"/>' % (pn.sx(0), pn.sy(0), INK))
        f.dot(pn, 0, 0, INK, r=1.8)
        T(f, pn.sx(3.9) - 2, pn.sy(0) + 20, rich([("x", "i")], FS), size=FS, anchor="end")
        T(f, pn.sx(0) + 9, pn.sy(3.9) + 11, rich([("y", "i")], FS), size=FS, anchor="start")
    T(f, 240, 282, rich([("z", "i"), " axis: out of the page"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(16, "수소 원자의 <i>n</i> = 2, <i>l</i> = 1인 두 state에서 <i>z</i> = 0인 평면의 <b>j</b>를 <i>z</i>축 위에서 내려다본 것. "
        "화살표의 길이는 그 화살표 가운데에서의 <b>j</b>의 크기에 비례하고, 원의 반지름은 <i>a</i><sub>0</sub>, 2<i>a</i><sub>0</sub>, 3<i>a</i><sub>0</sub>이다."))


# ---------------------------------------------------------------- 그림 17 (Problem 2.49)
def p2_49():
    f = Fig("gqm-p2-49", W, 320)
    pl = Panel(8, 40, 200, 200, xmin=-2, xmax=2, ymin=-2, ymax=2)
    T(f, 108, 22, rich([("xy", "i"), " plane"], 17), size=17, weight="700")
    for i in (-1.6, 1.6):
        for j in (-1.6, 1.6):
            out_of_page(f, *pl.p(i, j), r=7)
    T(f, pl.sx(-1.6) + 12, pl.sy(1.6) + 6, rich([("B", "b")], FS), size=FS, weight="700", anchor="start")
    C = circ(0, 0, 1.25, 0, 2 * PI, 120)
    line(f, pl, C, BLUE, width=2.6, close=True)
    for k in (64, 104):
        line(f, pl, [C[k - 1], C[k]], BLUE, width=2.6, arrow=True)
    t = math.radians(35)
    x, y = 1.25 * math.cos(t), 1.25 * math.sin(t)
    arr(f, pl, (x, y), (x - 0.85 * math.sin(t), y + 0.85 * math.cos(t)), ORANGE, width=2.8)
    arr(f, pl, (x, y), (x - 0.8 * math.cos(t), y - 0.8 * math.sin(t)), AQUA, width=2.8)
    f.dot(pl, x, y, INK, r=4.5)
    u = pl.p(x - 0.85 * math.sin(t), y + 0.85 * math.cos(t))
    T(f, u[0] - 8, u[1] + 4, rich([("Π", "b")], FS), size=FS, color=ORANGE, weight="700", anchor="end")
    u = pl.p(x - 0.8 * math.cos(t), y - 0.8 * math.sin(t))
    T(f, u[0] - 6, u[1] + 18, "force", size=FS, color=AQUA, weight="700")
    T(f, 108, 268, rich([("e", "i"), " &lt; 0"], FS), size=FS)
    pr = Panel(258, 40, 160, 212, xmin=-1.5, xmax=1.5, ymin=0, ymax=4.75)
    T(f, 338, 22, "Landau levels", size=17, weight="700")
    line(f, pr, [(-1.5, 0), (1.5, 0)], INK, width=1.2, opacity=0.8, arrow=True)
    line(f, pr, [(0, 0), (0, 4.75)], INK, width=1.2, opacity=0.6, arrow=True)
    for n in range(4):
        g = lambda k: (k, n + 0.5 + 0.5 * k * k)
        line(f, pr, samp(g, -1.4, 1.4, 60), ORANGE, width=2.6)
        f.dot(pr, 0, n + 0.5, INK, r=3)
        T(f, pr.sx(1.4) + 8, pr.sy(n + 0.5 + 0.98) + 8, rich([("n", "i"), " = %d" % n], FS), size=FS, anchor="start")
    darrow(f, pr, (-0.42, 0.62), (-0.42, 1.56), BLUE, width=1.8, opacity=1)
    T(f, pr.sx(-0.55), pr.sy(1.12) + 0, rich([("ħω", "i")], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, pr.sx(0) + 10, 52, rich([("E", "i")], FS), size=FS, anchor="start")
    T(f, pr.sx(1.5), pr.sy(0) + 20, rich([("k", "i")], FS), size=FS)
    T(f, 338, 300, rich([("ω", "i"), " = |", ("eB", "i"), "|/", ("mc", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(17, "종이 밖으로 나오는 <b>B</b> 속의 전자. 왼쪽은 고전 궤도를 +<i>z</i> 쪽에서 본 것으로, 힘이 늘 중심을 향하고 전자는 반시계 방향으로 돈다. "
        "오른쪽은 (b)에서 얻는 에너지이다. <i>xy</i>평면의 운동은 간격이 ħ<i>ω</i>인 level이 되고, 여기에 <i>z</i> 방향의 운동 에너지 ħ²<i>k</i>²/2<i>m</i>이 더해진다."))


for fn in (p2_1, p2_3, p2_5, p2_6, p2_7, p2_8, p2_9, p2_10,
           p2_14, p2_15, p2_24, p2_28, p2_29, p2_35, p2_35_dims, p2_39, p2_49):
    fn()

if __name__ == "__main__":
    main(FIGS, "ch2-ex")
