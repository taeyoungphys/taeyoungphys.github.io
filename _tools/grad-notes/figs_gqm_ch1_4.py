# -*- coding: utf-8 -*-
"""대학원 QM 1-4편 — Measurement와 spin 1/2 의 그림.

    (그림 1 은 강의 03 p.2, 그림 2 는 강의 03 p.5 캡처)
    gqm-sz-mean        그림 3  S_z 의 측정값과 expectation value
    (그림 4 는 강의 03 p.6 캡처)
    gqm-sgx-sgz        그림 5  S_x+ beam 을 SG ẑ 에 넣기 (강의 04 p.2 의 그림은 글자가 빠져 있어 새로 그린다)
    gqm-phase-circle   그림 6  |1 ± e^{iθ}| = √2 가 되는 θ
    gqm-handedness     그림 7  δ₂ 의 부호와 좌표계

방향은 손으로 정하지 않고 2×2 matrix 의 ⟨σ⟩ 로 계산한다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판 (높이는 상관없다)
HAT = {"x": [("x", "b"), ("ˆ", "hb", -9.6)], "y": [("ŷ", "b")], "z": [("ẑ", "b")]}     # x̂ 는 한 글자로 된 것이 없어 모자를 따로 얹는다
KET = lambda *s: ["|"] + list(s) + ["⟩"]


def rect(f, x, y, w, h, color=INK, op=0.07):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="7" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="1.6"/>'
          % (x, y, w, h, color, op, color))


# ---------------------------------------------------------------- 그림 3
def sz_mean():
    f = Fig("gqm-sz-mean", W, 262)
    pp = 0.773
    pn = Panel(70, 24, 380, 176, xmin=-0.72, xmax=0.78, ymin=0, ymax=1)
    arr(f, pn, (-0.72, 0), (0.78, 0), INK, width=1.2, opacity=0.7)
    for x, p, name in ((-0.5, 1 - pp, "−ħ/2"), (0.5, pp, "+ħ/2")):
        line(f, pn, [(x - .07, 0), (x - .07, p), (x + .07, p), (x + .07, 0)], BLUE, width=1.5, fill=BLUE, fill_op=0.5, close=True)
        T(f, pn.sx(x), pn.sy(p) - 8, "%.3f" % p, size=FS, color=BLUE, weight="700")
        T(f, pn.sx(x), pn.sy(0) + 24, name, size=FS)
    m = pp * 0.5 - (1 - pp) * 0.5
    assert abs(m - 0.273) < 1e-9
    line(f, pn, [(m, 0), (m, 0.56)], ORANGE, width=2.4, dash="5 4")
    T(f, pn.sx(m) - 24, pn.sy(0.60), rich(["⟨", ("S", "i"), ("z", "i_"), "⟩ = 0.273ħ"], FS), size=FS, color=ORANGE, weight="700")
    line(f, pn, [(0, 0), (0, -0.035)], INK, width=1.2)
    T(f, pn.sx(0), pn.sy(0) + 24, "0", size=FS)
    T(f, pn.sx(0.78), pn.sy(0) + 50, rich(["result of one measurement of ", ("S", "i"), ("z", "i_")], FS), size=FS, anchor="end", opacity=0.9)
    T(f, 8, 22, "probability", size=FS, anchor="start", opacity=0.9)
    FIGS[f.fid] = f.render(cap(3, "확률이 0.773과 0.227인 state에서 <i>S<sub>z</sub></i>를 잴 때. 한 번의 측정에서는 파란 막대가 있는 두 값 "
        "가운데 하나만 나온다. 주황색 점선은 두 값을 확률로 가중하여 평균한 expectation value이고, 이 자리에는 측정값이 없다."))


# ---------------------------------------------------------------- 그림 5
def sgx_sgz():
    f = Fig("gqm-sgx-sgz", W, 250)
    y = 110
    T(f, 24, y - 12, "beam", size=FS, anchor="start", opacity=0.9)
    arr(f, PX, (8, y), (76, y), INK, width=2.0)
    for x, ax in ((80, "x"), (286, "z")):
        rect(f, x, 70, 70, 80)
        T(f, x + 35, 116, rich(["SG"] + HAT[ax], 18), size=18, weight="600")
    # 첫 번째 장치에서 나온 두 beam
    arr(f, PX, (150, 92), (282, 92), BLUE, width=2.4)
    T(f, 216, 78, rich(KET(("S", "i"), ("x", "i_"), ";+"), FS), size=FS, color=BLUE, weight="700")
    line(f, PX, [(150, 132), (196, 162)], INK, width=2.0, opacity=0.75)
    line(f, PX, [(188, 174), (204, 150)], ORANGE, width=5)
    T(f, 196, 198, rich(KET(("S", "i"), ("x", "i_"), ";−"), FS), size=FS, opacity=0.9)
    # 두 번째 장치에서 나온 두 beam
    arr(f, PX, (356, 92), (412, 62), AQUA, width=2.4)
    arr(f, PX, (356, 128), (412, 158), AQUA, width=2.4)
    T(f, 418, 60, rich(["|+⟩"], FS), size=FS, anchor="start", color=AQUA, weight="700")
    T(f, 418, 168, rich(["|−⟩"], FS), size=FS, anchor="start", color=AQUA, weight="700")
    T(f, 450, 60, "1/2", size=FS, anchor="start")
    T(f, 450, 168, "1/2", size=FS, anchor="start")
    T(f, 448, 34, "prob.", size=FS, anchor="middle", opacity=0.9)
    T(f, 240, 234, rich(["⟨+|", ("S", "i"), ("x", "i_"), ";+⟩ and ⟨−|", ("S", "i"), ("x", "i_"), ";+⟩ have the same modulus"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(5, "<i>S<sub>x</sub></i>+ beam을 SG<b>ẑ</b>에 넣는 실험. 첫 번째 장치에서는 <i>S<sub>x</sub></i>− beam을 막는다. "
        "두 번째 장치에서는 <i>S<sub>z</sub></i>+와 <i>S<sub>z</sub></i>−가 반씩 나온다."))


# ---------------------------------------------------------------- 그림 6
def phase_circle():
    f = Fig("gqm-phase-circle", W, 320)
    pn = Panel(60, 14, 360, 292, xmin=-1.5, xmax=2.2, ymin=-1.5, ymax=1.5)
    circ = lambda r, t0=0, t1=2 * math.pi, c=0: samp(lambda t: (c + r * math.cos(t), r * math.sin(t)), t0, t1, 120)
    arr(f, pn, (-1.5, 0), (2.2, 0), INK, width=1.1, opacity=0.6)
    arr(f, pn, (0, -1.5), (0, 1.5), INK, width=1.1, opacity=0.6)
    line(f, pn, circ(math.sqrt(2)), INK, width=1.6, dash="6 4", opacity=0.75, close=True)
    line(f, pn, circ(1, c=1), BLUE, width=2.0, close=True)
    for s in (1, -1):
        z = 1 + cmath.exp(1j * s * math.pi / 2)
        assert abs(abs(z) - math.sqrt(2)) < 1e-12
        arr(f, pn, (0, 0), (z.real * .97, z.imag * .97), ORANGE, width=2.6)
        line(f, pn, [(1, 0), (1, s)], BLUE, width=1.8, dash="3 3")
        f.dot(pn, z.real, z.imag, ORANGE, r=5)
    f.dot(pn, 1, 0, INK, r=4)
    T(f, pn.sx(1) + 9, pn.sy(1) - 10, rich(["1 + ", ("i", "i")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pn.sx(1) + 9, pn.sy(-1) + 22, rich(["1 − ", ("i", "i")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pn.sx(1) + 8, pn.sy(0) - 8, "1", size=FS, anchor="start")
    T(f, pn.sx(2) + 6, pn.sy(0.55), rich(["1 + ", ("e", "i"), ("iθ", "i^")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    T(f, pn.sx(-1.02) - 8, pn.sy(1.02) - 6, "radius √2", size=FS, anchor="end")
    T(f, pn.sx(2.2), pn.sy(0) + 22, "Re", size=FS, anchor="end", opacity=0.85)
    T(f, pn.sx(0) + 9, pn.sy(1.5) + 8, "Im", size=FS, anchor="start", opacity=0.85)
    FIGS[f.fid] = f.render(cap(6, "복소평면에서 식 (1.108)의 뜻. <i>θ</i>가 변하면 1 + <i>e<sup>iθ</sup></i>은 파란 원을 따라 움직인다. "
        "크기가 √2인 곳은 점선 원과 만나는 두 점뿐이고, 이때 <i>e<sup>iθ</sup></i>은 ±<i>i</i>이다."))


# ---------------------------------------------------------------- 그림 7
def handedness():
    f = Fig("gqm-handedness", W, 296)
    r = 80
    for cx, s, col, title in ((120, 1, BLUE, "right-handed"), (360, -1, ORANGE, "left-handed")):
        cy = 152
        pn = Panel(cx - r, cy - r, 2 * r, 2 * r, xmin=-1, xmax=1, ymin=-1, ymax=1)
        line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 96), INK, width=1.1, opacity=0.4, close=True)
        # 오른손 좌표계의 xy 평면에 (|+⟩ + e^{iδ}|−⟩)/√2 의 ⟨σ⟩ 를 놓는다
        for d, name in ((0.0, "x"), (s * math.pi / 2, "y")):
            z = cmath.exp(1j * d)                              # 2 c₊* c₋ = e^{iδ}
            arr(f, pn, (0, 0), (z.real * .98, z.imag * .98), col, width=2.8)
            lx, ly = (pn.sx(1) + 15, cy + 6) if name == "x" else (cx + 10, pn.sy(z.imag) + (14 if s > 0 else -4))
            T(f, lx, ly, rich(HAT[name], 18), size=18, anchor="start" if name == "y" else "middle", color=col, weight="700")
        f.raw('<circle cx="%d" cy="%d" r="7" fill="none" stroke="%s" stroke-width="1.6"/><circle cx="%d" cy="%d" r="2.4" fill="%s"/>' % (cx, cy, INK, cx, cy, INK))
        T(f, cx - 12, cy - 8 if s < 0 else cy + 20, "ẑ", size=18, anchor="end", weight="700")
        T(f, cx, 28, rich([("δ", "i"), ("2", "_"), " = %sπ/2" % ("+" if s > 0 else "−")], FS), size=FS, weight="700", color=col)
        T(f, cx, 52, title, size=FS, color=col)
        sg = "+" if s > 0 else "−"
        T(f, cx, 264, rich(["|", ("S", "i"), ("y", "i_"), ";+⟩ ∝ |+⟩ %s " % sg, ("i", "i"), "|−⟩"], FS), size=FS)
    T(f, 240, 290, rich(["seen from +", ("z", "i"), ", with ", ("z", "i"), " toward the reader"], FS), size=FS, opacity=0.85)
    FIGS[f.fid] = f.render(cap(7, "+<i>z</i>에서 내려다본 <b>x̂</b>와 <b>ŷ</b>. <i>δ</i><sub>2</sub> = +π/2를 고르면 <b>ẑ</b> 둘레로 <b>x̂</b>에서 "
        "시계 반대 방향으로 90° 돌아간 자리에 <b>ŷ</b>가 놓여 오른손 좌표계가 된다. −π/2를 고르면 <b>ŷ</b>가 반대쪽을 향한다."))


sz_mean()
sgx_sgz()
phase_circle()
handedness()

if __name__ == "__main__":
    main(FIGS, "ch1-4")
