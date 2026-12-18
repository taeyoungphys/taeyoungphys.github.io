# -*- coding: utf-8 -*-
"""양자역학 1 · 07 에렌페스트 정리 — 그림 모듈.

원고: documents/01_학부_노트/01_양자역학1/07_QM_07_초안.md
    python figs_qm07.py ../../../documents/01_학부_노트/01_양자역학1/07_QM_07_초안.md   → 이 편 원고에만 그림을 끼워 넣는다
    python figs_qm07.py --own                          → 위와 같다 (원고 경로를 모듈이 안다)
    python figs_qm07.py                                → figs-qm07-preview.html (이 편 그림만)

이 편의 그림 id (원고의 <!-- fig:ID --> … <!-- /fig:ID --> 표식과 같아야 한다)
  원고에 나오는 순서 (그림 번호)
    1 qm-momentum-logic      같은 식 ⟨p⟩ = m d⟨x⟩/dt, 논리 방향만 반대 — Griffiths 의 가정 vs 이 노트의 정리 (2026-12-09 신규)
    2 qm-force               ← 옛 qm04-force
    3 qm-ehrenfest-exact     Ehrenfest가 정확할 때와 아닐 때 — 2차 퍼텐셜 vs 4차 퍼텐셜의 ⟨x⟩(t) (2026-12-09 신규)
    4 qm-phase-momentum      ← 옛 qm04-phase

공통 도우미(gauss, axis, rho_mix, bars, Fig, Panel, line, area …)는 figs_qm_common.py 에 있다. 그쪽은 고치지 않는다.
한 편에서만 쓰는 도우미는 이 파일 안에 둔다. 새 그림 함수는 FIGS["id"] = f.render(cap) 로 이 파일의 FIGS 에 담는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_qm_common import *  # noqa: E402,F401,F403

MANUSCRIPT = "01_학부_노트/01_양자역학1/07_QM_07_초안.md"
FIGS = {}

# ---------------------------------------------------------------- qm-phase-momentum: phase가 운동량을 나른다 (예제 1.C) (옛 id qm04-phase)
def fig_phase_momentum():
    f = Fig("qm-phase-momentum", 700, 255)
    env = lambda x: (2 / math.pi) ** 0.25 * math.exp(-x * x)
    for x0, k, ttl, pv in ((20, 0.0, ["(가) ", ("k", "i"), " = 0 — 실수 함수"], ["⟨", ("p", "i"), "⟩ = 0"]),
                           (370, 7.0, ["(나) ", ("k", "i"), " > 0 — phase가 돈다"],
                            ["⟨", ("p", "i"), "⟩ = ℏ", ("k", "i")])):
        pn = Panel(x0, 40, 310, 170, xmin=-2.7, xmax=2.7, ymin=-1.1, ymax=1.2)
        T(f, x0 + 155, 24, rich(ttl, 13.5), size=13.5, weight="700", opacity=0.9)
        for s in (1, -1):
            line(f, pn, samp(lambda x: (x, s * env(x)), -2.6, 2.6, 160), INK, width=1.2, dash="4 3", opacity=0.5)
        line(f, pn, samp(lambda x: (x, env(x) * math.cos(k * x)), -2.6, 2.6, 400), BLUE, width=2.0)
        axis(f, pn, -2.6, 2.6)
        lab(f, pn, 0.95, 0.8, ["±|Ψ|"], size=12, anchor="start", opacity=0.7)
        lab(f, pn, -2.55, 0.95, ["Re Ψ"], size=12.5, color=BLUE, anchor="start", weight="600")
        lab(f, pn, 0, -1.17, pv, size=13, color=ORANGE, weight="600")
    cap = ("<b>그림 4</b> — 예제 1.C의 wave function Ψ = <i>A</i> e<sup>−<i>ax</i>²</sup> e<sup><i>ikx</i></sup> 의 실수부(파랑)와 "
           "크기 |Ψ|(점선). 두 경우 모두 |Ψ|² 이 같으므로 위치를 재는 것만으로는 구별할 수 없다. 하지만 (나)처럼 "
           "phase가 <i>x</i> 를 따라 돌면 운동량의 expectation value가 ℏ<i>k</i> 가 된다.")
    FIGS["qm-phase-momentum"] = f.render(cap)


# ---------------------------------------------------------------- qm-force: <F> 와 F(<x>) 는 다르다 (옛 id qm04-force)
def fig_force():
    f = Fig("qm-force", 700, 300)
    x0, sg = 0.9, 0.4
    F = lambda x: -x ** 3
    Fm = -(x0 ** 3 + 3 * x0 * sg * sg)
    pt = Panel(60, 18, 600, 170, xmin=-0.55, xmax=2.05, ymin=-3.4, ymax=0.75)
    line(f, pt, [(-0.5, 0), (2.0, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pt, 1.98, 0.18, [("x", "i")], size=13, anchor="end", opacity=0.7)
    line(f, pt, samp(lambda x: (x, F(x)), -0.5, 3.35 ** (1 / 3), 160), BLUE, width=2.2)
    lab(f, pt, 1.55, -3.15, [("F", "i"), "(", ("x", "i"), ") = −", ("x", "i"), "³"], size=13.5, color=BLUE,
        anchor="start", weight="600")
    line(f, pt, [(x0, 0.0), (x0, F(x0))], ORANGE, width=1.3, dash="4 3")
    f.dot(pt, x0, F(x0), ORANGE, r=5)
    lab(f, pt, x0 - 0.04, -1.07, [("F", "i"), "(⟨", ("x", "i"), "⟩) ≈ −0.73"], size=12.5, color=ORANGE,
        anchor="end", weight="600")
    line(f, pt, [(-0.5, Fm), (2.0, Fm)], AQUA, width=1.6, dash="6 4")
    lab(f, pt, -0.48, Fm - 0.45, ["⟨", ("F", "i"), "⟩ ≈ −1.16 — ρ 로 가중한 평균"], size=12.5, color=AQUA,
        anchor="start", weight="600")
    lab(f, pt, 1.2, -0.45, ["오른쪽으로 갈수록 힘이 급격히 세진다"], size=11.5, anchor="start", opacity=0.75)
    pb = Panel(60, 205, 600, 70, xmin=-0.55, xmax=2.05, ymin=-0.05, ymax=1.15)
    rho = lambda x: math.exp(-(x - x0) ** 2 / (2 * sg * sg))
    cv = samp(lambda x: (x, rho(x)), -0.5, 2.0, 200)
    area(f, pb, cv + [(2.0, 0), (-0.5, 0)], BLUE, op=0.16)
    line(f, pb, cv, BLUE, width=1.8)
    line(f, pb, [(-0.5, 0), (2.0, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pb, [(x0, 0), (x0, 1.1)], ORANGE, width=1.3, dash="4 3")
    lab(f, pb, x0 + 0.04, 1.14, ["⟨", ("x", "i"), "⟩"], size=12.5, color=ORANGE, anchor="start", weight="600")
    lab(f, pb, 1.55, 0.55, ["ρ(", ("x", "i"), ") = |Ψ|²"], size=12.5, color=BLUE, anchor="start", weight="600")
    cap = ("<b>그림 2</b> — 퍼텐셜 <i>V</i> = <i>x</i>⁴/4, 즉 힘 <i>F</i>(<i>x</i>) = −<i>x</i>³ 속의 입자(단위는 생략). "
           "아래쪽 곡선은 확률밀도이며, ⟨<i>x</i>⟩ = 0.9, <i>σ</i> = 0.4 인 가우스 분포로 잡았다. Ehrenfest theorem에서 "
           "⟨<i>p</i>⟩ 를 바꾸는 것은 확률밀도로 가중한 평균 힘 ⟨<i>F</i>⟩ 이다. <i>F</i>(<i>x</i>) 의 그래프가 "
           "직선이 아니면 이 값은 일반적으로 평균 위치에서의 힘 <i>F</i>(⟨<i>x</i>⟩) 와 다르다.")
    FIGS["qm-force"] = f.render(cap)


# ---------------------------------------------------------------- qm-momentum-logic: 같은 식, 논리 방향만 반대 (신규, 2026-12-09)
def fig_momentum_logic():
    f = Fig("qm-momentum-logic", 700, 236)
    from figs import box
    phat = '<tspan font-family="Georgia, serif">p̂</tspan>'   # 명조로 쓰는 까닭은 figs_qm01.py 의 hat 설명 참고
    ph = [(phat, "i")]                       # 모자는 결합 문자(U+0302) — figs_qm01.py 와 같은 방식

    def row(y, ttl, b1, s1, c1, b3, s3):
        T(f, 20, y - 10, rich(ttl, 13.5), size=13.5, anchor="start", weight="700", opacity=0.9)
        box(f, 20, y, 205, 62, c1, fill_op=0.10)
        T(f, 122.5, y + 27, rich(b1, 14), size=14, color=c1, weight="600")
        T(f, 122.5, y + 48, rich(s1, 11.5), size=11.5, opacity=0.85)
        T(f, 241, y + 37, "+", size=18, weight="700", opacity=0.8)
        box(f, 257, y, 150, 62, INK, fill_op=0.04, width=1.2)
        T(f, 332, y + 27, "Schrödinger equation", size=13.5, weight="600")
        T(f, 332, y + 48, rich(s3[0], 11.5), size=11.5, opacity=0.85)
        arrow(f, "M %.1f %.1f L %.1f %.1f" % (413, y + 31, 447, y + 31), INK, width=1.6, opacity=0.8)
        T(f, 430, y + 22, "계산", size=11, opacity=0.7)
        box(f, 453, y, 227, 62, AQUA, fill_op=0.10)
        T(f, 566.5, y + 27, rich(b3, 14), size=14, color=AQUA, weight="600")
        T(f, 566.5, y + 48, rich(s3[1], 11.5), size=11.5, opacity=0.85)

    row(36, ["(가) Griffiths §1.5의 방법"],
        ["⟨", ("p", "i"), "⟩ = ", ("m", "i"), " d⟨", ("x", "i"), "⟩/d", ("t", "i")],
        ["받아들인다 — 가정 (식 1.32~1.33)"], ORANGE,
        ["⟨", ("p", "i"), "⟩ = ∫Ψ", ("*", "^"), "(−", ("i", "i"), "ℏ ∂/∂", ("x", "i"), ")Ψ d", ("x", "i")],
        (["postulate"], ["얻는다 — 운동량 operator의 꼴을 읽어 낸다"]))
    row(150, ["(나) 이 노트의 방법 (01편 → 07편)"],
        ["⟨", ("p", "i"), "⟩ = ∫Ψ", ("*", "^")] + ph + ["Ψ d", ("x", "i")],
        ["받아들인다 — 01편 ", (phat, "i"), " 와 끼워 넣기"], BLUE,
        ["⟨", ("p", "i"), "⟩ = ", ("m", "i"), " d⟨", ("x", "i"), "⟩/d", ("t", "i")],
        (["01편 ② + postulate ③"], ["얻는다 — 정리 (이 절에서 증명)"]))
    cap = ("<b>그림 1</b> — 운동량의 expectation value를 다루는 두 가지 방법. 두 방법 모두 Schrödinger equation을 쓰고 같은 "
           "식 두 개가 나오지만, 무엇을 받아들이고 무엇을 결과로 얻는지가 서로 반대이다. Griffiths는 "
           "⟨<i>p</i>⟩ = <i>m</i> d⟨<i>x</i>⟩/d<i>t</i> 를 가정하고 운동량 operator의 꼴을 읽어 낸다. 이 노트는 01편에서 "
           "정의한 운동량 operator를 Ψ<sup>*</sup> 와 Ψ 사이에 끼워 ⟨<i>p</i>⟩ 를 계산한다는 postulate를 받아들인다. "
           "그러면 Griffiths가 가정한 식을 증명할 수 있다. (가)의 왼쪽 상자와 (나)의 오른쪽 상자, "
           "(가)의 오른쪽 상자와 (나)의 왼쪽 상자가 같은 식이다. (나)의 Schrödinger equation은 01편의 정의 "
           "②(Hamiltonian operator)를 postulate ③에 넣은 것이다.")
    FIGS["qm-momentum-logic"] = f.render(cap)


# ---------------------------------------------------------------- qm-ehrenfest-exact: Ehrenfest 가 정확할 때와 아닐 때 (신규, 2026-12-09)
# 단위 ℏ = m = 1. 두 퍼텐셜 모두 고전 입자를 x0 = 4 에 정지시켜 놓으면 주기가 2π 가 되게 잡았다.
#   (가) V = x²/2 (ω = 1)        — ⟨x⟩(t) = 4 cos t, σ(t)² = σ0² cos²t + sin²t/(4σ0²) (해석해)
#   (나) V = λx⁴, λ = 0.0217688  — 고전 주기 T = (4·1.3110288)/(x0·√(2λ)) = 2π 가 되는 값
# 처음 파동함수는 둘 다 x0 = 4, σ0 = 0.5 인 실수 가우스 함수(⟨p⟩ = 0).
# (나) 의 ⟨x⟩(t), σ(t) 는 split-step Fourier 법(numpy, 격자 8192 점 · 폭 80, Δt = 0.0005)으로 0 ≤ t ≤ 3T 를
# 180 등분해 계산한 값이다. 격자 4096 점 · Δt = 0.002 와 비교한 차이는 1e-5 미만이다. 같은 방법으로 (가) 를 계산하면
# 해석해와 1e-5 이내로 맞는다. 다시 만들려면 _simulate_quartic() (numpy 필요).
_QX_LAM, _QX_X0, _QX_S0 = 0.021768811396488234, 4.0, 0.5
_QX_MEAN = [
    4.000, 3.968, 3.874, 3.722, 3.518, 3.270, 2.986, 2.675, 2.342, 1.996, 1.640, 1.277, 0.911, 0.543,
    0.173, -0.197, -0.566, -0.933, -1.297, -1.654, -2.001, -2.332, -2.642, -2.924, -3.171, -3.377,
    -3.535, -3.643, -3.696, -3.696, -3.643, -3.540, -3.392, -3.202, -2.978, -2.723, -2.444, -2.144,
    -1.828, -1.500, -1.162, -0.817, -0.469, -0.118, 0.231, 0.576, 0.913, 1.239, 1.550, 1.841, 2.109,
    2.348, 2.556, 2.728, 2.864, 2.960, 3.017, 3.033, 3.011, 2.951, 2.856, 2.728, 2.569, 2.383, 2.173,
    1.942, 1.693, 1.428, 1.153, 0.869, 0.580, 0.289, 0.000, -0.284, -0.559, -0.823, -1.072, -1.303,
    -1.513, -1.700, -1.862, -1.998, -2.106, -2.185, -2.235, -2.256, -2.248, -2.213, -2.152, -2.065,
    -1.955, -1.825, -1.675, -1.508, -1.327, -1.134, -0.932, -0.723, -0.512, -0.299, -0.088, 0.119,
    0.318, 0.508, 0.687, 0.852, 1.002, 1.135, 1.250, 1.346, 1.423, 1.479, 1.516, 1.532, 1.528, 1.505,
    1.464, 1.406, 1.332, 1.244, 1.142, 1.029, 0.907, 0.777, 0.642, 0.502, 0.361, 0.219, 0.080, -0.056,
    -0.187, -0.311, -0.427, -0.534, -0.630, -0.715, -0.788, -0.848, -0.896, -0.930, -0.951, -0.959,
    -0.955, -0.939, -0.911, -0.872, -0.824, -0.766, -0.701, -0.629, -0.551, -0.469, -0.384, -0.297,
    -0.210, -0.123, -0.038, 0.044, 0.123, 0.197, 0.266, 0.329, 0.385, 0.434, 0.475, 0.509, 0.534, 0.552,
    0.562, 0.563, 0.557, 0.544, 0.524, 0.499, 0.467, 0.431, 0.391, 0.347, 0.300, 0.252, 0.202]
_QX_SIG = [
    0.500, 0.499, 0.498, 0.497, 0.500, 0.506, 0.519, 0.538, 0.563, 0.595, 0.632, 0.675, 0.723, 0.775,
    0.831, 0.891, 0.952, 1.013, 1.071, 1.123, 1.164, 1.191, 1.198, 1.184, 1.147, 1.085, 1.003, 0.906,
    0.803, 0.707, 0.636, 0.607, 0.631, 0.700, 0.798, 0.913, 1.033, 1.153, 1.270, 1.382, 1.488, 1.587,
    1.678, 1.760, 1.831, 1.888, 1.930, 1.954, 1.959, 1.943, 1.907, 1.851, 1.778, 1.693, 1.600, 1.507,
    1.421, 1.352, 1.308, 1.295, 1.316, 1.369, 1.449, 1.548, 1.660, 1.777, 1.896, 2.010, 2.118, 2.215,
    2.299, 2.369, 2.423, 2.459, 2.478, 2.479, 2.463, 2.431, 2.385, 2.328, 2.263, 2.194, 2.125, 2.061,
    2.007, 1.967, 1.944, 1.940, 1.957, 1.992, 2.044, 2.109, 2.183, 2.261, 2.341, 2.418, 2.489, 2.552,
    2.606, 2.648, 2.679, 2.697, 2.703, 2.697, 2.682, 2.657, 2.625, 2.588, 2.548, 2.509, 2.471, 2.439,
    2.413, 2.395, 2.387, 2.389, 2.401, 2.421, 2.449, 2.483, 2.521, 2.561, 2.601, 2.639, 2.674, 2.705,
    2.730, 2.749, 2.761, 2.768, 2.768, 2.763, 2.753, 2.740, 2.724, 2.706, 2.688, 2.670, 2.654, 2.641,
    2.631, 2.626, 2.624, 2.627, 2.633, 2.643, 2.656, 2.671, 2.687, 2.703, 2.720, 2.735, 2.749, 2.760,
    2.770, 2.777, 2.782, 2.784, 2.783, 2.781, 2.776, 2.770, 2.763, 2.756, 2.748, 2.742, 2.737, 2.733,
    2.730, 2.729, 2.729, 2.731, 2.734, 2.738, 2.744, 2.750, 2.756, 2.763, 2.769, 2.775, 2.780]


def _simulate_quartic(N=8192, L=80.0, dt=0.0005, nout=181):
    """_QX_MEAN, _QX_SIG 를 다시 계산한다 (그림을 만들 때는 부르지 않는다). numpy 가 필요하다."""
    import numpy as np
    x = np.linspace(-L / 2, L / 2, N, endpoint=False)
    dx = x[1] - x[0]
    k = 2 * np.pi * np.fft.fftfreq(N, dx)
    psi = np.exp(-(x - _QX_X0) ** 2 / (4 * _QX_S0 ** 2)).astype(complex)
    psi /= np.sqrt(np.sum(abs(psi) ** 2) * dx)
    tout = 6 * np.pi / (nout - 1)
    nsub = int(round(tout / dt))
    h = tout / nsub
    eV = np.exp(-0.5j * _QX_LAM * x ** 4 * h)
    eK = np.exp(-0.5j * k * k * h)
    mean, sig = [], []
    for i in range(nout):
        if i:
            for _ in range(nsub):
                psi = eV * np.fft.ifft(eK * np.fft.fft(eV * psi))
        r = abs(psi) ** 2 * dx
        m = float(np.sum(x * r))
        mean.append(m)
        sig.append(float(np.sqrt(np.sum(x * x * r) - m * m)))
    return mean, sig


def _classical(force, x0, t1, n, sub=60):
    """정지 상태에서 출발한 고전 입자 (m = 1) 의 x(t). RK4."""
    h = t1 / n / sub
    x, v, out = x0, 0.0, [x0]
    for _ in range(n):
        for _ in range(sub):
            k1x, k1v = v, force(x)
            k2x, k2v = v + h / 2 * k1v, force(x + h / 2 * k1x)
            k3x, k3v = v + h / 2 * k2v, force(x + h / 2 * k2x)
            k4x, k4v = v + h * k3v, force(x + h * k3x)
            x += h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
            v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        out.append(x)
    return out


def fig_ehrenfest_exact():
    f = Fig("qm-ehrenfest-exact", 700, 414)
    n = len(_QX_MEAN) - 1
    per = 2 * math.pi
    ts = [3 * per * j / n for j in range(n + 1)]
    u = [t / per for t in ts]                       # 가로축: 고전 주기 T 를 단위로 잰 시간
    s0 = _QX_S0
    hm = [_QX_X0 * math.cos(t) for t in ts]
    hs = [math.sqrt(s0 * s0 * math.cos(t) ** 2 + math.sin(t) ** 2 / (4 * s0 * s0)) for t in ts]
    hc = _classical(lambda x: -x, _QX_X0, 3 * per, n)
    qc = _classical(lambda x: -4 * _QX_LAM * x ** 3, _QX_X0, 3 * per, n)
    panels = (
        (52, ["(가) ", ("V", "i"), " = ", ("x", "i"), "²/2 (2차) — ⟨", ("x", "i"), "⟩ 가 고전 궤적과 정확히 겹친다"],
         hm, hs, hc, ["폭이 변해도 ⟨", ("x", "i"), "⟩ 는 고전 궤적을 따른다"]),
        (250, ["(나) ", ("V", "i"), " = λ", ("x", "i"), "⁴ (4차) — ⟨", ("x", "i"), "⟩ 가 고전 궤적에서 점점 어긋난다"],
         _QX_MEAN, _QX_SIG, qc, ["⟨", ("F", "i"), "⟩ ≠ ", ("F", "i"), "(⟨", ("x", "i"), "⟩) 라서 진폭이 줄어든다"]),
    )
    # 범례
    lx = 360
    line(f, Panel(0, 0, 700, 414, 0, 700, 414, 0), [(lx, 14), (lx + 26, 14)], ORANGE, width=1.8, dash="5 4")
    T(f, lx + 32, 18, "고전 입자의 " + rich([("x", "i"), "(", ("t", "i"), ")"], 12), size=12, anchor="start", opacity=0.9)
    line(f, Panel(0, 0, 700, 414, 0, 700, 414, 0), [(lx + 130, 14), (lx + 156, 14)], BLUE, width=2.2)
    T(f, lx + 162, 18, rich(["⟨", ("x", "i"), "⟩(", ("t", "i"), ")"], 12), size=12, anchor="start", opacity=0.9)
    f.raw('<rect x="%.1f" y="8" width="22" height="12" fill="%s" fill-opacity="0.18"/>' % (lx + 222, BLUE))
    T(f, lx + 250, 18, rich(["⟨", ("x", "i"), "⟩ ± σ"], 12), size=12, anchor="start", opacity=0.9)
    for y0, ttl, mean, sig, cl, note in panels:
        T(f, 20, y0 - 8, rich(ttl, 13.5), size=13.5, anchor="start", weight="700", opacity=0.9)
        pn = Panel(52, y0, 620, 140, xmin=-0.04, xmax=3.12, ymin=-7.4, ymax=6.0)
        for j in (1, 2, 3):
            line(f, pn, [(j, -7.4), (j, 6.0)], INK, width=1.0, opacity=0.14)
        band = [(a, m + s) for a, m, s in zip(u, mean, sig)] + [(a, m - s) for a, m, s in reversed(list(zip(u, mean, sig)))]
        area(f, pn, band, BLUE, op=0.18)
        line(f, pn, [(0, 0), (3.08, 0)], INK, width=1.1, opacity=0.6, arrow=True)
        lab(f, pn, 3.07, -1.9, [("t", "i")], size=13, anchor="end", opacity=0.7)
        lab(f, pn, 0.03, 5.3, [("x", "i")], size=13, anchor="start", opacity=0.7)
        for yv, ys in ((4, "4"), (0, "0"), (-4, "−4")):                 # 세로 눈금 (검토 지적 19)
            line(f, pn, [(-0.035, yv), (0.0, yv)], INK, width=1.0, opacity=0.6)
            lab(f, pn, -0.045, yv, [ys], size=11, anchor="end", opacity=0.7, dy=4)
        line(f, pn, list(zip(u, mean)), BLUE, width=2.4)
        line(f, pn, list(zip(u, cl)), ORANGE, width=1.8, dash="5 4")     # 고전 궤적을 위에 — (가) 에서 겹친 것이 보이게
        lab(f, pn, 2.97, -7.0, note, size=11.5, anchor="end", opacity=0.8)
    pb = Panel(52, 250, 620, 140, xmin=-0.04, xmax=3.12, ymin=-7.4, ymax=6.0)
    for j, s in ((0, "0"), (1, "T"), (2, "2T"), (3, "3T")):
        lab(f, pb, j, -9.0, [(s, "i") if s != "0" else s], size=12, opacity=0.7)
    cap = ("<b>그림 3</b> — 같은 실수 가우스 wave packet(처음 위치 4, 폭 σ = 0.5, ⟨<i>p</i>⟩ = 0)을 두 퍼텐셜에 놓고 "
           "Schrödinger equation을 수치로 풀었다(단위 ℏ = <i>m</i> = 1). 주황 점선은 같은 곳에서 정지 상태로 출발한 "
           "고전 입자, 파랑 실선은 ⟨<i>x</i>⟩, 옅은 띠는 ⟨<i>x</i>⟩ ± σ 이다. 가로축은 고전 운동의 주기 <i>T</i> 를 "
           "단위로 잰 시간이다(두 퍼텐셜 모두 <i>T</i> = 2π 가 되게 세기를 골랐다). (가) 2차 퍼텐셜에서는 "
           "⟨<i>F</i>⟩ = <i>F</i>(⟨<i>x</i>⟩) 가 정확히 성립하므로, wave packet의 폭이 변하는데도 ⟨<i>x</i>⟩ 가 고전 궤적과 겹친다. "
           "(나) 4차 퍼텐셜에서는 처음 반 주기 동안은 거의 겹치지만, 시간이 갈수록 ⟨<i>x</i>⟩ 가 고전 궤적보다 조금씩 앞서고 "
           "진폭이 줄어든다.")
    FIGS["qm-ehrenfest-exact"] = f.render(cap)


fig_momentum_logic()
fig_force()
fig_ehrenfest_exact()
fig_phase_momentum()

if __name__ == "__main__":
    main(FIGS, "figs-qm07-preview.html", MANUSCRIPT, "양자역학 1 07 그림")
