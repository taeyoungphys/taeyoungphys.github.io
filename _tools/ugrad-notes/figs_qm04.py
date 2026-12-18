# -*- coding: utf-8 -*-
"""양자역학 1 · 04 앙상블 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/04_QM_04_초안.md
    python figs_qm04.py ../../../documents/01_학부_노트/01_양자역학1/04_QM_04_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm04.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm04.py                                → figs-qm04-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-sho-classical       ← 옛 qm02-sho
    qm-ensemble            ← 옛 qm04-ensemble
  신규 (2026-12-09 작성 단계)
    qm-repeat-vs-ensemble      그림 1. 곧바로 거듭 재기 / 잴 때마다 다시 준비 / 같은 상태 병 여러 개
    qm-pure-mixed              그림 3. pure 와 mixed — 모든 병에 같은 Ψ vs 병마다 다른 상태가 비율 pₖ 로
    qm-stat-ensembles          그림 4. 세 ensemble — 단열벽(N,V,E) / heat reservoir(N,V,T) / 열·입자 reservoir(μ,V,T)
    qm-bottle-hist             그림 5. 예제 1.B — 병 n = 10·100·10,000 개의 히스토그램과 평균 (03편 qm-sample-hist 와 색·표본 수를 맞춤)
  원고 안 순서: 1 qm-repeat-vs-ensemble, 2 qm-ensemble, 3 qm-pure-mixed, 4 qm-stat-ensembles,
               5 qm-bottle-hist, 6 qm-sho-classical

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/04_QM_04_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-sho-classical: 고전 harmonic oscillator 의 확률밀도 (Problem 1.11) (옛 id qm02-sho)
def fig_sho_classical():
    f = Fig("qm-sho-classical", 700, 280)
    Aa = 1.0
    pv = Panel(20, 30, 300, 220, xmin=-1.7, xmax=1.7, ymin=-0.25, ymax=1.6)
    T(f, 170, 20, rich(["퍼텐셜 ", ("V", "i"), " = ", ("kx", "i"), "²/2 와 에너지 ", ("E", "i")], 13), size=13,
      weight="700", opacity=0.9)
    line(f, pv, samp(lambda x: (x, x * x), -1.25, 1.25, 100), INK, width=1.6, opacity=0.8)
    E = 1.0
    line(f, pv, [(-1.6, E), (1.6, E)], ORANGE, width=1.6)
    lab(f, pv, 1.62, E + 0.06, [("E", "i")], size=13, color=ORANGE, anchor="end", weight="600")
    for xx, nm in ((-Aa, "−A"), (Aa, "+A")):
        line(f, pv, [(xx, 0), (xx, E)], INK, width=1.2, dash="4 3", opacity=0.7)
        lab(f, pv, xx, -0.18, [nm[0], (nm[1], "i")], size=12.5, weight="600")
    axis(f, pv, -1.6, 1.6)
    f.dot(pv, 0.55, E, ORANGE, r=5)
    arr(f, pv, (0.42, E + 0.12), (0.05, E + 0.12), ORANGE, width=1.6)
    lab(f, pv, 0, 1.33, "되돌이점에서 멈췄다가 돌아온다", size=11.5, opacity=0.85)
    pn = Panel(370, 30, 310, 220, xmin=-1.6, xmax=1.6, ymin=-0.25, ymax=1.75)
    T(f, 525, 20, rich(["확률밀도 ρ(", ("x", "i"), ")"], 13), size=13, weight="700", opacity=0.9)
    rho = lambda x: 1 / (math.pi * math.sqrt(Aa * Aa - x * x))
    cv = samp(lambda x: (x, min(rho(x), 1.62)), -0.9935, 0.9935, 240)
    area(f, pn, cv + [(0.9935, 0), (-0.9935, 0)], BLUE, op=0.16)
    line(f, pn, cv, BLUE, width=2.2)
    for xx, nm in ((-Aa, "−A"), (Aa, "+A")):
        line(f, pn, [(xx, 0), (xx, 1.65)], INK, width=1.1, dash="4 3", opacity=0.6)
        lab(f, pn, xx, -0.18, [nm[0], (nm[1], "i")], size=12.5, weight="600")
    axis(f, pn, -1.5, 1.5)
    line(f, pn, [(0, 0), (0, 1 / math.pi)], INK, width=1.0, dash="3 3", opacity=0.6)
    lab(f, pn, 0.05, 1 / math.pi + 0.1, ["1/(π", ("A", "i"), ")"], size=12, anchor="start", opacity=0.85)
    lab(f, pn, 0, 1.1, ["가장자리에서 크다"], size=12, opacity=0.85)
    cap = ("<b>그림 6</b> — 고전 harmonic oscillator. 왼쪽: 에너지 <i>E</i> 인 입자는 두 되돌이점 ±<i>A</i> 사이를 오간다. "
           "오른쪽: 무작위 시각에 찍은 위치의 확률밀도 <i>ρ</i>(<i>x</i>) = 1/(π√(<i>A</i>² − <i>x</i>²)). "
           "입자는 되돌이점 근처에서 느려져 오래 머무르므로 그곳의 확률밀도가 크고, 가장 빠르게 지나가는 가운데(<i>x</i> = 0)에서 "
           "확률밀도가 가장 작다.")
    FIGS["qm-sho-classical"] = f.render(cap)


# ---------------------------------------------------------------- qm-ensemble: 같은 계를 거듭 재기 vs ensemble (옛 id qm04-ensemble)
def fig_ensemble():
    f = Fig("qm-ensemble", 700, 280)
    # (가) 한 입자를 거듭 잰다
    pa = Panel(30, 48, 290, 180, xmin=0, xmax=9.2, ymin=-3.3, ymax=3.0)
    T(f, 175, 24, "(가) 한 입자를 곧바로 거듭 잰다", size=13.5, weight="700", opacity=0.9)
    line(f, pa, [(0.3, -3.0), (9.0, -3.0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pa, [(0.3, -3.0), (0.3, 2.9)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pa, 8.9, -2.75, "측정 순서", size=11.5, anchor="end", opacity=0.7)
    lab(f, pa, 0.5, 2.6, ["측정값 ", ("x", "i")], size=11.5, anchor="start", opacity=0.7)
    xv = 0.9
    line(f, pa, [(0.3, xv), (8.6, xv)], INK, width=1.0, dash="3 3", opacity=0.35)
    for k in range(1, 9):
        f.dot(pa, k, xv, ORANGE if k == 1 else INK, r=5 if k == 1 else 4)
        lab(f, pa, k, -3.0, str(k), size=10.5, opacity=0.55, dy=14)
    lab(f, pa, 1.0, xv + 0.75, "첫 결과는 무작위", size=11.5, color=ORANGE, anchor="start", weight="600")
    lab(f, pa, 4.8, xv - 1.0, "그다음부터는 같은 값", size=11.5, opacity=0.8)
    lab(f, pa, 4.8, xv - 1.55, "(collapse한 wave function을 다시 잰 값)", size=11, opacity=0.65)
    # (나) 똑같이 준비한 입자 여러 개를 한 번씩
    pb = Panel(380, 48, 300, 180, xmin=-3.6, xmax=3.9, ymin=-0.07, ymax=0.47)
    T(f, 530, 24, "(나) 똑같이 준비한 입자 여러 개를 한 번씩", size=13.5, weight="700", opacity=0.9)
    rng = random.Random(11)
    N, w = 800, 0.3
    cnt = {}
    for _ in range(N):
        x = rng.gauss(-0.9, 0.75) if rng.random() < 0.62 else rng.gauss(1.6, 0.55)
        b = math.floor(x / w)
        cnt[b] = cnt.get(b, 0) + 1
    for b, n in cnt.items():
        x0, x1, h = b * w, (b + 1) * w, n / (N * w)
        if x0 < -3.5 or x1 > 3.8:
            continue
        line(f, pb, [(x0, 0), (x0, h), (x1, h), (x1, 0)], INK, width=0.8, opacity=0.5, fill=INK, fill_op=0.13,
             close=True)
    cv = samp(lambda x: (x, rho_mix(x)), -3.5, 3.8, 240)
    line(f, pb, cv, BLUE, width=2.2)
    axis(f, pb, -3.5, 3.8)
    mu = 0.62 * (-0.9) + 0.38 * 1.6
    line(f, pb, [(mu, 0), (mu, 0.42)], ORANGE, width=1.6, dash="5 4")
    lab(f, pb, mu + 0.12, 0.43, ["⟨", ("x", "i"), "⟩"], size=12.5, color=ORANGE, anchor="start", weight="600")
    lab(f, pb, 2.6, 0.30, ["|Ψ|²"], size=13, color=BLUE, anchor="start", weight="600")
    lab(f, pb, -3.5, 0.43, "막대: 측정값", size=11, anchor="start", opacity=0.7)
    lab(f, pb, -3.5, 0.395, "800 개의 분포", size=11, anchor="start", opacity=0.7)
    cap = ("<b>그림 2</b> — expectation value는 어떤 평균인가. (가) 한 입자를 곧바로 거듭 재면 첫 결과만 무작위로 나온다. 그 뒤로는 "
           "collapse한 wave function을 다시 재는 것이므로 같은 값이 되풀이되고, 이 평균은 ⟨<i>x</i>⟩ 가 아니다. "
           "(나) 같은 상태 Ψ 로 준비한 입자 여러 개를 한 번씩 재면 결과의 분포(막대)가 |Ψ|² 을 따르고, "
           "그 평균이 ⟨<i>x</i>⟩ 로 다가간다. 주황 점선은 이론값 ⟨<i>x</i>⟩ 이며, 800 개의 평균은 이 값과 거의 같다. "
           "(모의 실험: 측정값 800 개를 |Ψ|² 에서 무작위로 뽑았다.)")
    FIGS["qm-ensemble"] = f.render(cap)


# ---------------------------------------------------------------- 이 편 전용 도우미 (화면 좌표)
def _rect(f, x, y, w, h, color=INK, fill_op=0.0, width=1.3, rx=6, dash=None, opacity=1.0, fill=None):
    ds = ' stroke-dasharray="%s"' % dash if dash else ""
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" fill-opacity="%.2f" '
          'stroke="%s" stroke-width="%.1f" opacity="%.2f"%s/>'
          % (x, y, w, h, rx, fill or color, fill_op, color, width, opacity, ds))


def _circ(f, x, y, r, color, opacity=1.0):
    f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>' % (x, y, r, color, opacity))


def _poly(f, pts, color, width=1.6, opacity=1.0):
    f.raw('<polyline points="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round" '
          'fill="none" opacity="%.2f"/>' % (" ".join("%.1f,%.1f" % p for p in pts), color, width, opacity))


def _bottle(f, cx, by, w=34, h=44, color=INK, shape=None, shape_color=BLUE, label=None, label_color=BLUE):
    """병 하나. (cx, by) 는 병 바닥 가운데. shape(u) (u ∈ [−1, 1] → 0~1) 를 주면 병 안에 |ψ|² 개형을 그린다."""
    _rect(f, cx - w / 2, by - h, w, h, color, fill_op=0.05, width=1.2, rx=7, opacity=0.75)
    _rect(f, cx - 6, by - h - 8, 12, 9, color, fill_op=0.05, width=1.1, rx=2, opacity=0.75)
    if shape is not None:
        base, top = by - 7, by - h + 9
        pts = [(cx + (w / 2 - 5) * u, base - (base - top) * shape(u)) for u in [k / 30 - 1 for k in range(61)]]
        _poly(f, [(cx - w / 2 + 4, base), (cx + w / 2 - 4, base)], color, width=0.8, opacity=0.4)
        _poly(f, pts, shape_color, width=1.6)
    if label is not None:
        T(f, cx, by - h / 2 + 5, label, size=14, color=label_color, weight="600")


def _step(f, x, y, w, h, top, bottom, color=INK, op=0.06):
    _rect(f, x, y, w, h, color, fill_op=op, width=1.2, rx=6)
    T(f, x + w / 2, y + 17, top, size=11.5, color=color, weight="600")
    T(f, x + w / 2, y + 34, bottom, size=12.5, color=color, weight="600")


def _harrow(f, x0, x1, y, color=INK):
    arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (x0, y, x1, y), color, width=1.3, opacity=0.7)


def _harrow2(f, x0, x1, y, color=INK):
    """양쪽 머리 화살표 — 드나드는 것을 나타낸다."""
    m = (x0 + x1) / 2
    arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (m, y, x0, y), color, width=1.5)
    arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (m, y, x1, y), color, width=1.5)


def _mix_shape(u):      # 두 봉우리 — qm-ensemble 의 |Ψ|² 와 같은 꼴
    return rho_mix(3.0 * u + 0.15) / 0.36


def _left_shape(u):
    return math.exp(-((u + 0.35) / 0.28) ** 2)


def _right_shape(u):
    return math.exp(-((u - 0.4) / 0.22) ** 2)


def _wide_shape(u):
    return 0.55 * math.exp(-(u / 0.55) ** 2)


# ---------------------------------------------------------------- qm-repeat-vs-ensemble: 곧바로 거듭 재기 / 다시 준비해서 재기 / ensemble
def fig_repeat_vs_ensemble():
    f = Fig("qm-repeat-vs-ensemble", 700, 360)
    xi = lambda k: [("x", "i"), (str(k), "_")]
    rows = [(18, "(가) 한 계를 곧바로 거듭 잰다"), (128, "(나) 한 계를, 잴 때마다 다시 준비해서 잰다"),
            (238, "(다) 똑같이 준비한 계 여러 개를 한 번씩 잰다")]
    for y, t in rows:
        T(f, 14, y + 4, t, size=13, anchor="start", weight="700", opacity=0.9)
    # (가)
    y = 34
    _step(f, 14, y, 64, 44, "준비", rich(["Ψ"], 12.5), BLUE, op=0.10)
    xs = [104, 194, 284, 374]
    _harrow(f, 80, xs[0] - 4, y + 22)
    for k, x in enumerate(xs):
        _step(f, x, y, 72, 44, "잰다", rich([("C", "i")], 12.5), ORANGE if k == 0 else INK, op=0.08)
        if k < len(xs) - 1:
            _harrow(f, x + 74, xs[k + 1] - 4, y + 22)
    T(f, 462, y + 27, "…", size=14, opacity=0.7)
    T(f, 486, y + 15, rich(["결과 ", ("C", "i"), ", ", ("C", "i"), ", ", ("C", "i"), ", … → 평균 ", ("C", "i")], 12),
      size=12, anchor="start", opacity=0.9)
    T(f, 486, y + 34, rich(["⟨", ("x", "i"), "⟩ 가 아니다"], 12), size=12, anchor="start", color=ORANGE,
      weight="600")
    # (나)
    y = 144
    x = 14
    for k in range(1, 4):
        _step(f, x, y, 64, 44, "준비", rich(["Ψ"], 12.5), BLUE, op=0.10)
        _harrow(f, x + 66, x + 82, y + 22)
        _step(f, x + 84, y, 64, 44, "잰다", rich(xi(k), 12.5), INK)
        if k < 3:
            _harrow(f, x + 150, x + 166, y + 22)
        x += 168
    T(f, 518, y + 27, "…", size=14, opacity=0.7)
    T(f, 540, y + 15, rich(["결과 ", ("x", "i"), ("1", "_"), ", ", ("x", "i"), ("2", "_"), ", ", ("x", "i"),
                            ("3", "_"), ", …"], 12), size=12, anchor="start", opacity=0.9)
    T(f, 540, y + 34, rich(["분포가 |Ψ|² 을 따른다"], 12), size=12, anchor="start", color=AQUA, weight="600")
    # (다)
    by = 306
    bx = [40 + 52 * k for k in range(8)]
    for k, cx in enumerate(bx):
        _bottle(f, cx, by, label="Ψ")
        T(f, cx, by + 20, rich(xi(k + 1) if k < 7 else [("x", "i"), ("n", "_i")], 12), size=12, opacity=0.9)
    T(f, 540, by - 34, rich(["결과 ", ("x", "i"), ("1", "_"), ", …, ", ("x", "i"), ("n", "_i")], 12), size=12,
      anchor="start", opacity=0.9)
    T(f, 540, by - 15, rich(["분포가 |Ψ|² 을 따른다"], 12), size=12, anchor="start", color=AQUA, weight="600")
    # (나) = (다)
    arrow(f, "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (668, 166, 688, 200, 688, 250, 668, 284), AQUA,
          width=1.4)
    arrow(f, "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (668, 284, 688, 250, 688, 200, 668, 166), AQUA,
          width=1.4)
    T(f, 622, 230, "같은 통계", size=12, color=AQUA, weight="700")
    T(f, 622, 246, "(둘 다 ensemble)", size=11, color=AQUA, opacity=0.85)
    cap = ("<b>그림 1</b> — ⟨<i>x</i>⟩ 를 얻으려고 위치를 재는 세 가지 방법. (가) 측정한 뒤 곧바로 다시 재면 collapse한 "
           "wave function을 다시 재는 것이므로 첫 결과 <i>C</i> 가 되풀이된다. 이 평균은 ⟨<i>x</i>⟩ 가 아니다. (나) 잴 때마다 "
           "계를 같은 절차로 상태 Ψ 에 다시 준비하면 결과가 매번 새로 흩어지고, 그 분포가 |Ψ|² 을 따른다. (다) 같은 절차로 "
           "준비한 계 <i>n</i> 개를 한 번씩 재도 같은 분포를 얻는다. 따라서 (나)와 (다)는 통계가 같고, expectation value는 "
           "이 두 방법으로 얻는 평균을 뜻한다.")
    FIGS["qm-repeat-vs-ensemble"] = f.render(cap)


# ---------------------------------------------------------------- qm-pure-mixed: pure ensemble 과 mixed ensemble
def fig_pure_mixed():
    f = Fig("qm-pure-mixed", 700, 330)
    f._marker(INK)   # 화살표가 없으면 svglib 가 빈 줄을 남겨 마크다운 HTML 블록이 끊긴다. 쓰지 않는 표식 하나로 막는다
    T(f, 170, 22, "(가) Pure ensemble", size=13.5, weight="700", opacity=0.9)
    T(f, 170, 40, "모든 병이 같은 상태 Ψ", size=12, opacity=0.75)
    T(f, 530, 22, "(나) Mixed ensemble", size=13.5, weight="700", opacity=0.9)
    T(f, 530, 40, rich(["병마다 상태가 다르다 — ", ("ψ", "i"), ("k", "_i"), " 가 비율 ", ("p", "i"), ("k", "_i"),
                        " 로"], 12), size=12, opacity=0.75)
    cols = [62, 116, 170, 224, 278]
    rows = [118, 188]
    for by in rows:
        for cx in cols:
            _bottle(f, cx, by, w=40, h=50, shape=_mix_shape, shape_color=BLUE)
    mix = [0, 1, 0, 2, 1, 0, 1, 0, 0, 2]   # ψ1: 5, ψ2: 3, ψ3: 2  → p = 1/2, 3/10, 1/5
    shapes = [(_left_shape, BLUE), (_right_shape, ORANGE), (_wide_shape, AQUA)]
    k = 0
    for by in rows:
        for cx in cols:
            sh, col = shapes[mix[k]]
            _bottle(f, cx + 360, by, w=40, h=50, shape=sh, shape_color=col)
            k += 1
    # 범례·설명
    T(f, 170, 228, rich(["측정값의 분포 = |Ψ|²"], 12.5), size=12.5, opacity=0.9)
    T(f, 170, 250, "확률은 양자역학의 indeterminacy에서만 생긴다", size=12, opacity=0.75)
    lg = [(BLUE, ["ψ", ("1", "_"), " : ", ("p", "i"), ("1", "_"), " = 1/2"]),
          (ORANGE, ["ψ", ("2", "_"), " : ", ("p", "i"), ("2", "_"), " = 3/10"]),
          (AQUA, ["ψ", ("3", "_"), " : ", ("p", "i"), ("3", "_"), " = 1/5"])]
    for j, (col, segs) in enumerate(lg):
        x0, y0 = (430 + 120 * (j % 2), 214 + 18 * (j // 2))
        _poly(f, [(x0, y0), (x0 + 16, y0)], col, width=2.4)
        T(f, x0 + 21, y0 + 4, rich(segs, 12), size=12, anchor="start", color=col, weight="600")
    T(f, 530, 256, "어느 상태인지 모르는 확률 × indeterminacy", size=12, opacity=0.75)
    _poly(f, [(350, 14), (350, 262)], INK, width=1.0, opacity=0.25)
    T(f, 350, 292, rich(["비율 ", ("p", "i"), ("k", "_i"), " 로 섞은 mixed ensemble은 (ψ", ("1", "_"), " + ψ", ("2", "_"),
                         ")/√2 같은 superposition 상태와 다르다"], 12), size=12, opacity=0.85)
    T(f, 350, 312, "(superposition 상태로 만든 ensemble은 pure ensemble이다. 둘의 차이는 간섭에서 드러난다)", size=11.5,
      opacity=0.7)
    cap = ("<b>그림 3</b> — pure ensemble과 mixed ensemble. 병 안의 곡선은 그 병에 든 입자의 |ψ|² 개형이다. (가) 모든 "
           "구성원이 같은 상태 Ψ 에 있다. 이 편 앞부분에서 다룬 ensemble이다. (나) 구성원 가운데 비율 <i>p</i><sub><i>k</i></sub> "
           "가 상태 ψ<sub><i>k</i></sub> 에 있다(여기서는 10 개 중 5 개, 3 개, 2 개). 어느 병이 어느 상태인지 모르기 때문에 생기는 "
           "고전적 확률 <i>p</i><sub><i>k</i></sub> 와, 각 상태 안의 양자역학적 확률 |ψ<sub><i>k</i></sub>|² 이 함께 들어간다. "
           "통계역학의 ensemble은 (나)의 꼴이다.")
    FIGS["qm-pure-mixed"] = f.render(cap)


# ---------------------------------------------------------------- qm-stat-ensembles: microcanonical · canonical · grand canonical
def fig_stat_ensembles():
    f = Fig("qm-stat-ensembles", 700, 330)
    kB = [("k", "i"), ("B", "_")]
    heads = [(117, "(가) Microcanonical ensemble"), (350, "(나) Canonical ensemble"), (583, "(다) Grand canonical ensemble")]
    for x, t in heads:
        T(f, x, 22, t, size=13.5, weight="700", opacity=0.9)
    rng = random.Random(4)
    def particles(x0, y0, w, h, n, color=INK):
        for _ in range(n):
            _circ(f, x0 + 10 + (w - 20) * rng.random(), y0 + 10 + (h - 20) * rng.random(), 2.6, color, 0.75)
    # (가) 고립계: 두꺼운 벽
    _rect(f, 47, 62, 140, 112, INK, fill_op=0.0, width=7, rx=4, opacity=0.45)
    _rect(f, 47, 62, 140, 112, INK, fill_op=0.04, width=1.2, rx=4, opacity=0.9)
    particles(47, 62, 140, 112, 14)
    T(f, 117, 52, "단열·고정·막힌 벽", size=11.5, opacity=0.75)
    # (나) 열저장체 안의 계
    _rect(f, 255, 44, 190, 162, ORANGE, fill_op=0.10, width=1.2, rx=10, opacity=0.9)
    T(f, 350, 180, "heat reservoir", size=11.5, color=ORANGE, weight="600")
    T(f, 350, 197, rich(["(온도 ", ("T", "i"), ")"], 11.5), size=11.5, color=ORANGE, weight="600")
    _rect(f, 300, 76, 100, 84, INK, fill_op=0.10, width=1.6, rx=4)
    particles(300, 76, 100, 84, 9)
    for yy in (96, 140):
        _harrow2(f, 264, 297, yy, ORANGE)
        _harrow2(f, 403, 436, yy, ORANGE)
    T(f, 350, 70, "에너지만 드나든다", size=11.5, color=ORANGE, opacity=0.95)
    # (다) 열·입자 저장체 안의 계 (구멍 뚫린 벽)
    _rect(f, 488, 44, 190, 162, AQUA, fill_op=0.10, width=1.2, rx=10, opacity=0.9)
    T(f, 583, 180, "heat reservoir", size=11.5, color=AQUA, weight="600")
    T(f, 583, 197, rich(["(온도 ", ("T", "i"), ", chemical potential μ)"], 11.5), size=11.5, color=AQUA, weight="600")
    _rect(f, 533, 76, 100, 84, INK, fill_op=0.10, width=1.6, rx=4, dash="6 5")
    particles(533, 76, 100, 84, 8)
    for px, py in ((502, 82), (516, 120), (504, 160), (652, 84), (664, 121), (650, 160)):   # 저장체 쪽 입자 (화살표·글자를 피한 자리)
        _circ(f, px, py, 2.6, AQUA, 0.75)
    for yy, col in ((100, ORANGE), (140, AQUA)):   # 주황 = 에너지, 초록 = 입자
        _harrow2(f, 497, 530, yy, col)
        _harrow2(f, 636, 669, yy, col)
    T(f, 583, 70, "에너지와 입자가 드나든다", size=11.5, color=AQUA, opacity=0.95)
    # 아래 표
    rows = [
        (117, ["고정: ", ("N", "i"), ", ", ("V", "i"), ", ", ("E", "i")],
         ["허용된 microstate는 모두"], ["같은 확률 1/Ω"]),
        (350, ["고정: ", ("N", "i"), ", ", ("V", "i"), ", ", ("T", "i")],
         ["에너지 ", ("E", "i"), ("s", "_i"), " 인 상태의 확률"],
         ["∝ exp(−", ("E", "i"), ("s", "_i"), "/", ("k", "i"), ("B", "_"), ("T", "i"), ")"]),
        (583, ["고정: μ, ", ("V", "i"), ", ", ("T", "i")],
         ["상태 ", ("s", "i"), " 의 확률"],
         ["∝ exp[−(", ("E", "i"), ("s", "_i"), " − μ", ("N", "i"), ("s", "_i"), ")/", ("k", "i"), ("B", "_"),
          ("T", "i"), "]"]),
    ]
    for x, a, b, c in rows:
        T(f, x, 228, rich(a, 13), size=13, weight="600", opacity=0.95)
        T(f, x, 254, rich(b, 12), size=12, opacity=0.8)
        T(f, x, 278, rich(c, 13), size=13, weight="600", opacity=0.95)
    T(f, 350, 316, "세 경우 모두 구성원들의 microstate가 서로 다른 mixed ensemble이다. 어느 microstate인지 모르므로 확률을 매긴다.",
      size=12, opacity=0.8)
    cap = ("<b>그림 4</b> — 통계역학의 세 ensemble. (가) microcanonical ensemble: 바깥과 아무것도 주고받지 않는 고립계이다. 입자 수 "
           "<i>N</i>, 부피 <i>V</i>, 에너지 <i>E</i> 가 정해져 있고, 그 조건을 만족하는 microstate Ω 개가 모두 같은 확률을 "
           "갖는다. (나) canonical ensemble: 온도 <i>T</i> 인 큰 heat reservoir와 에너지만 주고받는다. <i>N</i>, <i>V</i>, "
           "<i>T</i> 가 정해져 있고 상태의 확률은 Boltzmann factor를 따른다. (다) grand canonical ensemble: 벽에 구멍이 뚫려 있어 "
           "에너지(주황 화살표)와 입자(초록 화살표)를 모두 주고받는다. μ, <i>V</i>, <i>T</i> 가 정해져 있다.")
    FIGS["qm-stat-ensembles"] = f.render(cap)


# ---------------------------------------------------------------- qm-bottle-hist: 예제 1.B 병 N 개의 측정 (03편 qm-sample-hist 와 짝)
def fig_bottle_hist():
    """03편 qm-sample-hist 와 같은 색 규칙: 파란 막대 = 상대도수, 주황 선 = 확률(밀도),
    파란 점선 = 표본 평균, 주황 점선 = expectation value. 표본 수도 같게 n = 10, 100, 10,000."""
    f = Fig("qm-bottle-hist", 700, 260)
    rng = random.Random(25)
    w = 0.5
    means = []
    for j, n in enumerate((10, 100, 10000)):
        pn = Panel(18 + 228 * j, 48, 210, 160, xmin=-3.4, xmax=3.6, ymin=-0.07, ymax=0.62)
        T(f, pn.x0 + pn.w / 2, 26, rich(["병 ", ("n", "i"), " = {:,} 개".format(n)], 14), size=14, weight="700",
          opacity=0.9)
        xs = [rng.gauss(0.0, 1.0) for _ in range(n)]
        cnt = {}
        for x in xs:
            b = math.floor(x / w + 0.5)
            cnt[b] = cnt.get(b, 0) + 1
        for b, c in cnt.items():
            x0, x1, h = (b - 0.5) * w, (b + 0.5) * w, c / (n * w)
            if x0 < -3.3 or x1 > 3.3:
                continue
            line(f, pn, [(x0, 0), (x0, min(h, 0.6)), (x1, min(h, 0.6)), (x1, 0)], BLUE, width=1.0, fill=BLUE,
                 fill_op=0.5, close=True)
        line(f, pn, samp(lambda x: (x, gauss(x, 0.0, 1.0)), -3.3, 3.3, 160), ORANGE, width=2.4)
        axis(f, pn, -3.3, 3.5)
        for t, nm in ((-2, [("a", "i"), "−2σ"]), (0, [("a", "i")]), (2, [("a", "i"), "+2σ"])):
            line(f, pn, [(t, 0), (t, -0.015)], INK, width=1.0, opacity=0.6)
            lab(f, pn, t, -0.07, nm, size=11, opacity=0.7, dy=4)
        m = sum(xs) / n
        means.append(m)
        line(f, pn, [(0, 0), (0, 0.5)], ORANGE, width=1.2, dash="4 3", opacity=0.8)
        line(f, pn, [(m, 0), (m, 0.5)], BLUE, width=1.6, dash="4 3")
        sgn = "+" if m >= 0 else "−"
        lab(f, pn, -3.3, 0.55, ["표본 평균 ", ("a", "i"), " %s %.2fσ" % (sgn, abs(m))], size=12, color=BLUE,
            anchor="start", weight="600")
    T(f, 175, 252, rich(["막대: 측정값의 상대도수 밀도"], 12.5), size=12.5, color=BLUE, weight="600")
    T(f, 470, 252, rich(["주황 선: |Ψ|², 주황 점선: ⟨", ("x", "i"), "⟩ = ", ("a", "i")], 12.5), size=12.5,
      color=ORANGE, weight="600")
    cap = ("<b>그림 5</b> — 예제 1.B의 모의 실험. 위치의 expectation value가 <i>a</i>, 표준편차가 σ 인 가우스 상태로 준비한 병 "
           "<i>n</i> = 10, 100, 10,000 개를 한 번씩 잰 결과의 히스토그램(파란 막대)과 확률밀도 |Ψ|²(주황 선)이다. "
           "파란 점선은 측정값의 표본 평균, 주황 점선은 expectation value ⟨<i>x</i>⟩ = <i>a</i> 이다. 병이 많을수록 막대가 주황 선에 "
           "가까워지고, 표본 평균이 <i>a</i> 로 다가간다. 색 규칙은 03편 그림 3과 같다. "
           "(난수로 뽑은 한 번의 결과이다. 다시 뽑으면 막대와 표본 평균은 조금씩 달라진다.)")
    FIGS["qm-bottle-hist"] = f.render(cap)
    return means


fig_repeat_vs_ensemble()
fig_ensemble()
fig_pure_mixed()
fig_stat_ensembles()
fig_bottle_hist()
fig_sho_classical()

if __name__ == "__main__":
    main(FIGS, "figs-qm04-preview.html", MANUSCRIPT, "양자역학 1 04 그림")
