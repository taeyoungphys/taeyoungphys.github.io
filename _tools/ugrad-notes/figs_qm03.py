# -*- coding: utf-8 -*-
"""양자역학 1 · 03 확률 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/03_QM_03_초안.md
    python figs_qm03.py ../../../documents/01_학부_노트/01_양자역학1/03_QM_03_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm03.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm03.py                                → figs-qm03-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  기존
    qm-ages                ← 옛 qm02-ages
    qm-spread              ← 옛 qm02-spread
    qm-rock                ← 옛 qm02-rock
    qm-polar               ← 옛 qm02-polar
    qm-gauss               ← 옛 qm02-gauss
  신규 (2026-12-09 작성 단계)
    qm-sample-hist         표본 수와 히스토그램 — n = 10, 100, 10,000 의 상대도수와 표본 평균의 수렴

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/03_QM_03_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-ages: 나이 분포 히스토그램 (옛 id qm02-ages)
AGES = {14: 1, 15: 1, 16: 3, 22: 2, 24: 2, 25: 5}


def fig_ages():
    f = Fig("qm-ages", 700, 300)
    pn = Panel(40, 30, 630, 220, xmin=9.3, xmax=27.0, ymin=-0.9, ymax=6.0)
    for n in range(1, 6):
        line(f, pn, [(9.6, n), (26.6, n)], INK, width=0.8, opacity=0.13)
        lab(f, pn, 9.55, n - 0.12, str(n), size=11, anchor="end", opacity=0.6)
    bars(f, pn, AGES, BLUE)
    axis(f, pn, 9.6, 26.7, name="j")
    for j in range(10, 27):
        line(f, pn, [(j, 0), (j, -0.12)], INK, width=1.0, opacity=0.5)
        lab(f, pn, j, -0.55, str(j), size=11, opacity=0.65)
    lab(f, pn, 9.75, 5.55, [("N", "i"), "(", ("j", "i"), ") — 나이가 ", ("j", "i"), " 인 사람 수"], size=12.5,
        anchor="start", opacity=0.85)
    for xv, nm, col, yl in ((21, "평균 ⟨j⟩ = 21", ORANGE, 4.6), (23, "중앙값 23", AQUA, 3.7),
                            (25, "최빈값 25", INK, 5.55)):
        line(f, pn, [(xv, 0), (xv, yl - 0.35)], col, width=1.6, dash="5 4", opacity=0.95)
        segs = [nm.split("⟨")[0]]
        if "⟨" in nm:
            segs = ["평균 ⟨", ("j", "i"), "⟩ = 21"]
        lab(f, pn, xv, yl, segs, size=12.5, color=col, weight="600")
    lab(f, pn, 18.5, 2.2, ["나이가 21인 사람은 없다"], size=12, color=ORANGE, opacity=0.9)
    arr(f, pn, (19.6, 2.0), (20.85, 0.25), ORANGE, width=1.4)
    cap = ("<b>그림 1</b> — 방에 있는 14명의 나이 분포. 가장 흔한 값인 최빈값은 25, 나이순으로 세웠을 때 가운데 값인 중앙값은 23, "
           "평균은 21로 세 값이 모두 다르다. 또한 나이가 평균과 같은 21인 사람은 한 명도 없다.")
    FIGS["qm-ages"] = f.render(cap)


# ---------------------------------------------------------------- qm-spread: 평균이 같고 퍼진 정도가 다른 두 분포 (옛 id qm02-spread)
def fig_spread():
    f = Fig("qm-spread", 700, 240)
    narrow = {8: 1, 9: 4, 10: 6, 11: 4, 12: 1}
    wide = {5: 1, 6: 1, 7: 2, 8: 2, 9: 2, 10: 2, 11: 2, 12: 2, 13: 2, 14: 1, 15: 1}   # 10 을 중심으로 대칭 (평균 10, 18명)
    for x0, data, col, ttl in ((20, narrow, BLUE, "적게 퍼진 분포 (σ 작음)"), (370, wide, ORANGE, "많이 퍼진 분포 (σ 큼)")):
        pn = Panel(x0, 34, 310, 170, xmin=2.6, xmax=17.4, ymin=-1.0, ymax=6.8)
        T(f, x0 + 155, 22, ttl, size=13.5, weight="700", opacity=0.9)
        bars(f, pn, data, col, width=0.8, op=0.5)
        axis(f, pn, 3.0, 17.2, name="j")
        line(f, pn, [(10, 0), (10, 6.4)], INK, width=1.4, dash="5 4", opacity=0.8)
        lab(f, pn, 10.6, 6.1, ["⟨", ("j", "i"), "⟩"], size=12.5, anchor="start", opacity=0.9)
        n = sum(data.values())
        mu = sum(j * c for j, c in data.items()) / n
        sg = math.sqrt(sum((j - mu) ** 2 * c for j, c in data.items()) / n)
        line(f, pn, [(mu - sg, -0.45), (mu + sg, -0.45)], col, width=2.4)
        for xx in (mu - sg, mu + sg):
            line(f, pn, [(xx, -0.25), (xx, -0.65)], col, width=1.6)
        lab(f, pn, mu + sg + 0.3, -0.75, ["±σ"], size=12, color=col, anchor="start", weight="600")
    cap = ("<b>그림 2</b> — 두 분포는 평균이 10으로 같다. 하지만 왼쪽은 평균 가까이에 몰려 있고 오른쪽은 넓게 흩어져 있다. "
           "표준편차 <i>σ</i> 는 이 차이를 숫자 하나로 나타낸 것이다. 아래의 굵은 가로 막대는 ⟨<i>j</i>⟩ ± <i>σ</i> 구간을 나타낸다.")
    FIGS["qm-spread"] = f.render(cap)


# ---------------------------------------------------------------- qm-rock: 떨어지는 돌의 확률밀도 (옛 id qm02-rock)
def fig_rock():
    f = Fig("qm-rock", 700, 290)
    # 왼쪽: 절벽과 시간 간격이 같은 사진 위치
    pc = Panel(20, 25, 150, 240, xmin=0, xmax=1.0, ymin=1.08, ymax=-0.08)
    line(f, pc, [(0.05, 0), (0.42, 0), (0.42, 1.0), (0.05, 1.0)], INK, width=1.2, opacity=0.5)
    area(f, pc, [(0.05, -0.02), (0.42, -0.02), (0.42, 1.04), (0.05, 1.04)], INK, op=0.07)
    line(f, pc, [(0.0, 1.0), (1.0, 1.0)], INK, width=1.2, opacity=0.6)
    for k in range(11):
        tt = k / 10
        y = tt * tt
        f.dot(pc, 0.62, y, ORANGE, r=4.2)
    lab(f, pc, 0.75, 0.13, "같은 시간", size=11, anchor="start", opacity=0.85)
    lab(f, pc, 0.75, 0.19, "간격의 위치", size=11, anchor="start", opacity=0.85)
    arr(f, pc, (0.9, 0.42), (0.9, 0.9), INK, width=1.3, opacity=0.6)
    lab(f, pc, 0.62, 1.07, [("h", "i")], size=12, dy=4, opacity=0.8)
    lab(f, pc, 0.25, -0.03, [("x", "i"), " = 0"], size=11, opacity=0.8)
    # 오른쪽: rho(x)
    h = 1.0
    pn = Panel(230, 25, 440, 225, xmin=-0.08, xmax=1.12, ymin=-0.45, ymax=4.6)
    rho = lambda x: 1 / (2 * math.sqrt(h * x))
    cv = samp(lambda x: (x, rho(x)), 0.0125, 1.0, 200)
    area(f, pn, cv + [(1.0, 0), (0.0125, 0)], BLUE, op=0.16)
    line(f, pn, cv, BLUE, width=2.2)
    line(f, pn, [(1.0, 0), (1.0, rho(1.0))], BLUE, width=1.3, dash="4 3")
    line(f, pn, [(0, 0), (0, 4.45)], INK, width=1.1, opacity=0.6, arrow=True)
    axis(f, pn, -0.04, 1.1)
    lab(f, pn, 1.0, -0.32, [("h", "i")], size=13, weight="600")
    lab(f, pn, 0, -0.32, "0", size=12, opacity=0.7)
    line(f, pn, [(1 / 3, 0), (1 / 3, 2.6)], ORANGE, width=1.6, dash="5 4")
    lab(f, pn, 1 / 3 + 0.02, 2.75, ["⟨", ("x", "i"), "⟩ = ", ("h", "i"), "/3"], size=13, color=ORANGE, anchor="start",
        weight="600")
    lab(f, pn, 0.5, -0.32, [("h", "i"), "/2"], size=12, opacity=0.6)
    line(f, pn, [(0.5, 0), (0.5, -0.1)], INK, width=1.0, opacity=0.6)
    lab(f, pn, 0.05, 4.3, ["ρ(", ("x", "i"), ") = 1 / (2√", ("hx", "i"), ")"], size=13, color=BLUE, anchor="start",
        weight="600")
    lab(f, pn, 0.55, 1.45, ["위쪽(", ("x", "i"), " 작음)에서 오래 머문다"], size=12, anchor="start", opacity=0.85)
    lab(f, pn, 0.55, 1.15, ["→ 확률밀도가 크다"], size=12, anchor="start", opacity=0.85)
    cap = ("<b>그림 5</b> — 절벽에서 떨어지는 돌. 왼쪽: 같은 시간 간격으로 찍은 위치. 돌이 처음에는 느리게 움직이므로 위쪽에 점이 촘촘하다. "
           "오른쪽: 무작위 시각에 찍은 사진에서 돌이 <i>x</i> 근처에 있을 확률밀도 <i>ρ</i>(<i>x</i>). "
           "<i>x</i> → 0 에서 무한히 커지지만 그래프 아래의 전체 넓이는 1로 유한하다. 평균 거리는 <i>h</i>/3 로, 절벽 높이의 절반인 <i>h</i>/2 보다 작다.")
    FIGS["qm-rock"] = f.render(cap)


# ---------------------------------------------------------------- qm-polar: 극좌표 넓이 요소 (옛 id qm02-polar)
def fig_polar():
    f = Fig("qm-polar", 700, 300)
    pn = Panel(30, 15, 330, 270, xmin=-0.35, xmax=3.0, ymin=-0.35, ymax=2.4)
    for r in (0.5, 1.0, 1.5, 2.0, 2.5):
        line(f, pn, samp(lambda t: (r * math.cos(t), r * math.sin(t)), 0, math.pi / 2, 60), INK, width=0.9,
             opacity=0.22)
    for k in range(7):
        t = k * math.pi / 12
        line(f, pn, [(0, 0), (2.7 * math.cos(t), 2.7 * math.sin(t))], INK, width=0.9, opacity=0.22)
    line(f, pn, [(-0.2, 0), (2.9, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, -0.2), (0, 2.35)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pn, 2.88, -0.2, [("x", "i")], size=13, anchor="end", opacity=0.7)
    lab(f, pn, -0.12, 2.25, [("y", "i")], size=13, anchor="end", opacity=0.7)
    r0, dr, t0, dt = 1.5, 0.45, 0.42, 0.28
    patch = (samp(lambda t: (r0 * math.cos(t), r0 * math.sin(t)), t0, t0 + dt, 20)
             + samp(lambda t: ((r0 + dr) * math.cos(t), (r0 + dr) * math.sin(t)), t0 + dt, t0, 20))
    area(f, pn, patch, ORANGE, op=0.45)
    line(f, pn, patch + [patch[0]], ORANGE, width=1.6)
    line(f, pn, [(0, 0), (r0 * math.cos(t0), r0 * math.sin(t0))], BLUE, width=2.0)
    lab(f, pn, 0.60, 0.42, [("r", "i")], size=14, color=BLUE, weight="600")
    line(f, pn, samp(lambda t: (0.45 * math.cos(t), 0.45 * math.sin(t)), 0, t0, 20), INK, width=1.2, opacity=0.8)
    lab(f, pn, 0.58, 0.1, [("θ", "i")], size=13, opacity=0.9)
    rm = r0 + dr / 2
    tm = t0 + dt / 2
    lab(f, pn, (r0 + dr + 0.28) * math.cos(tm), (r0 + dr + 0.28) * math.sin(tm), [("r", "i"), " ", ("dθ", "i")],
        size=13, color=ORANGE, weight="600")
    lab(f, pn, (rm) * math.cos(t0) + 0.12, (rm) * math.sin(t0) - 0.2, [("dr", "i")], size=13, color=ORANGE,
        weight="600")
    T(f, 530, 95, rich(["작은 조각의 넓이"], 14), size=14, weight="700", opacity=0.9)
    T(f, 530, 128, rich(["(가로) × (세로) = ", ("dr", "i"), " × ", ("r", "i"), " ", ("dθ", "i")], 14), size=14,
      color=ORANGE, weight="600")
    T(f, 530, 175, rich([("dx", "i"), " ", ("dy", "i"), "  →  ", ("r", "i"), " ", ("dr", "i"), " ", ("dθ", "i")], 16),
      size=16, weight="700")
    T(f, 530, 215, rich(["반지름 ", ("r", "i"), " 인 원 위에서 각도 ", ("dθ", "i"), " 만큼의"], 12.5), size=12.5,
      opacity=0.8)
    T(f, 530, 235, rich(["호의 길이가 ", ("r", "i"), " ", ("dθ", "i"), " 이다"], 12.5), size=12.5, opacity=0.8)
    cap = ("<b>그림 4</b> — 극좌표의 넓이 요소. 반지름을 <i>dr</i>, 각도를 <i>dθ</i> 만큼 늘려서 생기는 작은 조각은 "
           "거의 직사각형이고, 두 변의 길이는 <i>dr</i> 과 <i>r</i> <i>dθ</i> 이다. 따라서 <i>dx</i> <i>dy</i> 대신 "
           "<i>r</i> <i>dr</i> <i>dθ</i> 를 쓴다. 이때 앞에 붙는 <i>r</i> 덕분에 치환적분으로 가우스 적분을 구할 수 있다.")
    FIGS["qm-polar"] = f.render(cap)


# ---------------------------------------------------------------- qm-gauss: 가우스 분포 (옛 id qm02-gauss)
def fig_gauss():
    f = Fig("qm-gauss", 700, 270)
    pn = Panel(30, 25, 640, 215, xmin=-3.6, xmax=4.6, ymin=-0.14, ymax=1.18)
    a, lam = 0.5, 1.0
    A = math.sqrt(lam / math.pi)
    rho = lambda x: math.exp(-lam * (x - a) ** 2)          # 꼭대기를 1 로 그린다 (실제 높이 A 는 글자로)
    sg = 1 / math.sqrt(2 * lam)
    cv = samp(lambda x: (x, rho(x)), -3.4, 4.4, 240)
    inside = samp(lambda x: (x, rho(x)), a - sg, a + sg, 60)
    area(f, pn, cv + [(4.4, 0), (-3.4, 0)], BLUE, op=0.12)
    area(f, pn, inside + [(a + sg, 0), (a - sg, 0)], BLUE, op=0.25)
    line(f, pn, cv, BLUE, width=2.2)
    axis(f, pn, -3.5, 4.5)
    for y0, y1 in ((0, 0.28), (0.45, 1.0)):                # "넓이 ≈ 0.68" 글자 자리는 비운다
        line(f, pn, [(a, y0), (a, y1)], ORANGE, width=1.5, dash="5 4")
    lab(f, pn, a, -0.1, [("a", "i"), " = ⟨", ("x", "i"), "⟩"], size=13, color=ORANGE, weight="600")
    for xx, nm in ((a - sg, [("a", "i"), " − σ"]), (a + sg, [("a", "i"), " + σ"])):
        line(f, pn, [(xx, 0), (xx, rho(xx))], INK, width=1.2, dash="4 3", opacity=0.8)
        lab(f, pn, xx, -0.1, nm, size=12.5, opacity=0.85)
    line(f, pn, [(a - 1.4, 1.0), (a + 0.05, 1.0)], INK, width=1.0, dash="3 3", opacity=0.6)
    lab(f, pn, a - 1.5, 0.97, ["꼭대기 높이 ", ("A", "i"), " = √(λ/π)"], size=12.5, anchor="end", opacity=0.85)
    lab(f, pn, a + sg + 0.25, 0.62, ["σ = 1/√(2λ)"], size=13, anchor="start", weight="600")
    lab(f, pn, 2.4, 0.3, ["λ 가 클수록 좁고 높다"], size=12, anchor="start", opacity=0.8)
    lab(f, pn, a, 0.33, "넓이 ≈ 0.68", size=12, opacity=0.85)
    cap = ("<b>그림 6</b> — 가우스 분포 <i>ρ</i>(<i>x</i>) = <i>A</i> e<sup>−λ(<i>x</i>−<i>a</i>)²</sup>. "
           "평균은 중심의 위치 <i>a</i> 와 같고, 폭은 표준편차 <i>σ</i> = 1/√(2λ) 로 정해진다. "
           "진하게 칠한 넓이는 평균에서 <i>σ</i> 이내에 있을 확률이며, 약 0.68이다.")
    FIGS["qm-gauss"] = f.render(cap)


# ---------------------------------------------------------------- qm-sample-hist: 표본 수와 히스토그램 (신규, 조정안 14 §5 03편)
# 방의 14명(AGES)에서 한 사람을 뽑아 나이를 적고 돌려보내는 시행을 되풀이한다 (복원 추출).
# 같은 난수열 하나의 앞 10개, 100개, 10,000개를 쓴다 — 아래 칸의 표본 평균 곡선과 위 세 칸이 같은 자료다.
# 04편 예제 1.B 그림(병 N 개의 위치 측정)과 짝이 되는 그림이다 (모양만 맞추고 코드는 각자).
SAMPLE_SEED = 6


def sample_ages(n_max=10000, seed=SAMPLE_SEED):
    room = [j for j, c in AGES.items() for _ in range(c)]
    rg = random.Random(seed)
    return [rg.choice(room) for _ in range(n_max)]


def fig_sample_hist():
    f = Fig("qm-sample-hist", 700, 500)
    s = sample_ages()
    ntot = sum(AGES.values())
    mu = sum(j * c for j, c in AGES.items()) / ntot
    sg = math.sqrt(sum((j - mu) ** 2 * c for j, c in AGES.items()) / ntot)
    # 위: 세 칸 — 상대도수 막대와 확률 P(j)
    for k, n in enumerate((10, 100, 10000)):
        x0 = 36 + k * 222
        pn = Panel(x0, 40, 200, 175, xmin=12.6, xmax=26.8, ymin=-0.11, ymax=0.62)
        for yv in (0.1, 0.2, 0.3, 0.4, 0.5):
            line(f, pn, [(12.8, yv), (26.4, yv)], INK, width=0.8, opacity=0.1)
            if k == 0:
                lab(f, pn, 12.55, yv - 0.012, "{:.1f}".format(yv), size=10, anchor="end", opacity=0.6)
        T(f, x0 + 100, 26, rich([("n", "i"), " = {:,}".format(n)], 14), size=14, weight="700", opacity=0.9)
        part = s[:n]
        freq = {j: part.count(j) / n for j in AGES}
        bars(f, pn, freq, BLUE, width=0.8, op=0.5)
        for j, c in AGES.items():
            line(f, pn, [(j - 0.4, c / ntot), (j + 0.4, c / ntot)], ORANGE, width=2.6)
        axis(f, pn, 12.8, 26.6, name="j")
        for j in (15, 20, 25):
            line(f, pn, [(j, 0), (j, -0.012)], INK, width=1.0, opacity=0.5)
            lab(f, pn, j, -0.06, str(j), size=11, opacity=0.65)
        mean_n = sum(part) / n
        line(f, pn, [(mu, 0), (mu, 0.5)], ORANGE, width=1.2, dash="4 3", opacity=0.8)
        line(f, pn, [(mean_n, 0), (mean_n, 0.5)], BLUE, width=1.6, dash="4 3")
        lab(f, pn, 13.0, 0.56, ["표본 평균 " + ("{:.1f}" if n == 10 else "{:.2f}").format(mean_n)], size=12, color=BLUE, anchor="start", weight="600")
    # 위 칸 범례
    T(f, 175, 238, rich(["막대: 상대도수 ", ("n", "i"), ("j", "_i"), " / ", ("n", "i")], 12.5), size=12.5, color=BLUE,
      weight="600")
    T(f, 420, 238, rich(["주황 선: 확률 ", ("P", "i"), "(", ("j", "i"), ") = ", ("N", "i"), "(", ("j", "i"), ")/14"], 12.5),
      size=12.5, color=ORANGE, weight="600")
    # 아래: 표본 평균의 수렴 (가로축 log n)
    pn = Panel(70, 270, 600, 190, xmin=-0.12, xmax=4.25, ymin=15.6, ymax=26.4)
    band_hi = samp(lambda t: (t, mu + sg / math.sqrt(10 ** t)), 0, 4, 120)
    band_lo = samp(lambda t: (t, mu - sg / math.sqrt(10 ** t)), 4, 0, 120)
    area(f, pn, band_hi + band_lo, INK, op=0.13)
    for yv in (16, 18, 20, 22, 24, 26):
        line(f, pn, [(-0.05, yv), (4.15, yv)], INK, width=0.8, opacity=0.1)
        lab(f, pn, -0.1, yv - 0.35, str(yv), size=11, anchor="end", opacity=0.6)
    line(f, pn, [(0, 15.6), (4.2, 15.6)], INK, width=1.1, opacity=0.6, arrow=True)
    for e in range(5):
        line(f, pn, [(e, 15.6), (e, 15.25)], INK, width=1.0, opacity=0.5)
        lab(f, pn, e, 14.55, "{:,}".format(10 ** e), size=11, opacity=0.65)
    lab(f, pn, 4.22, 14.55, [("n", "i")], size=13, anchor="start", opacity=0.75)
    line(f, pn, [(0, mu), (4.15, mu)], ORANGE, width=1.6, dash="5 4")
    lab(f, pn, 4.15, mu + 0.45, ["⟨", ("j", "i"), "⟩ = 21"], size=12.5, color=ORANGE, anchor="end", weight="600")
    pts, acc = [], 0
    for i, v in enumerate(s, start=1):
        acc += v
        if i <= 200 or i % 10 == 0:
            pts.append((math.log10(i), acc / i))
    line(f, pn, pts, BLUE, width=1.6)
    for n in (10, 100, 10000):
        m = sum(s[:n]) / n
        f.dot(pn, math.log10(n), m, BLUE, r=4.2)
    lab(f, pn, 1.25, 24.75, ["표본 평균이 시행 횟수 ", ("n", "i"), " 에 따라 변하는 모습"], size=12.5, anchor="start",
        opacity=0.9)
    lab(f, pn, 2.55, 18.3, ["회색 띠: ⟨", ("j", "i"), "⟩ ± σ/√", ("n", "i"), "   (σ ≈ 4.31, Problem 1.1)"], size=12, anchor="start",
        opacity=0.8)
    cap = ("<b>그림 3</b> — 방의 14명 가운데 한 사람을 무작위로 뽑아 나이를 적고 다시 돌려보내는 시행을 되풀이했다. "
           "위: 시행을 <i>n</i> = 10, 100, 10,000 번 했을 때 나이별 상대도수(파란 막대)와 확률 <i>P</i>(<i>j</i>)(주황 선). "
           "<i>n</i> 이 커질수록 막대의 높이가 주황 선에 가까워진다. 파란 점선은 표본 평균, 주황 점선은 expectation value 21이다. "
           "아래: 같은 시행에서 표본 평균이 <i>n</i> 에 따라 변하는 모습(가로축은 10배마다 같은 간격). "
           "회색 띠는 ⟨<i>j</i>⟩ ± <i>σ</i>/√<i>n</i> 이다. 표본 평균은 띠 안팎에서 흔들리면서 21에 다가간다.")
    FIGS["qm-sample-hist"] = f.render(cap)


fig_ages()
fig_spread()
fig_rock()
fig_polar()
fig_gauss()
fig_sample_hist()

if __name__ == "__main__":
    main(FIGS, "figs-qm03-preview.html", MANUSCRIPT, "양자역학 1 03 그림")
