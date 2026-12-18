# -*- coding: utf-8 -*-
"""양자역학 1 · 06 확률의 흐름과 확률에 대한 연속 방정식 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/06_QM_06_초안.md
    python figs_qm06.py ../../../documents/01_학부_노트/01_양자역학1/06_QM_06_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm06.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm06.py                                → figs-qm06-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-prob-flow           그림 1  ← 옛 qm03-flow
  신규 (2026-12-09 작성 단계, 조정안 14 §5)
    qm-fluid-flow          그림 2  유체의 흐름 — 관 속 구간 [a,b], ρv(a)·A 들어옴, ρv(b)·A 나감
    qm-charge-flow         그림 3  전하의 흐름 — 부피 V 의 전하와 닫힌 곡면을 뚫는 current density (ED 이관 대상)
    qm-prob-fluid          그림 4  probability fluid — 움직이는 wave packet의 |Ψ|², J(x), v = J/ρ; 옆 칸에 실수 stationary state J = 0

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/06_QM_06_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-prob-flow: probability current (옛 id qm03-flow)
def fig_prob_flow():
    f = Fig("qm-prob-flow", 700, 270)
    pn = Panel(30, 30, 640, 200, xmin=-3.8, xmax=4.2, ymin=-0.1, ymax=0.62)
    a, b = -0.6, 1.6
    rho = lambda x: 0.5 * math.exp(-(x - 0.3) ** 2 / 1.6) + 0.12 * math.exp(-(x + 2.2) ** 2 / 0.5)
    cv = samp(lambda x: (x, rho(x)), -3.6, 4.0, 240)
    area(f, pn, cv + [(4.0, 0), (-3.6, 0)], BLUE, op=0.10)
    sh = samp(lambda x: (x, rho(x)), a, b, 80)
    area(f, pn, sh + [(b, 0), (a, 0)], BLUE, op=0.32)
    line(f, pn, cv, BLUE, width=2.2)
    axis(f, pn, -3.7, 4.1)
    for xx, nm in ((a, "a"), (b, "b")):
        line(f, pn, [(xx, 0), (xx, 0.58)], INK, width=1.2, dash="4 3", opacity=0.7)
        lab(f, pn, xx, -0.075, [(nm, "i")], size=14, weight="600")
    arr(f, pn, (a - 1.25, 0.47), (a - 0.05, 0.47), ORANGE, width=2.6)
    lab(f, pn, a - 0.65, 0.515, [("J", "i"), "(", ("a", "i"), ", ", ("t", "i"), ") — 들어옴"], size=13, color=ORANGE,
        weight="600")
    arr(f, pn, (b + 0.05, 0.47), (b + 1.25, 0.47), ORANGE, width=2.6)
    lab(f, pn, b + 0.7, 0.515, [("J", "i"), "(", ("b", "i"), ", ", ("t", "i"), ") — 나감"], size=13, color=ORANGE,
        weight="600")
    lab(f, pn, (a + b) / 2, 0.2, [("P", "i"), ("ab", "i_"), "(", ("t", "i"), ")"], size=15, weight="700")
    lab(f, pn, (a + b) / 2 + 0.05, 0.12, "= 색칠한 넓이", size=12, opacity=0.85)
    lab(f, pn, -3.6, 0.60, ["오른쪽(+", ("x", "i"), ")으로 흐르면 ", ("J", "i"), " > 0"], size=12, anchor="start",
        opacity=0.8)
    cap = ("<b>그림 1</b> — 확률의 흐름. 구간 [<i>a</i>, <i>b</i>] 안의 확률 <i>P</i><sub><i>ab</i></sub> 는 "
           "양 끝으로 확률이 드나들기 때문에 변한다. 왼쪽 끝으로 들어오는 양 <i>J</i>(<i>a</i>, <i>t</i>) 에서 오른쪽 "
           "끝으로 나가는 양 <i>J</i>(<i>b</i>, <i>t</i>) 를 빼면 <i>P</i><sub><i>ab</i></sub> 가 늘어나는 빠르기가 된다. "
           "이 <i>J</i> 를 probability current라고 한다.")
    FIGS["qm-prob-flow"] = f.render(cap)


# ---------------------------------------------------------------- 이 편에서만 쓰는 도우미
def _ellipse(cx, cy, rx, ry, t0=0.0, t1=2 * math.pi, n=60):
    return samp(lambda t: (cx + rx * math.cos(t), cy + ry * math.sin(t)), t0, t1, n)


# ---------------------------------------------------------------- qm-fluid-flow: 유체의 흐름 (2026-12-09 신규)
def fig_fluid_flow():
    f = Fig("qm-fluid-flow", 700, 290)
    pn = Panel(20, 20, 660, 250, xmin=-0.3, xmax=10.3, ymin=-2.05, ymax=1.95)
    x0, x1, h = 0.6, 9.4, 0.62          # 관의 양 끝과 반지름(화면에서)
    a, b = 3.3, 6.7
    rx = 0.17                           # 단면 타원의 가로 반지름 (비스듬히 본 원)
    dens = lambda x: 0.55 + 0.45 * math.exp(-(x - 4.6) ** 2 / 2.2)   # 질량 밀도 (모양만)
    # 관 속 유체: 밀도가 클수록 진하게 (가는 띠를 겹쳐 칠한다)
    n = 88
    for k in range(n):
        xa = x0 + (x1 - x0) * k / n
        xb = x0 + (x1 - x0) * (k + 1) / n
        xm = 0.5 * (xa + xb)
        op = 0.10 + 0.22 * dens(xm) if a <= xm <= b else 0.04 + 0.10 * dens(xm)
        area(f, pn, [(xa, -h), (xb, -h), (xb, h), (xa, h)], BLUE, op=op)
    # 관 벽
    line(f, pn, [(x0, h), (x1, h)], INK, width=1.6, opacity=0.85)
    line(f, pn, [(x0, -h), (x1, -h)], INK, width=1.6, opacity=0.85)
    for xe in (x0, x1):
        line(f, pn, _ellipse(xe, 0, rx, h, -math.pi / 2, math.pi / 2), INK, width=1.2, opacity=0.6)
        line(f, pn, _ellipse(xe, 0, rx, h, math.pi / 2, 3 * math.pi / 2), INK, width=1.2, opacity=0.35,
             dash="3 3")
    # 유선: 흐름 방향을 보여 주는 작은 화살표
    for yy in (-0.36, 0.36):
        for xs in (1.0, 2.0, 7.6, 8.6):
            arr(f, pn, (xs, yy), (xs + 0.55, yy), INK, width=1.2, opacity=0.45)
    # 두 단면 a, b
    for xx in (a, b):
        line(f, pn, _ellipse(xx, 0, rx, h), AQUA, width=1.8, fill=AQUA, fill_op=0.18, close=True)
    lab(f, pn, a, -h - 0.3, [("a", "i")], size=14, weight="600")
    lab(f, pn, b, -h - 0.3, [("b", "i")], size=14, weight="600")
    # 들어오고 나가는 질량
    arr(f, pn, (a - 1.05, 0.0), (a - 0.02, 0.0), ORANGE, width=3.0)
    arr(f, pn, (b + 0.02, 0.0), (b + 1.05, 0.0), ORANGE, width=3.0)
    lab(f, pn, a - 0.2, h + 0.62, [("ρv", "i"), "(", ("a", "i"), ") · ", ("A", "i")], size=14, color=ORANGE,
        weight="700")
    lab(f, pn, a - 0.2, h + 0.27, "1초에 들어오는 질량", size=12, color=ORANGE, weight="600")
    lab(f, pn, b + 0.2, h + 0.62, [("ρv", "i"), "(", ("b", "i"), ") · ", ("A", "i")], size=14, color=ORANGE,
        weight="700")
    lab(f, pn, b + 0.2, h + 0.27, "1초에 나가는 질량", size=12, color=ORANGE, weight="600")
    # 구간 안의 질량
    lab(f, pn, 0.5 * (a + b), 0.08, [("M", "i"), ("ab", "i_"), "(", ("t", "i"), ")"], size=15, weight="700")
    lab(f, pn, 0.5 * (a + b), -0.32, "= 구간 안의 질량", size=12, opacity=0.85)
    # 단면적 표시
    lab(f, pn, x1 + 0.02, h + 0.27, ["단면적 ", ("A", "i")], size=12, anchor="end", opacity=0.8)
    # 아래 설명줄
    lab(f, pn, 5.0, -1.55, [("ρ", "i"), " : 질량 밀도 (kg/m³)　　", ("v", "i"), " : 흐르는 속도 (m/s)　　",
                            ("ρv", "i"), " : mass flux (kg·m⁻²·s⁻¹)"], size=12.5, opacity=0.85)
    lab(f, pn, 5.0, -1.92, "진할수록 밀도가 크다", size=11.5, opacity=0.6)
    cap = ("<b>그림 2</b> — 관 속 기체의 흐름. 단면적 <i>A</i> 가 일정한 관 속에서 구간 [<i>a</i>, <i>b</i>] 의 질량 "
           "<i>M</i><sub><i>ab</i></sub> 는 양 끝 단면으로 드나드는 질량으로만 바뀐다. 1초에 단면 하나를 지나는 질량은 "
           "<i>ρv</i>·<i>A</i> 이다. 따라서 질량이 생기거나 없어지지 않으면 "
           "d<i>M</i><sub><i>ab</i></sub>/d<i>t</i> = <i>A</i>[<i>ρv</i>(<i>a</i>) − <i>ρv</i>(<i>b</i>)] 이다. "
           "이는 그림 1 과 같은 꼴이다.")
    FIGS["qm-fluid-flow"] = f.render(cap)


# ---------------------------------------------------------------- qm-charge-flow: 전하의 흐름 (2026-12-09 신규, ED 이관 대상)
def fig_charge_flow():
    f = Fig("qm-charge-flow", 700, 330)
    pn = Panel(20, 15, 660, 300, xmin=-4.0, xmax=4.8, ymin=-2.0, ymax=2.0)
    cx, cy = -1.0, 0.0
    rr = lambda t: 1.45 + 0.16 * math.cos(3 * t) + 0.09 * math.sin(2 * t)
    P = lambda t: (cx + 1.22 * rr(t) * math.cos(t), cy + rr(t) * math.sin(t))

    def normal(t):
        e = 1e-4
        (xa, ya), (xb, yb) = P(t - e), P(t + e)
        dx, dy = xb - xa, yb - ya
        s = math.hypot(dx, dy)
        return dy / s, -dx / s          # 반시계 방향으로 돌 때 바깥 법선

    bd = samp(P, 0, 2 * math.pi, 160)
    line(f, pn, bd, AQUA, width=2.2, fill=AQUA, fill_op=0.08, close=True)
    # 부피 속 전하 (같은 씨앗으로 늘 같은 자리)
    rnd = random.Random(7)
    k = 0
    while k < 26:
        u, w = rnd.uniform(-2.8, 0.9), rnd.uniform(-1.55, 1.55)
        t = math.atan2(w - cy, (u - cx) / 1.22)
        r_in = math.hypot((u - cx) / 1.22, w - cy)
        in_label = (cx - 1.1 < u < cx + 0.65) and (-0.78 < w < 0.18)   # V·Q 글자 자리는 비운다
        if r_in < 0.82 * rr(t) and not in_label:
            f.dot(pn, u, w, BLUE, r=3.2)
            k += 1
    lab(f, pn, cx - 0.25, -0.12, [("V", "i")], size=20, weight="700", opacity=0.9)
    lab(f, pn, cx - 0.25, -0.5, ["전하 ", ("Q", "i"), " = ∫", ("ρ", "i"), " ", ("dτ", "i")], size=12.5,
        opacity=0.85)
    ts = math.radians(128)
    sx_, sy_ = P(ts)
    lab(f, pn, sx_ - 0.12, sy_ + 0.12, [("S", "i")], size=16, color=AQUA, weight="700", anchor="end")
    # 곡면을 뚫는 current density: 대부분 바깥으로, 하나는 안으로
    for deg, out, ln in ((8, True, 1.0), (52, True, 0.8), (-38, True, 0.9), (-95, True, 0.7), (205, False, 0.8)):
        t = math.radians(deg)
        px, py = P(t)
        nx, ny = normal(t)
        tilt = 0.25
        dx, dy = nx - tilt * ny, ny + tilt * nx
        s = math.hypot(dx, dy)
        dx, dy = dx / s, dy / s
        if out:
            arr(f, pn, (px - 0.35 * ln * dx, py - 0.35 * ln * dy), (px + 0.75 * ln * dx, py + 0.75 * ln * dy),
                ORANGE, width=2.6)
        else:
            arr(f, pn, (px + 0.8 * ln * dx, py + 0.8 * ln * dy), (px - 0.35 * ln * dx, py - 0.35 * ln * dy),
                ORANGE, width=2.6)
    px, py = P(math.radians(8))
    lab(f, pn, px + 0.85, py + 0.28, [("J", "b")], size=15, color=ORANGE, weight="700")
    t = math.radians(205)
    px, py = P(t)
    lab(f, pn, px - 0.55, py - 0.4, "들어오는 곳도 있다", size=11.5, color=ORANGE, opacity=0.9)
    # 바깥 법선 da
    t = math.radians(95)
    px, py = P(t)
    nx, ny = normal(t)
    arr(f, pn, (px, py), (px + 0.42 * nx, py + 0.42 * ny), INK, width=2.0)   # 끝이 패널(ymax 2.0) 안에 남게
    lab(f, pn, px + 0.42 * nx + 0.12, py + 0.2, [("d", "i"), ("a", "b"), " — 바깥 법선"], size=12.5,
        anchor="start", weight="600")
    # 오른쪽 식
    lab(f, pn, 3.15, 0.95, "부피 V 안의 전하가 줄어드는 빠르기", size=12, opacity=0.8)
    lab(f, pn, 3.15, 0.55, "= 곡면 S 를 뚫고 나가는 전류", size=12, opacity=0.8)
    lab(f, pn, 3.15, -0.05, [("dQ", "i"), "/", ("dt", "i"), " = −∮ ", ("J", "b"), " · ", ("d", "i"),
                             ("a", "b")], size=17, weight="700")
    lab(f, pn, 3.15, -0.75, ["발산 정리 → ∂", ("ρ", "i"), "/∂", ("t", "i"), " + ∇ · ", ("J", "b"), " = 0"],
        size=13.5, color=AQUA, weight="600")
    lab(f, pn, 3.15, -1.3, [("ρ", "i"), " : C/m³　　", ("J", "b"), " : A/m² = C·m⁻²·s⁻¹"], size=12, opacity=0.8)
    cap = ("<b>그림 3</b> — 전하의 흐름. 부피 <i>V</i> 안의 전하 <i>Q</i> 는 그 부피를 둘러싼 닫힌 곡면 <i>S</i> 를 "
           "뚫고 드나드는 전류로만 바뀐다. 곡면의 작은 조각 <i>d</i><b>a</b> 는 바깥을 향하므로 "
           "<b>J</b> · <i>d</i><b>a</b> &gt; 0 이면 전하가 나가고, &lt; 0 이면 들어온다. "
           "발산 정리로 곡면 적분을 부피 적분으로 바꾸면 미분꼴의 continuity equation이 된다.")
    FIGS["qm-charge-flow"] = f.render(cap)


# ---------------------------------------------------------------- qm-prob-fluid: probability fluid (2026-12-09 신규)
# free particle의 가우스 wave packet (ħ = m = 1). 처음 폭 s0, 처음 속도 v0.
#   |Ψ|² = 정규분포(중심 v0 t, 폭 s(t)),  s(t) = s0 √(1 + (t/τ)²),  τ = 2 m s0² / ħ
#   v(x, t) = S′/m = v0 + (x − v0 t) · t / (t² + τ²)     ← phase의 기울기에서 바로 나온다
def fig_prob_fluid():
    f = Fig("qm-prob-fluid", 700, 400)
    s0, v0, tt = 0.8, 2.0, 1.5
    tau = 2 * s0 * s0
    st = s0 * math.sqrt(1 + (tt / tau) ** 2)
    rho0 = lambda x: gauss(x, 0.0, s0)
    rho = lambda x: gauss(x, v0 * tt, st)
    vel = lambda x: v0 + (x - v0 * tt) * tt / (tt * tt + tau * tau)
    X0, X1 = -2.2, 7.6
    # 왼쪽 위: 확률밀도
    pa = Panel(20, 40, 450, 120, xmin=X0 - 0.2, xmax=X1 + 0.3, ymin=-0.06, ymax=0.56)
    T(f, 245, 24, "움직이며 퍼지는 wave packet", size=13, weight="700", opacity=0.9)
    c0 = samp(lambda x: (x, rho0(x)), X0, X1, 200)
    line(f, pa, c0, INK, width=1.3, dash="4 3", opacity=0.45)
    c1 = samp(lambda x: (x, rho(x)), X0, X1, 200)
    area(f, pa, c1 + [(X1, 0), (X0, 0)], BLUE, op=0.16)
    line(f, pa, c1, BLUE, width=2.2)
    axis(f, pa, X0, X1 + 0.2)
    lab(f, pa, 0.0, 0.53, "처음", size=11.5, opacity=0.6)
    lab(f, pa, v0 * tt + 1.25, 0.31, [("ρ", "i"), " = |Ψ|²"], size=13, color=BLUE, weight="600", anchor="start")
    # 왼쪽 가운데: probability current
    jmax = max(rho(x) * vel(x) for x in samp(lambda x: x, X0, X1, 200))
    pb = Panel(20, 178, 450, 105, xmin=X0 - 0.2, xmax=X1 + 0.3, ymin=-0.12 * jmax, ymax=1.15 * jmax)
    c2 = samp(lambda x: (x, rho(x) * vel(x)), X0, X1, 200)
    area(f, pb, c2 + [(X1, 0), (X0, 0)], ORANGE, op=0.14)
    line(f, pb, c2, ORANGE, width=2.2)
    axis(f, pb, X0, X1 + 0.2)
    lab(f, pb, v0 * tt + 1.55, 0.62 * jmax, [("J", "i"), " = ", ("ρv", "i")], size=13, color=ORANGE, weight="600",
        anchor="start")
    # 왼쪽 아래: velocity field v = J/ρ
    pc = Panel(20, 300, 450, 72, xmin=X0 - 0.2, xmax=X1 + 0.3, ymin=-1.0, ymax=1.0)
    rmax = rho(v0 * tt)
    for xk in [0.3 + 0.9 * j for j in range(8)]:      # 간격 0.9, 길이 0.22·v → 서로 겹치지 않는다
        op = max(0.3, min(1.0, math.sqrt(rho(xk) / rmax)))
        f.dot(pc, xk, 0.0, AQUA, r=2.2)
        arr(f, pc, (xk, 0.0), (xk + 0.22 * vel(xk), 0.0), AQUA, width=1.8, opacity=op)
    lab(f, pc, X0 - 0.1, -0.75, [("v", "i"), " = ", ("J", "i"), "/", ("ρ", "i"), " = ", ("S", "i"), "′/",
                                 ("m", "i")], size=13, color=AQUA, weight="600", anchor="start")
    lab(f, pc, X1 + 0.25, -0.75, "앞쪽이 빠르고 뒤쪽이 느리다 → 퍼진다", size=11.5, anchor="end", opacity=0.8)
    # 오른쪽: 실수 stationary state (infinite square well의 ground state 모양)
    f.raw('<rect x="495" y="30" width="190" height="350" rx="6" fill="none" stroke="currentColor" '
          'stroke-width="1" opacity="0.18"/>')
    T(f, 590, 24, "실수 stationary state", size=13, weight="700", opacity=0.9)
    pr = Panel(510, 55, 160, 110, xmin=-0.15, xmax=1.2, ymin=-0.15, ymax=2.3)
    cr = samp(lambda x: (x, 2 * math.sin(math.pi * x) ** 2), 0, 1, 80)
    area(f, pr, cr + [(1, 0), (0, 0)], BLUE, op=0.16)
    line(f, pr, cr, BLUE, width=2.2)
    line(f, pr, [(-0.1, 0), (1.12, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pr, 0.5, 2.12, [("ρ", "i"), " = |Ψ|²"], size=12.5, color=BLUE, weight="600")
    pr2 = Panel(510, 190, 160, 60, xmin=-0.15, xmax=1.2, ymin=-1.0, ymax=1.0)
    line(f, pr2, [(0, 0), (1, 0)], ORANGE, width=2.6)
    line(f, pr2, [(-0.1, 0), (1.12, 0)], INK, width=1.0, opacity=0.4)
    lab(f, pr2, 0.5, 0.42, [("J", "i"), " = 0,　", ("v", "i"), " = 0"], size=13, color=ORANGE, weight="600")
    T(f, 590, 290, "유체는 멈춰 있다", size=12.5, weight="600", opacity=0.9)
    T(f, 590, 315, rich(["그래도 ⟨", ("T", "i"), "⟩ > 0"], 12.5), size=12.5, color=ORANGE, weight="600")
    T(f, 590, 340, "운동 에너지가 흐름에", size=11.5, opacity=0.75)
    T(f, 590, 358, "다 담기지 않는다", size=11.5, opacity=0.75)
    cap = ("<b>그림 4</b> — Probability fluid. 왼쪽: 처음(<i>t</i> = 0)에 가장 좁았던 free particle의 wave packet이 오른쪽으로 "
           "움직이는 모습. 점선은 <i>t</i> = 0 의 모양이다. 위는 확률밀도 <i>ρ</i> = |Ψ|², 가운데는 probability current <i>J</i>, "
           "아래는 velocity field <i>v</i> = <i>J</i>/<i>ρ</i> 이다. 아래의 점은 화살표가 시작하는 자리이고, 화살표가 흐릴수록 "
           "그 자리의 <i>ρ</i> 가 작다. 앞쪽은 빠르고 뒤쪽은 느리므로 wave packet은 움직이면서 퍼진다. "
           "오른쪽: 실수 함수에 시간에만 의존하는 phase 인자를 곱한 stationary state에서는 <i>J</i> = 0 이므로 유체가 멈춰 있다. "
           "하지만 운동 에너지의 expectation value는 0 이 아니다.")
    FIGS["qm-prob-fluid"] = f.render(cap)


fig_prob_flow()
fig_fluid_flow()
fig_charge_flow()
fig_prob_fluid()

if __name__ == "__main__":
    main(FIGS, "figs-qm06-preview.html", MANUSCRIPT, "양자역학 1 06 그림")
