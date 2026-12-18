# -*- coding: utf-8 -*-
"""양자역학 1 · 02 양자역학의 통계론적 해석 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/02_QM_02_초안.md
    python figs_qm02.py ../../../documents/01_학부_노트/01_양자역학1/02_QM_02_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm02.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm02.py                                → figs-qm02-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-born                ← 옛 qm01-born
    qm-collapse            ← 옛 qm01-collapse
    qm-buildup             ← 옛 qm01-buildup
  신규 (2026-12-09 작성)
    qm-three-interpretations   세 해석의 이중 슬릿 — Copenhagen collapse / Bohm pilot wave와 궤적 / many-worlds branch

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import cmath, os, sys
from statistics import NormalDist

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/02_QM_02_초안.md"
FIGS = {}


def _render(f, cap):
    """f.render(cap) 에서 빈 줄을 뺀다. 화살표(marker)가 없는 그림이면 svglib 이 <defs> 자리에 빈 줄을 남기는데,
    원고 md 안의 SVG 에 빈 줄이 있으면 kramdown 이 HTML 블록을 끊어 그림이 깨진다 (2026-12-09, 04편 worker 보고)."""
    return "\n".join(ln for ln in f.render(cap).split("\n") if ln.strip())

# ---------------------------------------------------------------- qm-born: 확률밀도와 넓이 (옛 id qm01-born)
def fig_born():
    f = Fig("qm-born", 700, 290)
    pn = Panel(30, 22, 640, 240, xmin=-3.9, xmax=4.3, ymin=-0.075, ymax=0.43)
    a, b = 0.75, 2.45
    cv = samp(lambda x: (x, rho_mix(x)), -3.7, 4.1, 300)
    area(f, pn, cv + [(4.1, 0), (-3.7, 0)], BLUE, op=0.10)
    sh = samp(lambda x: (x, rho_mix(x)), a, b, 80)
    area(f, pn, sh + [(b, 0), (a, 0)], ORANGE, op=0.35)
    for xx, nm in ((a, "a"), (b, "b")):
        line(f, pn, [(xx, 0), (xx, rho_mix(xx) + 0.02)], ORANGE, width=1.3, dash="4 3")
        lab(f, pn, xx, -0.045, [(nm, "i")], size=14, color=ORANGE, weight="600")
    xs, w = -1.75, 0.13
    strip = samp(lambda x: (x, rho_mix(x)), xs, xs + w, 6)
    area(f, pn, strip + [(xs + w, 0), (xs, 0)], AQUA, op=0.75)
    line(f, pn, cv, BLUE, width=2.2)
    axis(f, pn, -3.8, 4.2)
    lab(f, pn, xs + w / 2, -0.045, [("dx", "i")], size=12, color=AQUA, weight="600")
    arr(f, pn, (-3.0, 0.3), (xs + 0.02, rho_mix(xs) * 0.55), AQUA, width=1.6)
    lab(f, pn, -3.75, 0.36, ["띠 하나의 넓이 |Ψ|² ", ("dx", "i")], size=12.5, color=AQUA, anchor="start", weight="600")
    lab(f, pn, -3.75, 0.325, ["= 그 띠 안에서 발견될 확률"], size=12.5, color=AQUA, anchor="start")
    arr(f, pn, (2.9, 0.33), (1.55, 0.13), ORANGE, width=1.6)
    lab(f, pn, 2.55, 0.395, ["색칠한 넓이 = 입자를"], size=12.5, color=ORANGE, anchor="start", weight="600")
    lab(f, pn, 2.55, 0.36, [("a", "i"), " 와 ", ("b", "i"), " 사이에서 발견할 확률"], size=12.5, color=ORANGE,
        anchor="start", weight="600")
    lab(f, pn, -0.95, 0.355, ["|Ψ(", ("x", "i"), ", ", ("t", "i"), ")|²"], size=14, color=BLUE, weight="600")
    lab(f, pn, -0.72, 0.1, "전체 넓이 = 1", size=12, opacity=0.8)
    cap = ("<b>그림 1</b> — Statistical interpretation. 세로축 |Ψ|² 은 확률이 아니라 <b>확률밀도</b>이다. 폭 <i>dx</i> 인 가는 띠의 넓이 "
           "|Ψ|² <i>dx</i> 가 그 띠 안에서 입자를 발견할 확률이다. 이 띠를 이어 붙인 넓이 ∫<sub><i>a</i></sub><sup><i>b</i></sup> "
           "|Ψ|² <i>dx</i> 는 <i>a</i> 와 <i>b</i> 사이에서 발견할 확률이 된다. 곡선이 높은 곳일수록 입자가 자주 발견된다.")
    FIGS["qm-born"] = _render(f, cap)


# ---------------------------------------------------------------- qm-collapse: 측정과 붕괴 (옛 id qm01-collapse)
def fig_collapse():
    f = Fig("qm-collapse", 700, 255)
    C = 1.0
    pans = []
    for i, x0 in enumerate((10, 260, 510)):
        pn = Panel(x0, 42, 180, 175, xmin=-3.0, xmax=3.0, ymin=-0.2, ymax=1.3)
        pans.append(pn)
        axis(f, pn, -2.9, 2.9)
    ttl = ["① 측정 직전", "② 측정 직후", "③ 조금 뒤"]
    fns = [lambda x: 2.4 * rho_mix(x), lambda x: 1.18 * math.exp(-(x - C) ** 2 / (2 * 0.07 ** 2)),
           lambda x: 1.2 * math.exp(-(x - C) ** 2 / (2 * 0.8 ** 2))]  # ①과 넓이를 맞춤 (약 2.38)
    cols = [BLUE, ORANGE, BLUE]
    for pn, t, fn, col in zip(pans, ttl, fns, cols):
        T(f, pn.x0 + pn.w / 2, 26, t, size=14, weight="700", opacity=0.9)
        cv = samp(lambda x: (x, fn(x)), -2.85, 2.85, 400)
        area(f, pn, cv + [(2.85, 0), (-2.85, 0)], col, op=0.16)
        line(f, pn, cv, col, width=2.0)
        line(f, pn, [(C, 0), (C, -0.07)], INK, width=1.3, opacity=0.8)
        lab(f, pn, C, -0.17, [("C", "i")], size=13, weight="600", dy=4)
    lab(f, pans[0], -2.85, 1.12, ["입자는 어디서든"], size=11.5, anchor="start", opacity=0.8)
    lab(f, pans[0], -2.85, 0.98, ["발견될 수 있다"], size=11.5, anchor="start", opacity=0.8)
    lab(f, pans[1], 1.25, 0.95, ["C 에 몰림"], size=11.5, anchor="start", color=ORANGE, weight="600")
    lab(f, pans[2], -2.85, 1.12, ["다시 퍼진다"], size=11.5, anchor="start", opacity=0.8)
    arrow(f, "M196,128 L254,128", INK, width=1.8)
    T(f, 225, 116, "측정", size=12, weight="600")
    T(f, 225, 148, rich(["결과 ", ("C", "i")], 11.5), size=11.5, opacity=0.8)
    arrow(f, "M446,128 L504,128", INK, width=1.8)
    T(f, 475, 112, "Schrödinger", size=11, weight="600")
    T(f, 475, 148, "equation", size=11, weight="600")
    cap = ("<b>그림 2</b> — 측정과 collapse. ① 측정 직전의 |Ψ|² 은 넓게 퍼져 있다. 이때 위치를 재서 입자를 <i>C</i> 에서 "
           "발견했다고 하자. ② 곧바로 한 번 더 재면 반드시 <i>C</i> 가 나온다. 그러려면 측정 직후의 wave function은 "
           "<i>C</i> 에 뾰족하게 몰려 있어야 한다. 이것이 <b>collapse</b>이다. ③ 그 뒤로는 다시 Schrödinger equation을 따라 "
           "퍼져 나간다. (①과 ③은 넓이가 같게 그렸고, ②만 높이를 줄였다. 실제로는 넓이가 1 이 되도록 훨씬 높고 뾰족하다.)")
    FIGS["qm-collapse"] = _render(f, cap)


# ---------------------------------------------------------------- qm-buildup: 전자가 하나씩 쌓이는 간섭무늬 (옛 id qm01-buildup)
def fig_buildup():
    f = Fig("qm-buildup", 700, 262)
    I = lambda x: (math.cos(2.6 * x) ** 2) * ((math.sin(0.85 * x) / (0.85 * x)) ** 2 if abs(x) > 1e-9 else 1.0)
    rng = random.Random(1989)
    W, H, top, gap = 152, 168, 30, 18
    xs0 = [12 + k * (W + gap) for k in range(4)]

    def draw_screen(x0):
        f.raw('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="4" fill="currentColor" fill-opacity="0.06" '
              'stroke="currentColor" stroke-opacity="0.35" stroke-width="1"/>' % (x0, top, W, H))

    def sample():
        while True:
            x = rng.uniform(-3.0, 3.0)
            if rng.random() < I(x):
                return x

    names = [["(가) 전자 10 개"], ["(나) 100 개"], ["(다) 1000 개"], ["(라) 확률밀도 |Ψ|²"]]
    for k, (n, s) in enumerate(((10, 4.0), (100, 2.8), (1000, 1.7))):
        x0 = xs0[k]
        draw_screen(x0)
        d = []
        for _ in range(n):
            x = sample()
            px = x0 + (x + 3.0) / 6.0 * W
            py = top + 6 + rng.random() * (H - 12)
            d.append("M%.1f %.1fh%.1fv%.1fh-%.1fz" % (px - s / 2, py - s / 2, s, s, s))
        f.raw('<path d="%s" fill="currentColor" fill-opacity="0.9"/>' % "".join(d))
    x0 = xs0[3]
    draw_screen(x0)
    pn = Panel(x0, top + 8, W, H - 16, xmin=-3.0, xmax=3.0, ymin=-0.05, ymax=1.08)
    cv = samp(lambda x: (x, I(x)), -3.0, 3.0, 300)
    area(f, pn, cv + [(3.0, 0), (-3.0, 0)], BLUE, op=0.22)
    line(f, pn, cv, BLUE, width=1.8)
    for k in range(4):
        T(f, xs0[k] + W / 2, top + H + 24, rich(names[k], 12.5), size=12.5, weight="600",
          color=BLUE if k == 3 else INK, opacity=0.9)
    T(f, 350, 18, "화면을 정면에서 본 모습 — 가로 방향이 간섭무늬 방향", size=12, opacity=0.7)
    cap = ("<b>그림 4</b> — 전자를 한 번에 하나씩 보내 화면에 쌓은 점(모의 실험). 전자 하나는 화면의 한 점에만 "
           "흔적을 남기고, 그 자리는 미리 알 수 없다. 하지만 점이 쌓일수록 (라)의 확률밀도 |Ψ|² 을 따라 줄무늬가 "
           "드러난다. 점의 가로 위치는 (라)의 분포에서 무작위로 뽑았다.")
    FIGS["qm-buildup"] = _render(f, cap)


# ---------------------------------------------------------------- qm-three-interpretations: 세 해석으로 본 이중 슬릿 (신규)
# 두 슬릿 = 폭 S2 인 가우스 파속 두 개 (중심 ±D2). 자유 Schrödinger 방정식의 정확한 해 (ħ = m = 1).
# 가로축은 시간 t (= 슬릿에서 화면 쪽으로 간 거리에 비례), 세로축은 화면 방향 x.
# Bohm 궤적은 안내 방정식 dx/dt = Im(∂ψ/∂x / ψ) 를 RK4 로 적분한 것이다 (그림용 근사가 아니라 실제 계산).
D2, S2, T2 = 1.0, 0.12, 1.6


def _psi2(x, t):
    s = S2 + 1j * t / (2 * S2)
    p = dp = 0j
    for a in (-D2, D2):
        ph = s ** -0.5 * cmath.exp(-(x - a) ** 2 / (4 * S2 * s))
        p += ph
        dp += -(x - a) / (2 * S2 * s) * ph
    return p, dp


def _bohm_v(x, t):
    p, dp = _psi2(x, t)
    return (dp / p).imag


def _bohm_traj(x0, n=480):
    x, t, h = x0, 0.0, T2 / n
    out = [(t, x)]
    for _ in range(n):
        k1 = _bohm_v(x, t)
        k2 = _bohm_v(x + h / 2 * k1, t + h / 2)
        k3 = _bohm_v(x + h / 2 * k2, t + h / 2)
        k4 = _bohm_v(x + h * k3, t + h)
        x += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        out.append((t, x))
    return out


def fig_three_interpretations():
    f = Fig("qm-three-interpretations", 700, 330)
    XM = 14.0                                  # 화면 방향 x 범위 ±XM (바깥 궤적 끝 ±13.4 가 들어가게)
    prof = lambda x: abs(_psi2(x, T2)[0]) ** 2  # 화면에서의 |Ψ|²
    pmax = max(prof(k * 0.05) for k in range(0, 260))
    W, top, H = 205, 52, 200
    xs0 = (12, 247, 482)
    ttl = ["① Copenhagen (정통 해석)", "② de Broglie–Bohm", "③ Many-worlds"]
    for k in range(3):
        T(f, xs0[k] + W / 2, 24, ttl[k], size=13.5, weight="700", opacity=0.9)
        f.raw('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="6" fill="currentColor" fill-opacity="0.04" '
              'stroke="currentColor" stroke-opacity="0.25" stroke-width="1"/>' % (xs0[k], top - 14, W, H + 28))

    def slit_wall(pn):
        # 슬릿 벽: t = 0 에 세로 벽, ±D2 에 틈
        g = 0.4
        for y0, y1 in ((-XM, -D2 - g), (-D2 + g, D2 - g), (D2 + g, XM)):
            line(f, pn, [(0, y0), (0, y1)], INK, width=3.0, opacity=0.75)

    def screen(pn, op=0.55):
        line(f, pn, [(T2, -XM), (T2, XM)], INK, width=2.0, opacity=0.6)
        sc = 0.32 * T2 / pmax  # 화면 오른쪽으로 |Ψ|² 을 눕혀 그린다
        cv = samp(lambda y: (T2 + 0.02 + sc * prof(y), y), -XM, XM, 260)
        area(f, pn, cv + [(T2 + 0.02, XM), (T2 + 0.02, -XM)], BLUE, op=0.18 * op / 0.55)
        line(f, pn, cv, BLUE, width=1.4, opacity=op + 0.3)

    def panel(k):
        return Panel(xs0[k] + 14, top, W - 28, H, xmin=-0.12, xmax=T2 * 1.36, ymin=-XM, ymax=XM)

    # ① Copenhagen — 두 슬릿에서 퍼지는 물결(파동함수)과, 화면에서 한 점으로 붕괴
    pn = panel(0)
    slit_wall(pn)
    sx, sy = pn.sx(0), [pn.sy(-D2), pn.sy(D2)]
    ux = (pn.sx(T2) - pn.sx(0)) / 6.0
    for yy in sy:
        for r in range(1, 5):
            rr = r * ux
            f.raw('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 1 %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.2" '
                  'opacity="%.2f"/>' % (sx + rr * math.cos(0.7), yy - rr * math.sin(0.7), rr, rr,
                                         sx + rr * math.cos(0.7), yy + rr * math.sin(0.7), BLUE, 0.6 - 0.08 * r))
    screen(pn)
    yC = 4.9
    f.raw('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s"/>' % (pn.sx(T2), pn.sy(yC), ORANGE))
    lab(f, pn, T2 * 0.5, 11.4, ["어느 슬릿으로?"], size=11, opacity=0.75)
    lab(f, pn, T2 * 0.5, 9.6, ["— 정해져 있지 않다"], size=11, opacity=0.75)
    lab(f, pn, 0, -XM - 1.5, ["두 슬릿"], size=10, opacity=0.7)
    lab(f, pn, T2, -XM - 1.5, ["화면"], size=10, opacity=0.7)
    T(f, xs0[0] + W / 2, top + H + 32, "화면에서 측정하는 순간", size=11.5, opacity=0.85)
    T(f, xs0[0] + W / 2, top + H + 48, rich(["Ψ 가 한 점으로 ", ("collapse", "b")], 11.5), size=11.5, color=ORANGE)

    # ② Bohm — 입자는 한 슬릿만 지난다. 두 슬릿을 다 지난 안내 파동이 궤적을 무늬 쪽으로 모은다
    pn = panel(1)
    slit_wall(pn)
    screen(pn, op=0.4)
    nd = NormalDist()
    n = 9
    for a in (-D2, D2):
        for j in range(n):
            x0 = a + S2 * nd.inv_cdf((j + 0.5) / n)
            tr = _bohm_traj(x0)
            hi = (a > 0 and j == 6)
            line(f, pn, [(t, x) for t, x in tr], ORANGE if hi else INK, width=1.8 if hi else 0.9,
                 opacity=1.0 if hi else 0.55)
            if hi:
                f.raw('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s"/>' % (pn.sx(tr[-1][0]), pn.sy(tr[-1][1]), ORANGE))
    lab(f, pn, 0, -XM - 1.5, ["두 슬릿"], size=10, opacity=0.7)
    lab(f, pn, T2, -XM - 1.5, ["화면"], size=10, opacity=0.7)
    T(f, xs0[1] + W / 2, top + H + 32, "입자는 한 슬릿만 지나고,", size=11.5, opacity=0.85)
    T(f, xs0[1] + W / 2, top + H + 48, "pilot wave가 궤적을 안내한다", size=11.5, color=ORANGE)

    # ③ 다세계 — 화면에 닿는 순간 결과마다 가지가 갈린다. 굵기는 |Ψ|² 가중치
    x0, y0 = xs0[2], top
    trunk = (x0 + 18, y0 + H / 2)
    node = (x0 + 70, y0 + H / 2)
    f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="currentColor" stroke-width="3.2" opacity="0.8"/>'
          % (trunk + node))
    f.raw('<circle cx="%.1f" cy="%.1f" r="4" fill="currentColor"/>' % node)
    T(f, node[0] - 26, node[1] - 12, "측정", size=11, opacity=0.8)
    T(f, trunk[0] + 4, node[1] + 22, "Ψ 하나", size=11, anchor="start", opacity=0.7)
    outs = [9.6, 5.0, 0.0, -5.0, -9.6]          # 밝은 줄무늬 다섯 곳 (위 가지 = 화면 위쪽 결과, ①② 와 같은 방향)
    wts = [prof(y) for y in outs]
    wmax = max(wts)
    for i, (yo, w) in enumerate(zip(outs, wts)):
        ey = y0 + 18 + i * (H - 36) / 4
        ex = x0 + 150
        f.raw('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="currentColor" '
              'stroke-width="%.1f" opacity="0.75"/>' % (node[0], node[1], node[0] + 40, node[1], ex - 40, ey, ex, ey,
                                                       0.8 + 2.6 * w / wmax))
        # 작은 화면: 세로 막대에 점 하나 (그 가지의 결과)
        sx0 = ex + 14
        f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="currentColor" stroke-width="1.6" opacity="0.6"/>'
              % (sx0, ey - 15, sx0, ey + 15))
        f.raw('<circle cx="%.1f" cy="%.1f" r="3.6" fill="%s"/>' % (sx0, ey - yo / XM * 15, ORANGE))
    T(f, xs0[2] + W / 2, top + H + 32, "결과마다 branch가 갈린다", size=11.5, opacity=0.85)
    T(f, xs0[2] + W / 2, top + H + 48, "(굵기 = |Ψ|² 가중치)", size=11.5, color=ORANGE)

    cap = ("<b>그림 3</b> — 전자 이중 슬릿 실험을 세 해석으로 읽은 것이다. "
           "①②에서 화면 오른쪽의 파란 곡선은 같은 확률밀도 |Ψ|² 이다. ① Copenhagen: 화면에 닿기 전 전자의 위치는 "
           "정해져 있지 않다. 측정하는 순간 wave function이 한 점(주황)으로 collapse한다. ② de Broglie–Bohm: 전자는 늘 정해진 "
           "위치를 갖고 한 슬릿만 지난다. 두 슬릿을 다 지난 pilot wave가 전자의 속도를 정하므로 궤적(선)이 밝은 줄무늬로 모인다. "
           "궤적은 두 슬릿을 종 모양으로 퍼진 파동 두 개로 둔 단순한 모형에서, 처음 위치를 |Ψ|² 분포대로 골라 실제로 계산한 것이다. "
           "①②의 가로 방향은 슬릿에서 화면까지 간 거리이다. "
           "③ Many-worlds: collapse가 없다. 화면과 전자의 상태가 짝지어지면서(entanglement) 결과마다 branch가 갈라지고, 각 branch의 관측자는 점 하나만 본다. "
           "branch의 굵기는 그 결과의 |Ψ|² 가중치이다. 세 해석이 내놓는 예측(화면 점들의 분포)은 같다.")
    FIGS["qm-three-interpretations"] = _render(f, cap)



fig_born()
fig_collapse()
fig_three_interpretations()
fig_buildup()

if __name__ == "__main__":
    main(FIGS, "figs-qm02-preview.html", MANUSCRIPT, "양자역학 1 02 그림")
