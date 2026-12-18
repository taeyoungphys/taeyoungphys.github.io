# -*- coding: utf-8 -*-
"""양자역학 1 · 09 바닥 상태 에너지 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/09_QM_09_초안.md
    python figs_qm09.py ../../../documents/01_학부_노트/01_양자역학1/09_QM_09_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm09.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm09.py                                → figs-qm09-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    (없음)
  신규 (2026-12-09 작성 단계에서 그림, 원고 등장 순서 = 그림 번호)
    qm-ground-rest             그림 1  정지한 공과 퍼진 ground state — 고전 입자는 바닥에 정지, |ψ₀|² 는 E₀ 만큼 위
    qm-confine-width           그림 2  갇힘 폭과 하한 — L 을 넓히면 운동 에너지 하한이 0으로
    qm-lower-bound             그림 3  하한 곡선 — ⟨H⟩(σ) = ħ²/(8mσ²) + ½mω²σ² 의 두 항과 합, 최솟값 ħω/2
    qm-thermal-energy          그림 4  온도와 평균 에너지 — 고전 직선 k_BT vs 양자 곡선(T = 0 에서 ħω/2)

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/09_QM_09_초안.md"
FIGS = {}

# ---------------------------------------------------------------- 이 편에서만 쓰는 도우미
# 단위: harmonic oscillator 그림은 길이를 σ0 = √(ℏ/2mω), 에너지를 ℏω 로 잰다.
#   V/ℏω = s²/4 (s = x/σ0), ground state |ψ0|² ∝ e^{−s²/2}, E0/ℏω = 1/2
def vho(s):
    return 0.25 * s * s


def dbl_arrow(f, pn, x, y0, y1, color, width=1.5):
    """세로 양쪽 화살표 (월드 좌표)."""
    ym = 0.5 * (y0 + y1)
    line(f, pn, [(x, ym), (x, y1)], color, width=width, arrow=True)
    line(f, pn, [(x, ym), (x, y0)], color, width=width, arrow=True)


def coth(u):
    return math.cosh(u) / math.sinh(u)


# ---------------------------------------------------------------- qm-ground-rest: 정지한 공과 퍼진 ground state
def fig_ground_rest():
    f = Fig("qm-ground-rest", 700, 285)
    heads = [(175, "(가) 고전 입자 — 바닥에 멈출 수 있다"), (525, "(나) 양자 입자 — 바닥에 멈출 수 없다")]
    for i, (cx, ttl) in enumerate(heads):
        T(f, cx, 22, ttl, size=13.5, weight="700", opacity=0.9)
        pn = Panel(cx - 160, 40, 320, 205, xmin=-3.0, xmax=3.0, ymin=-0.32, ymax=2.05)
        V = samp(lambda s: (s, vho(s)), -2.8, 2.8, 160)
        line(f, pn, V, INK, width=1.6, opacity=0.75)
        lab(f, pn, 2.25, vho(2.8) - 0.05, [("V", "i"), "(", ("x", "i"), ")"], size=12.5, anchor="end", opacity=0.75)
        line(f, pn, [(-2.9, 0), (2.9, 0)], INK, width=0.9, dash="3 3", opacity=0.45)
        lab(f, pn, -2.95, 0.06, [("V", "i"), ("min", "_")], size=11.5, anchor="start", opacity=0.7)
        if i == 0:
            f.dot(pn, 0, 0.0, ORANGE, r=7)
            lab(f, pn, 0, -0.27, ["위치 ", ("x", "i"), " = 0 에 정지"], size=12, opacity=0.85)
            lab(f, pn, 0, 0.42, [("E", "i"), " = ", ("V", "i"), ("min", "_"), " · 운동 에너지 0"], size=12.5,
                color=ORANGE, weight="600")
            lab(f, pn, 0, 1.55, "위치도 운동량도 정확히 정해진다", size=11.5, opacity=0.75)
        else:
            E0 = 0.5
            tp = math.sqrt(2.0)
            line(f, pn, [(-2.4, E0), (2.4, E0)], ORANGE, width=1.5, dash="6 4")
            lab(f, pn, -2.45, E0 + 0.05, [("E", "i"), ("0", "_")], size=12.5, color=ORANGE, anchor="end", weight="600")
            cv = samp(lambda s: (s, E0 + 0.9 * math.exp(-s * s / 2)), -2.3, 2.3, 200)
            area(f, pn, cv + [(2.3, E0), (-2.3, E0)], BLUE, op=0.18)
            line(f, pn, cv, BLUE, width=2.2)
            lab(f, pn, 0.55, E0 + 0.98, ["|", ("ψ", "i"), ("0", "_"), "|²"], size=13, color=BLUE, anchor="start",
                weight="600")
            for s in (-tp, tp):
                line(f, pn, [(s, 0), (s, E0)], INK, width=1.0, dash="2 3", opacity=0.5)
            dbl_arrow(f, pn, 2.45, 0.0, E0, ORANGE, width=1.4)
            lab(f, pn, 2.4, 0.18, ["ℏ", ("ω", "i"), "/2"], size=12, color=ORANGE, anchor="end", weight="600")
            lab(f, pn, 0, -0.27, "위치가 퍼져 있다 → 운동량도 퍼진다", size=12, opacity=0.85)
    cap = ("<b>그림 1</b> — 같은 용수철 퍼텐셜 <i>V</i> = ½<i>mω</i>²<i>x</i>² 에 놓인 두 입자. (가) 고전 입자는 "
           "바닥 <i>x</i> = 0 에 가만히 있을 수 있고, 그때 에너지는 <i>V</i><sub>min</sub> 이다. (나) 양자 입자의 "
           "에너지가 가장 낮은 상태(ground state)는 위치가 퍼진 가우스 분포이고, 에너지 <i>E</i><sub>0</sub> 는 "
           "<i>V</i><sub>min</sub> 보다 ℏ<i>ω</i>/2 만큼 높다. 파란 곡선은 확률밀도의 모양만 보인 것으로, "
           "높이 <i>E</i><sub>0</sub> 를 바닥선으로 삼아 그렸다(세로 눈금은 에너지와 다르다). 점선은 에너지 "
           "<i>E</i><sub>0</sub> 인 고전 입자가 돌아서는 자리다.")
    FIGS["qm-ground-rest"] = f.render(cap)


# ---------------------------------------------------------------- qm-confine-width: 갇힘 폭과 운동 에너지 하한
def fig_confine_width():
    f = Fig("qm-confine-width", 700, 262)
    pn = Panel(20, 40, 660, 195, xmin=0, xmax=660, ymin=-0.2, ymax=1.3)
    wells = [(15, 70, "폭 ", "L", "1", 1.0, 0.4), (125, 140, "폭 2", "L", "1/4", 0.25, 0.2),
             (315, 280, "폭 4", "L", "1/16", 0.0625, 0.1)]
    hw = 1.12
    for x0, w, pre, sym, frac, lvl, pk in wells:
        x1 = x0 + w
        line(f, pn, [(x0, hw), (x0, 0), (x1, 0), (x1, hw)], INK, width=2.2, opacity=0.85)
        for xx in (x0, x1):
            for k in range(6):
                yy = 0.12 + k * 0.18
                line(f, pn, [(xx, yy), (xx + (-8 if xx == x0 else 8), yy - 0.08)], INK, width=1.0, opacity=0.4)
        dens = samp(lambda u: (x0 + u * w, pk * math.sin(math.pi * u) ** 2), 0, 1, 120)
        area(f, pn, dens + [(x1, 0), (x0, 0)], BLUE, op=0.16)
        line(f, pn, dens, BLUE, width=1.6, opacity=0.9)
        line(f, pn, [(x0 + 2, lvl), (x1 - 2, lvl)], ORANGE, width=2.4)
        lab(f, pn, 0.5 * (x0 + x1), -0.17, [pre, (sym, "i")], size=12.5, weight="600", opacity=0.9)
        lab(f, pn, x1 + 12, lvl + 0.035 if lvl > 0.1 else lvl + 0.08, [frac], size=12, color=ORANGE,
            anchor="start", weight="600")
    lab(f, pn, 15, 1.2, ["하한 ℏ²/2", ("mL", "i"), "² 을 1 로 잡은 높이"], size=11.5, color=ORANGE, anchor="start",
        opacity=0.9)
    arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (pn.sx(600) + 6, pn.sy(0.85), pn.sx(655), pn.sy(0.85)), INK, width=1.6)
    lab(f, pn, 652, 0.98, [("L", "i"), " → ∞"], size=12.5, anchor="end", weight="600", opacity=0.9)
    lab(f, pn, 652, 0.68, "하한 → 0", size=12, anchor="end", opacity=0.85)
    lab(f, pn, 652, 0.55, "free", size=11.5, anchor="end", opacity=0.7)
    lab(f, pn, 652, 0.44, "particle", size=11.5, anchor="end", opacity=0.7)
    cap = ("<b>그림 2</b> — 벽 사이에 갇힌 입자의 운동 에너지 하한. 폭 <i>L</i> 에 갇히면 <i>σ<sub>x</sub></i> ≤ "
           "<i>L</i>/2 이므로 운동 에너지의 expectation value는 ℏ²/2<i>mL</i>² 보다 작을 수 없다(주황 선). 폭을 두 배로 "
           "넓히면 하한은 1/4 로, 네 배로 넓히면 1/16 로 내려간다. 벽을 한없이 멀리 치우면(free particle) 하한은 0 에 "
           "다가간다. 파란 곡선은 각 우물에서 퍼진 확률밀도의 한 예로, 넓이가 1 이므로 폭이 넓을수록 낮다. 세로 눈금은 에너지와 다르다.")
    FIGS["qm-confine-width"] = f.render(cap)


# ---------------------------------------------------------------- qm-lower-bound: harmonic oscillator 에너지의 하한 곡선
def fig_lower_bound():
    f = Fig("qm-lower-bound", 700, 315)
    pn = Panel(78, 22, 560, 240, xmin=0, xmax=3.15, ymin=0, ymax=2.0)
    K = lambda s: 0.25 / (s * s)
    U = lambda s: 0.25 * s * s
    s0, s1 = 0.36, 2.82
    cv = samp(lambda s: (s, K(s) + U(s)), s0, s1, 220)
    area(f, pn, [(0, 0), (3.05, 0), (3.05, 0.5), (0, 0.5)], INK, op=0.08)
    line(f, pn, [(0, 0.5), (3.05, 0.5)], INK, width=1.0, dash="5 4", opacity=0.5)
    line(f, pn, samp(lambda s: (s, K(s)), 0.355, s1, 160), ORANGE, width=1.7, dash="6 4")
    line(f, pn, samp(lambda s: (s, U(s)), 0.0, s1, 160), AQUA, width=1.7, dash="6 4")
    line(f, pn, cv, BLUE, width=2.4)
    line(f, pn, [(0, 0), (3.1, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, 0), (0, 1.97)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(1, 0), (1, 0.5)], INK, width=1.0, dash="2 3", opacity=0.6)
    f.dot(pn, 1, 0.5, BLUE, r=4.5)
    lab(f, pn, 1, -0.13, ["√(ℏ/2", ("mω", "i"), ")"], size=12, weight="600", opacity=0.9)
    lab(f, pn, 3.1, -0.13, [("σ", "i")], size=13, anchor="end", opacity=0.75)
    lab(f, pn, -0.04, 0.5, ["ℏ", ("ω", "i"), "/2"], size=12, anchor="end", weight="600", opacity=0.9, dy=4)
    lab(f, pn, -0.04, 1.0, ["ℏ", ("ω", "i")], size=12, anchor="end", opacity=0.7, dy=4)
    line(f, pn, [(-0.02, 1.0), (0.04, 1.0)], INK, width=1.0, opacity=0.6)
    lab(f, pn, -0.04, 1.9, "에너지의", size=11.5, anchor="end", opacity=0.75, dy=4)
    lab(f, pn, -0.04, 1.78, "expectation", size=11.5, anchor="end", opacity=0.75, dy=4)
    lab(f, pn, -0.04, 1.66, ["value ⟨", ("H", "i"), "⟩"], size=11.5, anchor="end", opacity=0.75, dy=4)
    lab(f, pn, 0.58, 1.55, ["ℏ²/8", ("mσ", "i"), "²"], size=12.5, color=ORANGE, anchor="start", weight="600")
    lab(f, pn, 0.58, 1.43, "(운동 에너지 하한)", size=11, color=ORANGE, anchor="start", opacity=0.9)
    lab(f, pn, 2.25, 0.85, ["½", ("mω", "i"), "²", ("σ", "i"), "²"], size=12.5, color=AQUA, anchor="start",
        weight="600")
    lab(f, pn, 2.25, 0.73, "(퍼텐셜 에너지 하한)", size=11, color=AQUA, anchor="start", opacity=0.9)
    lab(f, pn, 1.74, 1.0, "두 하한의 합", size=12, color=BLUE, anchor="end", weight="600")
    lab(f, pn, 1.52, 0.35, "가장 낮은 점 = ℏω/2", size=12, color=BLUE, anchor="start", weight="600")
    lab(f, pn, 2.3, 0.12, "어떤 상태의 ⟨H⟩ 도 이 띠 안으로 내려오지 못한다", size=11.5, opacity=0.8)
    cap = ("<b>그림 3</b> — harmonic oscillator에서 에너지 expectation value의 하한을 위치의 표준편차 <i>σ</i> 의 함수로 그렸다. 좁게 가두면 "
           "운동 에너지 하한(주황)이 커지고, 넓게 퍼뜨리면 퍼텐셜 에너지 하한(청록)이 커진다. 둘의 합(파랑)은 "
           "<i>σ</i> = √(ℏ/2<i>mω</i>) 에서 가장 낮고 그 값은 정확히 ℏ<i>ω</i>/2 다. 아래쪽 회색 띠(ℏ<i>ω</i>/2 아래)에는 "
           "어떤 상태의 에너지 expectation value도 들어올 수 없다. 가장 낮은 점에 놓인 상태가 08편 Problem 1.9의 가우스 wave function이다.")
    FIGS["qm-lower-bound"] = f.render(cap)


# ---------------------------------------------------------------- qm-thermal-energy: 온도와 oscillator의 평균 에너지
def fig_thermal_energy():
    f = Fig("qm-thermal-energy", 700, 305)
    pn = Panel(78, 22, 560, 230, xmin=0, xmax=2.2, ymin=0, ymax=2.3)
    q = samp(lambda t: (t, 0.5 * coth(0.5 / t)), 0.02, 2.12, 260)
    q = [(0.0, 0.5)] + q
    area(f, pn, q + [(2.12, 2.12), (0, 0)], BLUE, op=0.10)
    line(f, pn, [(0, 0), (2.12, 2.12)], ORANGE, width=2.0, dash="7 4")
    line(f, pn, q, BLUE, width=2.4)
    line(f, pn, [(0, 0), (2.17, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, 0), (0, 2.27)], INK, width=1.1, opacity=0.6, arrow=True)
    f.dot(pn, 0, 0.5, BLUE, r=4.5)
    f.dot(pn, 0, 0.0, ORANGE, r=4.5)
    lab(f, pn, -0.03, 0.5, ["ℏ", ("ω", "i"), "/2"], size=12, anchor="end", weight="600", dy=4)
    lab(f, pn, -0.03, 1.0, ["ℏ", ("ω", "i")], size=12, anchor="end", opacity=0.7, dy=4)
    line(f, pn, [(-0.012, 1.0), (0.025, 1.0)], INK, width=1.0, opacity=0.6)
    lab(f, pn, -0.03, 0.0, "0", size=12, anchor="end", opacity=0.7, dy=4)
    for t, nm in ((1.0, "ℏω"), (2.0, "2ℏω")):
        line(f, pn, [(t, -0.03), (t, 0.04)], INK, width=1.0, opacity=0.6)
        lab(f, pn, t, -0.16, nm, size=12, opacity=0.75)
    lab(f, pn, 2.17, -0.16, [("k", "i"), ("B", "_"), ("T", "i")], size=13, anchor="end", opacity=0.8)
    lab(f, pn, 0.04, 2.2, ["평균 에너지 ⟨", ("E", "i"), "⟩"], size=11.5, anchor="start", opacity=0.75)
    lab(f, pn, 1.55, 1.38, ["고전: ⟨", ("E", "i"), "⟩ = ", ("k", "i"), ("B", "_"), ("T", "i")], size=12.5, color=ORANGE,
        anchor="start", weight="600")
    lab(f, pn, 0.85, 1.62, ["양자: ⟨", ("E", "i"), "⟩ ≥ ", "ℏ", ("ω", "i"), "/2"], size=12.5, color=BLUE, anchor="end", weight="600")
    lab(f, pn, 0.05, 0.72, "zero-point energy", size=12, color=BLUE, anchor="start", weight="600")
    lab(f, pn, 0.32, 0.04, ["고전: ", ("T", "i"), " → 0 이면 0"], size=12, color=ORANGE, anchor="start", weight="600")
    lab(f, pn, 1.6, 0.75, "온도가 높으면 둘이 붙는다", size=11.5, anchor="start", opacity=0.75)
    cap = ("<b>그림 4</b> — 온도 <i>T</i> 의 열평형에 놓인 harmonic oscillator 하나의 평균 에너지(퍼텐셜의 바닥을 0 으로 잰다). "
           "고전역학(주황 점선)에서는 equipartition theorem에 따라 <i>k</i><sub>B</sub><i>T</i> 이고 <i>T</i> → 0 이면 0 이 된다. "
           "양자역학(파랑)에서는 <i>T</i> → 0 에서도 ℏ<i>ω</i>/2 로 남는다. <i>k</i><sub>B</sub><i>T</i> 가 ℏ<i>ω</i> 보다 "
           "충분히 크면 두 곡선이 거의 같아진다.")
    FIGS["qm-thermal-energy"] = f.render(cap)


fig_ground_rest()
fig_confine_width()
fig_lower_bound()
fig_thermal_energy()

if __name__ == "__main__":
    main(FIGS, "figs-qm09-preview.html", MANUSCRIPT, "양자역학 1 09 그림")
