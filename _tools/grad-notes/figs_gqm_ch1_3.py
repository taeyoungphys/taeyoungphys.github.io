# -*- coding: utf-8 -*-
"""대학원 QM 1-3편 — Base ket과 matrix representation 의 그림. 강의 02 의 이 범위에는 그림이 없어 모두 새로 그린다.

    gqm-completeness   그림 1  두 projection 을 더하면 처음의 ket 이 된다
    gqm-matrix-slots   그림 2  matrix element 의 행과 열
    gqm-spm-steps      그림 3  S₊ 와 S₋ 가 하는 일
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)
GA = ("α", "i")


def rect(f, x, y, w, h, color=INK, op=0.07, width=1.6):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="7" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"/>'
          % (x, y, w, h, color, op, color, width))


A = lambda n: [("a", "i"), ("(%d)" % n, "^")]


# ---------------------------------------------------------------- 그림 1
def completeness():
    f = Fig("gqm-completeness", W, 330)
    pn = Panel(60, 14, 330, 300, xmin=-0.28, xmax=1.18, ymin=-0.17, ymax=1.157)
    arr(f, pn, (-0.2, 0), (1.15, 0), INK, width=1.1, opacity=0.6)
    arr(f, pn, (0, -0.12), (0, 1.13), INK, width=1.1, opacity=0.6)
    c = (0.8, 0.6)
    assert abs(c[0] ** 2 + c[1] ** 2 - 1) < 1e-12
    line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, math.pi / 2, 60), INK, width=1.1, dash="3 4", opacity=0.5)
    line(f, pn, [(c[0], 0), c], INK, width=1.4, dash="5 4", opacity=0.75)
    line(f, pn, [(0, c[1]), c], INK, width=1.4, dash="5 4", opacity=0.75)
    arr(f, pn, (0, 0), (c[0], 0), BLUE, width=3.4)
    arr(f, pn, (0, 0), (0, c[1]), ORANGE, width=3.4)
    arr(f, pn, (0, 0), c, AQUA, width=3.4)
    T(f, pn.sx(c[0]) + 12, pn.sy(c[1]) - 6, rich(["|", GA, "⟩"], 19), size=19, anchor="start", color=AQUA, weight="700")
    proj = lambda n: ["|"] + A(n) + ["⟩⟨"] + A(n) + ["|", GA, "⟩"]
    T(f, pn.sx(c[0] / 2) + 10, pn.sy(0) + 27, rich(proj(1), FS), size=FS, color=BLUE, weight="700")
    T(f, pn.sx(0) + 12, pn.sy(c[1]) - 12, rich(proj(2), FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, pn.sx(1.15) + 8, pn.sy(0) + 6, rich(["|"] + A(1) + ["⟩"], FS), size=FS, anchor="start")
    T(f, pn.sx(0) - 10, pn.sy(1.13) + 12, rich(["|"] + A(2) + ["⟩"], FS), size=FS, anchor="end")
    FIGS[f.fid] = f.render(cap(1, "차원이 2이고 계수가 실수일 때의 completeness. 길이가 1인 |<i>α</i>⟩를 두 base ket 방향으로 투영한 파란 ket과 주황색 ket을 더하면 "
        "다시 |<i>α</i>⟩가 된다. 이 그림의 계수는 0.8과 0.6이고, 제곱하여 더하면 1이다."))


# ---------------------------------------------------------------- 그림 2
def matrix_slots():
    f = Fig("gqm-matrix-slots", W, 322)
    x0, y0, w, h = 112, 92, 108, 62
    T(f, x0 + 1.5 * w, 22, rich([("X", "i"), " acts on this base ket (column)"], FS), size=FS, color=BLUE, weight="600")
    T(f, 12, 72, "result", size=FS, anchor="start", color=ORANGE, weight="600")
    T(f, 12, 92, "(row)", size=FS, anchor="start", color=ORANGE, weight="600")
    for j in range(3):
        hot = j == 1
        T(f, x0 + w * (j + .5), 64, rich(["|"] + A(j + 1) + ["⟩"], 18), size=18, color=BLUE, weight="700" if hot else "400", opacity=1 if hot else .75)
        T(f, 70, y0 + h * (j + .5) + 6, rich(["⟨"] + A(j + 1) + ["|"], 18), size=18, color=ORANGE, weight="700" if j == 2 else "400", opacity=1 if j == 2 else .75)
    area(f, PX, [(x0 + w, y0), (x0 + 2 * w, y0), (x0 + 2 * w, y0 + 3 * h), (x0 + w, y0 + 3 * h)], BLUE, 0.16)
    area(f, PX, [(x0, y0 + 2 * h), (x0 + 3 * w, y0 + 2 * h), (x0 + 3 * w, y0 + 3 * h), (x0, y0 + 3 * h)], ORANGE, 0.16)
    for i in range(3):
        for j in range(3):
            hot = (i, j) == (2, 1)
            cx, cy = x0 + w * (j + .5), y0 + h * (i + .5) + 6
            T(f, cx, cy, rich([("X", "i"), ("%d%d" % (i + 1, j + 1), "_")], 18), size=18, weight="700" if hot else "400", opacity=1 if hot else .7)
    for s in (0, 1):                                              # 행렬의 괄호
        x = x0 + 3 * w * s
        d = 8 if s == 0 else -8
        line(f, PX, [(x + d, y0 - 4), (x, y0 + 10), (x, y0 + 3 * h - 10), (x + d, y0 + 3 * h + 4)], INK, width=1.8)
    T(f, x0 + 1.5 * w, 310, rich([("X", "i"), ("32", "_"), " = ⟨"] + A(3) + ["|", ("X", "i"), "|"] + A(2) + ["⟩"], 18), size=18, weight="600")
    FIGS[f.fid] = f.render(cap(2, "Matrix element의 자리. 열은 <i>X</i>가 작용하는 base ket, 행은 그 결과에서 성분을 읽는 base bra를 나타낸다. "
        "<i>j</i>번째 열을 세로로 읽으면 <i>X</i>|<i>a</i><sup>(<i>j</i>)</sup>⟩의 성분이 된다."))


# ---------------------------------------------------------------- 그림 3
def spm_steps():
    f = Fig("gqm-spm-steps", W, 262)
    yu, yd = 84, 196
    for y, k, v in ((yu, "|+⟩", "+ħ/2"), (yd, "|−⟩", "−ħ/2")):
        line(f, PX, [(120, y), (380, y)], INK, width=2.6)
        T(f, 108, y + 6, k, size=19, anchor="end", weight="700")
        T(f, 392, y + 6, v, size=FS, anchor="start")
    T(f, 418, 30, rich([("S", "i"), ("z", "i_")], FS), size=FS, weight="600")
    arr(f, PX, (200, yd - 5), (200, yu + 7), BLUE, width=3.0)
    arr(f, PX, (300, yu + 5), (300, yd - 7), ORANGE, width=3.0)
    T(f, 188, 146, rich([("S", "i"), ("+", "_")], 19), size=19, anchor="end", color=BLUE, weight="700")
    T(f, 312, 146, rich([("S", "i"), ("−", "_")], 19), size=19, anchor="start", color=ORANGE, weight="700")
    arr(f, PX, (200, yu - 5), (200, yu - 40), BLUE, width=2.2, dash="5 4", opacity=0.9)
    T(f, 200, yu - 50, rich([("S", "i"), ("+", "_"), "|+⟩ = 0"], FS), size=FS, color=BLUE, weight="600")
    arr(f, PX, (300, yd + 5), (300, yd + 36), ORANGE, width=2.2, dash="5 4", opacity=0.9)
    T(f, 300, yd + 56, rich([("S", "i"), ("−", "_"), "|−⟩ = 0"], FS), size=FS, color=ORANGE, weight="600")
    FIGS[f.fid] = f.render(cap(3, "<i>S</i><sub>+</sub>는 <i>S<sub>z</sub></i>의 값을 ħ만큼 올리고 <i>S</i><sub>−</sub>는 ħ만큼 내린다. 더 갈 곳이 없으면 결과가 null ket이다."))


completeness()
matrix_slots()
spm_steps()

if __name__ == "__main__":
    main(FIGS, "ch1-3")
