# -*- coding: utf-8 -*-
"""대학원 QM 01편 — Harmonic oscillator와 ladder operator 의 그림.

    (그림 1 은 강의 09 p.1 캡처)
    gqm-local-min         그림 2  local minimum 둘레의 포물선 근사
    gqm-ho-ladder         그림 3  a, a† 로 오르내리는 계단과 바닥, 정수가 아닌 n 이 안 되는 까닭
    gqm-ho-matrix         그림 4  a, a†, x 의 matrix 에서 0 이 아닌 자리
    gqm-ho-wavefunctions  그림 5  n = 0, 1, 2 의 wave function
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}


# ---------------------------------------------------------------- 그림 2
def local_min():
    f = Fig("gqm-local-min", W, 300)
    V = lambda x: 0.55 * (x * x - 1.7) ** 2 + 0.42 * x + 1.15
    d1 = lambda x: 2.2 * x * (x * x - 1.7) + 0.42
    d2 = lambda x: 2.2 * (3 * x * x - 1.7)
    mins = []
    for x in (-1.3, 1.3):                                     # dV/dx = 0 을 Newton 방법으로 푼다
        for _ in range(40):
            x -= d1(x) / d2(x)
        assert abs(d1(x)) < 1e-12 and d2(x) > 0
        mins.append(x)
    pn = Panel(24, 16, 432, 246, xmin=-2.35, xmax=2.45, ymin=0, ymax=4.3)
    arr(f, pn, (-2.35, 0), (2.45, 0), INK, width=1.2, opacity=0.7)
    for xm, col in zip(mins, (ORANGE, AQUA)):
        half = math.sqrt(2 * 2.5 / d2(xm))                    # 바닥에서 2.5 만큼 올라간 곳까지 그린다
        line(f, pn, samp(lambda x: (x, V(xm) + d2(xm) * (x - xm) ** 2 / 2), xm - half, xm + half, 80),
             col, width=2.4, dash="7 5")
    lo, hi = -2.09, 1.94
    line(f, pn, samp(lambda x: (x, V(x)), lo, hi, 160), BLUE, width=2.8)
    for xm, col in zip(mins, (ORANGE, AQUA)):
        line(f, pn, [(xm, 0), (xm, V(xm))], INK, width=1.1, dash="3 4", opacity=0.6)
        f.dot(pn, xm, V(xm), col, r=5)
        T(f, pn.sx(xm), pn.sy(0) + 22, rich([("x", "i"), ("min", "_")], FS), size=FS, color=col, weight="600")
    T(f, pn.sx(2.45), pn.sy(0) + 22, rich([("x", "i")], FS), size=FS)
    T(f, pn.sx(0.02), pn.sy(3.12), rich([("V", "i"), "(", ("x", "i"), ")"], FS), size=FS, color=BLUE, weight="700")
    FIGS[f.fid] = f.render(cap(2, "Local minimum이 두 개인 퍼텐셜(파란 선)과 각 local minimum에서 2차 항까지 남긴 포물선(점선). "
        "Local minimum 가까이에서는 포물선이 퍼텐셜과 거의 겹치고, 멀어지면 벌어진다. 파란 선은 설명을 위해 고른 4차 함수이다."))


# ---------------------------------------------------------------- 그림 3
def ho_ladder():
    f = Fig("gqm-ho-ladder", W, 372)
    y0, dy = 290, 66
    yl = lambda n: y0 - n * dy
    seg = lambda x1, x2, y, col=INK, w=2.4, op=0.95, dash=None: f.raw(
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" opacity="%.2f"%s/>'
        % (x1, y, x2, y, col, w, op, ' stroke-dasharray="%s"' % dash if dash else ""))
    # 왼쪽: 정수 n 의 계단
    xa, xb = 62, 212
    T(f, (xa + xb) / 2, 24, rich([("n", "i"), " = 0, 1, 2, …"], FS), size=FS, weight="700")
    for n in range(4):
        seg(xa, xb, yl(n), BLUE)
        T(f, xa - 10, yl(n) + 5.5, rich([("n", "i"), " = %d" % n], FS), size=FS, anchor="end")
        T(f, xb + 8, yl(n) + 5.5, "%d/2" % (2 * n + 1), size=FS, anchor="start", opacity=0.85)
    for n in range(3):
        arrow(f, "M %.1f,%.1f L %.1f,%.1f" % (110, yl(n) - 5, 110, yl(n + 1) + 7), AQUA, width=2.2)
        arrow(f, "M %.1f,%.1f L %.1f,%.1f" % (166, yl(n + 1) + 5, 166, yl(n) - 7), ORANGE, width=2.2)
        ym = (yl(n) + yl(n + 1)) / 2 + 6
        T(f, 101, ym, "√%d" % (n + 1), size=FS, anchor="end", color=AQUA, weight="600")
        T(f, 175, ym, "√%d" % (n + 1), size=FS, anchor="start", color=ORANGE, weight="600")
    T(f, 110, 50, rich([("a", "i"), ("†", "^")], 18), size=18, color=AQUA, weight="700")
    T(f, 166, 50, rich([("a", "i")], 18), size=18, color=ORANGE, weight="700")
    T(f, xb + 8, 50, rich([("E", "i"), "/ħω"], FS), size=FS, anchor="start", opacity=0.85)
    arrow(f, "M 166,%.1f L 166,%.1f" % (yl(0) + 5, yl(0) + 32), ORANGE, width=2.2)
    T(f, 137, yl(0) + 56, rich([("a", "i"), " |0⟩ = 0"], FS), size=FS, color=ORANGE, weight="700")
    f.raw('<line x1="284" y1="14" x2="284" y2="358" stroke="%s" stroke-width="1" opacity="0.25"/>' % INK)
    # 오른쪽: 정수가 아닌 n 에서 내려가는 경우 (n = 2.4)
    xc, xd = 362, 462
    T(f, 382, 24, rich([("n", "i"), " = 2.4 ?"], FS), size=FS, weight="700")
    seg(296, 470, yl(0), INK, 1.2, 0.5, "5 4")
    T(f, 296, yl(0) - 7, "0", size=FS, anchor="start", opacity=0.7)
    for n in (2.4, 1.4, 0.4, -0.6):
        bad = n < 0
        seg(xc, xd, yl(n), ORANGE if bad else BLUE, dash="6 5" if bad else None)
        T(f, xc - 10, yl(n) + 5.5, ("%.1f" % n).replace("-", "−"), size=FS, anchor="end", color=ORANGE if bad else INK,
          weight="700" if bad else "400")
    for n in (2.4, 1.4, 0.4):
        arrow(f, "M 412,%.1f L 412,%.1f" % (yl(n) + 5, yl(n - 1) - 7), ORANGE, width=2.2)
        T(f, 422, yl(0.2) + 5 if n == 0.4 else (yl(n) + yl(n - 1)) / 2 + 6, rich([("a", "i")], FS), size=FS, anchor="start", color=ORANGE, weight="700")
    T(f, 412, yl(0) + 68, rich([("n", "i"), " &lt; 0"], FS), size=FS, color=ORANGE, weight="700")
    FIGS[f.fid] = f.render(cap(3, "<i>a</i><sup>†</sup>와 <i>a</i>로 오르내리는 계단. 왼쪽의 √1, √2, √3은 (2.137)과 (2.138)의 계수이고, "
        "맨 아래의 |0⟩에 <i>a</i>를 작용하면 0이 되어 더 내려가지 않는다. 오른쪽처럼 정수가 아닌 <i>n</i>에서 출발하면 0을 건너뛰어 "
        "<i>n</i>이 음수인 eigenket이 나오는데, 이는 <i>n</i>이 음수일 수 없다는 (2.140)과 모순된다."))


# ---------------------------------------------------------------- 그림 4
def ho_matrix():
    f = Fig("gqm-ho-matrix", W, 232)
    D, c = 5, 28.0
    tops = ((26, rich([("a", "i")], 18), "low"), (180, rich([("a", "i"), ("†", "^")], 18), "up"),
            (334, rich([("a", "i"), " + ", ("a", "i"), ("†", "^")], 18), "both"))
    ytop = 56
    for x0, name, kind in tops:
        T(f, x0 + D * c / 2, 22, name, size=18, weight="700")
        for i in range(D):                                    # i 는 행 n′, j 는 열 n
            for j in range(D):
                x, y = x0 + j * c, ytop + i * c
                low, up = i == j - 1 and kind != "up", i == j + 1 and kind != "low"
                col = ORANGE if low else AQUA if up else INK
                f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%.2f" '
                      'stroke="%s" stroke-width="0.8" stroke-opacity="0.35"/>'
                      % (x, y, c, c, col, 0.30 if low or up else 0.12 if i == j else 0.0, INK))
                if low or up:
                    T(f, x + c / 2, y + c / 2 + 5.5, "√%d" % max(i, j), size=FS, color=col, weight="600")
        for k in range(D):
            T(f, x0 + (k + 0.5) * c, ytop - 7, str(k), size=FS, opacity=0.65)
            if x0 == 26:
                T(f, x0 - 7, ytop + (k + 0.5) * c + 5.5, str(k), size=FS, anchor="end", opacity=0.65)
    T(f, 240, ytop + D * c + 26, rich(["row ", ("n′", "i"), ",  column ", ("n", "i")], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(4, "<i>n</i> = 0부터 4까지의 matrix. 행은 <i>n</i>′, 열은 <i>n</i>이고 빈칸은 모두 0이다. "
        "<i>a</i>의 성분은 대각선 바로 위에만, <i>a</i><sup>†</sup>의 성분은 바로 아래에만 있다. <i>x</i>는 둘의 합에 비례하고, "
        "흐리게 칠한 대각선에는 0만 있다. 실제 matrix는 오른쪽과 아래로 끝없이 이어진다."))


# ---------------------------------------------------------------- 그림 5
def ho_wavefunctions():
    f = Fig("gqm-ho-wavefunctions", W, 372)
    u = [lambda y: math.pi ** -0.25 * math.exp(-y * y / 2),
         lambda y: math.pi ** -0.25 * math.sqrt(2) * y * math.exp(-y * y / 2),
         lambda y: math.pi ** -0.25 * (2 * y * y - 1) / math.sqrt(2) * math.exp(-y * y / 2)]
    R = 3.75
    pn = Panel(54, 18, 372, 304, xmin=-R, xmax=R, ymin=0, ymax=3.45)     # 세로축: E/ħω
    amp = 0.52                                                # wave function 을 세로로 줄여 그린다
    top = math.sqrt(2 * 3.4)
    line(f, pn, samp(lambda y: (y, y * y / 2), -top, top, 120), INK, width=1.8, opacity=0.55)
    arr(f, pn, (-R, 0), (R, 0), INK, width=1.2, opacity=0.7)
    for n, col in ((0, BLUE), (1, ORANGE), (2, AQUA)):
        e, tp = n + 0.5, math.sqrt(2 * n + 1)
        line(f, pn, [(-R + 0.1, e), (R - 0.1, e)], INK, width=1.0, opacity=0.35)
        for side in (-1, 1):
            line(f, pn, [(side * tp, e - 0.13), (side * tp, e + 0.13)], INK, width=2.0, opacity=0.9)
        curve = samp(lambda y: (y, e + amp * u[n](y)), -R + 0.1, R - 0.1, 200)
        area(f, pn, [(-R + 0.1, e)] + curve + [(R - 0.1, e)], col, op=0.20)
        line(f, pn, curve, col, width=2.6)
        T(f, pn.sx(-R) - 4, pn.sy(e) + 5.5, rich([("n", "i"), " = %d" % n], FS), size=FS, anchor="end", color=col, weight="700")
        T(f, pn.sx(R) + 2, pn.sy(e) + 5.5, "%d/2" % (2 * n + 1), size=FS, anchor="start", opacity=0.85)
    T(f, pn.sx(R) + 2, pn.sy(3.18), rich([("E", "i"), "/ħω"], FS), size=FS, anchor="start", opacity=0.85)
    for k in (-2, 0, 2):
        line(f, pn, [(k, 0), (k, 0.06)], INK, width=1.2, opacity=0.7)
        T(f, pn.sx(k), pn.sy(0) + 21, str(k).replace("-", "−"), size=FS, opacity=0.85)
    T(f, pn.sx(R), pn.sy(0) + 24, rich([("x′", "i"), "/", ("x", "i"), ("0", "_")], FS), size=FS)
    FIGS[f.fid] = f.render(cap(5, "<i>n</i> = 0, 1, 2의 wave function. 각 곡선은 자기 에너지의 높이에 맞추어 그렸고, "
        "회색 포물선은 퍼텐셜이다. 짧은 세로선은 고전 입자가 되돌아가는 점 <i>x</i>′ = ±√(2<i>n</i> + 1) <i>x</i><sub>0</sub>이다. "
        "Wave function은 그 바깥에서도 0이 아니다. 곡선의 높이는 세 함수에 같은 비율로 줄였다."))


local_min()
ho_ladder()
ho_matrix()
ho_wavefunctions()

if __name__ == "__main__":
    main(FIGS, "01")
