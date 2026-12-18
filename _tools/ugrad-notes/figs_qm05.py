# -*- coding: utf-8 -*-
"""양자역학 1 · 05 정규화 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/05_QM_05_초안.md
    python figs_qm05.py ../../../documents/01_학부_노트/01_양자역학1/05_QM_05_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm05.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm05.py                                → figs-qm05-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-tails               ← 옛 qm03-tails
    qm-triangle            ← 옛 qm03-triangle
    qm-cusp                ← 옛 qm03-cusp
  신규 (2026-12-09 작성 단계)
    qm-area-conserved      넓이는 그대로 — t₁, t₂, t₃ 의 |Ψ|² 모양은 달라도 넓이 1
  원고 안 순서와 캡션 번호: 그림 1 qm-tails, 2 qm-area-conserved, 3 qm-triangle, 4 qm-cusp

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/05_QM_05_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-tails: normalize할 수 있는 것과 없는 것 (옛 id qm03-tails)
def fig_tails():
    f = Fig("qm-tails", 700, 250)
    specs = [
        (20, "|Ψ|² = 일정", lambda x: 0.55, ORANGE, "넓이 = ∞ → normalize 불가"),
        (250, "|Ψ|² ∝ 1/(1 + |x|)", lambda x: 1.0 / (1 + abs(x)), ORANGE, "넓이 = ∞ → normalize 불가"),
        (480, "|Ψ|² ∝ 1/(1 + x²)", lambda x: 1.0 / (1 + x * x), BLUE, "넓이 = π → normalize 가능"),
    ]
    for x0, ttl, fn, col, note in specs:
        pn = Panel(x0, 38, 200, 165, xmin=-4.2, xmax=4.2, ymin=-0.15, ymax=1.3)
        T(f, x0 + 100, 22, ttl, size=13, weight="700", opacity=0.9)
        xs = [-4.0 + 8.0 * k / 400 for k in range(401)]
        cv = [(x, fn(x)) for x in xs]
        area(f, pn, cv + [(4.0, 0), (-4.0, 0)], col, op=0.16)
        line(f, pn, cv, col, width=2.0)
        axis(f, pn, -4.1, 4.1)
        for sgn in (-1, 1):
            arr(f, pn, (sgn * 3.2, fn(sgn * 3.2) + 0.25), (sgn * 4.1, fn(sgn * 3.2) + 0.25), INK, width=1.2,
                opacity=0.55)
        T(f, x0 + 100, 228, note, size=12, color=col, weight="600")
    cap = ("<b>그림 1</b> — 곡선 아래의 넓이가 유한해야 normalize할 수 있다. |Ψ|² 이 일정하면(왼쪽) 넓이가 끝없이 커진다. "
           "멀리서 1/|<i>x</i>| 처럼 줄어들면(가운데) 줄어드는 속도가 너무 느려서 역시 넓이가 무한대이다. 멀리서 1/<i>x</i>² 처럼 빨리 줄어들면(오른쪽) 넓이가 "
           "유한하다. 따라서 꼬리가 거듭제곱 꼴이면 |Ψ|² 은 1/|<i>x</i>| 보다 빨리, 즉 |Ψ| 는 1/√|<i>x</i>| 보다 빨리 0 으로 가야 한다.")
    FIGS["qm-tails"] = f.render(cap)


# ---------------------------------------------------------------- qm-area-conserved: 모양은 바뀌어도 넓이는 1 (신규, 2026-12-09)
def fig_area_conserved():
    """free particle 가우스 wave packet의 |Ψ|² 을 세 시각에 그린다.

    |Ψ|² 는 평균 x0 + v t, 표준편차 σ(t) = σ0 √(1 + (t/τ)²) 인 정규분포다 (τ = 2mσ0²/ħ).
    계산은 2장 15편 「Free particle과 wave packet」에서 한다. 여기서는 넓이가 늘 1 이라는 것만 보인다.
    """
    f = Fig("qm-area-conserved", 700, 250)
    pn = Panel(30, 30, 640, 180, xmin=-5.6, xmax=8.3, ymin=-0.16, ymax=1.32)
    s0, x0, u = 0.35, -4.0, 2.27          # σ0, 처음 중심, v·τ (세 곡선 모두 4.2σ 안쪽이 화면에 들어오게)
    specs = [(0.0, BLUE, "1"), (1.5, AQUA, "2"), (3.0, ORANGE, "3")]
    for tt, col, k in specs:
        mu = x0 + u * tt
        sg = s0 * math.sqrt(1 + tt * tt)
        lo, hi = max(mu - 4.2 * sg, -5.5), min(mu + 4.2 * sg, 8.15)
        cv = samp(lambda x: (x, gauss(x, mu, sg)), lo, hi, 160)
        area(f, pn, cv + [(hi, 0), (lo, 0)], col, op=0.18)
        line(f, pn, cv, col, width=2.2)
        top = gauss(mu, mu, sg)
        lab(f, pn, mu, top + 0.07, [("t", "i"), (k, "_")], size=14, color=col, weight="700")
        lab(f, pn, mu, -0.115, ["넓이 = 1"], size=12, color=col, weight="600")
    axis(f, pn, -5.5, 8.2)
    arr(f, pn, (-2.6, 1.2), (2.2, 1.2), INK, width=1.2, opacity=0.55)
    lab(f, pn, -0.2, 1.25, ["시간이 흐른다"], size=12, opacity=0.7)
    cap = ("<b>그림 2</b> — 세 시각 <i>t</i><sub>1</sub> &lt; <i>t</i><sub>2</sub> &lt; <i>t</i><sub>3</sub> 의 |Ψ|². "
           "오른쪽으로 움직이며 퍼지는 free particle의 가우스 wave packet을 그렸다(계산은 2장 15편 「Free particle과 wave packet」에서 한다). "
           "봉우리가 낮아지고 폭이 넓어지면서 모양은 계속 바뀌지만, 곡선 아래의 넓이는 언제나 1이다. "
           "Schrödinger equation이 이것을 보장한다.")
    FIGS["qm-area-conserved"] = f.render(cap)


# ---------------------------------------------------------------- qm-triangle: Problem 1.4 삼각형 wave function (옛 id qm03-triangle)
def fig_triangle():
    f = Fig("qm-triangle", 700, 250)
    pn = Panel(40, 25, 620, 190, xmin=-0.8, xmax=4.4, ymin=-0.25, ymax=1.35)
    a, b = 1.3, 3.4
    tri = [(0, 0), (a, 1.0), (b, 0)]
    area(f, pn, [(0, 0), (a, 1.0), (a, 0)], ORANGE, op=0.25)
    line(f, pn, [(-0.6, 0), (0, 0)] , BLUE, width=2.4)
    line(f, pn, tri, BLUE, width=2.4)
    line(f, pn, [(b, 0), (4.2, 0)], BLUE, width=2.4)
    axis(f, pn, -0.7, 4.3)
    line(f, pn, [(a, 0), (a, 1.0)], INK, width=1.1, dash="4 3", opacity=0.7)
    line(f, pn, [(-0.05, 1.0), (a, 1.0)], INK, width=1.0, dash="3 3", opacity=0.55)
    lab(f, pn, -0.12, 0.97, [("A", "i")], size=13, anchor="end", weight="600")
    for xx, nm in ((0, "0"), (a, "a"), (b, "b")):
        lab(f, pn, xx, -0.18, [(nm, "i") if nm != "0" else nm], size=13, weight="600")
    lab(f, pn, -0.3, 0.66, ["색칠한 넓이 ≠ 확률 —"], size=11.5, color=ORANGE, opacity=0.9)
    lab(f, pn, -0.3, 0.54, ["|Ψ|² 을 적분한 것이 확률"], size=11.5, color=ORANGE, opacity=0.9)
    arr(f, pn, (-0.05, 0.46), (a * 0.62, 0.22), ORANGE, width=1.3, opacity=0.85)
    lab(f, pn, a + 0.12, 1.12, ["Ψ(", ("x", "i"), ", 0)"], size=14, color=BLUE, anchor="start", weight="600")
    lab(f, pn, 2.6, 0.75, ["가장 잘 발견되는 곳: ", ("x", "i"), " = ", ("a", "i")], size=12.5, anchor="start",
        opacity=0.85)
    arr(f, pn, (2.55, 0.80), (a + 0.12, 0.99), INK, width=1.2, opacity=0.6)
    cap = ("<b>그림 3</b> — Problem 1.4의 wave function. 0 에서 <i>a</i> 까지 직선으로 올라간 다음 <i>b</i> 까지 직선으로 "
           "내려온다. 색칠한 부분은 <i>x</i> &lt; <i>a</i> 인 영역을 표시한 것이다. 확률은 이 삼각형의 넓이와 다르며, "
           "|Ψ|² 을 적분해서 구해야 한다.")
    FIGS["qm-triangle"] = f.render(cap)


# ---------------------------------------------------------------- qm-cusp: Problem 1.5 뾰족한 분포 (옛 id qm03-cusp)
def fig_cusp():
    f = Fig("qm-cusp", 700, 250)
    lam = 1.0
    pn = Panel(30, 22, 640, 195, xmin=-3.6, xmax=3.6, ymin=-0.16, ymax=1.18)
    rho = lambda x: lam * math.exp(-2 * lam * abs(x))
    sg = 1 / (math.sqrt(2) * lam)
    for lo, hi in ((-3.4, -sg), (sg, 3.4)):
        seg = samp(lambda x: (x, rho(x)), lo, hi, 80)
        area(f, pn, seg + [(hi, 0), (lo, 0)], ORANGE, op=0.35)
    seg = samp(lambda x: (x, rho(x)), -sg, sg, 80)
    area(f, pn, seg + [(sg, 0), (-sg, 0)], BLUE, op=0.15)
    line(f, pn, samp(lambda x: (x, rho(x)), -3.4, 3.4, 400), BLUE, width=2.2)
    axis(f, pn, -3.5, 3.5)
    for xx, nm in ((-sg, ["−σ"]), (sg, ["+σ"])):
        line(f, pn, [(xx, 0), (xx, rho(xx) + 0.06)], INK, width=1.2, dash="4 3", opacity=0.8)
        lab(f, pn, xx, -0.12, nm, size=12.5, weight="600")
    lab(f, pn, 0, -0.12, "0", size=12, opacity=0.7)
    lab(f, pn, 0.12, 1.06, ["|Ψ|² = λ e", ("−2λ|x|", "^")], size=14, color=BLUE, anchor="start", weight="600")
    lab(f, pn, 2.0, 0.32, ["양쪽 합 = e", ("−√2", "^"), " ≈ 0.243"], size=13, color=ORANGE, weight="600")
    arr(f, pn, (1.9, 0.26), (1.3, 0.06), ORANGE, width=1.4)
    arr(f, pn, (-1.9, 0.26), (-1.3, 0.06), ORANGE, width=1.4)
    lab(f, pn, -2.1, 0.32, "같은 넓이", size=12, color=ORANGE, opacity=0.9)
    cap = ("<b>그림 4</b> — Problem 1.5의 확률밀도 |Ψ|² = λ e<sup>−2λ|<i>x</i>|</sup>. <i>x</i> = 0 에서 뾰족하게 "
           "꺾인다. 좌우 대칭이므로 ⟨<i>x</i>⟩ = 0 이고, ±<i>σ</i> 바깥(주황)에서 발견될 확률은 λ 와 상관없이 "
           "e<sup>−√2</sup> ≈ 0.243 이다.")
    FIGS["qm-cusp"] = f.render(cap)


fig_tails()
fig_area_conserved()
fig_triangle()
fig_cusp()

if __name__ == "__main__":
    main(FIGS, "figs-qm05-preview.html", MANUSCRIPT, "양자역학 1 05 그림")
