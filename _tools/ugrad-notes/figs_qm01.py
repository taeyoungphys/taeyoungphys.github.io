# -*- coding: utf-8 -*-
"""양자역학 1 · 01 연산자로부터 시작하는 슈뢰딩거 방정식 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/01_QM_01_초안.md
    python figs_qm01.py ../../../documents/01_학부_노트/01_양자역학1/01_QM_01_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm01.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm01.py                                → figs-qm01-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-classical           ← 옛 qm01-classical
  신규 (2026-12-09 작성 단계)
    qm-operator-box            operator 상자 — Ψ 가 들어가 xΨ, −iħΨ′ 이 나오는 두 상자
    qm-quantization-flow       first quantization 흐름도 — 고전 H(x,p) → p̂ 치환 → Ĥ → iħ∂Ψ/∂t = ĤΨ, 화살표마다 정의/정의/postulate
    qm-planewave-phase         plane wave의 phase — e^{ikx} 의 실수부·허수부와 x 따라 도는 phase 화살표

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/01_QM_01_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-classical: 고전역학 vs 양자역학 (옛 id qm01-classical)
def fig_classical():
    f = Fig("qm-classical", 700, 250)
    V = lambda x: 0.22 * x * x
    for x0, ttl in ((20, [("고전역학 — 한 점의 위치 ", ""), ("x", "i"), "(", ("t", "i"), ")"]),
                    (370, ["양자역학 — 함수 Ψ(", ("x", "i"), ", ", ("t", "i"), ")"])):
        pn = Panel(x0, 40, 310, 190, xmin=-3.0, xmax=3.0, ymin=-0.42, ymax=2.3)
        T(f, x0 + 155, 24, rich(ttl, 14), size=14, weight="700", opacity=0.9)
        line(f, pn, samp(lambda x: (x, V(x)), -2.9, 2.9, 120), INK, width=1.3, opacity=0.4, dash="5 4")
        lab(f, pn, -2.45, V(2.75) - 0.05, [("V", "i"), "(", ("x", "i"), ")"], size=12, anchor="start", opacity=0.6)
        axis(f, pn, -2.9, 2.9)
        if x0 == 20:
            xp = 1.2
            line(f, pn, [(xp, 0), (xp, -0.18)], INK, width=1.1, opacity=0.7)
            f.dot(pn, xp, 0, ORANGE, r=7)
            arr(f, pn, (xp - 0.25, 0.32), (xp - 1.15, 0.32), ORANGE, width=2.0)
            lab(f, pn, xp - 0.7, 0.45, [("v", "i")], size=13, color=ORANGE)
            lab(f, pn, xp, -0.34, [("x", "i"), "(", ("t", "i"), ")"], size=13, color=ORANGE, weight="600")
            lab(f, pn, 0, 1.55, ["처음 위치와 속도 → ", ("x", "i"), "(", ("t", "i"), ")"], size=12, opacity=0.85)
        else:
            rho = lambda x: 1.45 * math.exp(-(x - 0.5) ** 2 / (2 * 0.62 ** 2))
            cv = samp(lambda x: (x, rho(x)), -2.6, 2.9, 160)
            area(f, pn, cv + [(2.9, 0), (-2.6, 0)], BLUE, op=0.18)
            line(f, pn, cv, BLUE, width=2.2)
            lab(f, pn, 1.25, 1.35, ["|Ψ(", ("x", "i"), ", ", ("t", "i"), ")|²"], size=13, color=BLUE, anchor="start",
                weight="600")
            lab(f, pn, 0, 1.95, ["처음 함수 Ψ(", ("x", "i"), ", 0) → Ψ(", ("x", "i"), ", ", ("t", "i"), ")"],
                size=12, opacity=0.85)
    cap = ("<b>그림 1</b> — 같은 퍼텐셜 <i>V</i>(<i>x</i>) 속의 같은 입자를 두 이론이 다르게 다룬다. "
           "고전역학에서는 한 점의 위치 <i>x</i>(<i>t</i>) 를 구한다(왼쪽). 양자역학에서는 "
           "<i>x</i> 전체에 걸쳐 값을 갖는 wave function Ψ(<i>x</i>, <i>t</i>) 를 구한다(오른쪽). Ψ 는 복소수이므로 "
           "오른쪽에는 그 크기의 제곱 |Ψ|² 을 그렸고, |Ψ|² 의 뜻은 02편에서 살펴본다.")
    FIGS["qm-classical"] = f.render(cap)


# ---------------------------------------------------------------- 이 편에서만 쓰는 도우미
from figs import box  # noqa: E402  (figs.py 의 화면 좌표 상자. figs.py 는 고치지 않는다)


def hat(s, st="i"):
    """모자 쓴 글자 조각 — x̂, p̂, Ĥ. 라틴 글자는 결합 문자(U+0302)로 얹는다
    (figs.rich 의 'h' 스타일은 기울임 글자 뒤에서 다음 글자와 겹친다).
    블로그 본문 글꼴(Inter)에서는 모자가 글자 옆으로 밀리므로 이 글자만 명조로 쓴다."""
    return [('<tspan font-family="Georgia, serif">%s</tspan>' % (s + "\u0302"), st)]


def harrow(f, x1, y1, x2, y2, color, width=1.8, dash=None):
    arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (x1, y1, x2, y2), color, width=width, dash=dash)


# ---------------------------------------------------------------- qm-operator-box: operator는 함수를 받아 함수를 내놓는다
def fig_operator_box():
    f = Fig("qm-operator-box", 700, 336)
    psi = lambda x: math.exp(-(x - 0.35) ** 2 / 0.9)
    dpsi = lambda x: -2 * (x - 0.35) / 0.9 * psi(x)
    I = lambda s: (s, "i")
    rows = [
        (40, BLUE, hat("x") + [" = ", I("x")], [I("x"), " 를 곱한다"],
         lambda x: x * psi(x), hat("x") + ["Ψ = ", I("x"), "Ψ(", I("x"), ")"], None),
        (178, ORANGE, hat("p") + [" = −", I("i"), "ℏ ∂/∂", I("x")], [I("x"), " 로 미분하고 −", I("i"), "ℏ 를 곱한다"],
         dpsi, hat("p") + ["Ψ = −", I("i"), "ℏ Ψ′(", I("x"), ")"], ["곡선은 Ψ′. 여기에 −", I("i"), "ℏ 를 곱한다"]),
    ]
    T(f, 105, 22, "들어가는 함수", size=12.5, weight="700", opacity=0.75)
    T(f, 350, 22, "operator", size=12.5, weight="700", opacity=0.75)
    T(f, 595, 22, "나오는 함수", size=12.5, weight="700", opacity=0.75)
    for y0, col, name, rule, out, outlab, note in rows:
        pin = Panel(20, y0, 170, 96, xmin=-2.4, xmax=2.6, ymin=-1.35, ymax=1.35)
        pout = Panel(510, y0, 170, 96, xmin=-2.4, xmax=2.6, ymin=-1.35, ymax=1.35)
        # 들어가는 함수 Ψ(x)
        axis(f, pin, -2.3, 2.5)
        line(f, pin, samp(lambda x: (x, psi(x)), -2.3, 2.5, 120), INK, width=2.0, opacity=0.9)
        lab(f, pin, 1.35, 0.95, ["Ψ(", I("x"), ")"], size=13, anchor="start", weight="600")
        # 상자
        box(f, 262, y0 + 14, 176, 68, col, fill_op=0.08)
        T(f, 350, y0 + 42, rich(name, 15), size=15, color=col, weight="700")
        T(f, 350, y0 + 66, rich(rule, 11.5), size=11.5, color=col, opacity=0.95)
        harrow(f, 196, y0 + 48, 258, y0 + 48, INK, width=1.6)
        harrow(f, 442, y0 + 48, 504, y0 + 48, col, width=1.8)
        # 나오는 함수
        axis(f, pout, -2.3, 2.5)
        line(f, pout, samp(lambda x: (x, out(x)), -2.3, 2.5, 160), col, width=2.0)
        lab(f, pout, 0.05, -1.62, outlab, size=12.5, color=col, weight="600")
        if note:
            lab(f, pout, 0.05, -2.05, note, size=10.5, color=col, opacity=0.8)
    T(f, 350, 328, "operator는 함수를 통째로 받아 다른 함수를 내놓는다",
      size=12.5, weight="600", opacity=0.85)
    cap = ("<b>그림 2</b> — operator는 함수를 받아 다른 함수를 내놓는 규칙이다. 같은 함수 Ψ(<i>x</i>)(왼쪽)를 "
           "넣어도 위치 operator <i>x̂</i> 는 <i>x</i> 를 곱한 함수를(위), 운동량 operator <i>p̂</i> 는 기울기 "
           "Ψ′(<i>x</i>) 에 −<i>i</i>ℏ 를 곱한 함수를(아래) 내놓는다. 여기서는 Ψ 를 실수 함수로 그렸으므로, "
           "−<i>i</i>ℏ 를 곱한 결과는 순허수가 되어 실수 축 하나로는 그릴 수 없다. 그래서 아래 오른쪽에는 Ψ′ 만 그렸다.")
    FIGS["qm-operator-box"] = f.render(cap)


# ---------------------------------------------------------------- qm-planewave-phase: plane wave의 phase와 운동량
def fig_planewave_phase():
    f = Fig("qm-planewave-phase", 700, 356)
    I = lambda s: (s, "i")
    T(f, 270, 20, rich(["Plane wave Ψ = e", ("ikx", "i^")], 14), size=14, weight="700",
      opacity=0.9)
    # 범례
    f.raw('<line x1="430" y1="15" x2="452" y2="15" stroke="%s" stroke-width="2.2"/>' % BLUE)
    T(f, 456, 19, rich(["Re Ψ = cos ", I("kx")], 11.5), size=11.5, anchor="start", color=BLUE)
    f.raw('<line x1="560" y1="15" x2="582" y2="15" stroke="%s" stroke-width="2.0" stroke-dasharray="5 4"/>'
          % ORANGE)
    T(f, 586, 19, rich(["Im Ψ = sin ", I("kx")], 11.5), size=11.5, anchor="start", color=ORANGE)
    rows = [(40, 1, "(가)", ["파장 ", I("λ")], [I("p"), " = ℏ", I("k"), " = ", I("h"), "/", I("λ")]),
            (194, 2, "(나)", ["파장 ", I("λ"), "/2"], ["운동량 2배"])]
    for y0, mult, tag, wl, pv in rows:
        k = 2 * math.pi * mult       # x 의 단위는 (가) 의 파장 λ
        pn = Panel(40, y0 + 36, 450, 104, xmin=0, xmax=2.08, ymin=-1.75, ymax=1.3)
        T(f, 2, y0 + 16, tag, size=13, anchor="start", weight="700", opacity=0.85)
        # phase 화살표 띠
        n = 16
        for j in range(n + 1):
            xs = 2.0 * j / n
            cx, cy = pn.sx(xs), y0 + 12
            th = k * xs
            f.raw('<circle cx="%.1f" cy="%.1f" r="10" fill="none" stroke="currentColor" stroke-width="0.8" '
                  'opacity="0.35"/>' % (cx, cy))
            ex, ey = cx + 9.5 * math.cos(th), cy - 9.5 * math.sin(th)
            f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.4" '
                  'marker-end="url(#%s)"/>' % (cx, cy, ex, ey, AQUA, f._marker(AQUA)))
        # 실수부·허수부
        axis(f, pn, 0, 2.06)
        line(f, pn, samp(lambda x: (x, math.cos(k * x)), 0, 2.0, 240), BLUE, width=2.2)
        line(f, pn, samp(lambda x: (x, math.sin(k * x)), 0, 2.0, 240), ORANGE, width=2.0, dash="5 4")
        # 한 파장 표시
        lam = 1.0 / mult
        for xx in (0, lam):
            line(f, pn, [(xx, -1.18), (xx, -1.42)], INK, width=1.0, opacity=0.6)
        line(f, pn, [(0, -1.3), (lam, -1.3)], INK, width=1.0, opacity=0.6)
        lab(f, pn, lam / 2, -1.68, wl, size=11.5, opacity=0.8)
        # 오른쪽 설명
        T(f, 512, y0 + 30, rich(["phase ", I("kx"), " 가 한 파장마다"], 12.5), size=12.5, anchor="start")
        T(f, 512, y0 + 48, "한 바퀴 돈다", size=12.5, anchor="start")
        T(f, 512, y0 + 76, rich(["돌아가는 빠르기 ", I("k"), " = 2π/", I("λ")] if mult == 1 else
                                [I("k"), " 가 두 배 → 두 배 빨리 돈다"], 12.5), size=12.5, anchor="start",
          color=AQUA, weight="600")
        T(f, 512, y0 + 102, rich(pv, 13.5), size=13.5, anchor="start", color=AQUA, weight="700")
    T(f, 350, 350, rich(hat("p") + [" 를 걸면 phase가 ", I("x"), " 를 따라 도는 빠르기 ", I("k"),
                         " 에 ℏ 를 곱한 값 ℏ", I("k"), " 가 나온다"], 13), size=13, weight="600", opacity=0.85)
    cap = ("<b>그림 3</b> — plane wave e<sup><i>ikx</i></sup> 의 실수부(파랑)와 허수부(주황 점선). 위의 작은 원은 "
           "각 점에서 복소수 Ψ 를 화살표로 그린 것이다. 크기는 어디서나 1이고, 방향(phase <i>kx</i>)만 "
           "<i>x</i> 를 따라 반시계 방향으로 돈다. 파장이 절반인 (나)에서는 phase가 두 배 빨리 돌고, "
           "de Broglie relation에 따라 운동량도 두 배이다. 운동량 operator <i>p̂</i> 를 걸면 이 빠르기 <i>k</i> 에 "
           "ℏ 를 곱한 값이 나온다. (출발점 ③에서 시간 인자 e<sup>−<i>iωt</i></sup> 를 붙이면 이 모양이 오른쪽으로 움직인다.)")
    FIGS["qm-planewave-phase"] = f.render(cap)


# ---------------------------------------------------------------- qm-quantization-flow: 정의 둘, postulate 하나
def fig_quantization_flow():
    f = Fig("qm-quantization-flow", 700, 400)
    I = lambda s: (s, "i")
    T(f, 150, 22, "고전역학", size=14, weight="700", opacity=0.85)
    T(f, 520, 22, "양자역학", size=14, weight="700", opacity=0.85)
    # 1행 — 위치·운동량
    box(f, 40, 38, 220, 56, INK, fill_op=0.04, width=1.3)
    T(f, 150, 62, rich(["위치 ", I("x"), ",  운동량 ", I("p")], 14), size=14)
    T(f, 150, 82, "수", size=11.5, opacity=0.7)
    box(f, 390, 38, 260, 56, BLUE, fill_op=0.08)
    T(f, 520, 62, rich(hat("x") + [" = ", I("x"), ",   "] + hat("p") + [" = −", I("i"), "ℏ ∂/∂", I("x")], 14),
      size=14, color=BLUE, weight="600")
    T(f, 520, 82, "operator", size=11.5, color=BLUE, opacity=0.8)
    harrow(f, 264, 66, 386, 66, BLUE, width=2.0)
    T(f, 325, 58, "① 정의", size=12.5, color=BLUE, weight="700")
    # 2행 — 에너지
    box(f, 40, 140, 220, 56, INK, fill_op=0.04, width=1.3)
    T(f, 150, 164, rich([I("H"), "(", I("x"), ", ", I("p"), ") = ", I("p"), ("2", "^"), "/2", I("m"),
                         " + ", I("V"), "(", I("x"), ")"], 14), size=14)
    T(f, 150, 184, "에너지를 나타내는 Hamiltonian", size=11.5, opacity=0.7)
    box(f, 390, 140, 260, 56, BLUE, fill_op=0.08)
    T(f, 520, 164, rich(hat("H") + [" = −(ℏ", ("2", "^"), "/2", I("m"), ") ∂", ("2", "^"), "/∂", I("x"),
                                    ("2", "^"), " + ", I("V"), "(", I("x"), ")"], 14), size=14, color=BLUE,
      weight="600")
    T(f, 520, 184, "Hamiltonian operator", size=11.5, color=BLUE, opacity=0.8)
    harrow(f, 264, 168, 386, 168, BLUE, width=2.0)
    T(f, 325, 160, "② 정의", size=12.5, color=BLUE, weight="700")
    T(f, 325, 186, rich([I("p"), " 를 "] + hat("p") + [" 로"], 11.5), size=11.5, color=BLUE, opacity=0.9)
    T(f, 325, 205, "first quantization", size=11.5, color=BLUE, opacity=0.9, weight="600")
    harrow(f, 610, 96, 610, 136, BLUE, width=1.3, dash="4 3")
    T(f, 618, 121, rich(hat("p") + [" 를 넣는다"], 11), size=11, anchor="start", color=BLUE,
      opacity=0.85)
    # 3행 — 시간 변화의 규칙
    box(f, 40, 262, 220, 70, INK, fill_op=0.04, width=1.3)
    T(f, 150, 290, rich([I("m"), " ", I("d"), ("2", "^"), I("x"), "/", I("dt"), ("2", "^"), " = −∂", I("V"),
                         "/∂", I("x")], 14), size=14)
    T(f, 150, 312, "Newton 법칙 — 이것도 따로 받아들인다", size=11.5, opacity=0.7)
    box(f, 390, 262, 260, 70, ORANGE, fill_op=0.10, width=1.8)
    T(f, 520, 290, rich([I("i"), "ℏ ∂Ψ/∂", I("t"), " = "] + hat("H") + ["Ψ"], 16), size=16, color=ORANGE,
      weight="700")
    T(f, 520, 314, "시간 변화의 규칙", size=11.5, color=ORANGE, opacity=0.9)
    harrow(f, 520, 198, 520, 258, ORANGE, width=2.2)
    T(f, 530, 226, "③ postulate", size=12.5, color=ORANGE, weight="700", anchor="start")
    T(f, 530, 243, "새로 받아들이는 규칙", size=11, color=ORANGE, anchor="start", opacity=0.9)
    f.raw('<line x1="264" y1="297" x2="386" y2="297" stroke="currentColor" stroke-width="1.1" '
          'stroke-dasharray="3 4" opacity="0.45"/>')
    T(f, 325, 289, "같은 역할", size=11, opacity=0.6)
    T(f, 520, 362, rich(["①②③ → ", I("i"), "ℏ ∂Ψ/∂", I("t"), " = −(ℏ", ("2", "^"), "/2", I("m"), ") ∂",
                         ("2", "^"), "Ψ/∂", I("x"), ("2", "^"), " + ", I("V"), "Ψ"], 13.5), size=13.5,
      weight="600")
    T(f, 520, 384, "Schrödinger equation", size=12.5, weight="700", opacity=0.85)
    cap = ("<b>그림 4</b> — Schrödinger equation을 세우는 세 단계. ①과 ②(파랑)는 고전역학의 양을 무엇으로 "
           "<b>나타낼지</b> 정하는 정의이다. ②의 치환을 first quantization이라고 부른다. ③(주황)은 wave function이 "
           "시간에 따라 <b>어떻게 바뀌는지</b>를 정하는 postulate이며, 고전역학에서 Newton 법칙을 따로 받아들이는 것과 "
           "같은 역할을 한다. 정의 두 개만으로는 방정식이 나오지 않는다.")
    FIGS["qm-quantization-flow"] = f.render(cap)


fig_classical()
fig_operator_box()
fig_planewave_phase()
fig_quantization_flow()

if __name__ == "__main__":
    main(FIGS, "figs-qm01-preview.html", MANUSCRIPT, "양자역학 1 01 그림")
