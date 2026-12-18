# -*- coding: utf-8 -*-
"""양자역학 1 · 10 에너지와 시간에 대한 불확정성 원리 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/10_QM_10_초안.md
    python figs_qm10.py ../../../documents/01_학부_노트/01_양자역학1/10_QM_10_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm10.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm10.py                                → figs-qm10-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    (없음)
  신규 (2026-12-09 10편 작성)
    qm-passing-packet          그림 1 지나가는 wave packet — 폭 σx 인 wave packet 이 x₀ 를 속력 v 로 통과, Δt ≈ σx/v
    qm-linewidth               그림 2 lifetime 과 linewidth — e^{−t/τ} 와 반치폭 ħ/τ 인 에너지 분포 (lifetime τ/2 와 비교)
    qm-quantum-scale-map       그림 3 양자와 고전의 경계 지도 — 로그 눈금, λ/d 와 E_d/k_BT (E_d = h²/3md²),
                               Prob 1.18 의 계 + 액체 헬륨(간격 0.3 nm, 4 K)이 한 직선 위에
  2026-12-15 2차 수정: 용어를 영어로 (S5), 그림 3 에서 "헬륨 기체 1기압 (4.2 K)" 점을 빼고 액체 헬륨을
    d = 0.3 nm, 4 K 로 다시 계산해 λ/d = 2.10 에 찍음 (S11)

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/10_QM_10_초안.md"
FIGS = {}


# ---------------------------------------------------------------- 이 편에서만 쓰는 도우미
def hdbl(f, pn, x0, x1, y, color, width=1.5):
    """가로 양쪽 화살표 (월드 좌표)."""
    xm = 0.5 * (x0 + x1)
    line(f, pn, [(xm, y), (x1, y)], color, width=width, arrow=True)
    line(f, pn, [(xm, y), (x0, y)], color, width=width, arrow=True)


def vtext(f, x, y, inner, size=12.5, opacity=0.75):
    """세로로 세운 글자 (화면 좌표, 축 이름용)."""
    f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="%s" text-anchor="middle" opacity="%.2f" '
          'transform="rotate(-90 %.1f %.1f)">%s</text>' % (x, y, INK, size, opacity, x, y, inner))


SUP = {"-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹"}


def pow10(n):
    return "1" if n == 0 else "10" + "".join(SUP[c] for c in str(n))


# ---------------------------------------------------------------- qm-passing-packet: 한 점을 지나가는 wave packet
def fig_passing_packet():
    f = Fig("qm-passing-packet", 700, 350)
    sg, x0 = 0.75, 6.0
    # 위: 세 시각의 |Ψ|²
    pn = Panel(30, 46, 640, 150, xmin=-0.6, xmax=12.6, ymin=-0.16, ymax=1.32)
    T(f, 30, 24, rich(["(가) 폭 ", ("σ", "i"), ("x", "i_"), " 인 wave packet이 속력 ", ("v", "i"), " 로 점 ", ("x", "i"), ("0", "_"),
                    " 를 지나간다"], 13), size=13, anchor="start", weight="700", opacity=0.9)
    centers = [(2.2, 0.35, "1"), (x0, 0.65, "2"), (9.8, 1.0, "3")]
    for c, op, k in centers:
        a, b = max(c - 3.2, -0.5), min(c + 3.2, 12.3)
        cv = samp(lambda x: (x, math.exp(-(x - c) ** 2 / (2 * sg * sg))), a, b, 160)
        area(f, pn, cv + [(b, 0), (a, 0)], BLUE, op=0.10 * op + 0.04)
        line(f, pn, cv, BLUE, width=2.0, opacity=op)
        lab(f, pn, c + (0.45 if c == x0 else 0), 1.1, [("t", "i"), (k, "_")], size=13, color=BLUE,
            anchor="start" if c == x0 else "middle", opacity=0.6 + 0.4 * op)
    line(f, pn, [(-0.5, 0), (12.5, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pn, 12.45, -0.13, [("x", "i")], size=13, anchor="end", opacity=0.7, dy=4)
    # 점 x0 (검출기)
    line(f, pn, [(x0, -0.05), (x0, 1.28)], ORANGE, width=1.5, dash="5 4")
    lab(f, pn, x0, -0.13, [("x", "i"), ("0", "_")], size=13, color=ORANGE, dy=4)
    # 폭 σx
    yh = math.exp(-0.5)
    hdbl(f, pn, x0, x0 + sg, yh, INK, width=1.3)
    lab(f, pn, x0 + sg + 0.12, yh - 0.03, [("σ", "i"), ("x", "i_")], size=13, anchor="start")
    # 속력 화살표
    arr(f, pn, (3.4, 0.82), (4.8, 0.82), INK, width=1.6)
    lab(f, pn, 4.1, 0.88, [("v", "i")], size=13)
    # 아래: 점 x0 에서 본 확률밀도의 시간 변화
    y1 = 240
    T(f, 30, y1 - 14, rich(["(나) 점 ", ("x", "i"), ("0", "_"), " 에서 본 |Ψ|² — 시간에 따라 한 번 솟았다 사라진다"], 13),
      size=13, anchor="start", weight="700", opacity=0.9)
    pt = Panel(30, y1, 640, 82, xmin=-0.6, xmax=12.6, ymin=-0.2, ymax=1.2)
    cv = samp(lambda t: (t, math.exp(-(t - x0) ** 2 / (2 * sg * sg))), 0.0, 12.0, 200)
    area(f, pt, cv + [(12.0, 0), (0.0, 0)], ORANGE, op=0.12)
    line(f, pt, cv, ORANGE, width=2.0)
    line(f, pt, [(-0.5, 0), (12.5, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pt, 12.45, -0.17, [("t", "i")], size=13, anchor="end", opacity=0.7, dy=4)
    for c, op, k in centers:
        line(f, pt, [(c, -0.06), (c, 0.06)], INK, width=1.1, opacity=0.6)
        lab(f, pt, c, -0.17, [("t", "i"), (k, "_")], size=12, opacity=0.7, dy=4)
    hdbl(f, pt, x0, x0 + sg, yh, INK, width=1.3)
    lab(f, pt, x0 + sg + 0.12, yh - 0.05, ["Δ", ("t", "i"), " ≈ ", ("σ", "i"), ("x", "i_"), " / ", ("v", "i")],
        size=13, anchor="start")
    cap = ("<b>그림 1</b> — 지나가는 wave packet. (가) 폭 <i>σ<sub>x</sub></i> 인 wave packet이 속력 <i>v</i> 로 점 "
           "<i>x</i><sub>0</sub> 를 지난다 (세 시각 <i>t</i><sub>1</sub> &lt; <i>t</i><sub>2</sub> &lt; "
           "<i>t</i><sub>3</sub>). (나) <i>x</i><sub>0</sub> 에 검출기를 두면, 입자가 잡힐 확률은 "
           "<i>t</i><sub>2</sub> 근처의 Δ<i>t</i> ≈ <i>σ<sub>x</sub></i>/<i>v</i> 동안만 크다. 따라서 이 Δ<i>t</i> 를 "
           "계가 눈에 띄게 변하는 데 걸리는 시간으로 볼 수 있다. wave packet이 움직이면서 넓어지는 효과(15편 "
           "「Free particle과 wave packet」)는 그리지 않았다.")
    FIGS["qm-passing-packet"] = f.render(cap)


# ---------------------------------------------------------------- qm-linewidth: lifetime 과 linewidth
def fig_linewidth():
    f = Fig("qm-linewidth", 700, 300)
    # 왼쪽: 남아 있을 확률
    T(f, 40, 24, "(가) excited state에 남아 있을 확률", size=13, anchor="start", weight="700", opacity=0.9)
    pl = Panel(40, 44, 270, 196, xmin=-0.15, xmax=4.3, ymin=-0.1, ymax=1.12)
    line(f, pl, samp(lambda t: (t, math.exp(-2 * t)), 0, 4.1, 160), ORANGE, width=2.0, dash="6 4")
    line(f, pl, samp(lambda t: (t, math.exp(-t)), 0, 4.1, 160), BLUE, width=2.2)
    line(f, pl, [(0, 0), (4.25, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pl, [(0, 0), (0, 1.1)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pl, 4.2, -0.09, [("t", "i")], size=13, anchor="end", opacity=0.7, dy=4)
    lab(f, pl, 0.08, 1.04, [("P", "i"), "(", ("t", "i"), ")"], size=12.5, anchor="start", opacity=0.75)
    lab(f, pl, -0.05, 1.0, "1", size=11.5, anchor="end", opacity=0.7, dy=4)
    e1 = math.exp(-1)
    line(f, pl, [(0, e1), (1, e1), (1, 0)], INK, width=1.1, dash="3 3", opacity=0.6)
    lab(f, pl, -0.05, e1, "1/e", size=11.5, anchor="end", opacity=0.7, dy=4)
    lab(f, pl, 1, -0.09, [("τ", "i")], size=13, color=BLUE, dy=4)
    lab(f, pl, 0.5, -0.09, [("τ", "i"), "/2"], size=11.5, color=ORANGE, dy=4)
    line(f, pl, [(0.5, -0.02), (0.5, 0.02)], ORANGE, width=1.2)
    lab(f, pl, 1.55, 0.52, [("e", "i"), ("−t/τ", "^")], size=13, color=BLUE, anchor="start")
    # 오른쪽: 에너지 분포
    T(f, 390, 24, "(나) excited state의 에너지 분포", size=13, anchor="start", weight="700", opacity=0.9)
    pr = Panel(390, 44, 290, 196, xmin=-3.2, xmax=3.2, ymin=-0.1, ymax=1.12)
    line(f, pr, samp(lambda e: (e, 0.5 / (1 + e * e)), -3.1, 3.1, 240), ORANGE, width=2.0, dash="6 4")
    cv = samp(lambda e: (e, 1 / (1 + 4 * e * e)), -3.1, 3.1, 240)
    area(f, pr, cv + [(3.1, 0), (-3.1, 0)], BLUE, op=0.10)
    line(f, pr, cv, BLUE, width=2.2)
    line(f, pr, [(-3.15, 0), (3.15, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pr, 3.1, -0.09, [("E", "i")], size=13, anchor="end", opacity=0.7, dy=4)
    line(f, pr, [(0, -0.02), (0, 1.02)], INK, width=1.0, dash="3 3", opacity=0.5)
    lab(f, pr, 0, -0.09, [("E", "i"), ("0", "_")], size=12.5, opacity=0.8, dy=4)
    hdbl(f, pr, -0.5, 0.5, 0.5, BLUE, width=1.4)
    hdbl(f, pr, -1, 1, 0.25, ORANGE, width=1.2)
    lab(f, pr, 0.62, 0.53, ["ℏ/", ("τ", "i")], size=13, color=BLUE, anchor="start")
    lab(f, pr, 1.25, 0.24, ["ℏ/(", ("τ", "i"), "/2)"], size=12, color=ORANGE, anchor="start")
    # 범례
    for k, (col, dash, txt) in enumerate([(BLUE, None, "lifetime τ"), (ORANGE, "6 4", "lifetime τ/2")]):
        y = 278
        x = 230 + k * 150
        f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"%s/>'
              % (x, y - 4, x + 30, y - 4, col, ' stroke-dasharray="%s"' % dash if dash else ""))
        T(f, x + 38, y, txt, size=12.5, anchor="start", opacity=0.85)
    cap = ("<b>그림 2</b> — lifetime과 linewidth. (가) excited state에 남아 있을 확률은 <i>e</i><sup>−<i>t</i>/<i>τ</i></sup> 로 "
           "줄어든다. <i>τ</i> 가 지나면 1/<i>e</i> ≈ 0.37이 남는다. (나) 이 상태의 에너지는 "
           "<i>E</i><sub>0</sub> 둘레에 퍼져 있고, 절반 높이에서 잰 폭이 ℏ/<i>τ</i> 다. lifetime이 절반이면(점선) "
           "폭은 두 배가 된다(주황 화살표, ℏ/(<i>τ</i>/2)). 두 곡선 아래의 넓이가 같으므로 점선의 꼭대기는 절반 높이에 있다.")
    FIGS["qm-linewidth"] = f.render(cap)


# ---------------------------------------------------------------- qm-quantum-scale-map: 양자와 고전의 경계 지도
# 점의 좌표: Problem 1.18 의 λ = h/√(3mk_BT), E_d = h²/(3md²) 로 계산한 값 (원고 풀이와 같은 상수).
#   (λ/d)² = E_d/k_BT 이므로 모든 점이 기울기 2 인 직선 위에 놓인다.
SCALE_PTS = [
    # 이름, λ/d, 글자 위치(로그 눈금으로 dx, dy), anchor
    ("우주 공간의 수소 (3 K)", 1.45e-7, (0.25, -0.6), "start"),
    ("헬륨 기체 1기압 (300 K)", 0.0212, (-0.25, 0.75), "end"),
    ("고체 속 규소 원자핵 (300 K)", 0.0917, (-0.25, 0.75), "end"),
    ("액체 헬륨 (4 K)", 2.10, (0.25, -1.6), "start"),  # d = 0.3 nm, E_d/k_B = 17.7 K → √(17.7/4)
    ("고체 속 자유 전자 (300 K)", 20.8, (-0.25, 0.75), "end"),
]


def fig_quantum_scale_map():
    f = Fig("qm-quantum-scale-map", 700, 450)
    X0, X1, Y0, Y1 = -8.0, 3.0, -16.0, 6.0
    pn = Panel(92, 16, 576, 352, xmin=X0, xmax=X1, ymin=Y0, ymax=Y1)
    # 네 칸
    area(f, pn, [(0, 0), (X1, 0), (X1, Y1), (0, Y1)], BLUE, op=0.16)
    area(f, pn, [(X0, Y0), (0, Y0), (0, 0), (X0, 0)], ORANGE, op=0.08)
    for q in ([(0, Y0), (X1, Y0), (X1, 0), (0, 0)], [(X0, 0), (0, 0), (0, Y1), (X0, Y1)]):
        area(f, pn, q, INK, op=0.04)
    # 1 근처의 흐린 띠 (경계가 아니라 어림)
    area(f, pn, [(-0.5, Y0), (0.5, Y0), (0.5, Y1), (-0.5, Y1)], INK, op=0.06)
    area(f, pn, [(X0, -1), (X1, -1), (X1, 1), (X0, 1)], INK, op=0.06)
    # 세로 점선은 "고체 속 자유 전자" 글자 자리(y ≈ 3.4~4.1)에서 끊는다
    for ya, yb in ((Y0, 3.1), (4.4, Y1)):
        line(f, pn, [(0, ya), (0, yb)], INK, width=1.0, dash="4 4", opacity=0.45)
    line(f, pn, [(X0, 0), (X1, 0)], INK, width=1.0, dash="4 4", opacity=0.45)
    # 테두리와 눈금
    line(f, pn, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], INK, width=1.0, opacity=0.35, close=True)
    for n in range(-8, 3, 2):  # 10³ 눈금은 오른쪽 끝이라 생략
        line(f, pn, [(n, Y0), (n, Y0 + 0.35)], INK, width=1.0, opacity=0.6)
        lab(f, pn, n, Y0 - 1.25, pow10(n), size=12, opacity=0.8)
    for n in range(-16, 7, 4):
        line(f, pn, [(X0, n), (X0 + 0.12, n)], INK, width=1.0, opacity=0.6)
        lab(f, pn, X0 - 0.12, n - 0.35, pow10(n), size=12, anchor="end", opacity=0.8)
    T(f, 92 + 288, 432, rich([("λ", "i"), " / ", ("d", "i"), "  (de Broglie wavelength ÷ 계의 길이)"], 13), size=13,
      opacity=0.85)
    vtext(f, 26, 16 + 176, rich([("E", "i"), ("d", "i_"), " / ", ("k", "i"), ("B", "_"), ("T", "i"),
                                 "  (갇힘 에너지 ÷ 열에너지)"], 13), size=13, opacity=0.85)
    # 칸 이름
    lab(f, pn, 2.25, 1.6, "양자적", size=15, color=BLUE, weight="700")
    lab(f, pn, -3.4, -10.2, "고전적", size=15, color=ORANGE, weight="700")
    lab(f, pn, 1.5, -9.0, "점이 올 수 없다", size=11.5, opacity=0.55)
    lab(f, pn, -4.0, 3.6, "점이 올 수 없다", size=11.5, opacity=0.55)
    lab(f, pn, -0.6, -14.8, "1 근처의 흐린 띠 →", size=11, anchor="end", opacity=0.6)
    # 직선 (λ/d)² = E_d/k_BT
    line(f, pn, [(X0, 2 * X0), (X1, 2 * X1)], INK, width=1.4, opacity=0.7)
    lab(f, pn, -7.75, -11.2, [("E", "i"), ("d", "i_"), "/", ("k", "i"), ("B", "_"), ("T", "i"), " = (", ("λ", "i"),
                             "/", ("d", "i"), ")²"], size=12.5, anchor="start", opacity=0.8)
    # 점
    for name, r, (dx, dy), anc in SCALE_PTS:
        X = math.log10(r)
        col = BLUE if X > 0 else ORANGE
        f.dot(pn, X, 2 * X, col, r=4.6)
        lab(f, pn, X + dx, 2 * X + dy, name, size=12, anchor=anc, color=INK, opacity=0.9)
    cap = ("<b>그림 3</b> — 양자와 고전의 경계 지도 (두 축 모두 로그 눈금). 가로는 길이 기준 <i>λ</i>/<i>d</i>, "
           "세로는 에너지 기준 <i>E<sub>d</sub></i>/<i>k</i><sub>B</sub><i>T</i> 다 (<i>E<sub>d</sub></i> = "
           "<i>h</i>²/3<i>md</i>²). 열평형에서는 (<i>λ</i>/<i>d</i>)² = <i>E<sub>d</sub></i>/<i>k</i><sub>B</sub><i>T</i> "
           "이므로 모든 계가 한 직선 위에 놓인다. 이 관계는 두 양의 정의에서 바로 나오므로, 왼쪽 위와 오른쪽 아래 칸에는 "
           "점이 올 수 없다. 여기서 <i>E<sub>d</sub></i> 는 길이 <i>d</i> 에 "
           "갇힌 입자의 에너지를 뜻하므로, 길이 기준과 에너지 기준은 같은 판정을 내린다. 양자와 고전 사이에는 뚜렷한 선이 "
           "없으므로 경계는 1 근처의 흐린 띠로 그렸다. 점의 값은 Problem 1.18의 식으로 계산했다 (액체 헬륨의 간격은 고체와 "
           "같은 0.3 nm로 잡았다).")
    # svglib 의 render 는 화살표(marker)가 없으면 <svg> 다음에 빈 줄을 남긴다. kramdown 은 빈 줄에서 HTML 블록을
    # 끝내므로 빈 줄을 지운다 (2026-12-09 통합 점검).
    FIGS["qm-quantum-scale-map"] = "\n".join(l for l in f.render(cap).split("\n") if l.strip())


fig_passing_packet()
fig_linewidth()
fig_quantum_scale_map()

if __name__ == "__main__":
    main(FIGS, "figs-qm10-preview.html", MANUSCRIPT, "양자역학 1 10 그림")
