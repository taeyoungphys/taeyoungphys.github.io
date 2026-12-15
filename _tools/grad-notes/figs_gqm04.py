# -*- coding: utf-8 -*-
"""대학원 QM 04편 — Free particle과 density of states 의 그림.

    gqm-periodic-box   그림 1  양 끝이 이어지는 파동과 이어지지 않는 파동
    gqm-xk-cell        그림 2  x–k 평면에서 state 하나가 차지하는 넓이 2π
    (그림 3 은 강의 10 p.4 캡처)
    gqm-k-lattice      그림 4  k-space 의 격자와 shell
    gqm-dos-energy     그림 5  격자점을 직접 센 값과 식 (2.214)
    gqm-dos-filling    그림 6  같은 state 를 채우는 fermion 과 boson
    gqm-p2-35          그림 7  Problem 2.35, 2차원 k-space 의 고리
    gqm-p2-35-dims     그림 8  Problem 2.35, 차원에 따른 density of states
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}


def lattice(nmax, dim):
    """정수 벡터의 n² 값마다 격자점이 몇 개인지 센다."""
    n2 = {}
    rng = range(-nmax, nmax + 1)
    for a in rng:
        for b in rng:
            for c in (rng if dim == 3 else (0,)):
                s = a * a + b * b + c * c
                if s <= nmax * nmax:
                    n2[s] = n2.get(s, 0) + 1
    return n2


# ---------------------------------------------------------------- 그림 1
def periodic_box():
    f = Fig("gqm-periodic-box", W, 338)
    x0, x1 = -0.3, 1.3
    rows = [(1.0, BLUE, ["n", " = 1"], None), (2.0, BLUE, ["n", " = 2"], None),
            (1.3, ORANGE, ["n", " = 1.3"], "not allowed")]
    px, pw, ph, gap = 112, 356, 82, 18
    box = Panel(px, 14, pw, 3 * ph + 2 * gap, xmin=x0, xmax=x1, ymin=0, ymax=1)
    area(f, box, [(0, 0), (1, 0), (1, 1), (0, 1)], INK, op=0.07)
    for i, (n, col, name, note) in enumerate(rows):
        pn = Panel(px, 14 + i * (ph + gap), pw, ph, xmin=x0, xmax=x1, ymin=-1.15, ymax=1.15)
        line(f, pn, [(x0, 0), (x1, 0)], INK, width=1.0, opacity=0.35)
        wave = lambda x: math.cos(2 * math.pi * n * x)
        line(f, pn, samp(lambda x: (x, wave(x)), 0, 1, 160), col, width=2.6)
        for lo, hi, shift in ((x0, 0, 1), (1, x1, -1)):      # 옆 상자에 놓인 같은 파동
            line(f, pn, samp(lambda x: (x, wave(x + shift)), lo, hi, 60), col, width=2.0, opacity=0.5)
        if note:
            for xb in (0, 1):                                 # 이어지지 않는 자리
                line(f, pn, [(xb, wave(0)), (xb, wave(1))], INK, width=1.4, dash="3 3", opacity=0.9)
                f.dot(pn, xb, wave(0), col, r=4.2)
                f.dot(pn, xb, wave(1), col, r=4.2)
        yc = 14 + i * (ph + gap) + ph / 2
        T(f, 4, yc + (0 if note else 5), rich([(name[0], "i"), name[1]], FS), size=FS, anchor="start", weight="600")
        if note:
            T(f, 4, yc + 22, note, size=FS, anchor="start", color=ORANGE, weight="600")
    for xb in (0, 1):
        line(f, box, [(xb, 0), (xb, 1)], INK, width=1.3, dash="5 4", opacity=0.6)
    yb = 14 + 3 * ph + 2 * gap + 22
    T(f, box.sx(0), yb, "0", size=FS)
    T(f, box.sx(1), yb, rich([("L", "i")], FS), size=FS)
    T(f, box.sx(x1), yb, rich([("x", "i")], FS), size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(1, "Periodic boundary condition을 만족하는 파동. 실수부 cos <i>kx</i>를 <i>k</i> = 2π<i>n</i>/<i>L</i>에 대해 "
        "그렸고, 흐린 선은 옆 상자에 놓인 같은 파동이다. <i>n</i>이 정수이면 값과 기울기가 상자의 양 끝에서 이어진다. "
        "<i>n</i> = 1.3이면 <i>x</i> = 0과 <i>x</i> = <i>L</i>에서 값이 끊어진다."))


# ---------------------------------------------------------------- 그림 2
def xk_cell():
    f = Fig("gqm-xk-cell", W, 372)
    pn = Panel(84, 30, 272, 292, xmin=0, xmax=1, ymin=-1.5, ymax=5.5)   # k 의 단위: 2π/L
    ns = range(-1, 6)
    for n in ns:                                              # state 하나가 차지하는 띠 (넓이 2π)
        if n % 2 == 0:
            area(f, pn, [(0, n - 0.5), (1, n - 0.5), (1, n + 0.5), (0, n + 0.5)], INK, op=0.07)
    area(f, pn, [(0, 4.5), (1, 4.5), (1, 5.5), (0, 5.5)], BLUE, op=0.30)
    xa, xb, ka, kb = 0.25, 0.75, 0.5, 4.5
    area(f, pn, [(xa, ka), (xb, ka), (xb, kb), (xa, kb)], AQUA, op=0.28)
    for n in ns:
        line(f, pn, [(0, n), (1, n)], BLUE, width=2.0, opacity=0.95)
    line(f, pn, [(xa, ka), (xb, ka), (xb, kb), (xa, kb)], AQUA, width=2.0, close=True)
    for x in (0, 1):
        line(f, pn, [(x, -1.5), (x, 5.5)], INK, width=1.3, dash="5 4", opacity=0.6)
    # 축
    line(f, pn, [(0, -1.5), (1.14, -1.5)], INK, width=1.2, opacity=0.7, arrow=True)
    line(f, pn, [(0, -1.5), (0, 5.85)], INK, width=1.2, opacity=0.7, arrow=True)
    T(f, pn.sx(0), pn.sy(-1.5) + 22, "0", size=FS)
    T(f, pn.sx(1), pn.sy(-1.5) + 22, rich([("L", "i")], FS), size=FS)
    T(f, pn.sx(1.14) + 4, pn.sy(-1.5) + 22, rich([("x", "i")], FS), size=FS)
    T(f, pn.sx(0) - 14, pn.sy(5.5) + 2, rich([("k", "i")], FS), size=FS, anchor="end")
    for n in (0, 1, 2):
        T(f, pn.sx(0) - 8, pn.sy(n) + 5.5, rich([("n", "i"), " = %d" % n], FS), size=FS, anchor="end", opacity=0.85)
    # Δx, Δk
    darrow(f, pn, (xa, -0.5), (xb, -0.5), AQUA, width=1.6, opacity=1)
    T(f, pn.sx(0.5), pn.sy(-0.5) + 19, rich(["Δ", ("x", "i")], FS), size=FS, color=AQUA, weight="700")
    darrow(f, pn, (0.13, ka), (0.13, kb), AQUA, width=1.6, opacity=1)
    T(f, pn.sx(0.13) - 7, pn.sy(2.5) + 5, rich(["Δ", ("k", "i")], FS), size=FS, color=AQUA, weight="700", anchor="end")
    # 간격 2π/L, 띠의 넓이
    darrow(f, pn, (1.07, 2), (1.07, 3), INK)
    T(f, pn.sx(1.07) + 10, pn.sy(2.5) + 5.5, rich(["2π/", ("L", "i")], FS), size=FS, anchor="start")
    T(f, pn.sx(1.07) + 10, pn.sy(5) - 4, "one state:", size=FS, anchor="start", color=BLUE, weight="600")
    T(f, pn.sx(1.07) + 10, pn.sy(5) + 17, "area 2π", size=FS, anchor="start", color=BLUE, weight="600")
    FIGS[f.fid] = f.render(cap(2, "상자 안의 state를 <i>x</i>와 <i>k</i>의 평면에 그린 것. 가로선 하나가 state 하나이고, "
        "<i>x</i>로는 길이 <i>L</i> 전체에 퍼져 있으며 <i>k</i>로는 2π/<i>L</i> 간격으로 놓인다. 따라서 state 하나가 차지하는 넓이는 "
        "<i>L</i> × 2π/<i>L</i> = 2π이다. 초록 상자에는 가로선 네 개가 절반씩 들어 있으므로 state 수는 2이고, "
        "이는 Δ<i>x</i>Δ<i>k</i>/2π와 같다."))


# ---------------------------------------------------------------- 그림 4
def k_lattice():
    f = Fig("gqm-k-lattice", W, 292)
    # 왼쪽: 3차원 격자의 한 칸
    V = View(az=-127, el=24)
    pl = Panel(4, 14, 226, 236, xmin=-1.98, xmax=2.32, ymin=-1.86, ymax=2.63)
    P = lambda a, b, c: V((a, b, c))
    for a in range(3):                                        # 가는 격자선
        for b in range(3):
            for p, q in (((0, a, b), (2, a, b)), ((a, 0, b), (a, 2, b)), ((a, b, 0), (a, b, 2))):
                line(f, pl, [P(*p), P(*q)], INK, width=0.9, opacity=0.22)
    faces = [[(2, 1, 0), (2, 2, 0), (2, 2, 1), (2, 1, 1)], [(1, 2, 0), (2, 2, 0), (2, 2, 1), (1, 2, 1)],
             [(1, 1, 1), (2, 1, 1), (2, 2, 1), (1, 2, 1)]]
    for face in faces:
        line(f, pl, [P(*v) for v in face], AQUA, width=1.8, fill=AQUA, fill_op=0.28, close=True)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                f.dot(pl, *P(a, b, c), BLUE, r=3.4)
    ends = {"x": (2.75, 0, 0), "y": (0, 2.6, 0), "z": (0, 0, 2.55)}
    for nm, e in ends.items():
        s = {"x": (2, 0, 0), "y": (0, 2, 0), "z": (0, 0, 2)}[nm]
        arr(f, pl, P(*s), P(*e), INK, width=1.2, opacity=0.7)
    ex, ey, ez = (pl.p(*P(*ends[k])) for k in "xyz")
    T(f, ex[0] - 2, ex[1] + 18, rich(sub("k", "x"), FS), size=FS)
    T(f, ey[0] + 4, ey[1] + 20, rich(sub("k", "y"), FS), size=FS)
    T(f, ez[0] + 14, ez[1] + 8, rich(sub("k", "z"), FS), size=FS)
    m = pl.p(*P(2, 1.5, 0))
    T(f, m[0] - 4, m[1] + 24, rich(["2π/", ("L", "i")], FS), size=FS, color=AQUA, weight="700")
    T(f, 113, 284, rich(["one state per (2π/", ("L", "i"), ")", ("3", "^")], FS), size=FS, weight="600")

    # 오른쪽: k_z = 0 단면과 shell
    pr = Panel(262, 24, 206, 206, xmin=-0.35, xmax=7.0, ymin=-0.35, ymax=7.0)
    r1, r2 = 5.0, 6.0
    arc = lambda r: samp(lambda t: (r * math.cos(t), r * math.sin(t)), 0, math.pi / 2, 60)
    area(f, pr, arc(r1) + arc(r2)[::-1], ORANGE, op=0.22)
    line(f, pr, arc(r1), ORANGE, width=1.8)
    line(f, pr, arc(r2), ORANGE, width=1.8)
    arr(f, pr, (0, 0), (7.0, 0), INK, width=1.2, opacity=0.7)
    arr(f, pr, (0, 0), (0, 7.0), INK, width=1.2, opacity=0.7)
    for a in range(7):
        for b in range(7):
            inside = r1 <= math.hypot(a, b) < r2
            if math.hypot(a, b) < 6.9:
                f.dot(pr, a, b, ORANGE if inside else BLUE, r=3.6 if inside else 2.8)
    t = math.radians(38)
    arr(f, pr, (0, 0), (r1 * math.cos(t), r1 * math.sin(t)), INK, width=1.5, opacity=0.9)
    T(f, pr.sx(1.9), pr.sy(2.12), rich([("k", "i")], FS), size=FS, weight="700")
    T(f, pr.sx(4.55), pr.sy(5.35), rich([("k", "i"), " + ", ("dk", "i")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pr.sx(6.9), pr.sy(0) + 22, rich(sub("k", "x"), FS), size=FS)
    T(f, pr.sx(0) - 8, pr.sy(6.6), rich(sub("k", "y"), FS), size=FS, anchor="end")
    T(f, 365, 284, rich(["shell, ", ("k", "i"), ("z", "i_"), " = 0"], FS), size=FS, weight="600")
    FIGS[f.fid] = f.render(cap(4, "<i>k</i>-space의 격자점. 점 하나가 state 하나이다. 왼쪽은 이웃한 점 사이의 간격이 2π/<i>L</i>이므로 "
        "state 하나가 부피 (2π/<i>L</i>)<sup>3</sup>을 차지하는 것을 나타낸다. 오른쪽은 <i>k<sub>z</sub></i> = 0 단면의 한 사분면이고, "
        "주황색 점이 반지름 <i>k</i>와 <i>k</i> + <i>dk</i> 사이의 shell에 든 state이다."))


# ---------------------------------------------------------------- 그림 5
def dos_energy():
    f = Fig("gqm-dos-energy", W, 318)
    n2 = lattice(15, 3)
    step, top = 10, 200
    cnt = [sum(v for s, v in n2.items() if a <= s < a + step) / step for a in range(0, top, step)]
    pn = Panel(58, 22, 404, 240, xmin=0, xmax=207, ymin=0, ymax=104)
    for y in (50, 100):
        line(f, pn, [(0, y), (top, y)], INK, width=0.9, opacity=0.2)
    for i, c in enumerate(cnt):
        a = i * step
        line(f, pn, [(a + 0.9, 0), (a + 0.9, c), (a + step - 0.9, c), (a + step - 0.9, 0)], BLUE, width=1.0,
             fill=BLUE, fill_op=0.5, close=True)
    line(f, pn, samp(lambda s: (s * s * top, 2 * math.pi * math.sqrt(top) * s), 0, 1, 120), ORANGE, width=2.8)
    arr(f, pn, (0, 0), (207, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 104), INK, width=1.2, opacity=0.7)
    for x in (0, 50, 100, 150, 200):
        T(f, pn.sx(x), pn.sy(0) + 21, str(x), size=FS, opacity=0.85)
    for y in (50, 100):
        T(f, pn.sx(0) - 8, pn.sy(y) + 5.5, str(y), size=FS, anchor="end", opacity=0.85)
    T(f, pn.sx(104), pn.sy(0) + 46, rich([("E", "i"), " / ", ("E", "i"), ("1", "_")], FS), size=FS)
    T(f, pn.sx(8), pn.sy(93), rich(["states per ", ("E", "i"), ("1", "_")], FS), size=FS, anchor="start")
    T(f, pn.sx(52), pn.sy(64), "(2.214)", size=FS, color=ORANGE, weight="700", anchor="middle")
    FIGS[f.fid] = f.render(cap(5, "격자점을 직접 세어 얻은 state 수(파란 막대)와 식 (2.214)(주황 곡선). 에너지의 단위는 "
        "<i>E</i><sub>1</sub> = (ħ<sup>2</sup>/2<i>m</i>)(2π/<i>L</i>)<sup>2</sup>이고, 폭이 10<i>E</i><sub>1</sub>인 구간마다 점을 세어 "
        "<i>E</i><sub>1</sub>당 개수로 나타냈다. 이 단위에서 (2.214)는 2π√(<i>E</i>/<i>E</i><sub>1</sub>)이다."))
    return cnt


# ---------------------------------------------------------------- 그림 6
def dos_filling():
    f = Fig("gqm-dos-filling", W, 300)
    deg = [1, 6, 12, 8]                                       # n² = 0, 1, 2, 3 의 격자점 수
    n2 = lattice(3, 3)
    assert [n2[s] for s in range(4)] == deg
    sw, gp, yb, dy = 11.0, 4.2, 236, 52
    for cx, title_, col in ((157, "fermion", BLUE), (372, "boson", ORANGE)):
        T(f, cx, 22, title_, size=17, weight="700", color=col)
        left = 8
        for s, g in enumerate(deg):
            y = yb - s * dy
            wtot = g * sw + (g - 1) * gp
            for j in range(g):
                x = cx - wtot / 2 + j * (sw + gp)
                f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" opacity="0.75"/>'
                      % (x, y, x + sw, y, INK))
                if title_ == "fermion" and left:
                    f.raw('<circle cx="%.1f" cy="%.1f" r="4.8" fill="%s"/>' % (x + sw / 2, y - 7, col))
                    left -= 1
        if title_ == "boson":                                  # 한 state 에 여덟 입자
            for j in range(8):
                f.raw('<circle cx="%.1f" cy="%.1f" r="4.8" fill="%s"/>'
                      % (cx + (j % 4 - 1.5) * 10.4, yb - 7 - (j // 4) * 10.4, col))
    for s in range(4):
        T(f, 2, yb - s * dy + 5, rich([("n", "i"), ("2", "^"), " = %d" % s], FS), size=FS, anchor="start")
    f.raw('<line x1="264" y1="34" x2="264" y2="246" stroke="%s" stroke-width="1" opacity="0.25"/>' % INK)
    T(f, 157, 272, "one per state", size=FS, opacity=0.9)
    T(f, 372, 272, "any number per state", size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(6, "같은 상자에 입자 8개를 넣었을 때의 ground state. 짧은 가로선 하나가 state 하나이고, "
        "<i>n</i><sup>2</sup> = 0, 1, 2, 3인 줄에 1, 6, 12, 8개가 있다. State의 수는 두 경우에 똑같고 채우는 방법만 다르다. "
        "Spin은 생각하지 않았다."))


# ---------------------------------------------------------------- 그림 7 (Problem 2.35)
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
    FIGS[f.fid] = f.render(cap(7, "2차원 <i>k</i>-space의 격자점과 고리. 반지름이 <i>k</i>와 <i>k</i> + <i>dk</i>인 두 원 사이의 넓이를 "
        "state 하나가 차지하는 넓이 (2π/<i>L</i>)<sup>2</sup>으로 나누면 고리 안의 state 수가 된다."))


# ---------------------------------------------------------------- 그림 8 (Problem 2.35)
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
    FIGS[f.fid] = f.render(cap(8, "차원에 따른 density of states의 모양. 세 곡선을 한 점에서 만나도록 크기를 맞추어 그렸으므로 "
        "곡선의 모양만 비교한다."))


periodic_box()
xk_cell()
k_lattice()
COUNTS = dos_energy()
dos_filling()
p2_35()
p2_35_dims()

if __name__ == "__main__":
    main(FIGS, "04")
