# -*- coding: utf-8 -*-
"""대학원 QM 1-1편 — Stern–Gerlach experiment와 spin state 의 그림.

    (그림 1 은 강의 01 p.4 캡처)
    gqm-sg-force      그림 2  뾰족한 극 가까이에서 자기 모멘트가 받는 힘
    (그림 3 은 강의 01 p.7, 그림 4 는 p.8 캡처)
    gqm-sg-labels     그림 5  S_z 와 S_x 의 값을 미리 적어 둔 모형의 예측과 실제 결과
    (그림 6, 7 은 강의 01 p.10 캡처)
    gqm-polarization  그림 8  45° 선편광과 원편광의 전기장이 그리는 자취

힘의 방향과 전기장의 자취는 손으로 정하지 않고 식으로 계산한다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판
S = lambda i, s="": [("S", "i"), (i, "i_"), s]


def rect(f, x, y, w, h, color=INK, op=0.07, width=1.6):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"/>'
          % (x, y, w, h, color, op, color, width))


# ---------------------------------------------------------------- 그림 2
def sg_force():
    f = Fig("gqm-sg-force", W, 330)
    cx, tip, flat = 240, 76, 256
    line(f, PX, [(150, 8), (330, 8), (330, 34), (cx, tip), (150, 34)], INK, width=1.6, fill=INK, fill_op=0.10, close=True)
    line(f, PX, [(70, flat), (410, flat), (410, flat + 30), (70, flat + 30)], INK, width=1.6, fill=INK, fill_op=0.10, close=True)
    T(f, cx, 34, "N (sharp edge)", size=FS, weight="600")
    T(f, cx, flat + 22, "S", size=FS, weight="600")
    for x in (95, 145, 193, 240, 287, 335, 385):                 # 자기력선: 뾰족한 극에서 나와 아래로 퍼진다
        u = (x - cx) / 145.0
        q = lambda t: (cx + 22 * u + (x - cx - 22 * u) * (1 - (1 - t) ** 2), tip + 2 - 10.3 * abs(u) * (1 - t) + (flat - tip - 6) * t)
        line(f, PX, samp(q, 0, 1, 40), INK, width=1.1, opacity=0.30, arrow=True)
    # 자기장 크기는 뾰족한 극(위)으로 갈수록 크다. 힘 = μ_B · d|B|/d(위) : μ 가 B 와 나란하면 위로, 반대이면 아래로
    for x, par, col, name in ((120, 1, BLUE, "parallel"), (360, -1, ORANGE, "antiparallel")):
        y, up = 168, par * (+1)                                  # d|B|/d(위) > 0
        arr(f, PX, (x, y - 25 * par), (x, y + 25 * par), col, width=4.0)       # μ. B 는 아래쪽
        xf = x + (-46 if par > 0 else 46)
        arr(f, PX, (xf, y + 24 * up), (xf, y - 24 * up), AQUA, width=3.0)
        T(f, xf + (-10 if par > 0 else 10), y + 6, rich([("F", "b")], 18), size=18, anchor="end" if par > 0 else "start", color=AQUA, weight="700")
        T(f, x + (14 if par > 0 else -14), y + 6, rich([("μ", "b")], 18), size=18, anchor="start" if par > 0 else "end", color=col, weight="700")
        T(f, x, 312, rich([("μ", "b"), " " + name + " to ", ("B", "b")], FS), size=FS, color=col, weight="600")
    T(f, 392, 112, rich([("B", "b"), " stronger"], FS), size=FS, anchor="start", opacity=0.9)
    arr(f, PX, (384, 124), (384, 92), INK, width=1.6, opacity=0.9)
    FIGS[f.fid] = f.render(cap(2, "장치의 단면에서 본 자기장과 힘. 자기력선은 개형이다. 자기장은 뾰족한 극 가까이에서 세다. Magnetic moment <b>μ</b>가 <b>B</b>와 같은 방향이면 "
        "자기장이 센 쪽으로, 반대 방향이면 약한 쪽으로 힘을 받는다."))


# ---------------------------------------------------------------- 그림 5
def sg_labels():
    f = Fig("gqm-sg-labels", W, 388)
    col = {"+": BLUE, "-": ORANGE}
    sg = lambda s: "+" if s == "+" else "−"

    def card(x, y, z, xx, on):
        op = 1.0 if on else 0.32
        f.raw('<g opacity="%.2f">' % op)
        rect(f, x, y, 108, 34, INK, 0.07 if on else 0.0, 1.4)
        T(f, x + 54, y + 23, rich(S("z", sg(z) + ", ") + S("x", sg(xx)), FS), size=FS)
        if not on:
            line(f, PX, [(x + 6, y + 29), (x + 102, y + 5)], INK, width=1.6)
        f.raw("</g>")

    kinds = [("+", "+"), ("+", "-"), ("-", "+"), ("-", "-")]
    ys = [52, 94, 136, 178]
    for x, t in ((8, "from oven"), (186, rich(["after "] + S("z", "+"), FS)), (364, rich(["after "] + S("x", "+"), FS))):
        T(f, x + 54, 32, t, size=FS, weight="600")
    left = []
    for y, (z, xx) in zip(ys, kinds):
        card(8, y, z, xx, True)
        card(186, y, z, xx, z == "+")
        card(364, y, z, xx, z == "+" and xx == "+")
        if z == "+" and xx == "+":
            left.append(z)
    for x in (124, 302):
        arr(f, PX, (x, 132), (x + 54, 132), INK, width=1.8, opacity=0.85)
    # 마지막 SG z 의 결과
    T(f, 8, 252, rich(["third apparatus SG", ("ẑ", "b")], FS), size=FS, anchor="start", weight="600")
    pred = {s: left.count(s) / len(left) for s in "+-"}
    x0, full = 178, 250
    for y, name, pr, c in ((268, "fixed labels", pred, INK), (324, "observed", {"+": 0.5, "-": 0.5}, AQUA)):
        T(f, 166, y + 24, name, size=FS, anchor="end", color=c, weight="600")
        x = x0
        for s in "+-":
            w = full * pr[s]
            if w:
                rect(f, x, y, w, 36, col[s], 0.30)
                T(f, x + w / 2, y + 24, rich(S("z", sg(s) + " %d%%" % round(100 * pr[s])), FS), size=FS, weight="600")
            x += w
    FIGS[f.fid] = f.render(cap(5, "원자마다 <i>S<sub>z</sub></i>와 <i>S<sub>x</sub></i>의 부호가 미리 적혀 있고 장치는 골라내기만 한다는 모형. "
        "두 번 골라낸 뒤에는 <i>S<sub>z</sub></i>+인 원자만 남으므로 세 번째 장치에서도 <i>S<sub>z</sub></i>+만 나와야 한다. 실험에서는 반씩 나온다."))


# ---------------------------------------------------------------- 그림 8
def polarization():
    f = Fig("gqm-polarization", W, 300)
    r = 78
    for cx, eps, col, t in ((120, (1, 1), BLUE, "45° linear"), (360, (1, 1j), ORANGE, "circular")):
        cy = 150
        pn = Panel(cx - 100, cy - 100, 200, 200, xmin=-100 / r, xmax=100 / r, ymin=-100 / r, ymax=100 / r)
        arr(f, pn, (-1.22, 0), (1.25, 0), INK, width=1.1, opacity=0.6)
        arr(f, pn, (0, -1.22), (0, 1.25), INK, width=1.1, opacity=0.6)
        E = lambda wt: tuple((c / math.sqrt(2) * cmath.exp(-1j * wt)).real for c in eps)       # z = 0 에서 Re ε
        line(f, pn, samp(E, 0, 2 * math.pi, 96), col, width=2.2, close=True)
        if t == "circular":
            assert abs(E(math.pi / 2)[1] - 1 / math.sqrt(2)) < 1e-12                           # 반시계 방향
            for k in range(8):
                p = E(k * math.pi / 4)
                f.dot(pn, p[0], p[1], col, r=3.2)
            head = [E(w) for w in (0.30, 0.42)]
            arr(f, pn, head[0], head[1], col, width=2.4)
        p = E(0.0 if t != "circular" else math.pi / 4)
        arr(f, pn, (0, 0), p, col, width=2.8)
        lx, ly = (p[0] + .10, p[1] + .16) if t != "circular" else (p[0] + .14, p[1] + .10)
        T(f, pn.sx(lx), pn.sy(ly), rich([("E", "b")], 18), size=18, anchor="start", color=col, weight="700")
        T(f, pn.sx(1.25), pn.sy(0) + 22, rich([("x", "i")], FS), size=FS)
        T(f, pn.sx(0) - 14, pn.sy(1.25) + 10, rich([("y", "i")], FS), size=FS)
        T(f, cx, 26, t, size=FS, color=col, weight="700")
        T(f, cx, 284, rich([("ε", "b"), " ∝ (1, "] + ([("i", "i")] if t == "circular" else ["1"]) + [")"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(8, "<i>z</i> = 0에서 빛을 마주 보고 본 전기장의 끝. 두 성분의 phase가 같으면 45° 방향의 직선 위를 오간다. "
        "<i>y</i> 성분의 phase가 90° 다르면 크기가 일정한 채로 원을 따라 돈다. 어느 쪽이든 <i>x</i>와 <i>y</i> 성분의 진폭은 같다."))


sg_force()
sg_labels()
polarization()

if __name__ == "__main__":
    main(FIGS, "ch1-1")
