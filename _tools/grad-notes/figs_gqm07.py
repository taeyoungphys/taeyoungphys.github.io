# -*- coding: utf-8 -*-
"""대학원 QM 07편 — Spin 1/2와 finite rotation 의 그림.

    (그림 1 은 강의 12 p.2 캡처)
    gqm-half-angle        그림 2  회전각 φ 와 ket 의 phase φ/2
    gqm-precession-field  그림 3  B 와 ⟨S⟩ 가 도는 방향 (e < 0 과 e > 0)
    (그림 4 는 강의 12 p.3, 그림 5 는 강의 12 p.5, 그림 6 은 강의 12 p.6, 그림 7 은 강의 13 p.2 캡처)
    gqm-p3-2              그림 8  Problem 3.2 — Bloch sphere 와 y 성분

도는 방향은 손으로 정하지 않고 2×2 matrix 로 ⟨σ⟩ 를 계산해서 얻는다.
"""
import cmath

from gqm_common import *  # noqa: F401,F403

FIGS = {}


def spin_dir(cp, cm):
    """spinor (c₊, c₋) 의 ⟨σ⟩."""
    z = cp.conjugate() * cm
    return (2 * z.real, 2 * z.imag, abs(cp) ** 2 - abs(cm) ** 2)


def up(beta, alpha):
    """식 (3.70)."""
    return (math.cos(beta / 2) * cmath.exp(-0.5j * alpha), math.sin(beta / 2) * cmath.exp(0.5j * alpha))


def turn_z(chi, phi):
    """exp(−iσ₃φ/2) χ."""
    return (chi[0] * cmath.exp(-0.5j * phi), chi[1] * cmath.exp(0.5j * phi))


def sph(V, f, pl, circles=True):
    """단위구의 윤곽과, 보이는 쪽의 큰 원 두 개."""
    n = (-V.sa * V.ce, -V.ca * V.ce, V.se)
    circ = samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120)
    area(f, pl, circ, INK, op=0.06)
    line(f, pl, circ, INK, width=1.1, opacity=0.4, close=True)
    for fn in (lambda t: (math.cos(t), math.sin(t), 0), lambda t: (0, math.cos(t), math.sin(t))):
        run = []
        for p in samp(fn, -math.pi, math.pi, 240) + [None]:
            if p and sum(a * b for a, b in zip(p, n)) > 0:
                run.append(V(p))
            else:
                if len(run) > 1:
                    line(f, pl, run, INK, width=1.0, opacity=0.35)
                run = []


