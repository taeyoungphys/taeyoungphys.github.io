# -*- coding: utf-8 -*-
"""대학원 QM 03편 — Schrödinger equation과 probability flux 의 그림.

    gqm-local-potential  그림 1   local potential 과 nonlocal potential 의 matrix element
    (그림 2 는 강의 09 p.8 캡처)
    gqm-bound-scattering 그림 3   E 와 먼 곳의 V 를 견준 두 경우
    gqm-shooting         그림 4   E 가 eigenvalue 에서 벗어나면 u 가 발산한다
    gqm-flux-cell        그림 5   상자 안의 ρ 와 j, 좁은 구간을 드나드는 흐름
    gqm-phase-front      그림 6   같은 phase 의 면과 ∇S
    gqm-hj-rays          그림 7   Hamilton–Jacobi equation 의 파면과 궤도
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PI = math.pi


def bisect(fn, a, b):
    fa = fn(a)
    for _ in range(100):
        c = (a + b) / 2
        fc = fn(c)
        if fa * fc <= 0:
            b = c
        else:
            a, fa = c, fc
    return (a + b) / 2


class Well:
    """깊이 V0, 폭 2a 인 우물. 길이의 단위는 a, 에너지의 단위는 V0, z0 = √(2mV0) a/ħ."""

    def __init__(self, z0):
        self.z0 = z0

    def even(self):
        q = bisect(lambda q: q * math.sin(q) - math.sqrt(self.z0 ** 2 - q * q) * math.cos(q), 1e-6, min(self.z0, PI / 2) - 1e-9)
        return q * q / self.z0 ** 2 - 1

    def odd(self):
        q = bisect(lambda q: q * math.cos(q) + math.sqrt(self.z0 ** 2 - q * q) * math.sin(q), PI / 2 + 1e-9, min(self.z0, PI) - 1e-9)
        return q * q / self.z0 ** 2 - 1

    def from_left(self, e):
        """왼쪽에서 e^{κx} 로 시작한 해. u(−a) = 1 로 맞춘다."""
        q, k = self.z0 * math.sqrt(1 + e), self.z0 * math.sqrt(-e)
        inside = lambda x: math.cos(q * (x + 1)) + k / q * math.sin(q * (x + 1))
        slope = lambda x: -q * math.sin(q * (x + 1)) + k * math.cos(q * (x + 1))
        A, B = (inside(1) + slope(1) / k) / 2, (inside(1) - slope(1) / k) / 2

        def u(x):
            if x < -1:
                return math.exp(k * (x + 1))
            if x <= 1:
                return inside(x)
            return A * math.exp(k * (x - 1)) + B * math.exp(-k * (x - 1))
        return u


# ---------------------------------------------------------------- 그림 1
def local_potential():
    f = Fig("gqm-local-potential", W, 296)
    n, c = 7, 26.0
    for left, kind, col in ((46, "local", BLUE), (284, "nonlocal", ORANGE)):
        top = 62
        T(f, left + n * c / 2, 20, kind, size=17, weight="700", color=col)
        T(f, left + n * c / 2, 52, rich([("x", "i"), "′"], FS), size=FS)
        T(f, left - 14, top + n * c / 2 + 5, rich([("x", "i"), "″"], FS), size=FS, anchor="end")
        for r in range(n):
            for s in range(n):
                y, x = (r - 3) / 3.0, (s - 3) / 3.0
                if kind == "local":
                    v = 0.35 + 0.6 * x * x if r == s else 0.0
                else:
                    v = 0.95 * math.exp(-1.3 * y * y) * math.exp(-1.3 * x * x)
                f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%.2f" '
                      'stroke="%s" stroke-width="0.8" stroke-opacity="0.35"/>'
                      % (left + s * c, top + r * c, c, c, col, v, INK))
        if kind == "local":
            T(f, left + 1.5 * c, top + 5.5 * c + 6, "0", size=20, opacity=0.8)
            T(f, left + 5.5 * c, top + 1.5 * c + 6, "0", size=20, opacity=0.8)
            T(f, left + n * c / 2, 276, rich([("V", "i"), "(", ("x", "i"), "′) ", ("δ", "i"), "(", ("x", "i"), "′ − ", ("x", "i"), "″)"], FS), size=FS)
        else:
            T(f, left + n * c / 2, 276, rich([("v", "i"), ("1", "_"), "(", ("x", "i"), "″) ", ("v", "i"), ("2", "_"), "(", ("x", "i"), "′)"], FS), size=FS)
    FIGS[f.fid] = f.render(cap(1, "위치를 일곱 점으로 끊어 나타낸 퍼텐셜의 matrix element ⟨<i>x</i>″|<i>V</i>|<i>x</i>′⟩. 진할수록 크기가 크다. "
        "Local 퍼텐셜은 대각선에만 값이 있으므로 <i>x</i>″에서의 결과에 <i>x</i>″에서의 wave function만 쓰인다. "
        "Nonlocal 퍼텐셜은 대각선 밖에도 값이 있어서 다른 자리의 wave function까지 쓰인다."))


# ---------------------------------------------------------------- 그림 3
def bound_scattering():
    f = Fig("gqm-bound-scattering", W, 330)
    w = Well(3.0)
    X = 3.6
    for left, ttl, col in ((14, "bound", BLUE), (254, "scattering", ORANGE)):
        pn = Panel(left, 40, 212, 236, xmin=-X, xmax=X, ymin=-1.18, ymax=1.25)
        T(f, left + 106, 20, ttl, size=17, weight="700", color=col)
        if ttl == "scattering":
            area(f, pn, [(-X, 0), (X, 0), (X, 1.25), (-X, 1.25)], ORANGE, op=0.13)
        line(f, pn, [(-X, 0), (-1, 0), (-1, -1), (1, -1), (1, 0), (X, 0)], INK, width=2.2, opacity=0.8)
        if ttl == "bound":
            for e in (w.even(), w.odd()):
                u = w.from_left(e)
                mx = max(abs(u(x / 50)) for x in range(-60, 61))
                line(f, pn, [(-X, e), (X, e)], INK, width=1.0, dash="4 4", opacity=0.5)
                # 오른쪽 바깥에서는 반올림 오차로 커지는 항이 섞이므로 대칭을 쓴다
                sgn = 1 if e == w.even() else -1
                uu = lambda x: u(x) if x < 1 else sgn * u(-x)
                line(f, pn, samp(lambda x: (x, e + 0.2 * uu(x) / mx), -X, X, 160), BLUE, width=2.6)
            T(f, pn.sx(X) - 2, pn.sy(w.even()) + 20, rich(sub("E", "1"), FS), size=FS, anchor="end")
            T(f, pn.sx(X) - 2, pn.sy(w.odd()) + 20, rich(sub("E", "2"), FS), size=FS, anchor="end")
        else:
            e = 0.55
            q, k = 3 * math.sqrt(1 + e), 3 * math.sqrt(e)
            A, B = math.cos(q), -q / k * math.sin(q)
            u = lambda x: math.cos(q * x) if abs(x) < 1 else A * math.cos(k * (abs(x) - 1)) + B * math.sin(k * (abs(x) - 1))
            line(f, pn, [(-X, e), (X, e)], INK, width=1.0, dash="4 4", opacity=0.5)
            line(f, pn, samp(lambda x: (x, e + 0.17 * u(x)), -X, X, 240), ORANGE, width=2.6)
            T(f, pn.sx(X) - 2, pn.sy(e) - 7, rich([("E", "i")], FS), size=FS, anchor="end")
    T(f, 232, 40 + 236 * 1.25 / 2.43 - 10, rich([("V", "i"), " → 0"], FS), size=FS, anchor="end", opacity=0.9)
    T(f, 120, 306, rich([("E", "i"), " &lt; 0: discrete"], FS), size=FS, weight="600")
    T(f, 360, 306, rich([("E", "i"), " &gt; 0: continuous"], FS), size=FS, weight="600")
    FIGS[f.fid] = f.render(cap(3, "먼 곳에서 <i>V</i> = 0인 우물의 energy eigenfunction. <i>E</i> &lt; 0이면 바깥에서 0으로 줄어드는 해가 "
        "정해진 에너지에서만 나온다. 이 우물에서는 두 개이다. <i>E</i> &gt; 0이면 바깥에서도 진동하는 해가 모든 에너지에서 나온다. "
        "각 곡선은 그 에너지의 높이에 그렸다. 우물의 깊이는 √(2<i>mV</i><sub>0</sub>) <i>a</i>/ħ = 3이 되도록 잡았다 (2<i>a</i>는 우물의 폭)."))


# ---------------------------------------------------------------- 그림 4
def shooting():
    f = Fig("gqm-shooting", W, 290)
    w = Well(2.0)
    e0 = w.even()
    pn = Panel(16, 20, 350, 232, xmin=-3, xmax=3.6, ymin=-1.6, ymax=3.0)
    area(f, pn, [(-1, -1.6), (1, -1.6), (1, 3.0), (-1, 3.0)], INK, op=0.07)
    arr(f, pn, (-3, 0), (3.75, 0), INK, width=1.2, opacity=0.7)
    ends = {}
    for e, col in ((e0 - 0.03, ORANGE), (e0 + 0.03, AQUA), (e0, BLUE)):
        u = w.from_left(e)
        g = (lambda x: u(x) if x < 1 else u(-x)) if col == BLUE else u
        pts = [p for p in samp(lambda x: (x, g(x)), -3, 3.6, 330)]
        cut = next((i for i, p in enumerate(pts) if p[1] > 2.9 or p[1] < -1.5), len(pts))
        pts = pts[:cut]
        ends[col] = pts[-1]
        line(f, pn, pts, col, width=2.8 if col == BLUE else 2.3)
    T(f, pn.sx(-0.0), pn.sy(-1.6) + 22, "well", size=FS, opacity=0.8)
    T(f, pn.sx(3.6), pn.sy(0) + 21, rich([("x", "i")], FS), size=FS)
    T(f, pn.sx(-2.95), pn.sy(2.55), rich([("u", "i"), "(", ("x", "i"), ")"], FS), size=FS, anchor="start")
    x, y = pn.p(*ends[ORANGE])
    T(f, x + 10, y + 12, rich([("E", "i"), " &lt; ", ("E", "i"), ("1", "_")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    x, y = pn.p(*ends[AQUA])
    T(f, x + 10, y + 2, rich([("E", "i"), " &gt; ", ("E", "i"), ("1", "_")], FS), size=FS, anchor="start", color=AQUA, weight="700")
    T(f, pn.sx(3.6) + 14, pn.sy(0) - 8, rich([("E", "i"), " = ", ("E", "i"), ("1", "_")], FS), size=FS, anchor="start", color=BLUE, weight="700")
    FIGS[f.fid] = f.render(cap(4, "왼쪽 먼 곳에서 0으로 가는 해를 오른쪽으로 이어 그린 것. 에너지가 eigenvalue <i>E</i><sub>1</sub>과 정확히 같을 때에만 "
        "오른쪽에서도 0으로 간다. 주황색과 초록색은 우물 깊이의 3%만큼 낮추고 높인 에너지이고, 서로 반대쪽으로 발산한다. "
        "우물의 깊이는 √(2<i>mV</i><sub>0</sub>) <i>a</i>/ħ = 2이고, 회색 띠가 우물이다."))


# ---------------------------------------------------------------- 그림 5
def flux_cell():
    f = Fig("gqm-flux-cell", W, 372)
    s = lambda n, x: math.sqrt(2) * math.sin(n * PI * x)
    rho = lambda x, p: (s(1, x) ** 2 + s(2, x) ** 2) / 2 + s(1, x) * s(2, x) * math.cos(p)
    j = lambda x: math.sin(PI * x) ** 3
    p0, p1 = PI / 2, PI / 2 + 0.28
    xa, xb = 0.64, 0.74
    top = Panel(54, 18, 400, 150, xmin=0, xmax=1, ymin=0, ymax=2.45)
    bot = Panel(54, 196, 400, 128, xmin=0, xmax=1, ymin=0, ymax=1.6)
    for pn in (top, bot):
        area(f, pn, [(xa, 0), (xb, 0), (xb, pn.ymax), (xa, pn.ymax)], AQUA, op=0.22)
        for x in (0, 1):
            line(f, pn, [(x, 0), (x, pn.ymax)], INK, width=2.0, opacity=0.8)
        line(f, pn, [(0, 0), (1, 0)], INK, width=1.2, opacity=0.7)
    line(f, top, samp(lambda x: (x, rho(x, p0)), 0, 1, 160), BLUE, width=2.6)
    line(f, top, samp(lambda x: (x, rho(x, p1)), 0, 1, 160), BLUE, width=2.0, dash="6 4", opacity=0.85)
    line(f, bot, samp(lambda x: (x, j(x)), 0, 1, 160), ORANGE, width=2.6)
    T(f, 46, 34, rich([("ρ", "i")], 18), size=18, anchor="end", color=BLUE, weight="700")
    T(f, 46, 212, rich([("j", "i")], 18), size=18, anchor="end", color=ORANGE, weight="700")
    # 구간을 드나드는 흐름. 길이는 j 에 비례한다
    k = 0.17
    arr(f, bot, (xa - k * j(xa), 1.3), (xa, 1.3), ORANGE, width=3.0)
    arr(f, bot, (xb, 1.3), (xb + k * j(xb), 1.3), ORANGE, width=3.0)
    T(f, bot.sx(xa - k * j(xa)) - 8, bot.sy(1.3) + 5, "in", size=FS, color=ORANGE, weight="700", anchor="end")
    T(f, bot.sx(xb + k * j(xb)) + 8, bot.sy(1.3) + 5, "out", size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, top.sx((xa + xb) / 2), top.sy(2.45) + 16, "up", size=FS, color=AQUA, weight="700")
    for x, t in ((0, "0"), (0.5, rich([("L", "i"), "/2"], FS)), (1, rich([("L", "i")], FS))):
        T(f, bot.sx(x), bot.sy(0) + 22, t, size=FS)
    T(f, bot.sx(0.5), bot.sy(0) + 44, rich([("x", "i")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(5, "우물에 갇힌 입자의 <i>ρ</i>와 <i>j</i>. 본문의 예에서 <i>ωt</i> = π/2일 때이고, 점선은 조금 뒤의 <i>ρ</i>이다. "
        "초록 구간에서는 왼쪽으로 들어오는 흐름이 오른쪽으로 나가는 흐름보다 많다. 두 흐름의 차이만큼 이 구간의 확률이 늘어난다."))


# ---------------------------------------------------------------- 그림 6
def phase_front():
    f = Fig("gqm-phase-front", W, 300)
    R = 3.0
    lam = 1.05
    # 왼쪽: plane wave
    pl = Panel(10, 34, 216, 216, xmin=-R, xmax=R, ymin=-R, ymax=R)
    T(f, 118, 20, "plane wave", size=17, weight="700", color=BLUE)
    th = math.radians(28)
    n, tg = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    f.begin_clip(pl, pad=0)
    for i in range(-4, 5):
        c = (n[0] * i * lam, n[1] * i * lam)
        line(f, pl, [(c[0] - 6 * tg[0], c[1] - 6 * tg[1]), (c[0] + 6 * tg[0], c[1] + 6 * tg[1])], BLUE, width=1.8, opacity=0.9)
    f.end_clip()
    for a, b in ((-1.35, -1.3), (-1.35, 1.3), (0.75, 0.0), (0.75, -2.0), (0.4, 2.0)):
        a = round(a / lam) * lam
        p = (n[0] * a + tg[0] * b, n[1] * a + tg[1] * b)
        arr(f, pl, p, (p[0] + 0.95 * n[0], p[1] + 0.95 * n[1]), ORANGE, width=2.6)
    # 오른쪽: spherical wave e^{ikr}/r
    pr = Panel(254, 34, 216, 216, xmin=-R, xmax=R, ymin=-R, ymax=R)
    T(f, 362, 20, "spherical wave", size=17, weight="700", color=BLUE)
    f.begin_clip(pr, pad=0)
    for i in range(1, 5):
        r = i * lam * 0.96
        line(f, pr, samp(lambda t: (r * math.cos(t), r * math.sin(t)), 0, 2 * PI, 120), BLUE, width=1.8, opacity=0.9, close=True)
    f.end_clip()
    f.dot(pr, 0, 0, INK, r=3.4)
    for i in (1, 2):
        r = i * lam * 0.96
        for q in range(6):
            t = math.radians(60 * q + (30 if i == 2 else 0))
            arr(f, pr, (r * math.cos(t), r * math.sin(t)), ((r + 0.85) * math.cos(t), (r + 0.85) * math.sin(t)), ORANGE, width=2.6)
    T(f, 240, 284, rich([("S", "i"), " = const."], FS), size=FS, color=BLUE, weight="700", anchor="end")
    T(f, 262, 284, rich(["∇", ("S", "i")], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    FIGS[f.fid] = f.render(cap(6, "Phase가 같은 면(파란 선)과 ∇<i>S</i>(주황 화살표). 이웃한 면 사이에서 <i>S</i>는 2πħ만큼 늘어난다. "
        "∇<i>S</i>는 이 면에 수직이고 <b>j</b>와 방향이 같다. Plane wave에서는 ∇<i>S</i>가 어디서나 운동량 <b>p</b>와 같고, "
        "바깥으로 퍼지는 spherical wave <i>e<sup>ikr</sup></i>/<i>r</i>에서는 크기가 ħ<i>k</i>로 같지만 방향이 자리마다 다르다."))


# ---------------------------------------------------------------- 그림 7
def hj_rays():
    f = Fig("gqm-hj-rays", W, 300)
    # m = g = 1, p_x = 0.75, E = 1. 올라가는 쪽 가지만 그린다. 파면은 W = p_x x − (2(E−y) − p_x²)^{3/2}/3
    px, E = 0.75, 1.0
    ymax = E - px * px / 2
    py = lambda y: math.sqrt(max(0.0, 2 * (E - y) - px * px))
    pn = Panel(30, 18, 400, 242, xmin=-0.1, xmax=2.1, ymin=-0.42, ymax=0.911)
    xof = lambda w, y: (w + py(y) ** 3 / 3) / px
    f.begin_clip(Panel(30, 18, 400, 242), pad=0)
    for i in range(-4, 12):
        line(f, pn, samp(lambda y: (xof(-0.2 + 0.2 * i, y), y), -0.45, ymax, 70), BLUE, width=1.6, opacity=0.85)
    f.end_clip()
    p0 = py(-0.42)
    for x0 in (-0.02, 0.36, 0.74):
        tr = [(x0 + px * t, -0.42 + p0 * t - t * t / 2) for t in [p0 * k / 60 for k in range(61)]]
        line(f, pn, tr, ORANGE, width=2.8)
        arr(f, pn, tr[33], tr[35], ORANGE, width=2.8)
    arr(f, pn, (2.02, 0.5), (2.02, 0.12), INK, width=2.0, opacity=0.85)
    T(f, pn.sx(2.02) + 10, pn.sy(0.3) + 5, rich([("F", "b")], FS), size=FS, anchor="start")
    T(f, 34, 286, rich([("S", "i"), " = const."], FS), size=FS, color=BLUE, weight="700", anchor="start")
    T(f, 428, 286, "trajectory", size=FS, color=ORANGE, weight="700", anchor="end")
    FIGS[f.fid] = f.render(cap(7, "아래로 고른 힘 <b>F</b>를 받는 고전 입자의 궤도(주황)와, Hamilton–Jacobi equation을 풀어 얻은 <i>S</i>가 같은 면(파랑). "
        "에너지와 수평 방향 운동량이 같은 궤도 세 개를 올라가는 구간만 그렸다. 궤도는 어디서나 파면에 수직이고, 이는 광선이 빛의 파면에 "
        "수직인 것과 같다. 느려질수록 파면의 간격이 넓어진다."))


local_potential()
bound_scattering()
shooting()
flux_cell()
phase_front()
hj_rays()

if __name__ == "__main__":
    main(FIGS, "03")
