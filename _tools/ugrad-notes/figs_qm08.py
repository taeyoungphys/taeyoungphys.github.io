# -*- coding: utf-8 -*-
"""양자역학 1 · 08 불확정성 원리 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/08_QM_08_초안.md
    python figs_qm08.py ../../../documents/01_학부_노트/01_양자역학1/08_QM_08_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm08.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm08.py                                → figs-qm08-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-waves               ← 옛 qm05-waves
    qm-wavepacket          ← 옛 qm05-fourier
    qm-gauss19             ← 옛 qm05-gauss19
  신규 (2026-12-09 작성 단계)
    qm-xp-ensemble             σx 와 σp 는 같은 앙상블의 서로 다른 계에서 한 번씩 잰다 — 두 히스토그램 (안내서 표 밖 추가)
    qm-fourier-pair            Fourier 짝 — 2×2: 좁은 |Ψ(x)|² ↔ 넓은 |Φ(p)|², 넓은 |Ψ(x)|² ↔ 좁은 |Φ(p)|²
    qm-sigma-map               σx–σp 지도 — 쌍곡선 σxσp = ħ/2 아래 금지 영역, Prob 1.9·1.16 위치
  원고 속 그림 번호: 1 qm-waves, 2 qm-xp-ensemble, 3 qm-wavepacket, 4 qm-fourier-pair, 5 qm-sigma-map, 6 qm-gauss19

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/08_QM_08_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-waves: 위치가 분명한 파동, 파장이 분명한 파동 (옛 id qm05-waves)
def fig_waves():
    f = Fig("qm-waves", 700, 310)
    lam = 6.0
    taper = lambda x: min(1.0, x / 2.5, (50 - x) / 2.5) if 0 < x < 50 else 0.0
    rows = [("(가) 파장은 분명하다 · 위치는 불분명하다", lambda x: taper(x) * math.cos(2 * math.pi * x / lam)),
            ("(나) 둘 다 어느 정도 분명하다",
             lambda x: math.exp(-(x - 25) ** 2 / (2 * 5.5 ** 2)) * math.cos(2 * math.pi * (x - 25) / lam)),
            ("(다) 위치는 분명하다 · 파장은 불분명하다", lambda x: math.exp(-(x - 25) ** 2 / (2 * 0.9 ** 2)))]
    for i, (ttl, fn) in enumerate(rows):
        y0 = 30 + i * 95
        pn = Panel(30, y0, 640, 62, xmin=-0.5, xmax=50.5, ymin=-1.15, ymax=1.15)
        T(f, 30, y0 - 6, ttl, size=12.5, anchor="start", weight="600", opacity=0.9)
        line(f, pn, [(0, 0), (50, 0)], INK, width=0.9, opacity=0.3)
        line(f, pn, samp(lambda x: (x, fn(x)), 0, 50, 700), BLUE if i != 1 else AQUA, width=2.0)
    cap = ("<b>그림 1</b> — 줄을 흔들어 만든 세 파동. (가) 길게 이어진 사인파는 파장이 분명하지만 "
           "어디에 있는지는 말하기 어렵다. (다) 짧은 펄스는 위치가 분명하지만 파장이라고 부를 만한 것이 없다. "
           "(나)는 그 중간이다. 위치가 분명할수록 파장은 불분명해진다.")
    FIGS["qm-waves"] = f.render(cap)


# ---------------------------------------------------------------- qm-wavepacket: 평면파를 더해 파속 만들기 (옛 id qm05-fourier)
def fig_wavepacket():
    f = Fig("qm-wavepacket", 700, 330)
    k0 = 3.0
    rows = [(0.25, "(가) wave number의 폭이 좁으면 → wave packet이 넓다"), (1.0, "(나) wave number의 폭이 넓으면 → wave packet이 좁다")]
    for i, (dk, ttl) in enumerate(rows):
        y0 = 44 + i * 150
        T(f, 20, y0 - 14, ttl, size=13, anchor="start", weight="700", opacity=0.9)
        pk = Panel(20, y0, 200, 100, xmin=-0.2, xmax=6.6, ymin=-0.12, ymax=1.15)
        g = lambda k: math.exp(-(k - k0) ** 2 / (2 * dk * dk))
        for kk in [k0 + dk * (j - 6) * 0.5 for j in range(13)]:
            if 0 <= kk <= 6.4:
                line(f, pk, [(kk, 0), (kk, g(kk))], ORANGE, width=2.2, opacity=0.55)
        line(f, pk, samp(lambda k: (k, g(k)), 0, 6.4, 200), ORANGE, width=1.6)
        line(f, pk, [(0, 0), (6.5, 0)], INK, width=1.1, opacity=0.6, arrow=True)
        lab(f, pk, 6.45, -0.11, [("k", "i")], size=12.5, anchor="end", opacity=0.7, dy=4)
        lab(f, pk, k0, -0.11, [("k", "i"), ("0", "_")], size=11.5, opacity=0.7, dy=4)
        if i == 0:
            lab(f, pk, 0.0, 1.08, "섞는 비율", size=11.5, anchor="start", opacity=0.75)
        arrow(f, "M240,%d L292,%d" % (y0 + 50, y0 + 50), INK, width=1.8)
        T(f, 266, y0 + 40, "더한다", size=11.5, weight="600")
        px = Panel(305, y0, 375, 100, xmin=-12, xmax=12, ymin=-1.15, ymax=1.15)
        line(f, px, [(-11.8, 0), (11.8, 0)], INK, width=1.1, opacity=0.6, arrow=True)
        lab(f, px, 11.7, -0.95, [("x", "i")], size=12.5, anchor="end", opacity=0.7)
        envf = lambda x: math.exp(-(dk * x) ** 2 / 2)
        for s in (1, -1):
            line(f, px, samp(lambda x: (x, s * envf(x)), -11.8, 11.8, 200), INK, width=1.0, dash="4 3", opacity=0.4)
        line(f, px, samp(lambda x: (x, envf(x) * math.cos(k0 * x)), -11.8, 11.8, 900), BLUE, width=1.8)
        if i == 0:
            lab(f, px, -11.8, 1.02, "더한 결과의 실수부", size=11.5, anchor="start", opacity=0.75)
    cap = ("<b>그림 3</b> — plane wave e<sup><i>ikx</i></sup> 여러 개를 더해 wave packet 만들기. 왼쪽은 wave number "
           "<i>k</i> 마다 섞는 비율이고, 오른쪽은 더한 결과의 실수부이다. (가)처럼 wave number를 좁은 범위에서만 섞으면 "
           "wave packet이 길게 퍼지고, (나)처럼 넓은 범위에서 섞으면 wave packet이 좁아진다. 즉, 두 폭은 반비례한다. "
           "<i>p</i> = ℏ<i>k</i> 이므로 위치의 폭과 운동량의 폭도 반비례한다.")
    FIGS["qm-wavepacket"] = f.render(cap)


# ---------------------------------------------------------------- qm-gauss19: Problem 1.9 의 가우스 파동함수 (옛 id qm05-gauss19)
def fig_gauss19():
    f = Fig("qm-gauss19", 700, 255)
    pn = Panel(30, 22, 640, 200, xmin=-3.6, xmax=3.6, ymin=-0.16, ymax=1.25)
    rho = lambda u: math.exp(-u * u / 2)
    V = lambda u: 0.25 * u * u
    line(f, pn, samp(lambda u: (u, V(u)), -2.15, 2.15, 120), INK, width=1.4, dash="6 4", opacity=0.6)
    lab(f, pn, 2.27, V(2.15) - 0.02, [("V", "i"), "(", ("x", "i"), ") = 2", ("ma", "i"), "²", ("x", "i"), "²"],
        size=12.5, anchor="start", opacity=0.75)
    cv = samp(lambda u: (u, rho(u)), -3.4, 3.4, 300)
    area(f, pn, cv + [(3.4, 0), (-3.4, 0)], BLUE, op=0.10)
    seg = samp(lambda u: (u, rho(u)), -1, 1, 80)
    area(f, pn, seg + [(1, 0), (-1, 0)], BLUE, op=0.22)
    line(f, pn, cv, BLUE, width=2.2)
    axis(f, pn, -3.5, 3.5)
    for xx, nm in ((-1, "−σ"), (1, "+σ")):
        line(f, pn, [(xx, 0), (xx, rho(xx) + 0.06)], INK, width=1.2, dash="4 3", opacity=0.8)
        lab(f, pn, xx, -0.12, nm, size=12.5, weight="600")
    lab(f, pn, 0, -0.12, "0", size=12, opacity=0.7)
    lab(f, pn, 0.18, 1.08, ["|Ψ|² = ", ("A", "i"), "² e", ("−2amx²/ℏ", "^")], size=14, color=BLUE, anchor="start",
        weight="600")
    T(f, 112, 70, rich([("σ", "i"), ("x", "i_"), " = √(ℏ/4", ("am", "i"), ")"], 13), size=13, opacity=0.9)
    cap = ("<b>그림 6</b> — Problem 1.9의 확률밀도(파랑)와, 이 wave function이 Schrödinger equation을 만족하게 하는 "
           "퍼텐셜(점선). 퍼텐셜은 용수철과 같은 2차 함수이고, 확률밀도는 가우스 분포이다. 진한 부분은 "
           "±<i>σ<sub>x</sub></i> 구간이다. 가로축은 <i>σ<sub>x</sub></i> 를 단위로 그렸고, 두 곡선의 세로 눈금은 서로 다르다.")
    FIGS["qm-gauss19"] = f.render(cap)


# ---------------------------------------------------------------- 이 편 전용 도우미
def _hist(f, pn, samples, lo, hi, nbin, color, op=0.5):
    """표본으로 히스토그램 막대를 그린다 (세로는 상대도수 / 칸 폭 = 밀도)."""
    w = (hi - lo) / nbin
    cnt = [0] * nbin
    for s in samples:
        j = int((s - lo) / w)
        if 0 <= j < nbin:
            cnt[j] += 1
    n = float(len(samples))
    for j, c in enumerate(cnt):
        if c == 0:
            continue
        x0 = lo + j * w
        h = c / (n * w)
        line(f, pn, [(x0, 0), (x0, h), (x0 + w, h), (x0 + w, 0)], color, width=1.0, fill=color, fill_op=op,
             close=True)


# ---------------------------------------------------------------- qm-xp-ensemble: σx 와 σp 는 서로 다른 계에서 잰다 (신규)
def fig_xp_ensemble():
    f = Fig("qm-xp-ensemble", 700, 330)
    # 준비 장치
    f.raw('<rect x="20" y="128" width="104" height="64" rx="8" fill="%s" fill-opacity="0.06" stroke="currentColor" '
          'stroke-width="1.5" opacity="0.85"/>' % INK)
    T(f, 72, 155, "준비 장치", size=13, weight="700", opacity=0.9)
    T(f, 72, 175, "늘 같은 Ψ", size=12, opacity=0.8)
    # 똑같이 준비한 계들 (작은 원)
    for r in range(2):
        for c in range(6):
            cx, cy = 150 + c * 18, 148 + r * 24
            f.raw('<circle cx="%.1f" cy="%.1f" r="6.5" fill="none" stroke="currentColor" stroke-width="1.2" '
                  'opacity="0.75"/>' % (cx, cy))
    T(f, 195, 202, "똑같이 준비한 계들", size=11.5, opacity=0.75)
    # 두 무리로 나눈다
    arrow(f, "M262,150 C300,150 300,80 336,80", BLUE, width=1.8)
    arrow(f, "M262,170 C300,170 300,240 336,240", ORANGE, width=1.8)
    T(f, 296, 86, "절반은", size=11.5, color=BLUE, weight="600", anchor="end")
    T(f, 300, 256, "나머지 절반은", size=11.5, color=ORANGE, weight="600", anchor="end")
    random.seed(8)
    sx, sp = 0.6, 1.6
    xs = [random.gauss(0, sx) for _ in range(600)]
    ps = [random.gauss(0, sp) for _ in range(600)]
    px = Panel(350, 24, 300, 96, xmin=-5, xmax=5, ymin=-0.08, ymax=0.86)
    pp = Panel(350, 190, 300, 96, xmin=-5, xmax=5, ymin=-0.08, ymax=0.86)
    T(f, 350, 18, rich(["위치 ", ("x", "i"), " 를 한 번 잰다"], 12.5), size=12.5, anchor="start", weight="600",
      color=BLUE)
    T(f, 350, 184, rich(["운동량 ", ("p", "i"), " 를 한 번 잰다"], 12.5), size=12.5, anchor="start", weight="600",
      color=ORANGE)
    _hist(f, px, xs, -5, 5, 40, BLUE)
    _hist(f, pp, ps, -5, 5, 40, ORANGE)
    for pn, nm, s, col in ((px, "x", sx, BLUE), (pp, "p", sp, ORANGE)):
        line(f, pn, [(-4.9, 0), (4.9, 0)], INK, width=1.1, opacity=0.6, arrow=True)
        lab(f, pn, 4.85, -0.07, [(nm, "i")], size=12.5, anchor="end", opacity=0.7, dy=4)
        ya = 0.78 if nm == "x" else 0.40      # 막대 꼭대기(약 0.7 / 0.3)보다 위
        arr(f, pn, (0, ya), (s, ya), col, width=1.4)
        arr(f, pn, (0, ya), (-s, ya), col, width=1.4)
        lab(f, pn, s + 0.15, ya - 0.02, ["±", ("σ", "i"), (nm, "i_")], size=12.5, anchor="start",
            color=col, weight="600")
    T(f, 350, 316, "각 계는 한 번만 잰다. 두 σ 는 서로 다른 계들에서 얻는다.", size=12, anchor="start",
      opacity=0.85)
    cap = ("<b>그림 2</b> — <i>σ<sub>x</sub></i> 와 <i>σ<sub>p</sub></i> 를 재는 방법. 같은 절차로 준비한 계들을 "
           "두 무리로 나누어, 한 무리에서는 위치를, 다른 무리에서는 운동량을 한 번씩 잰다. 측정값 하나하나는 정확하고, "
           "흩어진 정도는 히스토그램의 폭으로 나타난다(화살표는 ±<i>σ</i> 구간이다). 한 계를 두 번 재지 않으므로 위치를 재는 일이 운동량의 측정값에 "
           "영향을 줄 수 없다. 그래도 두 폭의 곱은 ℏ/2보다 작아지지 않는다. (막대는 가우스 분포에서 뽑은 "
           "표본 600개씩으로 그린 예시이다. 가로축은 ℏ = 1로 둔 무차원 값이고, <i>σ<sub>x</sub></i> = 0.6, "
           "<i>σ<sub>p</sub></i> = 1.6이므로 곱 0.96은 1/2보다 크다.)")
    FIGS["qm-xp-ensemble"] = f.render(cap)


# ---------------------------------------------------------------- qm-fourier-pair: 위치 분포와 운동량 분포는 Fourier 짝 (신규)
def fig_fourier_pair():
    f = Fig("qm-fourier-pair", 700, 380)
    rows = [(0.5, "(가) 좁은 wave packet"), (2.0, "(나) 넓은 wave packet")]
    T(f, 175, 18, rich(["위치 분포 |Ψ(", ("x", "i"), ")|²"], 13), size=13, weight="700", color=BLUE, opacity=0.95)
    T(f, 535, 18, rich(["운동량 분포 |Φ(", ("p", "i"), ")|²"], 13), size=13, weight="700", color=ORANGE,
      opacity=0.95)
    for i, (sx, ttl) in enumerate(rows):
        sp = 0.5 / sx
        y0 = 48 + i * 170
        T(f, 20, y0 - 2, ttl, size=12.5, anchor="start", weight="600", opacity=0.85)
        pl = Panel(20, y0 + 6, 310, 120, xmin=-5.2, xmax=5.2, ymin=-0.2, ymax=0.92)
        pr = Panel(380, y0 + 6, 310, 120, xmin=-3.6, xmax=3.6, ymin=-0.35, ymax=1.75)
        for pn, s, col, lo, hi, nm, unit in ((pl, sx, BLUE, -5.0, 5.0, "x", "L"),
                                             (pr, sp, ORANGE, -3.45, 3.45, "p", "ℏ/L")):
            cv = samp(lambda u: (u, gauss(u, 0, s)), lo, hi, 300)
            area(f, pn, cv + [(hi, 0), (lo, 0)], col, op=0.10)
            seg = samp(lambda u: (u, gauss(u, 0, s)), -s, s, 80)
            area(f, pn, seg + [(s, 0), (-s, 0)], col, op=0.25)
            line(f, pn, cv, col, width=2.0)
            line(f, pn, [(lo - 0.05, 0), (hi + 0.1, 0)], INK, width=1.1, opacity=0.6, arrow=True)
            lab(f, pn, hi + 0.08, pn.ymin * 0.55, [(nm, "i")], size=12.5, anchor="end", opacity=0.7, dy=4)
            for xx in (-s, s):
                line(f, pn, [(xx, 0), (xx, gauss(xx, 0, s) + 0.05)], INK, width=1.0, dash="4 3", opacity=0.7)
            if nm == "x":
                txt = [("L", "i"), "/2"] if s == 0.5 else ["2", ("L", "i")]
            else:
                txt = ["ℏ/", ("L", "i")] if s == 1.0 else ["ℏ/4", ("L", "i")]
            if s > 1.5:      # 넓은 곡선: 꼭대기보다 위에 둔다
                ly = gauss(0, 0, s) + 0.17
            elif s > 0.8:    # 글자가 곡선에 닿지 않게 올린다
                ly = gauss(0, 0, s) * 0.92
            elif s > 0.4:
                ly = gauss(0, 0, s) * 0.62
            else:
                ly = 0.5
            lab(f, pn, max(s, 0.55) + 0.25, ly, [("σ", "i"), (nm, "i_"), " = "] + txt, size=12.5, anchor="start",
                color=col, weight="600")
        # 가운데 양방향 화살표
        yc = y0 + 62
        arrow(f, "M338,%d L372,%d" % (yc, yc), INK, width=1.6)
        arrow(f, "M372,%d L338,%d" % (yc + 12, yc + 12), INK, width=1.6)
        T(f, 355, yc - 8, "Fourier", size=11, opacity=0.75)
    T(f, 350, 372, rich(["두 줄 모두 ", ("σ", "i"), ("x", "i_"), ("σ", "i"), ("p", "i_"), " = ℏ/2 — 한쪽이 좁아지면 다른 쪽이 넓어진다"],
                         12.5), size=12.5, opacity=0.9, weight="600")
    cap = ("<b>그림 4</b> — 가우스 wave packet의 위치 분포 |Ψ(<i>x</i>)|² (왼쪽)와 운동량 분포 |Φ(<i>p</i>)|² (오른쪽). "
           "가로축은 길이 단위 <i>L</i> 과 운동량 단위 ℏ/<i>L</i> 로 그렸고, 각 열의 세로 눈금은 같다(곡선 아래 넓이는 "
           "모두 1이다). 진한 부분은 ±<i>σ</i> 구간이다. (가)에서 (나)로 위치 분포를 네 배 넓히면 운동량 분포는 네 배 좁아진다. "
           "|Φ(<i>p</i>)|² 이 운동량의 확률밀도라는 것은 3장(21편)에서 보인다.")
    FIGS["qm-fourier-pair"] = f.render(cap)


# ---------------------------------------------------------------- qm-sigma-map: σx–σp 지도 (신규)
def fig_sigma_map():
    f = Fig("qm-sigma-map", 700, 420)
    pn = Panel(70, 20, 590, 330, xmin=0, xmax=3.2, ymin=0, ymax=3.0)
    hb = lambda c: samp(lambda u: (u, c / u), c / 3.0, 3.2, 200)
    # 금지 영역
    area(f, pn, [(0, 0), (0, 3.0)] + hb(0.5) + [(3.2, 0)], ORANGE, op=0.16)
    line(f, pn, hb(0.5), ORANGE, width=2.2)
    line(f, pn, hb(0.5976), AQUA, width=1.6, dash="6 4")
    # 축
    line(f, pn, [(0, 0), (3.15, 0)], INK, width=1.2, opacity=0.7, arrow=True)
    line(f, pn, [(0, 0), (0, 2.95)], INK, width=1.2, opacity=0.7, arrow=True)
    for t in (1, 2, 3):
        line(f, pn, [(t, 0), (t, -0.05)], INK, width=1.0, opacity=0.6)
        lab(f, pn, t, -0.05, str(t), size=11.5, opacity=0.7, dy=14)
        if t <= 2:
            line(f, pn, [(0, t), (-0.04, t)], INK, width=1.0, opacity=0.6)
            lab(f, pn, -0.06, t, str(t), size=11.5, anchor="end", opacity=0.7, dy=4)
    T(f, 365, 388, rich([("σ", "i"), ("x", "i_"), "  (단위 ", ("L", "i"), ")"], 13), size=13, opacity=0.85)
    T(f, 18, 30, rich([("σ", "i"), ("p", "i_")], 13), size=13, anchor="start", opacity=0.85)
    T(f, 18, 48, rich(["(단위 ℏ/", ("L", "i"), ")"], 11.5), size=11.5, anchor="start", opacity=0.75)
    # 금지 영역 글자
    lab(f, pn, 0.42, 0.42, "금지 영역", size=13, color=ORANGE, weight="700", anchor="start")
    lab(f, pn, 0.42, 0.42, [("σ", "i"), ("x", "i_"), ("σ", "i"), ("p", "i_"), " &lt; ℏ/2"], size=12, color=ORANGE,
        anchor="start", dy=17)
    # 가우스 (Problem 1.9) — 경계 위
    for u in (0.3, 0.6, 1.2, 2.4):
        f.dot(pn, u, 0.5 / u, BLUE, r=4.6)
    # 포물선 (Problem 1.16)
    for u in (0.45, 0.9, 1.8):
        f.dot(pn, u, 0.5976 / u, AQUA, r=4.0)
    # 범례
    lx, ly = 1.62, 2.82
    line(f, pn, [(lx, ly), (lx + 0.16, ly)], ORANGE, width=2.2)
    lab(f, pn, lx + 0.24, ly, [("σ", "i"), ("x", "i_"), ("σ", "i"), ("p", "i_"), " = ℏ/2 (경계)"], size=12.5,
        color=ORANGE, weight="600", anchor="start", dy=4)
    f.dot(pn, lx + 0.08, ly - 0.24, BLUE, r=4.6)
    lab(f, pn, lx + 0.24, ly - 0.24, "가우스 (Problem 1.9) — 경계 위", size=12.5, color=BLUE, weight="600",
        anchor="start", dy=4)
    line(f, pn, [(lx, ly - 0.48), (lx + 0.16, ly - 0.48)], AQUA, width=1.6, dash="6 4")
    f.dot(pn, lx + 0.08, ly - 0.48, AQUA, r=4.0)
    lab(f, pn, lx + 0.24, ly - 0.48, [("포물선 (Problem 1.16) — ", ""), ("σ", "i"), ("x", "i_"), ("σ", "i"),
                                     ("p", "i_"), " ≈ 0.598ℏ"], size=12.5, color=AQUA, weight="600",
        anchor="start", dy=4)
    # 폭만 바꾸면 쌍곡선을 따라 움직인다
    arr(f, pn, (0.62, 0.5 / 0.62 + 0.25), (1.15, 0.5 / 1.15 + 0.2), INK, width=1.3, opacity=0.7)
    lab(f, pn, 0.95, 0.5 / 0.95 + 0.36, "폭만 바꾸면 곡선을 따라 움직인다", size=11.5, anchor="start",
        opacity=0.8)
    # 둘 다 흩어진 상태
    f.dot(pn, 2.4, 1.55, INK, r=4.2)
    lab(f, pn, 2.4, 1.55, "둘 다 흩어진 상태 (허용)", size=12, anchor="middle", opacity=0.85, dy=-12)
    # 양 끝
    lab(f, pn, 0.32, 2.82, "↑ 뾰족한 펄스", size=11.5, anchor="start", opacity=0.75)
    lab(f, pn, 3.15, 0.42, ["긴 사인파 (e", ("ikx", "i^"), " 꼴) →"], size=11.5, anchor="end", opacity=0.75)
    cap = ("<b>그림 5</b> — <i>σ<sub>x</sub></i>–<i>σ<sub>p</sub></i> 지도. 모든 상태는 이 평면 위의 한 점이다. "
           "쌍곡선 <i>σ<sub>x</sub>σ<sub>p</sub></i> = ℏ/2 아래(주황)에는 어떤 wave function도 놓일 수 없다. 가우스 "
           "wave function(파랑, Problem 1.9)은 폭에 관계없이 경계 위에 있고, 포물선 모양(초록, Problem 1.16)은 경계보다 "
           "조금 위의 점선 위에 있다. 모양을 그대로 두고 폭만 바꾸면 점은 같은 쌍곡선을 따라 움직인다. 즉, 곱은 "
           "모양에 따라 정해진다. 긴 사인파는 e<sup><i>ikx</i></sup> 꼴의 파동을 말한다. <i>L</i> 은 임의로 고른 길이 단위이다.")
    FIGS["qm-sigma-map"] = f.render(cap)


fig_waves()
fig_xp_ensemble()
fig_wavepacket()
fig_fourier_pair()
fig_sigma_map()
fig_gauss19()

# svglib 의 render 는 defs(화살촉)가 없으면 <svg> 다음에 빈 줄을 남긴다. kramdown 은 빈 줄에서 HTML 블록을
# 끝내므로 그림이 깨진다. 이 편 그림에서 빈 줄을 모두 지운다 (figs.py · figs_qm_common.py 는 고치지 않는다).
for _k in FIGS:
    FIGS[_k] = "\n".join(_ln for _ln in FIGS[_k].split("\n") if _ln.strip())

if __name__ == "__main__":
    main(FIGS, "figs-qm08-preview.html", MANUSCRIPT, "양자역학 1 08 그림")
