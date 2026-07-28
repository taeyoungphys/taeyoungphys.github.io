# -*- coding: utf-8 -*-
"""1학년을 위한 선형대수 노트 — 본문 삽화 생성기."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scratchpad"))
from svglib import Fig, Panel, BLUE, ORANGE, AQUA, INK

FIGS = {}


def pan(x0, y0, w, h, xmin, xmax, yc=0.0):
    """x/y 축척이 같은 패널 (기하 그림이므로 필수)."""
    yspan = (xmax - xmin) * h / float(w)
    return Panel(x0, y0, w, h, xmin, xmax, yc - yspan / 2.0, yc + yspan / 2.0)


def base(fig, pn, grid=True, axes=True, frame=True):
    if frame:
        fig.frame(pn)
    fig.begin_clip(pn)
    if grid:
        fig.grid(pn)
    if axes:
        fig.axes(pn)
    return fig


def apply(M, v):
    a, b, c, d = M
    return (a * v[0] + b * v[1], c * v[0] + d * v[1])


def tgrid(fig, pn, M, rng=5, opacity=0.16):
    """M 으로 변환된 격자."""
    g = []
    for k in range(-rng, rng + 1):
        p1 = apply(M, (k, -rng)); p2 = apply(M, (k, rng))
        q1 = apply(M, (-rng, k)); q2 = apply(M, (rng, k))
        g.append((p1, p2)); g.append((q1, q2))
    for (p1, p2) in g:
        fig.seg(pn, p1[0], p1[1], p2[0], p2[1], INK, 1, opacity=opacity)


# ============================================================
# 1장. 벡터공간
# ============================================================
f = Fig("vecadd", 700, 300)
L = pan(24, 30, 310, 246, -0.9, 4.5, 1.6)
R = pan(366, 30, 310, 246, -2.9, 2.9, 0.0)
base(f, L); f.end_clip()
f.vec(L, 3, 1, BLUE, "v", lx=0.25, ly=-0.28)
f.vec(L, 1, 2, ORANGE, "w", lx=-0.3, ly=0.15)
f.seg(L, 3, 1, 4, 3, ORANGE, 1.4, dash="4 4", opacity=0.7)
f.seg(L, 1, 2, 4, 3, BLUE, 1.4, dash="4 4", opacity=0.7)
f.vec(L, 4, 3, AQUA, "v + w", lx=-0.55, ly=0.32)
f.stext(179, 20, "덧셈 — 평행사변형의 대각선")
base(f, R); f.end_clip()
f.vec(R, 2.4, 1.6, AQUA, "2v", lx=0.3, ly=0.18)
f.vec(R, 1.2, 0.8, BLUE, "v", lx=0.25, ly=-0.3)
f.vec(R, -1.2, -0.8, ORANGE, "−v", lx=-0.35, ly=-0.12)
f.seg(R, -2.7, -1.8, 2.7, 1.8, INK, 1.2, dash="5 5", opacity=0.35)
f.stext(521, 20, "스칼라배 — 같은 직선 위에 머문다")
FIGS["fig-vecadd"] = f.render(
    "그림 1.1 벡터공간에서 할 수 있는 일은 이 두 가지뿐이다. "
    "덧셈은 평행사변형의 대각선, 스칼라배는 같은 직선 위의 이동. "
    "선형결합이란 이 둘을 섞은 것이고, 그래서 <b>선형결합이 우리가 할 수 있는 전부</b>다.")

# --- span ---
f = Fig("span", 700, 300)
L = pan(24, 30, 310, 246, -2.9, 2.9, 0.0)
R = pan(366, 30, 310, 246, -2.9, 2.9, 0.0)
base(f, L)
f.seg(L, -2.8, -1.4, 2.8, 1.4, AQUA, 8, opacity=0.25)
f.end_clip()
f.vec(L, 2, 1, BLUE, "v", lx=0.2, ly=-0.32)
for t in (-1.05, 1.25):
    f.dot(L, 2 * t, 1 * t, AQUA, 3.2)
f.stext(179, 20, "재료가 하나 — span{v} = 직선")
base(f, R)
f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.16"/>'
      % (R.x0, R.y0, R.w, R.h, AQUA))
f.end_clip()
f.vec(R, 2, 1, BLUE, "v", lx=0.2, ly=-0.34)
f.vec(R, -0.8, 1.7, ORANGE, "w", lx=-0.2, ly=0.3)
for (x, y) in ((1.2, 2.1), (-1.9, -0.5), (2.2, -0.9)):
    f.dot(R, x, y, AQUA, 3.4)
f.stext(521, 20, "재료가 둘 — span{v, w} = 평면 전체")
FIGS["fig-span"] = f.render(
    "그림 1.2 span 은 “이 재료들로 도달할 수 있는 모든 곳”이다. "
    "재료가 하나면 직선, 서로 독립인 재료가 둘이면 평면 전체가 된다.")

# --- 선형독립 / 종속 ---
f = Fig("lindep", 700, 300)
L = pan(24, 30, 310, 246, -2.9, 2.9, 0.0)
R = pan(366, 30, 310, 246, -2.9, 2.9, 0.0)
base(f, L)
f.poly(L, [(0, 0), (2, 0.8), (2.8, 2.4), (0.8, 1.6)], AQUA, 0.20, AQUA, 1.4)
f.end_clip()
f.vec(L, 2, 0.8, BLUE, "v", lx=0.22, ly=-0.3)
f.vec(L, 0.8, 1.6, ORANGE, "w", lx=-0.3, ly=0.28)
f.stext(179, 20, "선형독립 — 넓이가 있다")
base(f, R)
f.seg(R, -2.8, -1.12, 2.8, 1.12, INK, 1.4, dash="5 5", opacity=0.4)
f.end_clip()
f.vec(R, 2, 0.8, BLUE, "v", lx=0.25, ly=-0.34)
f.vec(R, 1, 0.4, ORANGE, "w = ½v", lx=-0.42, ly=-0.44)
f.stext(521, 20, "선형종속 — 납작하다 (넓이 0)")
FIGS["fig-lindep"] = f.render(
    "그림 1.3 두 벡터가 만드는 평행사변형에 넓이가 있으면 선형독립, "
    "납작하게 눌려 넓이가 0이면 선형종속이다. 종속일 때 w 는 <b>군더더기</b>다 — "
    "빼도 span 이 달라지지 않는다. (이 “넓이”가 3장의 determinant 다.)")

# --- 기저는 좌표계의 선택 ---
f = Fig("basis", 700, 320)
L = pan(24, 34, 310, 262, -1.3, 4.3, 1.05)
R = pan(366, 34, 310, 262, -1.9, 3.7, 0.55)
s = 1 / math.sqrt(2)
base(f, L)
f.seg(L, 3, 0, 3, 1, INK, 1.2, dash="4 4", opacity=0.45)
f.seg(L, 0, 1, 3, 1, INK, 1.2, dash="4 4", opacity=0.45)
f.end_clip()
f.vec(L, 1, 0, BLUE, "e₁", lx=0.02, ly=-0.36)
f.vec(L, 0, 1, ORANGE, "e₂", lx=-0.36, ly=0.05)
f.vec(L, 3, 1, AQUA, "v", lx=0.28, ly=0.1)
f.label(L, 1.9, -0.82, "v = 3e₁ + 1e₂", color=INK, opacity=0.85, size=13)
f.stext(179, 22, "표준기저에서 본 v — 성분 (3, 1)")
base(f, R)
f.seg(R, -1.0, -1.0, 4.0, 4.0, INK, 1.1, opacity=0.28)
f.seg(R, -1.0, 1.0, 3.6, -3.6, INK, 1.1, opacity=0.28)
f.seg(R, 3, 1, 2, 2, INK, 1.2, dash="4 4", opacity=0.45)
f.seg(R, 3, 1, 1, -1, INK, 1.2, dash="4 4", opacity=0.45)
f.end_clip()
f.vec(R, s, s, BLUE, "f₁", lx=-0.12, ly=0.36)
f.vec(R, s, -s, ORANGE, "f₂", lx=0.34, ly=-0.2)
f.vec(R, 3, 1, AQUA, "v", lx=0.28, ly=0.1)
f.label(R, 1.55, -1.62, "v = 2√2 f₁ + √2 f₂", color=INK, opacity=0.85, size=13)
f.stext(521, 22, "45° 기울인 기저에서 본 v — 성분 (2√2, √2)")
FIGS["fig-basis"] = f.render(
    "그림 1.4 <b>화살표는 한 번도 움직이지 않았다.</b> 자를 다르게 댔을 뿐인데 성분이 완전히 달라졌다. "
    "(3, 1) 과 (2√2, √2) 는 같은 대상의 서로 다른 <b>주소</b>다. "
    "Part II 의 |0⟩,|1⟩ 기저와 |+⟩,|−⟩ 기저가 정확히 이 e 와 f 의 관계다.")

# ============================================================
# 2장. 행렬은 변환이다
# ============================================================
A = (2, 1, 1, 2)

f = Fig("columns", 560, 320)
P = pan(24, 34, 512, 262, -1.1, 6.9, 1.15)
base(f, P); f.end_clip()
f.vec(P, 1, 0, BLUE, "e₁", lx=0.0, ly=-0.34, dash="4 4", width=1.8)
f.vec(P, 0, 1, ORANGE, "e₂", lx=-0.34, ly=0.02, dash="4 4", width=1.8)
f.vec(P, 2, 1, BLUE, "Ae₁ = (2,1) — A의 1열", lx=1.5, ly=-0.02, anchor="start")
f.vec(P, 1, 2, ORANGE, "Ae₂ = (1,2) — A의 2열", lx=0.35, ly=0.02, anchor="start")
f.arc_arrow(P.sx(1.5), P.sy(0.5), 34, 120, 40, BLUE, 1.8)
f.arc_arrow(P.sx(0.5), P.sy(1.5), 34, 100, 20, ORANGE, 1.8)
FIGS["fig-columns"] = f.render(
    "그림 2.1 <b>행렬의 열은 기저벡터의 행선지다.</b> "
    "A = (2 1 ; 1 2) 는 “e₁ 은 (2,1) 로, e₂ 는 (1,2) 로 보내라”는 명부일 뿐이다. "
    "선형성 덕분에 이 둘만 알면 모든 벡터의 행선지가 정해진다.")

# --- 격자 변환 ---
f = Fig("gridtrans", 700, 330)
L = pan(24, 34, 310, 272, -2.6, 2.6, 0.0)
R = pan(366, 34, 310, 272, -3.9, 3.9, 0.0)
base(f, L)
f.poly(L, [(0, 0), (1, 0), (1, 1), (0, 1)], AQUA, 0.28, AQUA, 1.4)
f.end_clip()
f.vec(L, 1, 0, BLUE, "e₁", lx=0.1, ly=-0.34)
f.vec(L, 0, 1, ORANGE, "e₂", lx=-0.36, ly=0.06)
f.stext(179, 22, "변환 전 — 단위정사각형 (넓이 1)")
f.frame(R); f.begin_clip(R)
tgrid(f, R, A, 5)
f.axes(R, 0.30)
f.poly(R, [(0, 0), (2, 1), (3, 3), (1, 2)], AQUA, 0.28, AQUA, 1.4)
f.end_clip()
f.vec(R, 2, 1, BLUE, "Ae₁", lx=0.35, ly=-0.28)
f.vec(R, 1, 2, ORANGE, "Ae₂", lx=-0.4, ly=0.3)
f.stext(521, 22, "변환 후 — 격자가 통째로 기울었다")
FIGS["fig-gridtrans"] = f.render(
    "그림 2.2 선형변환은 격자를 <b>통째로</b> 옮긴다. 격자선은 여전히 직선이고, "
    "여전히 평행하며, 간격도 여전히 일정하다 — 원점도 그대로다. "
    "선형성이 그림으로 보면 바로 이것이다.")

# --- rank ---
B = (1, 2, 2, 4)
f = Fig("rank", 700, 330)
L = pan(24, 34, 310, 272, -3.9, 3.9, 0.0)
R = pan(366, 34, 310, 272, -5.4, 5.4, 0.0)
f.frame(L); f.begin_clip(L)
tgrid(f, L, A, 5); f.axes(L, 0.30)
f.poly(L, [(0, 0), (2, 1), (3, 3), (1, 2)], AQUA, 0.26, AQUA, 1.4)
f.end_clip()
f.vec(L, 2, 1, BLUE, "", lx=0)
f.vec(L, 1, 2, ORANGE, "", lx=0)
f.stext(179, 22, "rank 2 — 평면이 평면으로")
f.frame(R); f.begin_clip(R)
f.grid(R, 1, 0.10); f.axes(R, 0.30)
f.seg(R, -2.6, -5.2, 2.6, 5.2, AQUA, 9, opacity=0.28)
f.end_clip()
f.vec(R, 1, 2, BLUE, "(1,2)", lx=-0.9, ly=0.15)
f.vec(R, 2, 4, ORANGE, "(2,4) = 2·(1,2)", lx=1.55, ly=0.05)
f.label(R, 2.9, -2.6, "im(B) = 직선 하나", color=AQUA, size=13)
f.stext(521, 22, "rank 1 — 평면이 직선으로 눌린다")
FIGS["fig-rank"] = f.render(
    "그림 2.3 왼쪽 A = (2 1 ; 1 2) 는 열 둘이 독립이라 평면을 평면으로 보낸다(rank 2). "
    "오른쪽 B = (1 2 ; 2 4) 는 두 열이 같은 직선 위에 있어서 "
    "<b>평면 전체가 직선 하나로 납작하게 눌린다</b>(rank 1). "
    "im(B) 는 그 직선이고, 이것이 “열공간”이라는 이름의 뜻이다.")

# --- kernel (핵심 그림) ---
f = Fig("kernel", 700, 360)
L = pan(24, 46, 310, 290, -3.4, 3.4, 0.0)
R = pan(366, 46, 310, 290, -3.4, 3.4, 0.0)
base(f, L)
# ker 방향 (2,-1) 의 평행선들 = 같은 점으로 가는 벡터들의 집합
for c in (-2.0, -1.0, 1.0, 2.0):
    # ker 방향 (2,−1) 에 평행한 직선: y = −x/2 + c
    f.seg(L, -3.3, 1.65 + c, 3.3, -1.65 + c, INK, 1.3, dash="5 4", opacity=0.38)
f.seg(L, -3.3, 1.65, 3.3, -1.65, ORANGE, 3.0, dash="8 5")
f.end_clip()
f.vec(L, 2, -1, ORANGE, "(2, −1) ∈ ker B", lx=0.15, ly=-0.62, anchor="end")
f.dot(L, 0, 0, INK, 4)
f.label(L, -1.75, 2.3, "ker B", color=ORANGE, size=14)
f.dot(L, 1, 1, AQUA, 4.2); f.label(L, 1.0, 1.28, "p", color=AQUA, size=12)
f.dot(L, 3, 0, AQUA, 4.2); f.label(L, 3.0, 0.28, "q", color=AQUA, size=12)
f.stext(179, 26, "정의역 — 점선 한 줄이 한 점으로 간다")
base(f, R)
f.seg(R, -1.6, -3.2, 1.6, 3.2, AQUA, 9, opacity=0.26)
f.end_clip()
f.dot(R, 0, 0, ORANGE, 6)
f.label(R, 0.55, -0.62, "ker B 전체 → 0", color=ORANGE, size=12, anchor="start")
f.dot(R, 1.5, 3.0, AQUA, 4.6); f.label(R, 2.0, 2.65, "Bp = Bq", color=AQUA, size=12, anchor="start")
f.label(R, -2.15, -1.7, "im(B)", color=AQUA, size=13)
f.stext(521, 26, "치역 — p 와 q 가 같은 점에 겹친다")
FIGS["fig-kernel"] = f.render(
    "그림 2.4 <b>ker B 는 원점으로 뭉개져 버리는 방향이다.</b> "
    "굵은 주황 직선 위의 벡터는 전부 0 으로 가고, 그 직선에 평행한 점선 한 줄은 통째로 <b>한 점</b>으로 간다. "
    "그림의 p 와 q 는 서로 다른 벡터인데 상이 같다 — 결과만 보고는 어느 쪽에서 왔는지 알 수 없다. "
    "이것이 “정보가 소실되었다 = 되돌릴 수 없다 = 역행렬이 없다”의 정확한 그림이다.")

# --- rank-nullity ---
f = Fig("ranknullity", 640, 210)
def bar(f, x, y, w, h, parts):
    cx = x
    for (frac, color, txt) in parts:
        ww = w * frac
        f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s" '
              'fill-opacity="0.30" stroke="%s" stroke-width="1.4"/>'
              % (cx, y, ww, h, color, color))
        f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="13" font-weight="700" '
              'text-anchor="middle">%s</text>' % (cx + ww / 2, y + h / 2 + 5, color, txt))
        cx += ww
f.stext(60, 46, "A = (2 1 ; 1 2)", anchor="start", size=13, opacity=0.85)
bar(f, 200, 26, 380, 34, [(1.0, BLUE, "rank = 2")])
f.stext(596, 46, "+ 0", anchor="start", size=13, opacity=0.85)
f.stext(60, 126, "B = (1 2 ; 2 4)", anchor="start", size=13, opacity=0.85)
bar(f, 200, 106, 380, 34, [(0.5, BLUE, "rank = 1"), (0.5, ORANGE, "dim ker = 1")])
f.raw('<line x1="200" y1="166" x2="580" y2="166" stroke="%s" stroke-width="1.2" opacity="0.5"/>'
      % INK)
f.stext(390, 190, "정의역의 차원 = 2 — 살아남은 만큼(rank) + 뭉개진 만큼(nullity)",
        size=13, opacity=0.8)
FIGS["fig-ranknullity"] = f.render(
    "그림 2.5 rank-nullity 정리. 입력 공간의 차원은 <b>상으로 살아남은 차원</b>과 "
    "<b>핵으로 사라진 차원</b>으로 정확히 나뉜다. 눌린 만큼 정확히 잃는다.")

# ============================================================
# 3장. Determinant
# ============================================================
f = Fig("detarea", 700, 330)
L = pan(24, 34, 310, 272, -1.4, 4.3, 1.45)
R = pan(366, 34, 310, 272, -1.4, 4.3, 1.45)
base(f, L)
f.poly(L, [(0, 0), (1, 0), (1, 1), (0, 1)], AQUA, 0.30, AQUA, 1.6)
f.end_clip()
f.vec(L, 1, 0, BLUE, "e₁", lx=0.05, ly=-0.34)
f.vec(L, 0, 1, ORANGE, "e₂", lx=-0.34, ly=0.08)
f.label(L, 0.5, 0.42, "넓이 1", color=AQUA, size=13)
f.stext(179, 22, "변환 전")
base(f, R)
f.poly(R, [(0, 0), (2, 1), (3, 3), (1, 2)], AQUA, 0.30, AQUA, 1.6)
f.end_clip()
f.vec(R, 2, 1, BLUE, "Ae₁", lx=0.4, ly=-0.26)
f.vec(R, 1, 2, ORANGE, "Ae₂", lx=-0.42, ly=0.28)
f.label(R, 1.5, 1.4, "넓이 3", color=AQUA, size=13)
f.stext(521, 22, "변환 후 — det A = 3")
FIGS["fig-detarea"] = f.render(
    "그림 3.1 det 는 <b>넓이 배율</b>이다. 단위정사각형이 A 의 두 열이 만드는 평행사변형이 되고, "
    "그 넓이가 곧 |det A| 다. 여기서는 2·2 − 1·1 = 3, 즉 넓이가 3배가 되었다. "
    "3차원이면 부피 배율, n 차원이면 n 차원 부피의 배율이다.")

# --- det 부호 ---
f = Fig("detsign", 700, 330)
L = pan(24, 34, 310, 272, -2.2, 3.0, 0.4)
R = pan(366, 34, 310, 272, -2.2, 3.0, 0.4)
base(f, L)
f.poly(L, [(0, 0), (2, 1), (3, 3), (1, 2)], AQUA, 0.22, AQUA, 1.4)
f.end_clip()
f.vec(L, 2, 1, BLUE, "Ae₁", lx=0.42, ly=-0.24)
f.vec(L, 1, 2, ORANGE, "Ae₂", lx=-0.44, ly=0.26)
f.arc_arrow(L.sx(0), L.sy(0), 62, 27, 63, AQUA, 2.0)
f.label(L, 1.02, 1.28, "반시계", color=AQUA, size=12)
f.stext(179, 22, "det A = 3 > 0 — 방향 유지")
base(f, R)
f.poly(R, [(0, 0), (1, 0), (1, -1), (0, -1)], AQUA, 0.22, AQUA, 1.4)
f.end_clip()
f.vec(R, 1, 0, BLUE, "Fe₁ = (1,0)", lx=0.85, ly=0.26)
f.vec(R, 0, -1, ORANGE, "Fe₂ = (0,−1)", lx=0.05, ly=-0.36)
f.arc_arrow(R.sx(0), R.sy(0), 52, 2, -86, AQUA, 2.0)
f.label(R, 1.35, -0.62, "시계", color=AQUA, size=12)
f.stext(521, 22, "det F = −1 < 0 — 방향이 뒤집혔다")
FIGS["fig-detsign"] = f.render(
    "그림 3.2 det 의 <b>부호</b>는 넓이가 아니라 방향(orientation)을 말한다. "
    "e₁ 에서 e₂ 로 가는 회전이 반시계로 유지되면 양수, "
    "거울처럼 뒤집혀 시계 방향이 되면 음수다. "
    "x축 반사 F 는 넓이는 그대로(|−1| = 1)이지만 뒤집혔으므로 det = −1 이다.")

# --- det = 0 ---
f = Fig("detzero", 700, 360)
L = pan(24, 46, 310, 290, -2.6, 2.6, 0.3)
R = pan(366, 46, 310, 290, -5.0, 5.0, 0.0)
base(f, L)
f.poly(L, [(0, 0), (1, 0), (1, 1), (0, 1)], AQUA, 0.30, AQUA, 1.6)
f.seg(L, -2.5, 1.25, 2.5, -1.25, ORANGE, 2.6, dash="8 5")
f.end_clip()
f.vec(L, 1, 0, BLUE, "e₁", lx=0.08, ly=-0.3)
f.vec(L, 0, 1, ORANGE, "e₂", lx=-0.3, ly=0.1)
f.label(L, -1.35, 1.02, "ker B", color=ORANGE, size=13)
f.label(L, 0.5, 0.44, "넓이 1", color=AQUA, size=12)
f.stext(179, 26, "변환 전")
base(f, R)
f.seg(R, -2.4, -4.8, 2.4, 4.8, AQUA, 10, opacity=0.30)
f.end_clip()
f.vec(R, 1, 2, BLUE, "Be₁", lx=-0.75, ly=0.1)
f.vec(R, 2, 4, ORANGE, "Be₂", lx=0.85, ly=0.05)
f.dot(R, 0, 0, ORANGE, 6)
f.label(R, 2.6, -1.8, "넓이 0", color=AQUA, size=13)
f.stext(521, 26, "변환 후 — det B = 0, 선분으로 붕괴")
FIGS["fig-detzero"] = f.render(
    "그림 3.3 <b>det = 0 은 “납작해졌다”는 뜻이다.</b> "
    "정사각형이 선분이 되어 넓이가 사라졌고, 동시에 주황 직선(ker B) 전체가 원점 한 점으로 빨려 들어갔다. "
    "그림 2.4 와 같은 사건을 넓이 쪽에서 본 것일 뿐이다 — "
    "det A = 0 ⟺ 열이 종속 ⟺ ker ≠ {0} ⟺ rank &lt; n ⟺ 역행렬이 없다. "
    "다섯 문장이 전부 이 한 장의 그림이다.")

# --- det 곱셈성 ---
f = Fig("detmult", 700, 250)
Ps = [pan(20 + i * 232, 40, 200, 170, -0.8, 3.6, 1.55) for i in range(3)]
sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
B1 = (2, 0, 0, 1); A1 = (1, 0, 0, 3)
shapes = [sq,
          [apply(B1, p) for p in sq],
          [apply(A1, apply(B1, p)) for p in sq]]
titles = ["넓이 1", "B 적용 — 넓이 2", "A 적용 — 넓이 6"]
for P, shp, t in zip(Ps, shapes, titles):
    base(f, P, grid=True, axes=True)
    f.poly(P, shp, AQUA, 0.30, AQUA, 1.5)
    f.end_clip()
    f.stext(P.x0 + P.w / 2, P.y0 - 12, t)
for i in (0, 1):
    f.stext(Ps[i].x0 + Ps[i].w + 16, 132, "→", size=17, opacity=0.7)
f.stext(350, 236, "det(AB) = det A · det B — 3 × 2 = 6", size=13, opacity=0.85)
FIGS["fig-detmult"] = f.render(
    "그림 3.4 배율은 <b>곱해진다</b>. B 가 넓이를 2배로, 이어서 A 가 3배로 만들면 전체는 6배다. "
    "det(AB) = det A · det B 라는 공식이 말하는 것이 이것뿐이다.")

# ============================================================
# 4장. Eigenvalue와 eigenvector
# ============================================================
f = Fig("eigen", 700, 340)
L = pan(24, 40, 310, 276, -0.9, 4.4, 1.6)
R = pan(366, 40, 310, 276, -2.0, 4.6, 1.05)
base(f, L)
f.seg(L, -0.8, 0, 4.3, 0, INK, 1.4, dash="6 4", opacity=0.45)
f.end_clip()
f.vec(L, 1, 0, BLUE, "v = e₁", lx=0.42, ly=-0.34)
f.vec(L, 2, 1, AQUA, "Av = (2,1)", lx=0.7, ly=0.2)
f.arc_arrow(L.sx(0), L.sy(0), 78, 2, 24, AQUA, 1.8)
f.label(L, 2.05, 0.28, "직선을 벗어났다", color=AQUA, size=12, anchor="start")
f.stext(179, 26, "보통의 벡터 — 방향이 돌아간다")
base(f, R)
f.seg(R, -1.4, -1.4, 3.8, 3.8, INK, 1.4, dash="6 4", opacity=0.45)
f.seg(R, -1.4, 1.4, 2.6, -2.6, INK, 1.4, dash="6 4", opacity=0.45)
f.end_clip()
f.vec(R, 1, 1, BLUE, "f₁", lx=-0.34, ly=0.16)
f.vec(R, 3, 3, AQUA, "Af₁ = 3f₁", lx=0.95, ly=-0.08, anchor="start")
f.vec(R, 1, -1, ORANGE, "f₂ = Af₂", lx=0.72, ly=-0.16)
f.stext(521, 26, "고유벡터 — 자기 직선 위에 머문다")
FIGS["fig-eigen"] = f.render(
    "그림 4.1 A = (2 1 ; 1 2) 는 대부분의 벡터를 <b>직선 밖으로</b> 돌려버린다. "
    "그런데 f₁ = (1,1) 은 3배로 늘어날 뿐 같은 직선 위에 남고(λ = 3), "
    "f₂ = (1,−1) 은 아예 꼼짝도 하지 않는다(λ = 1). "
    "고유벡터의 정의는 “크기만 변하는 벡터”가 아니라 <b>“자기가 span 하는 직선 위에 머무는 벡터”</b>다.")

# --- λ 부호별 ---
f = Fig("eigenlambda", 760, 250)
labels = [("λ = 2", 2.0), ("λ = ½", 0.5), ("λ = −1", -1.0), ("λ = 0", 0.0)]
for i, (t, lam) in enumerate(labels):
    P = pan(16 + i * 186, 44, 168, 168, -2.4, 2.4, 0.0)
    base(f, P)
    f.seg(P, -2.3, -1.15, 2.3, 1.15, INK, 1.3, dash="5 4", opacity=0.45)
    f.end_clip()
    f.vec(P, 1.6, 0.8, BLUE, "", width=2.2)
    if abs(lam) < 1e-9:
        f.dot(P, 0, 0, AQUA, 6)
        f.label(P, 0.05, -0.75, "원점으로", color=AQUA, size=11)
    else:
        f.vec(P, 1.6 * lam, 0.8 * lam, AQUA, "", width=2.6)
    f.stext(P.x0 + P.w / 2, P.y0 - 14, t)
f.stext(380, 238,
        "λ 가 음수여도, 0 이어도 — 벡터는 여전히 같은 직선 위에 있다 (λ = 0 이면 그 벡터가 곧 ker 다)",
        size=12, opacity=0.8)
FIGS["fig-eigenlambda"] = f.render(
    "그림 4.2 고유값의 부호가 하는 일. λ &gt; 1 이면 늘어나고, 0 &lt; λ &lt; 1 이면 줄어들고, "
    "λ &lt; 0 이면 <b>정반대로 뒤집히지만 여전히 같은 직선 위</b>다. "
    "λ = 0 이면 원점으로 뭉개지는데, 이 경우가 바로 2.3절의 ker 다 — "
    "고유값 0 을 갖는다는 것과 핵이 자명하지 않다는 것은 같은 말이다.")

# --- 대각화 ---
f = Fig("diag", 700, 330)
L = pan(24, 38, 310, 272, -4.0, 4.0, 0.35)
R = pan(366, 38, 310, 272, -4.0, 4.0, 0.35)
f.frame(L); f.begin_clip(L)
f.grid(L, 1, 0.13); f.axes(L, 0.30)
f.poly(L, [(0, 0), (2, 1), (3, 3), (1, 2)], AQUA, 0.20, AQUA, 1.3)
f.end_clip()
f.vec(L, 2, 1, BLUE, "", width=2.2)
f.vec(L, 1, 2, ORANGE, "", width=2.2)
f.label(L, 0.1, -2.62, "표준기저에서는 뒤엉킨 행렬 (2 1 ; 1 2)", color=INK, size=12, opacity=0.85)
f.stext(179, 26, "e 좌표계에서 본 A")
f.frame(R); f.begin_clip(R)
f.seg(R, -3.9, -3.9, 3.9, 3.9, INK, 1.2, opacity=0.35)
f.seg(R, -3.9, 3.9, 3.9, -3.9, INK, 1.2, opacity=0.35)
f.poly(R, [(0, 0), (2.12, 2.12), (2.83, 1.41), (0.71, -0.71)], AQUA, 0.20, AQUA, 1.3)
f.end_clip()
f.vec(R, 2.12, 2.12, BLUE, "3f₁", lx=-0.62, ly=0.28)
f.vec(R, 0.71, -0.71, ORANGE, "1f₂", lx=0.55, ly=-0.15)
f.label(R, 0.1, -2.62, "고유기저에서는 대각행렬 (3 0 ; 0 1)", color=INK, size=12, opacity=0.85)
f.stext(521, 26, "f 좌표계에서 본 같은 A")
FIGS["fig-diag"] = f.render(
    "그림 4.3 대각화란 <b>변환이 가장 단순해 보이는 좌표계를 고르는 일</b>이다. "
    "같은 변환인데, 고유벡터를 축으로 삼으면 “첫 축 방향으로 3배, 둘째 축 방향으로 1배”라는 "
    "지극히 단순한 이야기가 된다. 1.3절의 “기저는 좌표계의 선택”에서 <b>가장 좋은 선택</b>을 고른 것이다.")

# ============================================================
# Bridge
# ============================================================
f = Fig("rotnoeigen", 620, 320)
P = pan(24, 38, 572, 262, -3.9, 3.9, 0.0)
base(f, P)
f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.2" '
      'opacity="0.35" stroke-dasharray="5 4"/>' % (P.sx(0), P.sy(0), P.sx(1.6) - P.sx(0), INK))
f.end_clip()
for ang in (0, 60, 120, 180, 240, 300):
    a = math.radians(ang)
    b = math.radians(ang + 40)
    f.seg(P, -2.6 * math.cos(a), -2.6 * math.sin(a), 2.6 * math.cos(a), 2.6 * math.sin(a),
          INK, 1.1, dash="4 4", opacity=0.30)
    f.vec(P, 1.6 * math.cos(a), 1.6 * math.sin(a), BLUE, "", width=1.9)
    f.vec(P, 1.6 * math.cos(b), 1.6 * math.sin(b), AQUA, "", width=1.9)
f.stext(310, 26, "R(40°) — 어느 화살표도 자기 점선 위에 남지 못한다")
FIGS["fig-rotnoeigen"] = f.render(
    "그림 B.1 회전은 <b>모든</b> 방향을 옮긴다. 파란 화살표(변환 전)와 초록 화살표(변환 후)가 "
    "한 번도 같은 점선 위에 놓이지 않는다는 것이 “실수 고유벡터가 없다”는 말의 그림이다. "
    "θ 가 0 이나 π 일 때만 예외다. 그런데 복소수까지 허용하면 λ = e<sup>±iθ</sup> 라는 고유값이 "
    "멀쩡히 존재한다 — 무대를 ℂⁿ 으로 옮기는 첫 번째 이유다.")

# --- 간섭 ---
f = Fig("interfere", 700, 300)
for k, (x0p, ttl, back) in enumerate(((24, "위상이 같다 — 보강 간섭", False),
                                      (366, "위상이 반대다 — 상쇄 간섭", True))):
    P = pan(x0p, 40, 310, 236, -0.9, 3.1, 0.35)
    base(f, P, grid=False)
    f.end_clip()
    ax, ay = 1.2, 0.75
    bx = -1.2 if back else 1.2
    f.vec(P, ax, ay, BLUE, "a", lx=0.18 if back else -0.6, ly=0.22, x0=0.0, y0=ay)
    f.vec(P, ax + bx, ay, ORANGE, "b", lx=0.55 if back else -0.6, ly=0.22,
          x0=ax, y0=ay)
    f.seg(P, ax + bx, ay, ax + bx, -0.45, INK, 1.1, dash="4 4", opacity=0.4)
    f.seg(P, 0, ay, 0, -0.45, INK, 1.1, dash="4 4", opacity=0.4)
    if not back:
        f.vec(P, ax + bx, -0.45, AQUA, "a + b", lx=-1.2, ly=-0.36, x0=0.0, y0=-0.45)
    else:
        f.dot(P, 0, -0.45, AQUA, 6.5)
        f.label(P, 0.72, -0.82, "a + b = 0", color=AQUA, size=13)
    f.stext(P.x0 + P.w / 2, P.y0 - 12, ttl)
FIGS["fig-interfere"] = f.render(
    "그림 B.2 amplitude 는 복소평면 위의 화살표이고, 두 경로가 합쳐질 때는 "
    "<b>확률이 아니라 화살표가 더해진다.</b> 위상이 맞으면 길어지고(보강), 반대면 상쇄되어 사라진다. "
    "|a+b|² = |a|² + |b|² + 2Re(a*b) 의 마지막 교차항이 바로 이 그림이며, "
    "양자 알고리즘은 사실상 이 항을 설계하는 기술이다.")

# ============================================================
# Part II
# ============================================================
f = Fig("amplitude", 620, 310)
P = pan(24, 44, 572, 236, -1.7, 3.3, 0.42)
base(f, P)
f.end_clip()
th = math.radians(38)
r = 1.5
f.raw('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="none" stroke="%s" '
      'stroke-width="1.4" opacity="0.55"/>'
      % (P.sx(0.55), P.sy(0), P.sx(0.55) - P.sx(0), P.sx(0.55) - P.sx(0),
         P.sx(0.55 * math.cos(th)), P.sy(0.55 * math.sin(th)), INK))
f.vec(P, r * math.cos(th), r * math.sin(th), BLUE,
      'z = r e<tspan baseline-shift="super" font-size="10">iθ</tspan>',
      lx=0.2, ly=0.16, anchor="start")
f.seg(P, r * math.cos(th), r * math.sin(th), r * math.cos(th), 0, INK, 1.2, dash="4 4", opacity=0.5)
f.label(P, 0.78, 0.14, "θ", color=INK, size=13)
f.label(P, 0.36, 0.66, "r = |z|", color=BLUE, size=12)
f.label(P, r * math.cos(th), -0.34, "Re z", color=INK, size=12, opacity=0.75)
f.stext(310, 30, "복소평면 — 크기 r 과 위상 θ 를 가진 화살표")
f.stext(310, 298, "관측되는 것은 크기의 제곱 |z|² = z*z ≥ 0 뿐이다 — 그런데 위상 θ 는 합쳐질 때 드러난다",
        size=12, opacity=0.8)
FIGS["fig-amplitude"] = f.render(
    "그림 5.1 복소수 계수(probability amplitude)는 <b>크기와 위상을 가진 화살표</b>다. "
    "관측되는 확률은 크기의 제곱 |z|² 뿐이지만, 여러 경로가 합쳐질 때는 위상이 결과를 바꾼다. "
    "실수만 쓰면 이 화살표가 직선 위에 갇혀 위상을 담을 자리가 없어진다.")

# --- Bloch sphere ---
f = Fig("bloch", 560, 400)
cx, cy, R0 = 280, 202, 118
f.raw('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.4" opacity="0.4"/>'
      % (cx, cy, R0, INK))
f.raw('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="%s" stroke-width="1.2" '
      'opacity="0.28" stroke-dasharray="5 4"/>' % (cx, cy, R0, 36, INK))
f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" opacity="0.45"/>'
      % (cx, cy - R0 - 16, cx, cy + R0 + 16, INK))
f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" opacity="0.45"/>'
      % (cx - R0 - 16, cy, cx + R0 + 16, cy, INK))
f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" opacity="0.45"/>'
      % (cx - 78, cy + 50, cx + 78, cy - 50, INK))
f.stext(cx, cy - R0 - 26, "|0⟩", color=BLUE, size=15, opacity=1.0)
f.stext(cx, cy + R0 + 40, "|1⟩", color=BLUE, size=15, opacity=1.0)
f.stext(cx + R0 + 40, cy + 5, "|+⟩", color=ORANGE, size=15, opacity=1.0)
f.stext(cx - R0 - 40, cy + 5, "|−⟩", color=ORANGE, size=15, opacity=1.0)
f.stext(cx + 100, cy - 62, "|i⟩", color=INK, size=13, opacity=0.6)
mid = f._marker(AQUA)
ax, ay = cx + 66, cy - 82
f.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
      'marker-end="url(#%s)"/>' % (cx, cy, ax, ay, AQUA, mid))
f.stext(ax - 26, ay - 10, "|ψ⟩", color=AQUA, size=15, opacity=1.0)
f.stext(cx, 26, "Bloch sphere — ℂ² 의 단위벡터 전체", size=13, opacity=0.8)
f.stext(cx, 384, "서로 직교하는 상태는 구 위에서 90° 가 아니라 정반대편에 놓인다",
        size=12, opacity=0.78)
FIGS["fig-bloch"] = f.render(
    "그림 5.2 큐빗 하나의 상태 전체를 그리면 구가 된다. "
    "주의할 것이 하나 있다 — <b>이 구는 ℂ² 자체가 아니다.</b> "
    "global phase 를 버리고 남은 것을 그린 것이라서, "
    "선형대수적으로 직교하는 |0⟩ 과 |1⟩ 이 그림에서는 <b>정반대편</b>에 놓인다. "
    "편리한 지도일 뿐, 계산은 성분으로 하는 것이 안전하다.")

# --- 내적 = 사영 ---
f = Fig("projection", 620, 320)
P = pan(24, 40, 572, 246, -1.0, 4.3, 0.52)
base(f, P)
f.end_clip()
psi = (1.7, 1.25)
f.vec(P, 2.6, 0, BLUE, "φ (단위벡터 방향)", lx=0.18, ly=0.2, anchor="start")
f.vec(P, psi[0], psi[1], AQUA, "ψ", lx=0.02, ly=0.22)
f.seg(P, psi[0], psi[1], psi[0], 0, INK, 1.3, dash="4 4", opacity=0.55)
f.raw('<rect x="%.1f" y="%.1f" width="11" height="11" fill="none" stroke="%s" '
      'stroke-width="1.1" opacity="0.55"/>' % (P.sx(psi[0]) - 11, P.sy(0) - 11, INK))
f.seg(P, 0, -0.28, 0, 0, INK, 1.0, dash="3 3", opacity=0.4)
f.seg(P, psi[0], -0.28, psi[0], 0, INK, 1.0, dash="3 3", opacity=0.4)
f.vec(P, psi[0], -0.28, ORANGE, "", width=3.2, x0=0, y0=-0.28)
f.label(P, psi[0] / 2, -0.62, "⟨φ|ψ⟩ — φ 방향으로 내린 그림자의 길이", color=ORANGE, size=13)
f.stext(310, 28, "내적 = 한 벡터를 다른 벡터 위에 내린 그림자")
FIGS["fig-projection"] = f.render(
    "그림 6.1 내적 ⟨φ|ψ⟩ 는 <b>ψ 안에 φ 성분이 얼마나 들어 있는가</b>를 재는 수다. "
    "실수 공간에서는 그림자의 길이 그대로이고, 복소수 공간에서는 그 값이 복소수가 되어 "
    "크기와 위상을 함께 담는다. 두 벡터가 수직이면 그림자가 0 — "
    "그래서 직교는 “겹치는 성분이 전혀 없다 = 완벽히 구별 가능하다”가 된다.")

# --- completeness ---
f = Fig("completeness", 620, 320)
P = pan(24, 44, 572, 240, -1.1, 4.2, 0.58)
base(f, P)
f.end_clip()
psi = (2.0, 1.2)
f.vec(P, psi[0], 0, BLUE, "|0⟩⟨0|ψ⟩", lx=-0.02, ly=-0.34)
f.vec(P, 0, psi[1], ORANGE, "|1⟩⟨1|ψ⟩", lx=0.3, ly=0.04, anchor="start")
f.seg(P, psi[0], 0, psi[0], psi[1], ORANGE, 1.3, dash="4 4", opacity=0.6)
f.seg(P, 0, psi[1], psi[0], psi[1], BLUE, 1.3, dash="4 4", opacity=0.6)
f.vec(P, psi[0], psi[1], AQUA, "|ψ⟩", lx=0.2, ly=0.14, anchor="start")
f.stext(310, 30, "사영들을 전부 더하면 원래 벡터가 복원된다")
f.stext(310, 306, "|0⟩⟨0| + |1⟩⟨1| = 𝟙", color=AQUA, size=15, opacity=1.0)
FIGS["fig-completeness"] = f.render(
    "그림 7.1 completeness relation Σ|i⟩⟨i| = 𝟙 이 그림으로는 바로 이것이다. "
    "|i⟩⟨i| 는 벡터를 i 축에 내리는 <b>사영 연산자</b>이고, "
    "직교기저의 사영을 전부 더하면 잃은 것 없이 원래 벡터가 된다. "
    "수식 중간에 𝟙 을 끼워 넣는 그 흔한 조작이 “축마다 성분으로 분해했다가 다시 합치기”다.")

# --- unitary vs hermitian ---
f = Fig("unihermit", 700, 330)
L = pan(24, 40, 310, 268, -2.3, 2.3, 0.0)
R = pan(366, 40, 310, 268, -2.3, 2.3, 0.0)
base(f, L)
f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.6" '
      'opacity="0.45"/>' % (L.sx(0), L.sy(0), L.sx(1.4) - L.sx(0), INK))
f.end_clip()
f.vec(L, 1.4, 0, BLUE, "", width=2.3)
f.vec(L, 1.4 * math.cos(math.radians(55)), 1.4 * math.sin(math.radians(55)), AQUA, "", width=2.3)
f.arc_arrow(L.sx(0), L.sy(0), 74, 6, 49, AQUA, 1.8)
f.label(L, 0.05, -1.75, "길이도 각도도 그대로", color=INK, size=12, opacity=0.85)
f.stext(179, 28, "Unitary — 원이 원으로 (회전)")
base(f, R)
f.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.2" '
      'opacity="0.28" stroke-dasharray="5 4"/>' % (R.sx(0), R.sy(0), R.sx(1.0) - R.sx(0), INK))
f.raw('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" '
      'stroke-width="1.6" opacity="0.5" transform="rotate(-45 %.1f %.1f)"/>'
      % (R.sx(0), R.sy(0), R.sx(1.8) - R.sx(0), R.sx(0.6) - R.sx(0), INK, R.sx(0), R.sy(0)))
f.end_clip()
f.vec(R, 1.27, 1.27, BLUE, "", width=2.3)
f.vec(R, 0.42, -0.42, ORANGE, "", width=2.3)
f.label(R, 0.05, -1.75, "직교하는 두 축 방향으로 실수배", color=INK, size=12, opacity=0.85)
f.stext(521, 28, "Hermitian — 원이 타원으로 (늘이기)")
FIGS["fig-unihermit"] = f.render(
    "그림 8.1 두 주인공의 성격 차이. <b>Unitary</b> 는 길이와 각도를 그대로 두고 돌리기만 한다 — "
    "그래서 확률의 총합이 보존되고, 양자 게이트가 전부 여기에 속한다. "
    "<b>Hermitian</b> 은 서로 직교하는 축을 골라 그 방향으로 <b>실수배</b>만 한다 — "
    "그 실수 배율이 측정값이고, 그래서 관측량이 여기에 속한다.")

# --- tensor ---
f = Fig("tensor", 640, 300)
x0, y0, cw, ch = 176, 62, 132, 84
names = [["|00⟩", "|01⟩"], ["|10⟩", "|11⟩"]]
for i in range(2):
    for j in range(2):
        f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8" fill="%s" '
              'fill-opacity="0.16" stroke="%s" stroke-width="1.4"/>'
              % (x0 + j * (cw + 12), y0 + i * (ch + 12), cw, ch, AQUA, AQUA))
        f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="19" font-weight="700" '
              'text-anchor="middle">%s</text>'
              % (x0 + j * (cw + 12) + cw / 2, y0 + i * (ch + 12) + ch / 2 + 7, AQUA, names[i][j]))
for j, nm in enumerate(("|0⟩", "|1⟩")):
    f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="15" font-weight="700" '
          'text-anchor="middle">%s</text>' % (x0 + j * (cw + 12) + cw / 2, y0 - 14, ORANGE, nm))
for i, nm in enumerate(("|0⟩", "|1⟩")):
    f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="15" font-weight="700" '
          'text-anchor="end">%s</text>' % (x0 - 16, y0 + i * (ch + 12) + ch / 2 + 6, BLUE, nm))
f.stext(x0 + cw + 6, 32, "큐빗 B 의 기저", color=ORANGE, size=13, opacity=1.0)
f.stext(76, y0 + ch + 6, "큐빗 A 의 기저", color=BLUE, size=13, opacity=1.0)
f.stext(320, 280, "dim(ℂ² ⊗ ℂ²) = 2 × 2 = 4 — 더하기가 아니라 곱하기다",
        size=13, opacity=0.85)
FIGS["fig-tensor"] = f.render(
    "그림 10.1 tensor product 의 기저는 <b>모든 조합</b>이다. "
    "큐빗 두 개의 기저는 2 + 2 = 4 가 아니라 2 × 2 = 4 개이고, "
    "큐빗이 n 개면 2ⁿ 개가 된다. 이 지수적 증가가 고전 컴퓨터로 양자계를 흉내내기 어려운 이유이자, "
    "얽힘(entanglement)이 살 수 있는 자리다.")


if __name__ == "__main__":
    import io, json
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs.json")
    io.open(out, "w", encoding="utf-8").write(json.dumps(FIGS, ensure_ascii=False, indent=1))
    print("figures:", len(FIGS))
    for k in FIGS:
        print(" ", k, len(FIGS[k]))