# ---------------------------------------------------------------- 그림 2
def half_angle():
    f = Fig("gqm-half-angle", W, 316)
    xs = [56 + 92 * k for k in range(5)]
    f.raw('<rect x="%d" y="4" width="84" height="308" rx="8" fill="%s" fill-opacity="0.15"/>' % (xs[2] - 42, ORANGE))
    r = 34
    for k, (x, nm, val) in enumerate(zip(xs, ("0", "π", "2π", "3π", "4π"), ("1", "−i", "−1", "i", "1"))):
        phi = k * math.pi
        T(f, x, 26, rich([("φ", "i"), " = " + nm], FS), size=FS, weight="700")
        chi = turn_z(up(math.pi / 2, 0.0), phi)
        S = spin_dir(*chi)
        ph = cmath.exp(-0.5j * phi)
        for cy, v, col, rate in ((104, (S[0], S[1]), BLUE, 1.0), (234, (ph.real, ph.imag), ORANGE, -0.5)):
            pn = Panel(x - r, cy - r, 2 * r, 2 * r, xmin=-1, xmax=1, ymin=-1, ymax=1)
            line(f, pn, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 72), INK, width=1.1, opacity=0.5, close=True)
            line(f, pn, [(-1, 0), (1, 0)], INK, width=0.8, opacity=0.3)
            line(f, pn, [(0, -1), (0, 1)], INK, width=0.8, opacity=0.3)
            if k:                                             # 지나온 각: 조금씩 커지는 나선
                tot = rate * phi
                end = tot - math.copysign(0.22, tot)
                line(f, pn, samp(lambda t: ((0.30 + 0.34 * t / tot) * math.cos(t), (0.30 + 0.34 * t / tot) * math.sin(t)),
                                 0.0, end, 120), INK, width=1.3, opacity=0.75, arrow=True)
            arr(f, pn, (0, 0), (0.97 * v[0], 0.97 * v[1]), col, width=3.0)
        T(f, x, 296, val if "i" not in val else rich([val.replace("i", ""), ("i", "i")] if val != "i" else [("i", "i")], FS),
          size=FS, color=ORANGE, weight="700")
    T(f, 14, 56, rich(["direction of ⟨", ("S", "b"), "⟩ in the ", ("xy", "i"), " plane, seen from +", ("z", "i")], FS),
      size=FS, anchor="start", color=BLUE, weight="700")
    T(f, 14, 184, rich(["phase factor of |+⟩:  ", ("e", "i"), ("−iφ/2", "i^")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(2, "회전각 <i>φ</i>가 커질 때 ⟨<b>S</b>⟩의 방향(위)과 |+⟩의 phase(아래). 위 줄은 +<i>z</i>에서 내려다본 <i>xy</i>평면이고 오른쪽이 +<i>x</i>, 위쪽이 +<i>y</i>이다. 아래 줄은 복소평면이고 오른쪽이 실수축, 위쪽이 "
        "허수축이다. 처음의 ⟨<b>S</b>⟩는 +<i>x</i> 방향이다. 가는 선은 지금까지 돈 각을 나타낸다. <i>φ</i> = 2π에서 ⟨<b>S</b>⟩는 처음의 방향으로 "
        "돌아오지만 phase는 −1이고, <i>φ</i> = 4π에서 둘 다 처음과 같아진다."))


# ---------------------------------------------------------------- 그림 3
def precession_field():
    f = Fig("gqm-precession-field", W, 312)
    V = View(az=-112, el=24)
    be = math.radians(48)
    f.raw('<line x1="240" y1="20" x2="240" y2="300" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    for x0, sgn, ttl in ((4, +1, [("e", "i"), " &lt; 0  (electron)"]), (244, -1, [("e", "i"), " &gt; 0"])):
        pl = Panel(x0, 34, 232, 270, xmin=-1.16, xmax=1.16, ymin=-0.98, ymax=1.72)
        T(f, x0 + 116, 24, rich(ttl, FS), size=FS, weight="700")
        a0 = math.radians(-52) if sgn > 0 else math.radians(94)
        # φ = ωt: H = ωS_z, ω = −eB/m_e c. e < 0 이면 ω > 0, e > 0 이면 ω < 0
        chi = up(be, a0)
        S = lambda t: spin_dir(*turn_z(chi, sgn * t))
        d = S(0.01)
        assert (d[1] * S(0)[0] - d[0] * S(0)[1]) * sgn > 0     # e < 0 이면 +z 에서 보아 반시계 방향
        O = V((0, 0, 0))
        for nm, v, k, off in (("x", (1, 0, 0), 1.02, (-10, 12)), ("y", (0, 1, 0), 0.98, (4, 20))):
            q = V(tuple(k * c for c in v))
            arr(f, pl, O, q, INK, width=1.2, opacity=0.65)
            p = pl.p(*q)
            T(f, p[0] + off[0], p[1] + off[1], rich([(nm, "i")], FS), size=FS)
        arr(f, pl, O, V((0, 0, 1.62)), AQUA, width=3.0)
        p = pl.p(*V((0, 0, 1.62)))
        T(f, p[0] + 16, p[1] + 10, rich([("B", "b")], FS), size=FS, color=AQUA)
        ring = samp(lambda t: V(S(t)), 0, 2 * math.pi, 120)
        line(f, pl, ring, INK, width=1.2, opacity=0.5, dash="5 5", close=True)
        go = samp(lambda t: V(S(t)), 0.16, 1.5, 50)
        line(f, pl, go, INK, width=2.4, arrow=True)
        # magnetic moment μ = (e/m_e c) S : e < 0 이면 S 와 반대, e > 0 이면 같은 방향
        mu = tuple(-sgn * (0.86 if sgn > 0 else 1.32) * c for c in S(0))
        arr(f, pl, O, V(mu), ORANGE, width=2.2, dash="7 4")
        arr(f, pl, O, V(tuple(0.98 * c for c in S(0))), BLUE, width=3.4)
        p = pl.p(*V(S(0)))
        T(f, *( (p[0] - 2, p[1] + 30) if sgn > 0 else (p[0] + 2, p[1] + 30)), rich(["⟨", ("S", "b"), "⟩"], FS), size=FS, color=BLUE, weight="700",
          anchor="end" if sgn > 0 else "start")
        p = pl.p(*V(mu))
        T(f, p[0] + (6 if sgn > 0 else 4), p[1] + (14 if sgn > 0 else -8), rich([("μ", "b")], FS), size=FS, color=ORANGE, anchor="start")
    FIGS[f.fid] = f.render(cap(3, "자기장 <b>B</b> 속에서 ⟨<b>S</b>⟩가 도는 방향. 전자는 <i>e</i> &lt; 0이므로 magnetic moment <b>μ</b>가 "
        "<b>S</b>와 반대 방향이고, ⟨<b>S</b>⟩는 <b>B</b>를 축으로 오른손 방향으로 돈다(왼쪽). 전하의 부호가 반대이면 도는 방향도 반대이다(오른쪽). "
        "<b>μ</b>와 ⟨<b>S</b>⟩는 단위가 다르므로 화살표의 길이는 비교하지 않는다."))


# ---------------------------------------------------------------- 그림 8
def p3_2():
    f = Fig("gqm-p3-2", W, 340)
    b, a = math.pi / 3, math.pi / 3
    n = spin_dir(*up(b, a))
    assert abs(n[1] - 0.75) < 1e-12
    V = View(az=-118, el=20)
    pl = Panel(4, 32, 224, 224, xmin=-1.30, xmax=1.42, ymin=-1.30, ymax=1.42)
    sph(V, f, pl)
    O = V((0, 0, 0))
    line(f, pl, [V((0, -1, 0)), O], INK, width=1.1, opacity=0.45, dash="4 4")
    for nm, v, k, off in (("x", (1, 0, 0), 1.7, (-9, 12)), ("y", (0, 1, 0), 1.42, (2, -10)), ("z", (0, 0, 1), 1.36, (13, 8))):
        q = V(tuple(k * c for c in v))
        line(f, pl, [O, V(v)], INK, width=1.0, opacity=0.4, dash="4 4")
        arr(f, pl, V(v), q, INK, width=1.2, opacity=0.75)
        p = pl.p(*q)
        T(f, p[0] + off[0], p[1] + off[1], rich([(nm, "i")], FS), size=FS)
    line(f, pl, [V(n), V((0, n[1], 0))], INK, width=1.3, opacity=0.8, dash="4 4")
    arr(f, pl, O, V((0, n[1], 0)), ORANGE, width=3.0)
    arr(f, pl, O, V(tuple(0.98 * c for c in n)), BLUE, width=3.0)
    p = pl.p(*V(n))
    T(f, p[0] + 12, p[1] - 8, rich([("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, color=BLUE)
    for s_, off in ((1, (0, 0)), (-1, (0, 0))):
        f.dot(pl, *V((0, s_, 0)), AQUA, r=4.6)

    # 오른쪽: y 축과 n̂ 을 포함하는 평면
    R = 84
    pr = Panel(264, 52, 2.3 * R, 2.3 * R, xmin=-1.15, xmax=1.15, ymin=-1.15, ymax=1.15)
    f.raw('<line x1="246" y1="30" x2="246" y2="326" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    th = math.acos(n[1])
    q = (math.cos(th), math.sin(th))
    line(f, pr, samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120), INK, width=1.1, opacity=0.45, close=True)
    line(f, pr, [(-1, 0), (1, 0)], INK, width=1.1, opacity=0.6)
    line(f, pr, [q, (q[0], 0)], INK, width=1.3, opacity=0.8, dash="4 4")
    arr(f, pr, (0, 0), (q[0], 0), ORANGE, width=3.0)
    arr(f, pr, (0, 0), (0.98 * q[0], 0.98 * q[1]), BLUE, width=3.0)
    line(f, pr, samp(lambda t: (0.34 * math.cos(t), 0.34 * math.sin(t)), 0, th, 20), INK, width=1.3)
    T(f, pr.sx(0.46), pr.sy(0.15), rich([("θ", "i")], FS), size=FS)
    T(f, pr.sx(q[0]) + 12, pr.sy(q[1]) - 6, rich([("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, color=BLUE)
    T(f, pr.sx(q[0] / 2), pr.sy(0) + 20, rich(sub("n", "y"), FS), size=FS, color=ORANGE, weight="700")
    for s_ in (1, -1):
        f.dot(pr, s_, 0, AQUA, r=4.6)
    # 확률 눈금
    yr = 284
    f.raw('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (pr.sx(-1), yr, pr.sx(1), yr, INK))
    for u, nm in ((-1, "0"), (0, "½"), (1, "1")):
        f.raw('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (pr.sx(u), yr - 5, pr.sx(u), yr + 5, INK))
        T(f, pr.sx(u), yr + 23, nm, size=FS)
    f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.6"/>'
          % (pr.sx(q[0]), pr.sy(0) + 6, pr.sx(q[0]), yr, ORANGE))
    f.raw('<circle cx="%.1f" cy="%d" r="5" fill="%s"/>' % (pr.sx(q[0]), yr, ORANGE))
    T(f, pr.sx(0), yr + 46, rich([("P", "i"), " = (1 + ", ("n", "i"), ("y", "i_"), ") / 2"], FS), size=FS, color=ORANGE, weight="700")
    T(f, 112, 290, rich(["● ", ("±y", "i"), ":  (1, ±", ("i", "i"), ") / √2"], FS), size=FS, color=AQUA, weight="700")
    T(f, 112, 330, "Bloch sphere", size=FS, opacity=0.9)
    T(f, pr.sx(0), 30, rich(["plane of ", ("y", "i"), " and ", ("n", "b"), ("ˆ", "h", -0.54 * FS)], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(8, "Problem 3.2의 확률을 Bloch sphere에서 읽는 방법. 왼쪽의 초록 점은 <i>σ<sub>y</sub></i>의 두 eigenvector가 놓인 "
        "+<i>y</i>와 −<i>y</i>이다. 오른쪽은 <i>y</i>축과 <b>n̂</b>을 포함하는 평면이다. <b>n̂</b>을 <i>y</i>축에 내린 자리가 −1에서 1까지 "
        "움직일 때 확률은 0에서 1까지 고르게 커진다. 그림의 <b>n̂</b>에서는 <i>n<sub>y</sub></i> = 0.75이고 <i>P</i> = 0.875이다."))


half_angle()
precession_field()
p3_2()

if __name__ == "__main__":
    main(FIGS, "07")