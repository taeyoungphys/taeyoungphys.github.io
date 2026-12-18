# -*- coding: utf-8 -*-
"""양자역학 1 · 부록 0A 복소수 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/99_QM_0A_초안.md
    python figs_qm0a.py ../../../documents/01_학부_노트/01_양자역학1/99_QM_0A_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm0a.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm0a.py                                → figs-qm0a-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-euler               ← 옛 qm03-euler (「Euler 공식」, 그림 2)
  2026-12-09 작성 단계에서 더한 것 (안내서 표에는 "(없음)" — 0A 작성 worker 가 더함)
    qm-complex-plane       「복소수의 켤레와 크기」 그림 1 — 복소평면, 켤레(거울상), 크기(원점까지 거리)
    qm-complex-polar       「Phase」 그림 3 — (가) z = |z|e^{iφ} (나) 곱하면 크기는 곱, phase는 합
    qm-relative-phase      「Phase」 그림 4 — (가) global phase: 합의 길이 그대로 (나) relative phase: 합의 길이가 바뀜
    qm-times-i             「복소 지수의 미분」 그림 5 — (가) i 를 곱하면 90° 회전 (나) d/dθ e^{iθ} = ie^{iθ} 는 접선 방향

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/99_QM_0A_초안.md"
FIGS = {}

# ---------------------------------------------------------------- 이 편에서만 쓰는 도우미
def _axes(f, pn, xr, yr, names=("실수축", "허수축")):
    """복소평면 축 두 개와 이름. xr, yr 는 (시작, 끝)."""
    line(f, pn, [(xr[0], 0), (xr[1], 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, yr[0]), (0, yr[1])], INK, width=1.1, opacity=0.6, arrow=True)
    if names:
        dx = 0.02 * (pn.xmax - pn.xmin)
        dy = 0.06 * (pn.ymax - pn.ymin)
        lab(f, pn, xr[1] - dx, -dy, names[0], size=11, anchor="end", opacity=0.7)
        lab(f, pn, 0.04 * (pn.xmax - pn.xmin), yr[1] - dy, names[1], size=11, anchor="start", opacity=0.7)


def _arc(f, pn, r, a0, a1, color=INK, width=1.2, opacity=1.0, arrow=False):
    pts = samp(lambda t: (r * math.cos(t), r * math.sin(t)), a0, a1, 24)
    line(f, pn, pts, color, width=width, opacity=opacity, arrow=arrow)


def _rmark(f, pn, P, u, v, s, color=INK, opacity=0.8):
    """P 에서 두 단위 방향 u, v 사이의 직각 표시 (월드 좌표)."""
    q1 = (P[0] + s * u[0], P[1] + s * u[1])
    q2 = (q1[0] + s * v[0], q1[1] + s * v[1])
    q3 = (P[0] + s * v[0], P[1] + s * v[1])
    line(f, pn, [q1, q2, q3], color, width=1.1, opacity=opacity)


# ---------------------------------------------------------------- qm-complex-plane: 복소평면, 켤레, 크기
def fig_complex_plane():
    f = Fig("qm-complex-plane", 700, 300)
    pn = Panel(30, 12, 330, 276, xmin=-0.55, xmax=2.75, ymin=-1.7, ymax=1.7)
    _axes(f, pn, (-0.5, 2.65), (-1.62, 1.62))
    a, b = 1.8, 1.05
    # 실수부·허수부 점선
    line(f, pn, [(a, 0), (a, b)], AQUA, width=1.3, dash="4 3")
    line(f, pn, [(0, b), (a, b)], AQUA, width=1.3, dash="4 3", opacity=0.8)
    line(f, pn, [(a, 0), (a, -b)], ORANGE, width=1.1, dash="2 3", opacity=0.7)
    # 크기 = 원점까지 거리
    arr(f, pn, (0, 0), (a, b), BLUE, width=2.4)
    arr(f, pn, (0, 0), (a, -b), ORANGE, width=2.0, dash="5 4")
    f.dot(pn, a, b, BLUE, r=4)
    f.dot(pn, a, -b, ORANGE, r=4)
    lab(f, pn, a + 0.08, b + 0.1, ["z = ", ("a", "i"), " + ", ("ib", "i")], size=14, color=BLUE, anchor="start",
        weight="700")
    lab(f, pn, a + 0.08, -b - 0.2, ["z", ("*", "^"), " = ", ("a", "i"), " − ", ("ib", "i")], size=14, color=ORANGE,
        anchor="start", weight="600")
    lab(f, pn, a - 0.07, -0.2, [("a", "i")], size=13, color=AQUA, anchor="end", weight="700")
    lab(f, pn, -0.08, b - 0.05, [("b", "i")], size=13, color=AQUA, anchor="end", weight="700")
    lab(f, pn, a / 2 - 0.12, b / 2 + 0.13, ["|z|"], size=13.5, color=BLUE, anchor="end", weight="700")
    # 설명
    T(f, 535, 60, rich(["실수부 ", ("a", "i"), ", 허수부 ", ("b", "i"), " — 평면 위의 점 (", ("a", "i"), ", ",
                        ("b", "i"), ")"], 13), size=13, opacity=0.9)
    T(f, 535, 105, rich(["켤레 z", ("*", "^"), " = 실수축에 대한 거울상"], 13), size=13, color=ORANGE)
    T(f, 535, 150, rich(["크기 |z| = √(", ("a", "i"), "² + ", ("b", "i"), "²) = 원점까지의 거리"], 13), size=13,
      color=BLUE)
    T(f, 535, 205, rich(["z", ("*", "^"), "z = ", ("a", "i"), "² + ", ("b", "i"), "² = |z|²"], 16), size=16,
      weight="700")
    T(f, 535, 235, rich(["언제나 0 이상인 실수"], 12.5), size=12.5, opacity=0.8)
    cap = ("<b>그림 1</b> — 복소평면. 복소수 <i>z</i> = <i>a</i> + <i>ib</i> 는 가로 좌표가 실수부 <i>a</i>, "
           "세로 좌표가 허수부 <i>b</i> 인 점으로 나타낸다. 이때 켤레 <i>z</i>* = <i>a</i> − <i>ib</i> 는 실수축에 대한 "
           "거울상이 된다. 크기 |<i>z</i>| 는 원점까지의 거리이고, 그 제곱은 <i>z</i>*<i>z</i> 와 같다.")
    FIGS["qm-complex-plane"] = f.render(cap)


# ---------------------------------------------------------------- qm-complex-polar: 크기와 phase, 곱하면 phase가 더해진다
def fig_complex_polar():
    f = Fig("qm-complex-polar", 700, 300)
    # (가) 극형식
    pa = Panel(15, 30, 330, 262, xmin=-0.45, xmax=2.2, ymin=-0.45, ymax=1.75)
    f.frame(pa)
    T(f, 180, 22, rich(["(가) 크기와 phase"], 13.5), size=13.5, weight="700", opacity=0.9)
    _axes(f, pa, (-0.35, 2.1), (-0.35, 1.65))
    r, ph = 1.75, 0.68
    c, s = r * math.cos(ph), r * math.sin(ph)
    line(f, pa, [(c, 0), (c, s)], AQUA, width=1.3, dash="4 3")
    line(f, pa, [(0, 0), (c, 0)], AQUA, width=2.4, opacity=0.8)
    arr(f, pa, (0, 0), (c, s), BLUE, width=2.4)
    f.dot(pa, c, s, BLUE, r=4)
    _arc(f, pa, 0.42, 0, ph, INK, width=1.2)
    lab(f, pa, 0.52, 0.15, [("φ", "i")], size=14)
    lab(f, pa, c / 2 - 0.1, s / 2 + 0.12, ["|z|"], size=13.5, color=BLUE, anchor="end", weight="700")
    lab(f, pa, c / 2, -0.17, ["|z| cos ", ("φ", "i")], size=12, color=AQUA, weight="600")
    lab(f, pa, c + 0.05, s / 2, ["|z| sin ", ("φ", "i")], size=12, color=AQUA, anchor="start", weight="600")
    lab(f, pa, c - 0.1, s + 0.12, ["z = |z| e", ("iφ", "^i")], size=14.5, color=BLUE, anchor="middle", weight="700")
    # (나) 곱셈
    pb = Panel(355, 30, 330, 262, xmin=-0.45, xmax=2.2, ymin=-0.45, ymax=1.75)
    f.frame(pb)
    T(f, 520, 22, rich(["(나) 곱하면 크기는 곱해지고 phase는 더해진다"], 13.5), size=13.5, weight="700", opacity=0.9)
    _axes(f, pb, (-0.35, 2.1), (-0.35, 1.65), names=None)
    r1, p1 = 1.2, 0.3
    r2, p2 = 1.15, 0.62
    z1 = (r1 * math.cos(p1), r1 * math.sin(p1))
    z2 = (r2 * math.cos(p2), r2 * math.sin(p2))
    zz = (r1 * r2 * math.cos(p1 + p2), r1 * r2 * math.sin(p1 + p2))
    arr(f, pb, (0, 0), z1, BLUE, width=2.2)
    arr(f, pb, (0, 0), z2, ORANGE, width=2.2)
    arr(f, pb, (0, 0), zz, AQUA, width=2.6)
    _arc(f, pb, 0.38, 0, p1, BLUE, width=1.3)
    _arc(f, pb, 0.62, 0, p2, ORANGE, width=1.3)
    _arc(f, pb, 0.95, 0, p1 + p2, AQUA, width=1.3)
    lab(f, pb, z1[0] + 0.06, z1[1] - 0.12, ["z", ("1", "_")], size=14, color=BLUE, anchor="start", weight="700")
    lab(f, pb, z2[0] + 0.06, z2[1] + 0.02, ["z", ("2", "_")], size=14, color=ORANGE, anchor="start", weight="700")
    lab(f, pb, zz[0] + 0.06, zz[1] + 0.0, ["z", ("1", "_"), "z", ("2", "_")], size=14, color=AQUA, anchor="start",
        weight="700")
    lab(f, pb, 1.2, 1.53, ["크기 |z", ("1", "_"), "||z", ("2", "_"), "|"], size=12.5, color=AQUA, anchor="start")
    lab(f, pb, 1.2, 1.35, ["phase ", ("φ", "i"), ("1", "_"), " + ", ("φ", "i"), ("2", "_")], size=12.5, color=AQUA,
        anchor="start")
    cap = ("<b>그림 3</b> — (가) 복소수는 크기 |<i>z</i>| 와 각 <i>φ</i> 로도 정할 수 있다. 이 각을 phase라 하고, "
           "<i>z</i> = |<i>z</i>| e<sup><i>iφ</i></sup> 로 쓴다. (나) 두 복소수를 곱하면 크기는 곱해지고 phase는 더해진다. "
           "따라서 크기가 1 인 e<sup><i>iα</i></sup> 를 곱하는 것은 화살표를 <i>α</i> 만큼 돌리는 것과 같다.")
    FIGS["qm-complex-polar"] = f.render(cap)


# ---------------------------------------------------------------- qm-relative-phase: global phase와 relative phase
def fig_relative_phase():
    f = Fig("qm-relative-phase", 700, 310)
    z1 = (1.1, 0.2)
    z2 = (0.45, 0.75)

    def rot(v, a):
        return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))

    def add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def chain(pn, a1, a2, op, dash=None, labels=None):
        # labels = (o1, o2, o3): 각 (x, y, anchor). o1 은 Ψ1 화살표 가운데, o2 는 Ψ2 화살표 가운데,
        # o3 은 합 화살표 끝을 기준으로 한 라벨 위치다.
        w1, w2 = rot(z1, a1), rot(z2, a2)
        s = add(w1, w2)
        arr(f, pn, (0, 0), w1, BLUE, width=2.2, opacity=op, dash=dash)
        arr(f, pn, w1, s, ORANGE, width=2.2, opacity=op, dash=dash)
        arr(f, pn, (0, 0), s, AQUA, width=2.6, opacity=op, dash=dash)
        if labels:
            o1, o2, o3 = labels
            lab(f, pn, w1[0] / 2 + o1[0], w1[1] / 2 + o1[1], ["Ψ", ("1", "_")], size=13.5, color=BLUE,
                anchor=o1[2], weight="700")
            lab(f, pn, (w1[0] + s[0]) / 2 + o2[0], (w1[1] + s[1]) / 2 + o2[1], ["Ψ", ("2", "_")], size=13.5,
                color=ORANGE, anchor=o2[2], weight="700")
            lab(f, pn, s[0] + o3[0], s[1] + o3[1], ["Ψ", ("1", "_"), "+Ψ", ("2", "_")], size=13.5, color=AQUA,
                anchor=o3[2], weight="700")
        return s

    # (가) global phase
    pa = Panel(15, 30, 330, 240, xmin=-1.1, xmax=2.2, ymin=-0.45, ymax=2.0)
    f.frame(pa)
    T(f, 180, 22, rich(["(가) 둘 다 α 만큼 돌린다 — global phase"], 13.5), size=13.5, weight="700", opacity=0.9)
    _axes(f, pa, (-1.0, 2.1), (-0.35, 1.92), names=None)
    al = 0.9  # 두 패널 모두 같은 각 α 로 돌린다
    s0 = chain(pa, 0, 0, 0.3, dash="4 3")
    s1 = chain(pa, al, al, 1.0, labels=((0.15, -0.1, "start"), (0.12, -0.02, "start"), (-0.33, -0.9, "end")))
    T(f, 180, 292, rich(["|Ψ", ("1", "_"), " + Ψ", ("2", "_"), "| 는 그대로이다 (전체가 함께 돈다)"], 13), size=13,
      color=AQUA)
    # (나) relative phase
    pb = Panel(355, 30, 330, 240, xmin=-1.1, xmax=2.2, ymin=-0.45, ymax=2.0)
    f.frame(pb)
    T(f, 520, 22, rich(["(나) Ψ", ("2", "_"), " 만 α 만큼 돌린다 — relative phase"], 13.5), size=13.5, weight="700",
      opacity=0.9)
    _axes(f, pb, (-1.0, 2.1), (-0.35, 1.92), names=None)
    chain(pb, 0, 0, 0.3, dash="4 3")
    chain(pb, 0, al, 1.0, labels=((0.25, 0.15, "middle"), (0.02, 0.26, "start"), (-0.05, 0.12, "end")))
    T(f, 520, 292, rich(["|Ψ", ("1", "_"), " + Ψ", ("2", "_"), "| 가 달라진다 (간섭)"], 13), size=13, color=AQUA)
    cap = ("<b>그림 4</b> — global phase와 relative phase. 점선은 돌리기 전, 실선은 돌린 뒤의 화살표이다. (가) 두 항에 같은 "
           "e<sup><i>iα</i></sup> 를 곱하면 화살표 세 개가 함께 돌기 때문에 합의 길이 |Ψ<sub>1</sub> + Ψ<sub>2</sub>| 가 바뀌지 않는다. "
           "(나) 한 항에만 곱하면 두 화살표 사이의 각이 바뀌어 합의 길이가 달라진다. "
           "즉, wave function의 phase 가운데 간섭항에 나타나는 것은 relative phase뿐이다.")
    FIGS["qm-relative-phase"] = f.render(cap)


# ---------------------------------------------------------------- qm-times-i: i 를 곱하면 90° 회전, e^{iθ} 의 미분은 접선
def fig_times_i():
    f = Fig("qm-times-i", 700, 300)
    # (가) i 곱하기
    pa = Panel(15, 30, 330, 262, xmin=-1.75, xmax=1.75, ymin=-1.35, ymax=1.45)
    f.frame(pa)
    T(f, 180, 22, rich(["(가) ", ("i", "i"), " 를 곱하면 90° 돌아간다"], 13.5), size=13.5, weight="700", opacity=0.9)
    _axes(f, pa, (-1.65, 1.65), (-1.28, 1.38), names=None)
    ph = 0.45
    r = 1.15
    zs = [(r * math.cos(ph + k * math.pi / 2), r * math.sin(ph + k * math.pi / 2)) for k in range(4)]
    cols = [BLUE, ORANGE, INK, INK]
    names = [["z"], [("i", "i"), "z"], ["−z"], ["−", ("i", "i"), "z"]]
    offs = [(0.08, -0.05, "start"), (-0.08, 0.06, "end"), (-0.1, 0.0, "end"), (0.1, -0.12, "start")]
    for k in range(4):
        arr(f, pa, (0, 0), zs[k], cols[k], width=2.2 if k < 2 else 1.6, opacity=1.0 if k < 2 else 0.6)
        lab(f, pa, zs[k][0] + offs[k][0], zs[k][1] + offs[k][1], names[k], size=14, color=cols[k], anchor=offs[k][2],
            weight="700", opacity=1.0 if k < 2 else 0.7)
    _arc(f, pa, 0.42, ph, ph + math.pi / 2, INK, width=1.2, arrow=True)
    lab(f, pa, 0.2, 0.62, ["90°"], size=12, opacity=0.85)
    lab(f, pa, -1.6, -1.18, [("i", "i"), " = e", ("iπ/2", "^i")], size=13, anchor="start", opacity=0.85)
    # (나) 단위원 위의 속도
    # 접선 화살표를 반지름과 같은 길이(속력 1)로 그리려고 (가)보다 범위를 조금 넓혔다.
    pb = Panel(355, 30, 330, 262, xmin=-1.85, xmax=1.85, ymin=-1.3, ymax=1.65)
    f.frame(pb)
    T(f, 520, 22, rich(["(나) ", ("θ", "i"), " 로 미분하면 접선 방향"], 13.5), size=13.5, weight="700", opacity=0.9)
    _axes(f, pb, (-1.75, 1.75), (-1.22, 1.55), names=None)
    line(f, pb, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120), INK, width=1.2, opacity=0.35)
    th = 0.6
    P = (math.cos(th), math.sin(th))
    tdir = (-math.sin(th), math.cos(th))
    arr(f, pb, (0, 0), P, BLUE, width=2.2)
    f.dot(pb, P[0], P[1], BLUE, r=4)
    Q = (P[0] + tdir[0], P[1] + tdir[1])  # |i e^{iθ}| = 1
    arr(f, pb, P, Q, ORANGE, width=2.4)
    _rmark(f, pb, P, (-P[0], -P[1]), tdir, 0.12)
    _arc(f, pb, 0.3, 0, th, INK, width=1.2)
    lab(f, pb, 0.4, 0.12, [("θ", "i")], size=13)
    lab(f, pb, P[0] + 0.1, P[1] - 0.12, ["e", ("iθ", "^i")], size=14, color=BLUE, anchor="start", weight="700")
    lab(f, pb, Q[0] + 0.17, Q[1] + 0.0, [("i", "i"), "e", ("iθ", "^i"), " = ", ("d", ""), "e", ("iθ", "^i"), "/",
                                          ("d", ""), ("θ", "i")], size=13.5, color=ORANGE, anchor="start",
        weight="700")
    lab(f, pb, -1.75, -1.03, ["속도가 반지름에 수직"], size=12, anchor="start", opacity=0.85)
    lab(f, pb, -1.75, -1.21, ["→ 크기 1 을 유지하며 돈다"], size=12, anchor="start", opacity=0.85)
    cap = ("<b>그림 5</b> — (가) <i>i</i> = e<sup><i>iπ</i>/2</sup> 이므로 <i>i</i> 를 곱하면 크기는 그대로이고 "
           "phase만 90° 늘어난다. 네 번 곱하면 처음 자리로 돌아온다. (나) 따라서 e<sup><i>iθ</i></sup> 를 <i>θ</i> 로 미분한 "
           "<i>i</i>e<sup><i>iθ</i></sup> 는 반지름에 수직, 즉 원의 접선 방향을 향한다. 점은 단위원을 벗어나지 않고 "
           "속력 1 로 돈다.")
    FIGS["qm-times-i"] = f.render(cap)


# ---------------------------------------------------------------- qm-euler: Euler 공식 — 단위원 (옛 id qm03-euler)
def fig_euler():
    f = Fig("qm-euler", 700, 300)
    pn = Panel(40, 15, 300, 270, xmin=-1.45, xmax=1.45, ymin=-1.3, ymax=1.3)
    line(f, pn, [(-1.4, 0), (1.4, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, -1.25), (0, 1.27)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pn, 1.38, -0.15, "실수축", size=11.5, anchor="end", opacity=0.7)
    lab(f, pn, 0.06, 1.17, "허수축", size=11.5, anchor="start", opacity=0.7)
    line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 160), INK, width=1.2, opacity=0.35)
    th = 0.85
    c, s = math.cos(th), math.sin(th)
    line(f, pn, [(c, 0), (c, s)], AQUA, width=1.4, dash="4 3")
    line(f, pn, [(0, 0), (c, 0)], AQUA, width=2.6, opacity=0.8)
    arr(f, pn, (0, 0), (c, s), BLUE, width=2.4)
    arr(f, pn, (0, 0), (c, -s), ORANGE, width=2.0, dash="5 4")
    f.dot(pn, c, s, BLUE, r=4)
    f.dot(pn, c, -s, ORANGE, r=4)
    lab(f, pn, c + 0.06, s + 0.08, ["e", ("iθ", "^i")], size=15, color=BLUE, anchor="start", weight="700")
    lab(f, pn, c + 0.06, -s - 0.12, ["e", ("−iθ", "^i"), " = (e", ("iθ", "^i"), ")*"], size=14, color=ORANGE,
        anchor="start", weight="600")
    lab(f, pn, c / 2, -0.13, ["cos ", ("θ", "i")], size=12.5, color=AQUA, weight="600")
    lab(f, pn, c - 0.05, s / 2 - 0.08, ["sin ", ("θ", "i")], size=12.5, color=AQUA, anchor="end", weight="600")
    line(f, pn, samp(lambda t: (0.28 * math.cos(t), 0.28 * math.sin(t)), 0, th, 20), INK, width=1.2)
    lab(f, pn, 0.36, 0.12, [("θ", "i")], size=13)
    lab(f, pn, -1.05, 1.05, "반지름 1", size=12, opacity=0.75)
    T(f, 520, 80, rich(["e", ("iθ", "^i"), " = cos ", ("θ", "i"), " + ", ("i", "i"), " sin ", ("θ", "i")], 17), size=17,
      weight="700")
    T(f, 520, 130, rich(["θ 가 늘면 단위원을 반시계 방향으로 돈다"], 12.5), size=12.5, opacity=0.85)
    T(f, 520, 175, rich(["켤레 = 실수축에 대한 거울상"], 12.5), size=12.5, color=ORANGE, opacity=0.95)
    T(f, 520, 220, rich(["|e", ("iθ", "^i"), "|² = cos²", ("θ", "i"), " + sin²", ("θ", "i"), " = 1"], 14), size=14,
      weight="600")
    cap = ("<b>그림 2</b> — Euler 공식. e<sup><i>iθ</i></sup> 는 복소평면에서 반지름 1 인 원 위, 각도 <i>θ</i> 인 점이다. "
           "이 점의 실수부는 cos <i>θ</i>, 허수부는 sin <i>θ</i> 이다. 켤레 e<sup>−<i>iθ</i></sup> 는 실수축에 대한 거울상이고, "
           "크기는 언제나 1 이다.")
    FIGS["qm-euler"] = f.render(cap)


fig_complex_plane()
fig_euler()
fig_complex_polar()
fig_relative_phase()
fig_times_i()

if __name__ == "__main__":
    main(FIGS, "figs-qm0a-preview.html", MANUSCRIPT, "양자역학 1 0A 그림")
