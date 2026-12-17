# -*- coding: utf-8 -*-
"""대학원 QM 1-6편 — Change of basis와 diagonalization 의 그림. 강의 05 p.2–5 에는 그림이 없어 모두 새로 그린다.

    gqm-u-columns         그림 1  transformation matrix 의 열
    gqm-passive-axes      그림 2  축을 돌리는 것과 벡터를 거꾸로 돌리는 것
    gqm-two-level-eigen   그림 3  2×2 Hermitian matrix 의 두 eigenvalue
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}
PX = Panel(0, 0, W, 400, xmin=0, xmax=W, ymin=400, ymax=0)      # 화면 좌표를 그대로 쓰는 판
I_ = lambda s: (s, "i")
N_ = lambda n: ("(%d)" % n, "^")


def rect(f, x, y, w, h, color=INK, op=0.07, rx=7, width=1.6):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"/>'
          % (x, y, w, h, rx, color, op, color, width))


# ---------------------------------------------------------------- 그림 1
def u_columns():
    f = Fig("gqm-u-columns", W, 290)
    x0, y0, cw, ch = 112, 70, 112, 50
    cols = (BLUE, ORANGE, AQUA)
    for l, col in enumerate(cols):
        x = x0 + l * cw
        rect(f, x + 4, y0 + 2, cw - 8, 3 * ch - 4, col, 0.16, rx=6)
        arr(f, PX, (x + cw / 2, 40), (x + cw / 2, 64), col, width=1.8)
        T(f, x + cw / 2, 30, rich(["|", I_("b"), N_(l + 1), "⟩"], 18), size=18, color=col, weight="700")
        for k in range(3):
            T(f, x + cw / 2, y0 + (k + .5) * ch + 6, rich(["⟨", I_("a"), N_(k + 1), "|", I_("b"), N_(l + 1), "⟩"], FS), size=FS)
    for x, d in ((x0 - 4, 9), (x0 + 3 * cw + 4, -9)):
        line(f, PX, [(x + d, y0 - 4), (x, y0 - 4), (x, y0 + 3 * ch + 4), (x + d, y0 + 3 * ch + 4)], INK, width=1.6, opacity=0.85)
    T(f, 52, y0 + 1.5 * ch + 7, rich([I_("U"), "  ≐"], 20), size=20, weight="700")
    T(f, 240, 252, rich(["column ", I_("l"), ":  components of |", I_("b"), ("(l)", "i^"), "⟩ in the old basis"], FS), size=FS)
    T(f, 240, 280, rich(["orthonormal columns  ⇔  ", I_("U"), "†", I_("U"), " = 1"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(1, "3차원 ket space에서 transformation matrix의 구조. 열마다 새 base ket 하나를 이전 basis로 전개한 계수가 놓인다. "
        "열끼리 서로 직교하고 길이가 1이라는 것이 곧 <i>U</i><sup>†</sup><i>U</i> = 1이다."))


# ---------------------------------------------------------------- 그림 2
def passive_axes():
    f = Fig("gqm-passive-axes", W, 320)
    th, al = math.radians(30), math.radians(65)                  # 축을 돌린 각, 이전 축에서 잰 화살표의 각
    R = 150.0
    v = (math.cos(al), math.sin(al))
    new = (math.cos(th) * v[0] + math.sin(th) * v[1], -math.sin(th) * v[0] + math.cos(th) * v[1])       # U†(old)
    assert abs(new[0] - math.cos(al - th)) < 1e-12 and abs(new[1] - math.sin(al - th)) < 1e-12
    for cx, rot in ((104, th), (304, 0.0)):
        cy = 232
        pt = lambda p: (cx + R * p[0], cy - R * p[1])
        e1, e2 = (math.cos(rot), math.sin(rot)), (-math.sin(rot), math.cos(rot))
        a = al if rot else al - th
        u = (math.cos(a), math.sin(a))
        ol = lambda e, k: (k * e[0], k * e[1])
        if rot:                                                  # 이전 축
            arr(f, PX, pt((0, 0)), pt((1.0, 0)), INK, width=1.4, opacity=0.5)
            arr(f, PX, pt((0, 0)), pt((0, 1.0)), INK, width=1.4, opacity=0.5)
            T(f, pt((1.0, 0))[0] - 4, pt((1.0, 0))[1] + 22, "old", size=FS, opacity=0.7)
            f.arc_arrow(cx, cy, 56, 0, 27, ORANGE, width=1.6)
            T(f, cx + 74, cy - 14, rich([I_("θ")], FS), size=FS, color=ORANGE)
        for e, s in ((e1, "1"), (e2, "2")):
            arr(f, PX, pt((0, 0)), pt(ol(e, 1.05)), ORANGE, width=2.2)
        c1, c2 = u[0] * e1[0] + u[1] * e1[1], u[0] * e2[0] + u[1] * e2[1]
        assert abs(c1 - new[0]) < 1e-12 and abs(c2 - new[1]) < 1e-12
        tip = ol(u, 0.95)
        for e, c in ((e1, c1), (e2, c2)):
            line(f, PX, [pt(tip), pt(ol(e, .95 * c))], INK, width=1.2, dash="4 4", opacity=0.75)
            line(f, PX, [pt((0, 0)), pt(ol(e, .95 * c))], AQUA, width=4)
        arr(f, PX, pt((0, 0)), pt(tip), BLUE, width=2.8)
        q = pt(ol(u, 1.08))
        T(f, q[0] + (2 if rot else 8), q[1] + (-4 if rot else 4), rich(["|", I_("α"), "⟩"], 18), size=18, color=BLUE, weight="700", anchor="middle" if rot else "start")
    T(f, 122, 24, rich(["axes turned by ", I_("θ")], FS), size=FS, weight="700")
    T(f, 376, 24, rich(["|", I_("α"), "⟩ turned by −", I_("θ")], FS), size=FS, weight="700")
    T(f, 240, 300, "same components (green) in both pictures", size=FS, color=AQUA, weight="700")
    FIGS[f.fid] = f.render(cap(2, "성분이 실수인 2차원의 예. 왼쪽은 화살표를 그대로 두고 축만 <i>θ</i>만큼 돌린 것이고, 오른쪽은 축을 그대로 두고 화살표를 "
        "−<i>θ</i>만큼 돌린 것이다. 주황색 축에서 읽은 두 성분(초록색)은 서로 같다. 그래서 base ket을 <i>U</i>로 옮기면 성분에는 <i>U</i><sup>†</sup>가 곱해진다."))


# ---------------------------------------------------------------- 그림 3
def two_level_eigen():
    f = Fig("gqm-two-level-eigen", W, 310)
    pn = Panel(40, 40, 400, 226, xmin=-4, xmax=4, ymin=-2.35, ymax=2.35)
    v = 0.6
    lam = lambda d, s: s * math.sqrt((d / 2) ** 2 + v * v)
    arr(f, pn, (-4, 0), (4.1, 0), INK, width=1.1, opacity=0.6)
    arr(f, pn, (0, -2.35), (0, 2.45), INK, width=1.1, opacity=0.6)
    for s in (1, -1):
        line(f, pn, [(-4, -2 * s), (4, 2 * s)], INK, width=1.4, dash="5 5", opacity=0.6)
    for s, col in ((1, BLUE), (-1, ORANGE)):
        line(f, pn, samp(lambda d: (d, lam(d, s)), -4, 4, 120), col, width=2.8)
    darrow(f, pn, (0, v - .04), (0, -v + .04), AQUA, width=2.2, opacity=1.0)
    line(f, PX, [(pn.sx(0) + 6, pn.sy(0.22)), (pn.sx(1.12), pn.sy(0.22))], AQUA, width=1.2, dash="3 3")
    T(f, pn.sx(1.2), pn.sy(0.22) + 5, rich(["2|", I_("v"), "|"], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, pn.sx(1.15), pn.sy(1.28), rich([I_("λ"), ("+", "_")], 18), size=18, color=BLUE, weight="700")
    T(f, pn.sx(1.15), pn.sy(-1.28) + 12, rich([I_("λ"), ("−", "_")], 18), size=18, color=ORANGE, weight="700")
    T(f, pn.sx(3.55), pn.sy(1.2), rich([I_("ε"), ("1", "_")], FS), size=FS, opacity=0.9)
    T(f, pn.sx(3.55), pn.sy(-1.2) + 8, rich([I_("ε"), ("2", "_")], FS), size=FS, opacity=0.9)
    T(f, pn.sx(4.1), pn.sy(0) + 22, rich([I_("ε"), ("1", "_"), " − ", I_("ε"), ("2", "_")], FS), size=FS, anchor="end")
    T(f, 240, 24, rich(["eigenvalues, measured from (", I_("ε"), ("1", "_"), " + ", I_("ε"), ("2", "_"), ")/2"], FS), size=FS, opacity=0.9)
    T(f, 240, 298, rich(["dashed: ", I_("v"), " = 0"], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(3, "2×2 Hermitian matrix의 두 eigenvalue를 <i>ε</i><sub>1</sub> − <i>ε</i><sub>2</sub>에 따라 그린 것. "
        "대각선 밖의 성분 <i>v</i>가 0이면 점선처럼 두 값이 가운데에서 만난다. <i>v</i>가 0이 아니면 만나지 않고, 가장 가까울 때의 간격이 2|<i>v</i>|이다."))


u_columns()
passive_axes()
two_level_eigen()

if __name__ == "__main__":
    main(FIGS, "ch1-6")
