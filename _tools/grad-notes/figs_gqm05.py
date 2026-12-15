# -*- coding: utf-8 -*-
"""대학원 QM 05편 — Gauge transformation과 Aharonov–Bohm effect 의 그림.

    (그림 1 은 강의 10 p.7 캡처)
    gqm-two-gauges   그림 2   같은 B 를 주는 두 A 와, 같은 궤도에서 달라지는 p
    (그림 3 은 강의 10 p.1 캡처)
    gqm-local-phase  그림 4   어디서나 같은 phase 와 위치마다 다른 phase
    gqm-ab-shell     그림 5   solenoid 를 둘러싼 shell 과 얇은 shell 의 에너지
    gqm-ab-paths     그림 6   flux 를 사이에 둔 두 경로와 간섭 구역의 세기
    gqm-p2-49        그림 7   Problem 2.49, 원운동 궤도와 Landau level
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


def into_page(f, x, y, r=8, color=INK):
    d = r * 0.7071
    f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.6"/>'
          '<path d="M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.6"/>'
          % (x, y, r, color, x - d, y - d, x + d, y + d, x - d, y + d, x + d, y - d, color))


# ---------------------------------------------------------------- 그림 2
def two_gauges():
    # e = −1, B = 1 (종이 밖), m = c = 1. 전자는 반시계 방향, 각진동수 1. Π = v, p = Π + eA/c
    f = Fig("gqm-two-gauges", W, 330)
    R, ca, cb = 1.25, 0.0, 0.55
    for left, ttl, fn in (
            (8, [("A", "b"), " = ½", ("B", "i"), "(−", ("y", "i"), ", ", ("x", "i"), ", 0)"], lambda x, y: (-y / 2, x / 2)),
            (250, [("A", "b"), " = ", ("B", "i"), "(−", ("y", "i"), ", 0, 0)"], lambda x, y: (-y, 0.0))):
        pn = Panel(left, 40, 222, 222, xmin=-2.4, xmax=2.4, ymin=-2.4, ymax=2.4)
        T(f, left + 111, 22, rich(ttl, 17), size=17, weight="600")
        for i in range(-2, 3):
            for j in range(-2, 3):
                ax, ay = fn(i, j)
                k = 0.36
                if abs(ax) + abs(ay) < 1e-9:
                    f.dot(pn, i, j, BLUE, r=2.2)
                else:
                    arr(f, pn, (i - k * ax / 2, j - k * ay / 2), (i + k * ax / 2, j + k * ay / 2), BLUE, width=1.7, opacity=0.75)
        line(f, pn, circ(ca, cb, R), INK, width=1.5, dash="5 4", opacity=0.75, close=True)
        for deg in (-35, 145):
            t = math.radians(deg)
            x, y = ca + R * math.cos(t), cb + R * math.sin(t)
            vx, vy = -R * math.sin(t), R * math.cos(t)
            ax, ay = fn(x, y)
            px, py = vx - ax, vy - ay
            arr(f, pn, (x, y), (x + vx, y + vy), ORANGE, width=2.8)
            arr(f, pn, (x, y), (x + px, y + py), AQUA, width=2.8)
            f.dot(pn, x, y, INK, r=3.6)
    y = 292
    out_of_page(f, 26, y - 5)
    T(f, 42, y, rich([("B", "b")], FS), size=FS, anchor="start", weight="700")
    for x, col, s in ((104, BLUE, [("A", "b")]), (196, ORANGE, [("Π", "b"), " = ", ("m", "i"), ("v", "b")]), (330, AQUA, [("p", "b"), " = ", ("Π", "b"), " + ", ("e", "i"), ("A", "b"), "/", ("c", "i")])):
        f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x, y - 5, x + 24, y - 5, col))
        T(f, x + 32, y, rich(s, FS), size=FS, anchor="start", color=col, weight="600")
    T(f, 240, 320, "electron orbit seen from +z", size=FS, opacity=0.85)
    FIGS[f.fid] = f.render(cap(2, "종이 밖으로 나오는 같은 <b>B</b>를 주는 두 vector potential과, 그 속에서 반시계 방향으로 도는 전자의 같은 궤도(점선). "
        "점을 찍은 두 곳에서 속도와 <b>Π</b>(주황)는 두 그림에서 같지만 <b>p</b>(초록)는 다르다. "
        "오른쪽 gauge에서는 <b>p</b>의 <i>x</i> 성분이 두 점에서 같고, 궤도를 도는 동안 변하지 않는다."))


# ---------------------------------------------------------------- 그림 4
def local_phase():
    f = Fig("gqm-local-phase", W, 330)
    n, r = 9, 17
    xs = [40 + 50 * i for i in range(n)]
    beta = lambda i: 2.3 * math.sin(0.62 * i) + 0.25 * i
    rows = ((34, BLUE, "original", lambda i: 0.0),
            (136, AQUA, "global", lambda i: PI / 3),
            (238, ORANGE, "local", beta))
    form = {"original": [("ψ", "i")], "global": [("e", "i"), ("iβ", "i^"), (" ψ", "i"), ",  ", ("β", "i"), " = const."],
            "local": [("e", "i"), ("iβ", "i^"), ("(", "^"), ("x", "b^"), (")", "^"), (" ψ", "i"), ",  ", ("β", "i"), " = ", ("β", "i"), "(", ("x", "b"), ")"]}
    for top, col, name, b in rows:
        T(f, 22, top, name, size=17, weight="700", color=col, anchor="start")
        T(f, 458, top, rich(form[name], 17), size=17, anchor="end")
        yc = top + 34
        for i, x in enumerate(xs):
            a = b(i)
            f.raw('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1" stroke-opacity="0.6"/>' % (x, yc, r, col, INK))
            pn = Panel(x - r, yc - r, 2 * r, 2 * r, xmin=-1, xmax=1, ymin=-1, ymax=1)
            arr(f, pn, (-0.7 * math.cos(a), -0.7 * math.sin(a)), (0.95 * math.cos(a), 0.95 * math.sin(a)), col, width=2.6)
    f.raw('<line x1="22" y1="304" x2="456" y2="304" stroke="%s" stroke-width="1.2" opacity="0.7" marker-end="url(#%s)"/>' % (INK, f._marker(INK)))
    T(f, 240, 325, "position", size=FS, opacity=0.85)
    FIGS[f.fid] = f.render(cap(4, "여러 위치에서 wave function의 phase를 화살표의 방향으로 나타낸 것. 가운데 줄은 모두 60°씩 돌렸으므로 이웃한 두 점의 방향 차이가 처음과 같다. "
        "아래 줄은 위치마다 다른 각으로 돌렸으므로 이웃한 점 사이의 차이가 달라진다. 화살표의 길이, 즉 |<i>ψ</i>|는 세 줄에서 모두 같다."))


# ---------------------------------------------------------------- 그림 5
def ab_shell():
    f = Fig("gqm-ab-shell", W, 330)
    cx, yt, yb = 104, 112, 236
    Ra, rya, Rb, ryb = 34, 11, 84, 27
    pn = Panel(0, 0, W, 330, xmin=0, xmax=W, ymin=330, ymax=0)      # 화면 좌표 그대로
    E = lambda y, R, ry, a, b: samp(lambda t: (cx + R * math.cos(t), y + ry * math.sin(t)), a, b, 60)
    # shell 의 옆면과 윗면
    area(f, pn, E(yb, Rb, ryb, 0, PI) + E(yt, Rb, ryb, PI, 0), AQUA, op=0.16)
    ring = E(yt, Rb, ryb, 0, 2 * PI) + E(yt, Ra, rya, 2 * PI, 0)
    area(f, pn, ring, AQUA, op=0.34)
    # solenoid (구멍 속)
    for y in (yb, yt):
        line(f, pn, E(y, Ra, rya, 0, 2 * PI), INK, width=1.6, opacity=1 if y == yt else 0.6, dash=None if y == yt else "4 4", close=True)
    for s in (-1, 1):
        line(f, pn, [(cx + s * Ra, yt), (cx + s * Ra, yb)], INK, width=1.2, dash="4 4", opacity=0.6)
        line(f, pn, [(cx + s * Rb, yt), (cx + s * Rb, yb)], INK, width=1.8, opacity=0.9)
    line(f, pn, E(yt, Rb, ryb, 0, 2 * PI), INK, width=1.8, opacity=0.9, close=True)
    line(f, pn, E(yb, Rb, ryb, 0, PI), INK, width=1.8, opacity=0.9)
    for dx in (-18, 0, 18):
        arr(f, pn, (cx + dx, yt + 4), (cx + dx, 44), BLUE, width=2.4)
        arr(f, pn, (cx + dx, 298), (cx + dx, yb + ryb + 5), BLUE, width=2.4)
    T(f, cx + 34, 54, rich([("B", "b")], 17), size=17, color=BLUE, weight="700", anchor="start")
    # 위에서 보아 반시계 방향인 A
    am = E(yt, 60, 19, 0.30 * PI, 0.72 * PI)[::-1]
    line(f, pn, am, ORANGE, width=2.6, arrow=True)
    T(f, cx - 46, yt + 46, rich([("A", "b")], 17), size=17, color=ORANGE, weight="700")
    T(f, cx + 58, yt + 72, "shell", size=FS, color=AQUA, weight="700")
    T(f, cx, 322, rich([("B", "b"), " = 0 for ", ("ρ", "i"), " &gt; ", ("ρ", "i"), ("a", "i_")], 16), size=16, anchor="middle")
    # 얇은 shell 의 에너지
    pr = Panel(236, 40, 228, 208, xmin=-1.5, xmax=1.5, ymin=0, ymax=2.3)
    line(f, pr, [(-1.5, 0), (1.5, 0)], INK, width=1.2, opacity=0.8)
    line(f, pr, [(-1.5, 0), (-1.5, 2.3)], INK, width=1.2, opacity=0.8)
    f.begin_clip(pr, pad=0)
    for m in range(-3, 4):
        line(f, pr, samp(lambda q: (q, (m + q) ** 2), -1.5, 1.5, 120), INK, width=1.5, opacity=0.55)
    f.end_clip()
    line(f, pr, samp(lambda q: (q, (q - round(q)) ** 2), -1.5, 1.5, 300), ORANGE, width=3.4)
    for q in (-1, 0, 1):
        line(f, pr, [(q, 0), (q, -0.05)], INK, width=1.2)
        T(f, pr.sx(q), pr.sy(0) + 22, str(q).replace("-", "−"), size=FS)
    for m, q, e in ((1, -1.0, 0.36), (0, 0.0, 0.36), (-1, 1.0, 0.36)):
        T(f, pr.sx(q), pr.sy(e) - 2, rich([("m", "i"), " = " + str(m).replace("-", "−")], 15), size=15)
    T(f, 350, 24, rich([("E", "i"), " − ", ("E", "i"), ("⊥", "_"), "   (thin shell)"], FS), size=FS, weight="600")
    T(f, 350, 302, rich(["|", ("e", "i"), "|", ("Φ", "i"), ("B", "i_"), " / 2πħ", ("c", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(5, "왼쪽은 긴 solenoid를 구멍에 끼운 shell이다. <b>B</b>는 구멍 안에만 있지만 <b>A</b>는 shell 안에서도 0이 아니고, <b>B</b>를 오른손 방향으로 감는다. "
        "오른쪽은 얇은 shell에 갇힌 전자의 에너지를 구멍의 magnetic flux <i>Φ<sub>B</sub></i>에 대해 그린 것이다. <i>E</i><sub>⊥</sub>는 <i>ρ</i>와 <i>z</i> 방향의 에너지이다. "
        "바닥 에너지(주황)는 가로축이 정수일 때에만 처음 값으로 돌아온다."))


# ---------------------------------------------------------------- 그림 6
def ab_paths():
    f = Fig("gqm-ab-paths", W, 380)
    pn = Panel(0, 0, W, 190, xmin=0, xmax=W, ymin=190, ymax=0)
    yc, xs, xd = 100, 74, 382
    path = lambda s: samp(lambda t: (xs + (xd - xs) * t, yc - s * 68 * math.sin(PI * t) ** 0.85), 0, 1, 80)
    for s, col in ((1, BLUE), (-1, ORANGE)):
        P = path(s)
        line(f, pn, P, col, width=3.0)
        for k in (20, 64):
            line(f, pn, [P[k - 1], P[k]], col, width=3.0, arrow=True)
    f.raw('<circle cx="228" cy="%d" r="34" fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="1.6" stroke-dasharray="5 4"/>' % (yc, AQUA, INK))
    f.raw('<circle cx="228" cy="%d" r="26" fill="%s" fill-opacity="0.22" stroke="%s" stroke-width="1.6"/>' % (yc, AQUA, INK))
    into_page(f, 228, yc, 10)
    T(f, 270, yc + 6, rich([("B", "b")], 17), size=17, weight="700", anchor="start")
    for x in (xs, xd):
        f.raw('<circle cx="%d" cy="%d" r="4.5" fill="%s"/>' % (x, yc, INK))
    T(f, xs - 10, yc + 6, "source", size=FS, anchor="end")
    T(f, xd + 10, yc - 4, "interference", size=FS, anchor="start")
    T(f, xd + 10, yc + 16, "region", size=FS, anchor="start")
    T(f, 112, 42, "above", size=17, color=BLUE, weight="700")
    T(f, 112, 172, "below", size=17, color=ORANGE, weight="700")
    # 위 − 아래 = 시계 방향
    c = samp(lambda t: (228 + 48 * math.cos(t), yc + 48 * math.sin(t)), math.radians(195), math.radians(320), 40)
    line(f, pn, c, INK, width=1.8, opacity=0.9, arrow=True)
    pr = Panel(60, 226, 380, 104, xmin=-2, xmax=2, ymin=0, ymax=1.06)
    line(f, pr, [(-2, 0), (2, 0)], INK, width=1.2, opacity=0.8)
    line(f, pr, samp(lambda q: (q, (1 + math.cos(2 * PI * q)) / 2), -2, 2, 240), AQUA, width=2.8)
    for q in range(-2, 3):
        line(f, pr, [(q, 0), (q, -0.05)], INK, width=1.2)
        T(f, pr.sx(q), pr.sy(0) + 21, str(q).replace("-", "−"), size=FS)
    T(f, 250, 216, "intensity at the interference point", size=FS)
    T(f, 250, 374, rich(["|", ("e", "i"), "|", ("Φ", "i"), ("B", "i_"), " / 2πħ", ("c", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(6, "입자가 들어갈 수 없는 원통(점선)의 위와 아래를 지나는 두 경로. 위 경로로 가서 아래 경로로 돌아오는 닫힌 길은 시계 방향이므로(화살표), "
        "<b>B</b>가 종이 안으로 들어갈 때 <i>Φ<sub>B</sub></i>가 양수이다. 아래는 두 경로의 길이가 같고 세기가 같을 때 만나는 점에서의 세기이다. "
        "<i>Φ<sub>B</sub></i>가 2πħ<i>c</i>/|<i>e</i>|만큼 변할 때마다 같은 값으로 돌아온다."))


# ---------------------------------------------------------------- 그림 7 (Problem 2.49)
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
    FIGS[f.fid] = f.render(cap(7, "종이 밖으로 나오는 <b>B</b> 속의 전자. 왼쪽은 고전 궤도를 +<i>z</i> 쪽에서 본 것으로, 힘이 늘 중심을 향하고 전자는 반시계 방향으로 돈다. "
        "오른쪽은 (b)에서 얻는 에너지이다. <i>xy</i>평면의 운동은 간격이 ħ<i>ω</i>인 level이 되고, 여기에 <i>z</i> 방향의 운동 에너지 ħ²<i>k</i>²/2<i>m</i>이 더해진다."))


for fn in (two_gauges, local_phase, ab_shell, ab_paths, p2_49):
    fn()

if __name__ == "__main__":
    main(FIGS, "05")
