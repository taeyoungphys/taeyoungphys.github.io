# -*- coding: utf-8 -*-
"""학부생 노트(전자기학 2 · 양자역학 1) 삽화 생성기.

선형대수 노트의 svglib.py 를 그대로 가져다 쓴다 (색·화살표·글자 규칙이 같다).
그림은 원고 md 안의 표식 사이에 인라인 SVG 로 끼워 넣는다.

    <!-- fig:ID -->
    ...이 사이가 통째로 바뀐다...
    <!-- /fig:ID -->

    python figs.py ../../../documents/01_학부_노트/02_전자기학2/99_ED_0A_초안.md

그림의 크기 (2026-12 부터 새로 그리는 학부 그림의 규칙. 이미 그린 그림은 그대로 둔다)
  폭은 480, 글씨는 14 이상으로 그린다 — Fig("이름", 480, 높이), size=14 이상. 첨자와 눈금 숫자도 같다.
  휴대폰의 글 칸은 약 362px 이라서, 폭 700 에 글씨 13 이면 7px 로 줄어 읽을 수 없다. 480 에 14 이면 약 10.5px 이다.
  그림 안에 쓸 말이 많아 좁으면 글씨를 줄이지 말고 설명글(figcaption)로 옮기거나 그림을 둘로 나눈다.
"""
import io, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "linear-algebra-notes"))
from svglib import Fig, Panel, BLUE, ORANGE, AQUA, INK  # noqa: E402

FIGS = {}


# ---------------------------------------------------------------- 3D 투영
class View:
    """방위각 az, 앙각 el 로 본 정사영. 3차원 점 → 2차원 '월드' 좌표."""

    def __init__(self, az=-28.0, el=20.0):
        self.ca, self.sa = math.cos(math.radians(az)), math.sin(math.radians(az))
        self.ce, self.se = math.cos(math.radians(el)), math.sin(math.radians(el))

    def __call__(self, P):
        X, Y, Z = P
        x = X * self.ca - Y * self.sa
        y = X * self.sa + Y * self.ca
        return (x, Z * self.ce + y * self.se)


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def mul(k, v):
    return tuple(k * c for c in v)


def norm(v):
    return math.sqrt(sum(c * c for c in v))


# ---------------------------------------------------------------- 그림: 스칼라 삼중곱
def fig_triple():
    f = Fig("triple", 700, 400)
    pn = Panel(40, 10, 620, 380, xmin=-0.75, xmax=4.75, ymin=-1.0, ymax=2.45)
    V = View(az=-28, el=20)
    O = (0.0, 0.0, 0.0)
    B = (2.5, 0.0, 0.0)
    C = (0.8, 1.7, 0.0)
    A = (0.75, 0.55, 1.75)
    p = lambda P: V(P)

    # 밑면 (B, C 가 만드는 평행사변형)
    f.poly(pn, [p(O), p(B), p(add(B, C)), p(C)], ORANGE, fill_op=0.16, stroke=ORANGE, width=1.2)
    # 뒤로 숨는 모서리 (점선)
    for P1, P2 in [(C, add(C, A)), (C, add(B, C))]:
        f.seg(pn, *p(P1), *p(P2), color=INK, width=1.2, dash="4 4", opacity=0.45)
    # 보이는 모서리
    edges = [(B, add(B, A)), (add(B, C), add(B, C, A)),
             (A, add(A, B)), (add(A, B), add(A, B, C)), (add(A, B, C), add(A, C)), (add(A, C), A)]
    for P1, P2 in edges:
        f.seg(pn, *p(P1), *p(P2), color=INK, width=1.3, opacity=0.6)
    # 윗면 살짝 칠하기
    f.poly(pn, [p(A), p(add(A, B)), p(add(A, B, C)), p(add(A, C))], INK, fill_op=0.04, stroke="none", width=0)

    # 높이 h: A 의 끝에서 밑면으로 내린 수선
    F = (A[0], A[1], 0.0)
    f.seg(pn, *p(A), *p(F), color=BLUE, width=1.6, dash="5 4")
    # 직각 표시
    s = 0.16
    q1 = add(F, (0, 0, s)); q2 = add(F, (s * 0.8, s * 0.6, s)); q3 = add(F, (s * 0.8, s * 0.6, 0))
    f.raw('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.2" opacity="0.8"/>'
          % (" ".join("%.1f,%.1f" % pn.p(*p(q)) for q in (q1, q2, q3)), BLUE))

    # B×C 방향 (밑면의 법선) — 길이는 줄여서 그린다
    N = (0.0, 0.0, 2.35)
    f.vec(pn, *p(N), AQUA, width=2.4)
    f.label(pn, *add(p(N), (-0.1, -0.05)), '<tspan font-weight="700">B</tspan> × <tspan font-weight="700">C</tspan>',
            color=AQUA, anchor="end", size=15)

    # 각 α (A 와 B×C 사이)
    ah = mul(1 / norm(A), A)
    arc = []
    for k in range(21):
        t = k / 20
        d = add(mul(1 - t, (0, 0, 1)), mul(t, ah))
        d = mul(0.62 / norm(d), d)
        arc.append(pn.p(*p(d)))
    f.raw('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.3"/>'
          % (" ".join("%.1f,%.1f" % q for q in arc), INK))
    mid = add(mul(0.5, (0, 0, 1)), mul(0.5, ah)); mid = mul(0.8 / norm(mid), mid)
    f.label(pn, *p(mid), '<tspan font-style="italic">α</tspan>', size=15, dy=5)

    # 세 벡터
    f.vec(pn, *p(B), ORANGE, width=2.6)
    f.vec(pn, *p(C), ORANGE, width=2.6)
    f.vec(pn, *p(A), BLUE, width=2.8)
    f.label(pn, *add(p(B), (0.08, -0.16)), "B", color=ORANGE, size=17, weight="700")
    f.label(pn, *add(p(C), (-0.02, 0.1)), "C", color=ORANGE, size=17, weight="700", anchor="end")
    f.label(pn, *add(p(A), (0.1, 0.06)), "A", color=BLUE, size=17, weight="700", anchor="start")
    f.dot(pn, *p(O), INK, r=2.6)

    # 설명 글자
    hm = p(add(F, (0, 0, 0.9)))
    f.label(pn, hm[0] + 0.1, hm[1], '높이 <tspan font-style="italic">h</tspan> = <tspan font-style="italic">A</tspan> cos <tspan font-style="italic">α</tspan>',
            color=BLUE, anchor="start", size=14)
    bc = p(add(mul(0.55, B), mul(0.5, C)))
    f.label(pn, bc[0], bc[1] - 0.04, '밑넓이 = |<tspan font-weight="700">B</tspan> × <tspan font-weight="700">C</tspan>|',
            color=ORANGE, size=14)

    cap = ("<b>그림 2</b> — 스칼라 삼중곱은 평행육면체의 부피다. 밑면은 <b>B</b>, <b>C</b> 가 만드는 평행사변형이고 "
           "그 넓이가 |<b>B</b> × <b>C</b>| 다. 높이는 <b>A</b> 를 밑면의 법선 <b>B</b> × <b>C</b> "
           "방향으로 사영한 길이 <i>h</i> = <i>A</i> cos <i>α</i> 다. 둘을 곱하면 "
           "<b>A</b> · (<b>B</b> × <b>C</b>) 가 된다.")
    FIGS["triple"] = f.render(cap)


# ---------------------------------------------------------------- 화면 좌표 도우미 (흐름도용)
def rich(segs, fs):
    """글자 조각 → tspan. 조각은 "글자" 또는 (글자, 스타일[, dx]).
    스타일: i 기울임, b 굵게(벡터), _ 아래첨자, ^ 위첨자."""
    out, cur = [], 0.0
    for seg in segs:
        if isinstance(seg, str):
            seg = (seg, "")
        text, st = seg[0], seg[1]
        dx = seg[2] if len(seg) > 2 else None
        shift, small = 0.0, False
        if "_" in st:
            shift, small = 0.28 * fs, True
        if "^" in st:
            shift, small = -0.42 * fs, True
        if "h" in st:          # 앞 글자 위에 얹는 모자(ˆ). 그리스 문자에 결합 문자가 어긋나서 직접 얹는다
            shift, small = -0.38 * fs, True
            if dx is None:
                dx = -0.52 * fs
        a = []
        if abs(shift - cur) > 1e-6:
            a.append('dy="%.1f"' % (shift - cur))
        if dx is not None:
            a.append('dx="%.1f"' % dx)
        if small:
            a.append('font-size="%.1f"' % (0.72 * fs))
        if "i" in st:
            a.append('font-style="italic"')
        if "b" in st:
            a.append('font-weight="700"')
        cur = shift
        out.append("<tspan %s>%s</tspan>" % (" ".join(a), text) if a else "<tspan>%s</tspan>" % text)
    return "".join(out)


def T(f, x, y, inner, size=13, anchor="middle", color=INK, weight="400", opacity=1.0):
    f.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="%s" font-weight="%s" text-anchor="%s" '
          'opacity="%.2f">%s</text>' % (x, y, color, size, weight, anchor, opacity, inner))


def box(f, x, y, w, h, color, fill_op=0.06, width=1.6, rx=8):
    f.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" fill-opacity="%.2f" '
          'stroke="%s" stroke-width="%.1f"/>' % (x, y, w, h, rx, color, fill_op, color, width))


def badge(f, x, y, n, color):
    f.raw('<circle cx="%.1f" cy="%.1f" r="10" fill="none" stroke="%s" stroke-width="1.4"/>' % (x, y, color))
    T(f, x, y + 4.5, str(n), size=12, color=color, weight="700")


def arrow(f, d, color, width=1.8, dash=None, opacity=1.0):
    ds = ' stroke-dasharray="%s"' % dash if dash else ""
    f.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" opacity="%.2f"%s marker-end="url(#%s)"/>'
          % (d, color, width, opacity, ds, f._marker(color)))


# ---------------------------------------------------------------- 그림: 기본정리 → Green → 세 정리
def fig_flow():
    f = Fig("flow", 700, 584)
    I = lambda s: (s, "i")
    Bv = lambda s: (s, "b")

    # ---- 0. 미적분학의 제2 기본정리
    box(f, 180, 8, 340, 92, INK, fill_op=0.04)
    badge(f, 196, 24, 0, INK)
    f.raw('<line x1="212" y1="60" x2="286" y2="60" stroke="%s" stroke-width="2.4"/>' % INK)
    for x, lab, sg in ((212, "a", "−"), (286, "b", "+")):
        f.raw('<circle cx="%d" cy="60" r="3.8" fill="%s"/>' % (x, INK))
        T(f, x, 80, rich([I(lab)], 13), size=13)
        T(f, x, 48, sg, size=13, opacity=0.75, weight="700")
    T(f, 304, 36, "미적분학의 제2 기본정리", size=14, anchor="start", weight="700")
    T(f, 304, 62, rich(["∫", ("a", "i_"), ("b", "i^", -5), " ", I("F"), "′(", I("x"), ") ", I("dx"),
                        " = ", I("F"), "(", I("b"), ") − ", I("F"), "(", I("a"), ")"], 13),
      anchor="start")
    T(f, 304, 86, "구간 → 양 끝점", size=12, anchor="start", opacity=0.72)

    # ---- 1. Green 정리
    box(f, 130, 150, 440, 152, BLUE, fill_op=0.05)
    badge(f, 146, 166, 1, BLUE)
    f.raw('<path d="M158,202 C153,172 193,162 213,174 C238,187 235,217 213,228 C188,240 163,230 158,202 Z" '
          'fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="1.8"/>' % (BLUE, BLUE))
    f.arc_arrow(196, 201, 13, -50, 230, BLUE, width=1.6)
    T(f, 241, 190, rich([I("C")], 12), size=12, anchor="start", color=BLUE)
    T(f, 255, 178, "Green 정리", size=15, anchor="start", weight="700", color=BLUE)
    T(f, 255, 204, rich(["∮ (", I("P dx"), " + ", I("Q dy"), ") = ∬ (∂", ("x", "i_"), I("Q"),
                         " − ∂", ("y", "i_"), I("P"), ") ", I("dx dy")], 13), anchor="start")
    T(f, 255, 228, "평면 영역 → 테두리 곡선", size=12, anchor="start", opacity=0.72)
    # 두 얼굴
    box(f, 142, 246, 204, 46, AQUA, fill_op=0.08, width=1.2, rx=6)
    T(f, 244, 264, "법선형 — 뚫고 나가는 양", size=11.5, color=AQUA, weight="700")
    T(f, 244, 284, rich(["∮ ", Bv("F"), "·", Bv("n̂"), " ", I("dl"), " = ∬ (∇·", Bv("F"), ") ",
                         I("dx dy")], 12.5), size=12.5)
    box(f, 354, 246, 204, 46, ORANGE, fill_op=0.08, width=1.2, rx=6)
    T(f, 456, 264, "접선형 — 테두리를 도는 양", size=11.5, color=ORANGE, weight="700")
    T(f, 456, 284, rich(["∮ ", Bv("F"), "·", I("d"), Bv("l"), " = ∬ (∇×", Bv("F"), ")·ẑ ",
                         I("dx dy")], 12.5), size=12.5)

    # ---- 2, 3, 4
    Y = 380
    specs = [
        (10, INK, 2, "gradient 정리",
         ["∫", ("a", "i_"), ("b", "i^", -5), " ∇", I("T"), "·", I("d"), Bv("l"), " = ", I("T"), "(", I("b"),
          ") − ", I("T"), "(", I("a"), ")"], "곡선 → 양 끝점"),
        (245, AQUA, 3, "발산 정리",
         ["∫", ("V", "i_"), " (∇·", Bv("F"), ") ", I("dτ"), " = ∮", ("S", "i_"), " ", Bv("F"), "·", I("d"),
          Bv("a")], "부피 → 닫힌 면"),
        (480, ORANGE, 4, "Stokes 정리",
         ["∫", ("S", "i_"), " (∇×", Bv("F"), ")·", I("d"), Bv("a"), " = ∮", ("P", "i_"), " ", Bv("F"), "·",
          I("d"), Bv("l")], "곡면 → 테두리 곡선"),
    ]
    for x, col, n, title, formula, dom in specs:
        cx = x + 105
        box(f, x, Y, 210, 155, col, fill_op=0.05)
        badge(f, x + 16, Y + 16, n, col)
        T(f, cx, Y + 24, title, size=14, weight="700", color=col)
        T(f, cx, Y + 120, rich(formula, 13))
        T(f, cx, Y + 144, dom, size=12, opacity=0.72)

    # 아이콘 — 곡선과 두 끝점
    f.raw('<path d="M68,458 C95,418 135,478 162,432" fill="none" stroke="%s" stroke-width="2.4"/>' % INK)
    for x, y in ((68, 458), (162, 432)):
        f.raw('<circle cx="%d" cy="%d" r="3.8" fill="%s"/>' % (x, y, INK))
    T(f, 60, 474, rich([I("a")], 13), size=13)
    T(f, 172, 430, rich([I("b")], 13), size=13, anchor="start")
    # 아이콘 — 부피와 바깥으로 나가는 화살표
    f.raw('<ellipse cx="350" cy="442" rx="30" ry="21" fill="%s" fill-opacity="0.16" stroke="%s" '
          'stroke-width="1.8"/>' % (AQUA, AQUA))
    for deg in (0, 60, 120, 180, 240, 300):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        f.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5" '
              'marker-end="url(#%s)"/>' % (350 + 30 * c, 442 - 21 * s, 350 + 45 * c, 442 - 33 * s,
                                             AQUA, f._marker(AQUA)))
    T(f, 350, 447, rich([I("V")], 13), size=13, color=AQUA)
    # 아이콘 — 곡면(둥근 지붕)과 테두리
    f.raw('<path d="M547,456 C549,414 621,414 623,456 A38,10 0 0 1 547,456 Z" fill="%s" fill-opacity="0.16" '
          'stroke="none"/>' % ORANGE)
    f.raw('<path d="M547,456 C549,414 621,414 623,456" fill="none" stroke="%s" stroke-width="1.8"/>' % ORANGE)
    f.raw('<path d="M547,456 A38,10 0 0 1 623,456" fill="none" stroke="%s" stroke-width="1.3" '
          'stroke-dasharray="4 3" opacity="0.55"/>' % ORANGE)
    f.raw('<path d="M547,456 A38,10 0 0 0 623,456" fill="none" stroke="%s" stroke-width="1.8"/>' % ORANGE)
    arrow(f, "M560,463.6 A38,10 0 0 0 611,463.2", ORANGE, width=1.8)
    T(f, 585, 445, rich([I("S")], 13), size=13, color=ORANGE)
    T(f, 628, 470, rich([I("P")], 12), size=12, anchor="start", color=ORANGE)

    # ---- 화살표
    arrow(f, "M350,100 L350,147", INK)
    T(f, 362, 130, rich([I("x"), " 방향, ", I("y"), " 방향으로 한 번씩"], 12), size=12, anchor="start",
      opacity=0.85)
    arrow(f, "M180,54 C110,54 60,84 60,150 L60,377", INK)
    T(f, 80, 118, "곡선 위로", size=12, anchor="start", opacity=0.85)
    T(f, 80, 134, "그대로", size=12, anchor="start", opacity=0.85)
    arrow(f, "M130,212 C110,212 106,226 106,246 L106,377", BLUE, dash="5 4")
    T(f, 114, 334, "닫힌 경로,", size=12, anchor="start", color=BLUE)
    T(f, 114, 350, "역방향", size=12, anchor="start", color=BLUE)
    arrow(f, "M244,292 C244,336 350,336 350,377", AQUA)
    T(f, 360, 360, "3차원으로", size=12, anchor="start", color=AQUA, weight="600")
    arrow(f, "M456,292 C456,336 585,336 585,377", ORANGE)
    T(f, 595, 360, "곡면 위로", size=12, anchor="start", color=ORANGE, weight="600")

    T(f, 350, 570, "다섯 정리가 모두 같은 말을 한다 — 미분을 영역에서 적분하면 경계에서의 값만 남는다",
      size=13, weight="600", opacity=0.85)

    cap = ("<b>그림 9</b> — 미적분학의 기본정리 하나가 Green 정리를 거쳐 세 갈래로 뻗는다. 칸마다 칠한 부분이 "
           "영역이고, 굵은 선과 점이 그 경계다. Green 정리를 법선 성분으로 읽어 한 차원 올리면 발산 정리, "
           "접선 성분으로 읽어 곡면 위로 옮기면 Stokes 정리다. gradient 정리는 기본정리에서 바로 나오고, "
           "Green 정리는 닫힌 경로와 역방향(curl 이 0 이면 gradient 로 쓸 수 있다)을 맡는다(점선).")
    FIGS["flow"] = f.render(cap)


# ---------------------------------------------------------------- 월드 좌표 도우미
# 굵은 script r (분리 벡터). 페이지에 griffiths-r.css 가 있어야 Griffiths 모양으로 보인다.
SRB = '<tspan font-family="GriffithsR, serif" font-weight="400" font-style="normal">\U0001D4FB</tspan>'


def pstr(pn, pts):
    return " ".join("%.1f,%.1f" % pn.p(x, y) for x, y in pts)


def line(f, pn, pts, color=INK, width=1.6, dash=None, opacity=1.0, fill=None, fill_op=0.0,
         close=False, arrow=False):
    a = ['points="%s"' % pstr(pn, pts), 'stroke="%s"' % color, 'stroke-width="%.1f"' % width,
         'stroke-linejoin="round"', 'stroke-linecap="round"']
    if opacity != 1.0:
        a.append('opacity="%.2f"' % opacity)
    a.append('fill="%s" fill-opacity="%.2f"' % (fill, fill_op) if fill else 'fill="none"')
    if dash:
        a.append('stroke-dasharray="%s"' % dash)
    if arrow:
        a.append('marker-end="url(#%s)"' % f._marker(color))
    f.raw("<%s %s/>" % ("polygon" if close else "polyline", " ".join(a)))


def area(f, pn, pts, color, op=0.14):
    line(f, pn, pts, color="none", width=0, fill=color, fill_op=op, close=True)


def arr(f, pn, p, q, color, width=1.8, opacity=1.0, dash=None):
    line(f, pn, [p, q], color, width=width, opacity=opacity, dash=dash, arrow=True)


def head(f, pn, pts, i, color, width=1.8):
    """곡선 pts 의 i 번째 점에 진행 방향 화살촉."""
    line(f, pn, [pts[i - 1], pts[i]], color, width=width, arrow=True)


def lab(f, pn, x, y, segs, size=13, color=INK, anchor="middle", weight="400", opacity=1.0, dy=0):
    inner = rich(segs, size) if isinstance(segs, list) else segs
    f.label(pn, x, y, inner, color=color, anchor=anchor, size=size, weight=weight, opacity=opacity, dy=dy)


def samp(fn, t0, t1, n=80):
    return [fn(t0 + (t1 - t0) * k / n) for k in range(n + 1)]


def rmark(f, pn, P, u, v, s, color=INK, opacity=0.8):
    """P 에서 두 방향 u, v (단위벡터) 사이 직각 표시."""
    q1 = (P[0] + s * u[0], P[1] + s * u[1])
    q2 = (q1[0] + s * v[0], q1[1] + s * v[1])
    q3 = (P[0] + s * v[0], P[1] + s * v[1])
    line(f, pn, [q1, q2, q3], color, width=1.1, opacity=opacity)


def clip_begin(f, pn, pts):
    f._nclip += 1
    cid = "clip-%s-%d" % (f.fid, f._nclip)
    f.defs.append('<clipPath id="%s"><polygon points="%s"/></clipPath>' % (cid, pstr(pn, pts)))
    f.raw('<g clip-path="url(#%s)">' % cid)


def sub3(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def unit(v):
    n = norm(v)
    return tuple(c / n for c in v)


def title(f, x, y, text, size=13):
    T(f, x, y, text, size=size, weight="700", opacity=0.85)


# ---------------------------------------------------------------- 그림 1: 내적과 외적
def fig_dotcross():
    f = Fig("dotcross", 700, 300)
    # 왼쪽 — 내적은 사영
    pn = Panel(10, 10, 330, 280, xmin=-0.4, xmax=3.6, ymin=-0.7, ymax=2.7)
    A, B, F = (1.6, 1.9), (3.0, 0.0), (1.6, 0.0)
    th = math.atan2(A[1], A[0])
    line(f, pn, [(0, -0.13), (F[0], -0.13)], BLUE, width=5, opacity=0.4)
    line(f, pn, [A, F], INK, width=1.3, dash="4 4", opacity=0.7)
    rmark(f, pn, F, (-1, 0), (0, 1), 0.14)
    line(f, pn, samp(lambda t: (0.55 * math.cos(t), 0.55 * math.sin(t)), 0, th, 30), INK, width=1.3)
    lab(f, pn, 0.75 * math.cos(th / 2), 0.75 * math.sin(th / 2) - 0.07, [("θ", "i")], size=14)
    f.vec(pn, *B, ORANGE, width=2.6)
    f.vec(pn, *A, BLUE, width=2.6)
    f.dot(pn, 0, 0, INK, r=2.6)
    lab(f, pn, 3.05, 0.12, [("B", "b")], size=16, color=ORANGE, anchor="start")
    lab(f, pn, 1.5, 1.98, [("A", "b")], size=16, color=BLUE, anchor="end")
    lab(f, pn, 0.8, -0.45, [("A", "i"), " cos ", ("θ", "i")], size=13, color=BLUE)
    lab(f, pn, 2.5, 2.42, [("A", "b"), " · ", ("B", "b"), " = (", ("A", "i"), " cos ", ("θ", "i"), ") ", ("B", "i")],
        size=14)
    # 오른쪽 — 외적은 평행사변형
    V = View(az=-28, el=38)
    pn2 = Panel(360, 10, 330, 280, xmin=-0.5, xmax=3.9, ymin=-1.15, ymax=2.58)
    O3, A3, B3 = (0, 0, 0), (2.4, 0, 0), (0.6, 2.0, 0)
    f.poly(pn2, [V(O3), V(A3), V(add(A3, B3)), V(B3)], AQUA, fill_op=0.13, stroke=AQUA, width=1.0)
    line(f, pn2, [V(B3), V((0.6, 0, 0))], INK, width=1.3, dash="4 4", opacity=0.7)
    q = [V(p) for p in ((0.78, 0, 0), (0.78, 0.18, 0), (0.6, 0.18, 0))]
    line(f, pn2, q, INK, width=1.1, opacity=0.8)
    lab(f, pn2, *add(V((0.6, 1.0, 0)), (0.08, -0.04)), [("B", "i"), " sin ", ("θ", "i")], size=12, anchor="start")
    phB = math.atan2(2.0, 0.6)
    arc = samp(lambda t: V((0.5 * math.cos(t), 0.5 * math.sin(t), 0)), 0.05, phB - 0.1, 30)
    line(f, pn2, arc, INK, width=1.4)
    head(f, pn2, arc, len(arc) - 1, INK, width=1.4)
    lab(f, pn2, *V((0.62 * math.cos(phB / 2) + 0.05, 0.62 * math.sin(phB / 2), 0)), [("θ", "i")], size=14,
        anchor="start", dy=4)
    lab(f, pn2, *V((2.05, 1.05, 0)), ["넓이 = |", ("A", "b"), " × ", ("B", "b"), "|"], size=13, color=AQUA,
        weight="600", dy=4)
    f.vec(pn2, *V((0, 0, 2.2)), AQUA, width=2.6)
    ring = samp(lambda t: V((0.3 * math.cos(t), 0.3 * math.sin(t), 1.45)), math.radians(-150), math.radians(165), 40)
    line(f, pn2, ring, AQUA, width=1.4)
    head(f, pn2, ring, len(ring) - 1, AQUA, width=1.4)
    lab(f, pn2, *add(V((0, 0, 2.2)), (0.12, 0.0)), [("A", "b"), " × ", ("B", "b")], size=15, color=AQUA,
        anchor="start", weight="600")
    lab(f, pn2, *add(V((0, 0, 1.45)), (0.42, 0.26)), "A → B 로 감는 오른손", size=12, color=AQUA, anchor="start")
    f.vec(pn2, *V(B3), ORANGE, width=2.6)
    f.vec(pn2, *V(A3), BLUE, width=2.6)
    f.dot(pn2, *V(O3), INK, r=2.6)
    lab(f, pn2, *add(V(A3), (0.1, -0.12)), [("A", "b")], size=16, color=BLUE, anchor="start")
    lab(f, pn2, *add(V(B3), (-0.05, 0.12)), [("B", "b")], size=16, color=ORANGE, anchor="end")
    cap = ("<b>그림 1</b> — 왼쪽: 내적은 사영이다. <b>A</b> 의 끝에서 <b>B</b> 위로 수선을 내리면 "
           "<b>B</b> 방향으로 잰 <b>A</b> 의 길이 <i>A</i> cos <i>θ</i> 가 나오고, 여기에 <i>B</i> 를 곱한 것이 "
           "<b>A</b> · <b>B</b> 다. 오른쪽: 외적의 크기는 두 벡터가 만드는 평행사변형의 넓이 "
           "<i>A</i> · <i>B</i> sin <i>θ</i> 이고, 방향은 <b>A</b> 에서 <b>B</b> 로 오른손 네 손가락을 감았을 때 "
           "엄지가 가리키는 쪽이다.")
    FIGS["dotcross"] = f.render(cap)


# ---------------------------------------------------------------- 그림 3: 분리 벡터
def fig_sep():
    f = Fig("sep", 700, 340)
    pn = Panel(20, 10, 660, 320, xmin=-0.5, xmax=6.1, ymin=-0.4, ymax=2.8)

    def blob(t):
        R = 1.0 + 0.13 * math.cos(2 * t) + 0.09 * math.sin(3 * t)
        return (2.0 + 1.25 * R * math.cos(t), 1.5 + 0.8 * R * math.sin(t))

    shape = samp(blob, 0, 2 * math.pi, 120)
    line(f, pn, shape, INK, width=1.2, opacity=0.45, fill=INK, fill_op=0.10, close=True)
    lab(f, pn, 0.55, 2.42, ["전하 분포 ", ("ρ", "i"), "(", ("r", "b"), "′)"], size=13, opacity=0.8, anchor="start")
    O, S, P = (0.0, 0.0), (2.35, 1.3), (5.25, 1.55)
    ghosts = [(1.35, 1.85), (2.85, 2.0), (1.75, 1.05)]
    for g in ghosts:
        arr(f, pn, g, P, AQUA, width=1.4, opacity=0.35)
        f.dot(pn, *g, ORANGE, r=3.0)
    # 미소 부피 dτ′
    d = 0.11
    line(f, pn, [(S[0] - d, S[1] - d), (S[0] + d, S[1] - d), (S[0] + d, S[1] + d), (S[0] - d, S[1] + d)], ORANGE,
         width=1.3, fill=ORANGE, fill_op=0.35, close=True)
    lab(f, pn, S[0] - 0.05, S[1] - 0.38, [("dτ", "i"), "′"], size=13, color=ORANGE)
    arr(f, pn, O, S, ORANGE, width=2.4)
    arr(f, pn, O, P, BLUE, width=2.4)
    arr(f, pn, S, P, AQUA, width=3.0)
    f.dot(pn, *S, ORANGE, r=4.0)
    f.dot(pn, *P, BLUE, r=4.5)
    f.dot(pn, *O, INK, r=3.0)
    lab(f, pn, -0.12, -0.08, "원점", size=12, anchor="end", opacity=0.75)
    lab(f, pn, 1.02, 0.78, [("r", "b"), "′"], size=17, color=ORANGE, anchor="end")
    lab(f, pn, 2.9, 0.55, [("r", "b")], size=17, color=BLUE)
    lab(f, pn, 3.9, 1.62, SRB, size=22, color=AQUA)
    lab(f, pn, S[0] + 0.16, S[1] + 0.12, "원천점", size=12, color=ORANGE, anchor="start", weight="600")
    lab(f, pn, P[0], P[1] + 0.25, "장점", size=13, color=BLUE, weight="700")
    lab(f, pn, P[0], P[1] - 0.38, "(고정)", size=12, color=BLUE)
    lab(f, pn, 5.3, 2.5, SRB + " = " + rich([("r", "b"), " − ", ("r", "b"), "′"], 16), size=16)
    cap = ("<b>그림 3</b> — 원점에서 원천점과 장점으로 가는 위치 벡터가 <b>r</b>′ 과 <b>r</b> 이고, "
           "원천점에서 장점으로 가는 것이 분리 벡터 "
           '<span style="font-family:GriffithsR,serif">\U0001D4FB</span> 다. 전하가 퍼져 있으면 '
           "원천점이 분포 전체를 훑으며 움직이고(흐린 화살표들), 그동안 장점은 고정되어 있다.")
    FIGS["sep"] = f.render(cap)


# ---------------------------------------------------------------- 그림 4: gradient 와 등고선
def fig_grad():
    f = Fig("grad", 700, 340)
    pn = Panel(10, 10, 680, 320, xmin=-3.5, xmax=3.5, ymin=-1.65, ymax=1.65)
    a, b = 2.0, 1.0
    levels = [0.9, 0.75, 0.6, 0.45, 0.3, 0.15]
    for L in levels:
        c = math.sqrt(-math.log(L))
        line(f, pn, samp(lambda t: (a * c * math.cos(t), b * c * math.sin(t)), 0, 2 * math.pi, 100), INK,
             width=1.2, opacity=0.45, close=True)
    f.dot(pn, 0, 0, INK, r=3)
    lab(f, pn, 0, -0.2, "봉우리", size=12, opacity=0.75)

    def grad_at(L, t, k=0.6):
        c = math.sqrt(-math.log(L))
        x, y = a * c * math.cos(t), b * c * math.sin(t)
        gx, gy = -L * 2 * x / a ** 2, -L * 2 * y / b ** 2
        return (x, y), (x + k * gx, y + k * gy)

    for L, off in ((0.15, 0), (0.6, 15)):
        for deg in range(0, 360, 30):
            p, q = grad_at(L, math.radians(deg + off))
            arr(f, pn, p, q, BLUE, width=2.0)
    # 수직 표시 하나
    L, t = 0.15, math.radians(60)
    c = math.sqrt(-math.log(L))
    p = (a * c * math.cos(t), b * c * math.sin(t))
    tg = unit((-a * math.sin(t), b * math.cos(t), 0))[:2]
    nv = unit((-p[0] / a ** 2, -p[1] / b ** 2, 0))[:2]
    rmark(f, pn, p, tg, nv, 0.12, BLUE)
    lab(f, pn, 3.4, 1.42, "위아래: 등고선이 촘촘하다 → 화살표가 길다", size=12.5, anchor="end", opacity=0.85)
    lab(f, pn, 3.4, -1.52, "좌우: 등고선이 듬성하다 → 화살표가 짧다", size=12.5, anchor="end", opacity=0.85)
    lab(f, pn, -3.4, 1.42, ["화살표 = ∇", ("T", "i")], size=13, anchor="start", color=BLUE, weight="600")
    cap = ("<b>그림 4</b> — 언덕 <i>T</i>(<i>x</i>, <i>y</i>) 의 등고선과 여러 점에서의 ∇<i>T</i>. "
           "화살표는 모두 봉우리 쪽(<i>T</i> 가 커지는 쪽)을 향하고 등고선에 수직이다. "
           "등고선 간격이 좁은 곳일수록 같은 거리에서 <i>T</i> 가 많이 변하므로 화살표가 길다.")
    FIGS["grad"] = f.render(cap)


# ---------------------------------------------------------------- 그림 5, 6 공통: 세 칸짜리 벡터장
def _field_panels(f):
    return [Panel(x0, 0, 220, 250, xmin=-1.75, xmax=1.75, ymin=-2.0, ymax=2.0) for x0 in (10, 240, 470)]


RING = [(x, y) for x in (-1.0, -0.5, 0.0, 0.5, 1.0) for y in (-1.0, -0.5, 0.0, 0.5, 1.0) if max(abs(x), abs(y)) >= 1.0]


def fig_div():
    f = Fig("div", 700, 262)
    pns = _field_panels(f)
    fields = [lambda x, y: (0.32 * x, 0.32 * y), lambda x, y: (-0.32 * x, -0.32 * y), lambda x, y: (0.45, 0.0)]
    titles = ["(a) 퍼져 나간다", "(b) 모여든다", "(c) 고르게 흐른다"]
    results = [["∇·", ("v", "b"), " &gt; 0"], ["∇·", ("v", "b"), " &lt; 0"], ["∇·", ("v", "b"), " = 0"]]
    for k, (pn, F) in enumerate(zip(pns, fields)):
        for (x, y) in RING:
            vx, vy = F(x, y)
            if k == 2:
                arr(f, pn, (x - vx / 2, y), (x + vx / 2, y), INK, width=1.5, opacity=0.6)
            else:
                arr(f, pn, (x, y), (x + vx, y + vy), INK, width=1.5, opacity=0.6)
        s = 0.27
        line(f, pn, [(-s, -s), (s, -s), (s, s), (-s, s)], BLUE, width=1.4, dash="4 3", fill=BLUE, fill_op=0.08,
             close=True)
        out_, in_ = 0.27, 0.55
        faces = [((1, 0)), ((-1, 0)), ((0, 1)), ((0, -1))]
        for (ux, uy) in faces:
            if k == 0:
                arr(f, pn, (ux * out_, uy * out_), (ux * in_, uy * in_), AQUA, width=2.6)
            elif k == 1:
                arr(f, pn, (ux * in_, uy * in_), (ux * out_, uy * out_), ORANGE, width=2.6)
        if k == 2:
            arr(f, pn, (-in_, 0), (-out_, 0), ORANGE, width=2.6)
            arr(f, pn, (out_, 0), (in_, 0), AQUA, width=2.6)
        title(f, pn.sx(0), pn.sy(1.62), titles[k])
        lab(f, pn, 0, -1.72, results[k], size=14, weight="600")
    cap = ("<b>그림 5</b> — 세 벡터장과 그 안에 놓은 작은 상자(점선). 초록 화살표는 상자 면을 뚫고 나가는 양, "
           "주황 화살표는 들어오는 양이다. (a) 사방으로 나가기만 하므로 발산이 양수, (b) 들어오기만 하므로 음수, "
           "(c) 왼쪽으로 들어온 만큼 오른쪽으로 나가므로 0 이다.")
    FIGS["div"] = f.render(cap)


def fig_curl():
    f = Fig("curl", 700, 262)
    pns = _field_panels(f)
    # (a) 소용돌이
    pn = pns[0]
    for (x, y) in RING + [(0.6, 0.0), (-0.6, 0.0), (0.0, 0.6), (0.0, -0.6)]:
        arr(f, pn, (x, y), (x - 0.3 * y, y + 0.3 * x), INK, width=1.5, opacity=0.6)
    loop = samp(lambda t: (0.3 * math.cos(t), 0.3 * math.sin(t)), 0, 2 * math.pi, 60)
    line(f, pn, loop, BLUE, width=2.0)
    for i in (15, 35, 55):
        head(f, pn, loop, i, BLUE, width=2.0)
    title(f, pn.sx(0), pn.sy(1.62), "(a) 소용돌이")
    lab(f, pn, 0, -1.72, ["∇×", ("v", "b"), " ≠ 0"], size=14, weight="600")
    # (b) 고른 흐름
    pn = pns[1]
    for (x, y) in RING:
        arr(f, pn, (x - 0.22, y), (x + 0.22, y), INK, width=1.5, opacity=0.6)
    s = 0.35
    line(f, pn, [(-s, -s), (s, -s), (s, s), (-s, s)], BLUE, width=1.4, dash="4 3", close=True)
    arr(f, pn, (-0.22, -s), (0.22, -s), AQUA, width=2.6)
    arr(f, pn, (-0.22, s), (0.22, s), AQUA, width=2.6)
    lab(f, pn, 0, -0.68, "아래 변 +", size=11, color=AQUA)
    lab(f, pn, 0, 0.5, "위 변 −", size=11, color=AQUA)
    title(f, pn.sx(0), pn.sy(1.62), "(b) 고른 흐름")
    lab(f, pn, 0, -1.72, ["∇×", ("v", "b"), " = 0"], size=14, weight="600")
    # (c) 전단류
    pn = pns[2]
    vel = lambda y: 0.32 + 0.2 * y
    for y in (-1.0, -0.5, 0.5, 1.0):
        for x in (-1.0, 0.0, 1.0):
            v = vel(y)
            arr(f, pn, (x - v / 2, y), (x + v / 2, y), INK, width=1.5, opacity=0.6)
    line(f, pn, [(-s, -s), (s, -s), (s, s), (-s, s)], BLUE, width=1.4, dash="4 3", close=True)
    arr(f, pn, (-vel(s) / 2 - 0.08, s), (vel(s) / 2 + 0.08, s), ORANGE, width=2.8)
    arr(f, pn, (-vel(-s) / 2 + 0.02, -s), (vel(-s) / 2 - 0.02, -s), AQUA, width=2.8)
    cw = samp(lambda t: (0.17 * math.cos(t), 0.17 * math.sin(t)), math.radians(120), math.radians(-160), 40)
    line(f, pn, cw, BLUE, width=1.6)
    head(f, pn, cw, len(cw) - 1, BLUE, width=1.6)
    lab(f, pn, 1.3, 0.2, "빠르다", size=11, color=ORANGE, anchor="end")
    lab(f, pn, 1.3, -0.62, "느리다", size=11, color=AQUA, anchor="end")
    title(f, pn.sx(0), pn.sy(1.62), "(c) 전단류")
    lab(f, pn, 0, -1.72, ["∇×", ("v", "b"), " ≠ 0"], size=14, weight="600")
    cap = ("<b>그림 6</b> — 작은 고리(파랑)를 따라 <b>v</b> 를 선적분한다. (a) 소용돌이에서는 고리를 도는 내내 "
           "<b>v</b> 가 같은 쪽을 향하므로 순환이 쌓인다. (b) 고른 흐름에서는 아래 변에서 얻은 만큼을 위 변에서 "
           "잃어 알짜 순환이 0 이다. (c) 전단류는 흐름이 곧게 가는데도 위 변의 기여(긴 주황)가 아래 변(짧은 초록)보다 "
           "커서 알짜 순환(시계 방향)이 남는다.")
    FIGS["curl"] = f.render(cap)


# ---------------------------------------------------------------- 그림 7: 2계 미분 관계도
def fig_second():
    f = Fig("second", 700, 400)

    def node(cx, cy, w, main, sub_, color=INK, op=0.05):
        box(f, cx - w / 2, cy - 23, w, 46, color, fill_op=op, width=1.4)
        T(f, cx, cy - 1, rich(main, 15), size=15, color=color, weight="600")
        T(f, cx, cy + 16, sub_, size=11, color=color, opacity=0.75)

    def edge(p, q, opname, color=INK, dash=None, lpos=0.5, loff=(0, -7), xmark=False):
        arrow(f, "M%.1f,%.1f L%.1f,%.1f" % (p[0], p[1], q[0], q[1]), color, width=1.6, dash=dash)
        mx, my = p[0] + (q[0] - p[0]) * lpos, p[1] + (q[1] - p[1]) * lpos
        T(f, mx + loff[0], my + loff[1], rich(opname, 14), size=14, color=color, weight="600")
        if xmark:
            cx, cy = p[0] + (q[0] - p[0]) * 0.62, p[1] + (q[1] - p[1]) * 0.62
            f.raw('<path d="M%.1f,%.1f l10,10 M%.1f,%.1f l-10,10" stroke="%s" stroke-width="2.4"/>'
                  % (cx - 5, cy - 5, cx + 5, cy - 5, ORANGE))

    v = ("v", "b")
    T(f, 70, 22, "스칼라에서 출발", size=12, opacity=0.7, weight="600")
    T(f, 70, 210, "벡터에서 출발", size=12, opacity=0.7, weight="600")
    node(70, 90, 80, [("T", "i")], "스칼라")
    node(240, 90, 90, ["∇", ("T", "i")], "벡터")
    node(450, 45, 170, ["∇·(∇", ("T", "i"), ") = ∇", ("2", "^"), ("T", "i")], "스칼라 — Laplacian")
    node(450, 135, 170, ["∇×(∇", ("T", "i"), ") = 0"], "항상 0", color=ORANGE, op=0.08)
    node(70, 285, 80, [v], "벡터")
    node(240, 230, 90, ["∇·", v], "스칼라")
    node(240, 345, 90, ["∇×", v], "벡터")
    node(450, 285, 170, ["∇·(∇×", v, ") = 0"], "항상 0", color=ORANGE, op=0.08)
    node(450, 362, 170, ["∇×(∇×", v, ")"], "벡터", color=BLUE, op=0.08)
    node(625, 240, 120, ["∇(∇·", v, ")"], "벡터")
    node(625, 362, 120, ["−∇", ("2", "^"), v], "벡터")

    edge((110, 90), (193, 90), ["∇"])
    edge((285, 82), (363, 52), ["∇·"], loff=(-6, -8))
    edge((285, 98), (363, 128), ["∇×"], loff=(-8, 16), xmark=True)
    edge((110, 275), (193, 238), ["∇·"], loff=(-8, -8))
    edge((110, 295), (193, 337), ["∇×"], loff=(-10, 14))
    edge((285, 231), (563, 239), ["∇"], lpos=0.12, loff=(0, -8))
    edge((285, 338), (363, 293), ["∇·"], loff=(-8, -8), xmark=True)
    edge((285, 352), (363, 360), ["∇×"], loff=(0, 18))
    # 갈라지기
    arrow(f, "M535,355 C552,340 560,262 563,250", BLUE, width=1.8)
    arrow(f, "M535,362 L563,362", BLUE, width=1.8)
    T(f, 625, 297, "둘의 합으로", size=12, color=BLUE, weight="600")
    T(f, 625, 313, "갈라진다", size=12, color=BLUE, weight="600")
    cap = ("<b>그림 7</b> — ∇ 를 두 번 쓰는 다섯 가지 조합. ✕ 표시한 두 경로는 무엇에서 출발하든 0 이 된다. "
           "∇×(∇×<b>v</b>) 는 다른 두 조합 ∇(∇·<b>v</b>) 와 −∇<sup>2</sup><b>v</b> 의 합으로 갈라진다(파랑).")
    FIGS["second"] = f.render(cap)


# ---------------------------------------------------------------- 그림 8: 적분의 방향 규약
def fig_orient():
    f = Fig("orient", 700, 270)
    # (a) 선 요소
    pn = Panel(5, 20, 185, 230, xmin=-1.3, xmax=1.3, ymin=-1.6, ymax=1.6)
    cv = samp(lambda t: (t, 0.55 * math.sin(2.2 * t) + 0.15 * t), -1.05, 1.05, 80)
    line(f, pn, cv, INK, width=2.0)
    for i in (18, 40, 62):
        p, q = cv[i], cv[i + 1]
        d = unit((q[0] - p[0], q[1] - p[1], 0))
        arr(f, pn, p, (p[0] + 0.42 * d[0], p[1] + 0.42 * d[1]), BLUE, width=2.2)
    f.dot(pn, *cv[0], INK, r=3.5)
    f.dot(pn, *cv[-1], INK, r=3.5)
    lab(f, pn, cv[0][0], cv[0][1] - 0.3, [("a", "i")], size=13)
    lab(f, pn, cv[-1][0], cv[-1][1] + 0.18, [("b", "i")], size=13)
    lab(f, pn, cv[40][0] + 0.1, cv[40][1] + 0.35, [("d", "i"), ("l", "b")], size=14, color=BLUE)
    title(f, pn.sx(0), 22, "(a) 선 요소")
    T(f, pn.sx(0), 252, "정한 방향(a → b)을 따라간다", size=11.5, opacity=0.8)
    # (b) 닫힌 면
    pn = Panel(195, 20, 160, 230, xmin=-1.15, xmax=1.15, ymin=-1.65, ymax=1.65)
    circ = samp(lambda t: (0.75 * math.cos(t), 0.75 * math.sin(t)), 0, 2 * math.pi, 80)
    line(f, pn, circ, AQUA, width=1.6, fill=AQUA, fill_op=0.10, close=True)
    eq_f = samp(lambda t: (0.75 * math.cos(t), 0.22 * math.sin(t)), math.pi, 2 * math.pi, 40)
    eq_b = samp(lambda t: (0.75 * math.cos(t), 0.22 * math.sin(t)), 0, math.pi, 40)
    line(f, pn, eq_f, AQUA, width=1.0, opacity=0.7)
    line(f, pn, eq_b, AQUA, width=1.0, opacity=0.4, dash="3 3")
    for deg in (20, 90, 160, 225, 315):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        arr(f, pn, (0.75 * c, 0.75 * s), (1.12 * c, 1.12 * s), AQUA, width=2.0)
    lab(f, pn, 0, -0.05, [("d", "i"), ("a", "b"), " 바깥쪽"], size=11.5, color=AQUA, weight="600")
    title(f, pn.sx(0), 22, "(b) 닫힌 면")
    T(f, pn.sx(0), 252, "항상 바깥쪽이 양", size=11.5, opacity=0.8)
    # (b′) 열린 면
    V = View(az=-25, el=24)
    pn = Panel(360, 20, 165, 230, xmin=-1.15, xmax=1.15, ymin=-1.0, ymax=2.2)
    rim = [V((0.85 * math.cos(t), 0.85 * math.sin(t), 0)) for t in [2 * math.pi * k / 80 for k in range(81)]]
    w3 = (math.cos(math.radians(-25)), -math.sin(math.radians(-25)), 0)   # 화면 가로 방향
    dome = [V(add(mul(0.85 * math.cos(t), w3), (0, 0, 0.75 * math.sin(t)))) for t in
            [math.pi * k / 40 for k in range(41)]]
    front = [V((0.85 * math.cos(t), 0.85 * math.sin(t), 0)) for t in
             [math.radians(205 + 180 * k / 60) for k in range(61)]]
    area(f, pn, dome + front, ORANGE, op=0.14)
    line(f, pn, dome, ORANGE, width=1.5)
    line(f, pn, rim, ORANGE, width=1.0, opacity=0.4, dash="3 3")
    line(f, pn, front, ORANGE, width=2.0)
    head(f, pn, front, 35, ORANGE, width=2.0)
    top = V((0, 0, 0.75))
    arr(f, pn, top, V((0, 0, 1.65)), AQUA, width=2.4)
    ring = samp(lambda t: V((0.22 * math.cos(t), 0.22 * math.sin(t), 1.2)), math.radians(-160), math.radians(160), 40)
    line(f, pn, ring, AQUA, width=1.4)
    head(f, pn, ring, len(ring) - 1, AQUA, width=1.4)
    lab(f, pn, *add(V((0, 0, 1.65)), (0.1, 0.02)), [("d", "i"), ("a", "b")], size=14, color=AQUA, anchor="start")
    lab(f, pn, *add(V((0.85, 0, 0)), (0.05, -0.32)), "테두리 방향", size=11, color=ORANGE, anchor="middle")
    title(f, pn.sx(0), 22, "(b) 열린 면")
    T(f, pn.sx(0), 252, "테두리 방향에 오른손을 맞춘다", size=11.5, opacity=0.8)
    # (c) 부피 요소
    V = View(az=-30, el=22)
    pn = Panel(530, 20, 165, 230, xmin=-0.6, xmax=1.6, ymin=-0.9, ymax=2.2)
    dx, dy, dz = 1.0, 0.8, 0.9
    P = lambda x, y, z: V((x * dx, y * dy, z * dz))
    area(f, pn, [P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)], BLUE, op=0.10)
    area(f, pn, [P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)], BLUE, op=0.16)
    area(f, pn, [P(1, 0, 0), P(1, 1, 0), P(1, 1, 1), P(1, 0, 1)], BLUE, op=0.22)
    for a_, b_ in [((0, 1, 0), (0, 0, 0)), ((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1))]:
        line(f, pn, [P(*a_), P(*b_)], INK, width=1.1, dash="3 3", opacity=0.45)
    for a_, b_ in [((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 0, 1)),
                   ((1, 1, 0), (1, 1, 1)), ((0, 0, 1), (1, 0, 1)), ((1, 0, 1), (1, 1, 1)), ((1, 1, 1), (0, 1, 1)),
                   ((0, 1, 1), (0, 0, 1))]:
        line(f, pn, [P(*a_), P(*b_)], BLUE, width=1.5)
    lab(f, pn, *add(P(0.5, 0, 0), (0, -0.25)), [("dx", "i")], size=13)
    lab(f, pn, *add(P(1, 0.5, 0), (0.12, -0.12)), [("dy", "i")], size=13, anchor="start")
    lab(f, pn, *add(P(0, 0, 0.5), (-0.1, 0)), [("dz", "i")], size=13, anchor="end")
    title(f, pn.sx(0.5), 22, "(c) 부피 요소")
    T(f, pn.sx(0.5), 252, rich([("dτ", "i"), " = ", ("dx dy dz", "i")], 12), size=12, opacity=0.85)
    cap = ("<b>그림 8</b> — 적분 요소와 방향. (a) 곡선 위의 <i>d</i><b>l</b> 은 정한 진행 방향을 따른다. "
           "(b) 닫힌 면에서 <i>d</i><b>a</b> 는 항상 바깥쪽이다. 열린 면에서는 테두리를 도는 방향(주황)으로 오른손 "
           "네 손가락을 감았을 때 엄지가 가리키는 쪽이 <i>d</i><b>a</b> 다. (c) 미소 부피 <i>dτ</i> 는 방향이 없는 "
           "스칼라다.")
    FIGS["orient"] = f.render(cap)


# ---------------------------------------------------------------- 그림 10: Green 정리의 증명
def fig_green():
    f = Fig("green", 700, 300)
    # (a) y 방향으로 단순한 영역
    pn = Panel(5, 10, 255, 280, xmin=-0.35, xmax=3.3, ymin=-0.6, ymax=3.4)
    a, b = 0.45, 2.85
    g1 = lambda x: 0.75 + 0.22 * math.sin(1.7 * x)
    g2 = lambda x: 2.3 + 0.3 * math.cos(1.4 * x) + 0.12 * x
    bot = samp(lambda x: (x, g1(x)), a, b, 60)
    topc = samp(lambda x: (x, g2(x)), b, a, 60)
    line(f, pn, bot + topc, BLUE, width=0, fill=BLUE, fill_op=0.10, close=True)
    x0, w = 1.55, 0.14
    area(f, pn, [(x0, g1(x0)), (x0 + w, g1(x0 + w)), (x0 + w, g2(x0 + w)), (x0, g2(x0))], ORANGE, op=0.35)
    line(f, pn, [(-0.2, 0), (3.2, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    for xx, nm in ((a, "a"), (b, "b")):
        line(f, pn, [(xx, 0), (xx, g1(xx))], INK, width=1.0, dash="3 3", opacity=0.5)
        lab(f, pn, xx, -0.32, [(nm, "i")], size=13)
    lab(f, pn, 3.2, -0.32, [("x", "i")], size=13, anchor="end", opacity=0.7)
    for pts in (bot, topc):
        line(f, pn, pts, BLUE, width=2.0)
    left = [(a, g2(a)), (a, g1(a))]
    right = [(b, g1(b)), (b, g2(b))]
    line(f, pn, left, BLUE, width=2.0)
    line(f, pn, right, BLUE, width=2.0)
    head(f, pn, bot, 22, BLUE, width=2.0)
    head(f, pn, topc, 40, BLUE, width=2.0)
    mid = lambda P, Q: ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    arr(f, pn, (b, g1(b) + 0.2), mid(*right), BLUE, width=2.0)
    arr(f, pn, (a, g2(a) - 0.2), mid(*left), BLUE, width=2.0)
    lab(f, pn, 2.3, g1(2.3) - 0.3, [("C", "i"), ("1", "_")], size=13, color=BLUE)
    lab(f, pn, b + 0.1, (g1(b) + g2(b)) / 2, [("C", "i"), ("2", "_")], size=13, color=BLUE, anchor="start")
    lab(f, pn, 0.9, g2(0.9) + 0.2, [("C", "i"), ("3", "_")], size=13, color=BLUE)
    lab(f, pn, a - 0.08, (g1(a) + g2(a)) / 2, [("C", "i"), ("4", "_")], size=13, color=BLUE, anchor="end")
    lab(f, pn, 2.5, g2(2.5) + 0.3, [("y", "i"), " = ", ("g", "i"), ("2", "_"), "(", ("x", "i"), ")"], size=12)
    lab(f, pn, 1.0, 0.25, [("y", "i"), " = ", ("g", "i"), ("1", "_"), "(", ("x", "i"), ")"], size=12)
    lab(f, pn, x0 + w / 2, g2(x0) + 0.22, [("x", "i"), " 고정"], size=11, color=ORANGE, weight="700")
    title(f, pn.sx(1.5), 22, "(a) y 방향으로 단순한 영역")
    # (b) 잘라서 붙이기
    pn = Panel(265, 10, 215, 280, xmin=-1.5, xmax=1.57, ymin=-2.0, ymax=2.0)

    def blob(t):
        R = 1.0 + 0.16 * math.cos(3 * t + 0.4) + 0.08 * math.sin(2 * t)
        return (1.15 * R * math.cos(t), 1.35 * R * math.sin(t) - 0.1)

    shp = samp(blob, 0, 2 * math.pi, 140)
    line(f, pn, shp, BLUE, width=2.0, fill=BLUE, fill_op=0.10, close=True)
    for i in (12, 47, 82, 117):
        head(f, pn, shp, i, BLUE, width=2.0)
    xs = [p for p in shp if abs(p[0] - 0.05) < 0.05]
    ytop = max(p[1] for p in xs)
    ybot = min(p[1] for p in xs)
    line(f, pn, [(0.05, ybot), (0.05, ytop)], INK, width=1.4, dash="5 4", opacity=0.7)
    arr(f, pn, (-0.1, -0.45), (-0.1, 0.45), ORANGE, width=2.2)
    arr(f, pn, (0.2, 0.45), (0.2, -0.45), ORANGE, width=2.2)
    lab(f, pn, -0.55, 0.0, "왼쪽 조각", size=11, opacity=0.8)
    lab(f, pn, 0.7, 0.0, "오른쪽 조각", size=11, opacity=0.8)
    lab(f, pn, 0.05, -1.82, "자른 선은 반대 방향으로 두 번 → 지워진다", size=11, color=ORANGE, weight="600")
    title(f, pn.sx(0), 22, "(b) 잘라서 붙이기")
    # (c) 접선과 바깥 법선
    pn = Panel(485, 10, 210, 280, xmin=-1.5, xmax=1.5, ymin=-2.0, ymax=2.0)
    C, R = (-1.6, -0.75), 1.95
    arcp = samp(lambda t: (C[0] + R * math.cos(t), C[1] + R * math.sin(t)), math.radians(-25), math.radians(85), 60)
    area(f, pn, arcp + [(-1.5, arcp[-1][1]), (-1.5, -1.6), (arcp[0][0], -1.6)], BLUE, op=0.10)
    line(f, pn, arcp, BLUE, width=2.0)
    head(f, pn, arcp, 52, BLUE, width=2.0)
    t0 = math.radians(30)
    Q = (C[0] + R * math.cos(t0), C[1] + R * math.sin(t0))
    tg, nv = (-math.sin(t0), math.cos(t0)), (math.cos(t0), math.sin(t0))
    arr(f, pn, Q, (Q[0] + 0.95 * tg[0], Q[1] + 0.95 * tg[1]), BLUE, width=2.4)
    arr(f, pn, Q, (Q[0] + 0.95 * nv[0], Q[1] + 0.95 * nv[1]), AQUA, width=2.4)
    rmark(f, pn, Q, tg, nv, 0.14)
    f.dot(pn, *Q, INK, r=3)
    lab(f, pn, Q[0] + 0.95 * tg[0] - 0.05, Q[1] + 0.95 * tg[1] + 0.15,
        [("d", "i"), ("l", "b"), " = (", ("dx", "i"), ", ", ("dy", "i"), ")"], size=12, color=BLUE)
    lab(f, pn, 0.85, 0.32, [("n̂", "b"), " ", ("dl", "i")], size=12, color=AQUA)
    lab(f, pn, 0.85, 0.07, ["= (", ("dy", "i"), ", −", ("dx", "i"), ")"], size=12, color=AQUA)
    lab(f, pn, -0.85, -0.9, [("D", "i")], size=15, color=BLUE)
    lab(f, pn, 0.05, -1.82, "영역은 늘 왼쪽, 바깥은 오른쪽", size=11, opacity=0.8)
    title(f, pn.sx(0), 22, "(c) 접선과 바깥 법선")
    cap = ("<b>그림 10</b> — (a) 아래 곡선과 위 곡선 사이의 영역. 테두리를 반시계로 돌면 <i>C</i><sub>1</sub> 은 "
           "오른쪽으로, <i>C</i><sub>3</sub> 은 왼쪽으로 지나가고, 세로변 <i>C</i><sub>2</sub>, <i>C</i><sub>4</sub> 에서는 "
           "<i>dx</i> = 0 이다. 칠한 띠는 <i>x</i> 를 고정하고 <i>y</i> 로 적분하는 한 줄이다. (b) 영역을 자르면 자른 선을 "
           "두 조각이 반대 방향으로 한 번씩 지나가 선적분이 지워진다. (c) 반시계로 돌 때 접선 <i>d</i><b>l</b> 을 시계 "
           "방향으로 90° 돌리면 바깥 법선이 된다.")
    FIGS["green"] = f.render(cap)


# ---------------------------------------------------------------- 그림 11: 발산 정리 — z 방향으로 단순한 부피
def fig_divthm():
    f = Fig("divthm", 700, 450)
    pn = Panel(20, 10, 660, 430, xmin=-2.75, xmax=3.85, ymin=-1.2, ymax=3.1)
    V = View(az=-30, el=22)
    ax, by = 1.6, 1.1
    f1 = lambda x, y: 0.85 + 0.12 * x + 0.10 * y + 0.06 * x * x
    f2 = lambda x, y: 2.05 + 0.2 * math.cos(1.1 * x) + 0.12 * y - 0.04 * x * x
    E = lambda t: (ax * math.cos(t), by * math.sin(t))
    ts = lambda t0, t1, n=80: [t0 + (t1 - t0) * k / n for k in range(n + 1)]
    tL = math.atan2(0.5 * by, 0.866 * ax)          # 화면에서 가장 오른쪽
    tR = tL + math.pi                               # 가장 왼쪽
    floor = lambda T_: [V((*E(t), 0.0)) for t in T_]
    bottom = lambda T_: [V((*E(t), f1(*E(t)))) for t in T_]
    top = lambda T_: [V((*E(t), f2(*E(t)))) for t in T_]
    front_T, back_T = ts(tR, tL + 2 * math.pi), ts(tL, tR)
    # 바닥의 그림자
    line(f, pn, floor(ts(0, 2 * math.pi, 120)), INK, width=1.0, opacity=0.45, fill=INK, fill_op=0.07,
         close=True, dash="4 3")
    # 그림자 위 작은 칸 dx dy
    x0, y0, d = -0.75, 0.15, 0.32
    sq = [(x0, y0), (x0 + d, y0), (x0 + d, y0 + d), (x0, y0 + d)]
    line(f, pn, [V((x, y, 0)) for x, y in sq], AQUA, width=1.2, fill=AQUA, fill_op=0.35, close=True)
    # 숨은 아랫면 테두리
    line(f, pn, bottom(back_T), INK, width=1.1, dash="4 3", opacity=0.45)
    # 아랫면 조각(숨음)과 아래로 향한 법선
    line(f, pn, [V((x, y, f1(x, y))) for x, y in sq], ORANGE, width=1.2, dash="3 2", fill=ORANGE, fill_op=0.25,
         close=True)
    # 그림자로 내리는 점선
    for x, y in sq:
        line(f, pn, [V((x, y, f2(x, y))), V((x, y, 0))], INK, width=0.9, dash="2 3", opacity=0.45)
    # 옆면(앞쪽)
    side = bottom(front_T) + top(front_T)[::-1]
    area(f, pn, side, INK, op=0.07)
    # 윗면
    line(f, pn, top(ts(0, 2 * math.pi, 120)), AQUA, width=1.8, fill=AQUA, fill_op=0.13, close=True)
    line(f, pn, bottom(front_T), INK, width=1.6, opacity=0.85)
    for t in (tL, tR):
        line(f, pn, [V((*E(t), f1(*E(t)))), V((*E(t), f2(*E(t))))], INK, width=1.6, opacity=0.85)
    # 윗면 조각과 법선
    xc, yc = x0 + d / 2, y0 + d / 2
    line(f, pn, [V((x, y, f2(x, y))) for x, y in sq], AQUA, width=1.4, fill=AQUA, fill_op=0.45, close=True)
    h = 1e-4
    nt = unit((-(f2(xc + h, yc) - f2(xc - h, yc)) / (2 * h), -(f2(xc, yc + h) - f2(xc, yc - h)) / (2 * h), 1.0))
    Pt = (xc, yc, f2(xc, yc))
    arr(f, pn, V(Pt), V(add(Pt, mul(0.75, nt))), AQUA, width=2.6)
    lab(f, pn, *add(V(add(Pt, mul(0.75, nt))), (0.08, 0.02)), [("d", "i"), ("a", "b"), " — 바깥 법선이 위로"],
        size=13, color=AQUA, anchor="start", weight="600")
    nb = unit(((f1(xc + h, yc) - f1(xc - h, yc)) / (2 * h), (f1(xc, yc + h) - f1(xc, yc - h)) / (2 * h), -1.0))
    Pb = (xc, yc, f1(xc, yc))
    arr(f, pn, V(Pb), V(add(Pb, mul(0.55, nb))), ORANGE, width=2.4)
    # 옆면 조각과 수평 법선
    t_s = math.radians(5)
    ex, ey = E(t_s)
    zs = (f1(ex, ey) + f2(ex, ey)) / 2
    tg = unit((-ax * math.sin(t_s), by * math.cos(t_s), 0))
    ns = unit((math.cos(t_s) / ax, math.sin(t_s) / by, 0))
    pts = [add((ex, ey, zs), mul(s1 * 0.16, tg), (0, 0, s2 * 0.16)) for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    line(f, pn, [V(p) for p in pts], INK, width=1.2, fill=INK, fill_op=0.25, close=True)
    arr(f, pn, V((ex, ey, zs)), V(add((ex, ey, zs), mul(0.65, ns))), INK, width=2.2)
    lab(f, pn, *add(V(add((ex, ey, zs), mul(0.65, ns))), (0.1, -0.05)), "옆면 — 법선이 수평",
        size=12.5, anchor="start", weight="600")
    # 이름표
    lab(f, pn, *add(V((*E(math.radians(40)), f2(*E(math.radians(40))))), (0.2, 0.18)),
        ["윗면 ", ("z", "i"), " = ", ("f", "i"), ("2", "_"), "(", ("x", "i"), ", ", ("y", "i"), ")"],
        size=13, anchor="start", color=AQUA, weight="600")
    lab(f, pn, *add(V((*E(math.radians(195)), f1(*E(math.radians(195))))), (-0.12, -0.05)),
        ["아랫면 ", ("z", "i"), " = ", ("f", "i"), ("1", "_"), "(", ("x", "i"), ", ", ("y", "i"), ")"],
        size=13, anchor="end", color=ORANGE, weight="600")
    lab(f, pn, *add(V(add(Pb, mul(0.55, nb))), (-0.14, 0.1)), [("d", "i"), ("a", "b"), " — 아래로"],
        size=12.5, color=ORANGE, anchor="end", weight="600")
    lab(f, pn, *add(V((x0 + d, y0, 0)), (0.08, -0.12)), [("dx dy", "i")], size=12.5, color=AQUA, anchor="start",
        weight="600")
    lab(f, pn, *add(V(E(math.radians(250)) + (0,)), (-0.2, -0.25)), ["그림자 ", ("D", "i")], size=13, opacity=0.8,
        anchor="end")
    cap = ("<b>그림 11</b> — <i>z</i> 방향으로 단순한 부피. 윗면의 작은 조각과 아랫면의 작은 조각은 바닥에 같은 그림자 "
           "<i>dx dy</i> 를 드리운다. <i>d</i><b>a</b> 의 <i>z</i> 성분은 그 그림자의 넓이이므로 윗면에서는 "
           "+<i>dx dy</i>, 아랫면에서는 바깥 법선이 아래를 향해 −<i>dx dy</i> 다. 옆면은 법선이 수평이라 <i>z</i> 성분이 0 이다.")
    FIGS["divthm"] = f.render(cap)


# ---------------------------------------------------------------- 그림 12: Stokes 정리 — 매개변수화
def fig_stokes():
    f = Fig("stokes", 700, 330)
    pn = Panel(10, 10, 250, 300, xmin=-0.4, xmax=2.9, ymin=-0.5, ymax=3.46)
    line(f, pn, [(0, 0), (2.8, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    line(f, pn, [(0, 0), (0, 3.3)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pn, 2.8, -0.3, [("u", "i")], size=13, anchor="end")
    lab(f, pn, -0.15, 3.2, [("v", "i")], size=13, anchor="end")
    U0, V0 = 1.4, 1.5

    def Dpt(t):
        R = 1.0 + 0.08 * math.cos(3 * t)
        return (U0 + 0.95 * R * math.cos(t), V0 + 1.05 * R * math.sin(t))

    bd = samp(Dpt, 0, 2 * math.pi, 120)
    line(f, pn, bd, BLUE, width=2.0, fill=BLUE, fill_op=0.10, close=True)
    for i in (20, 60, 100):
        head(f, pn, bd, i, BLUE, width=2.0)
    u0, v0, du = 1.25, 1.25, 0.38
    line(f, pn, [(u0, v0), (u0 + du, v0), (u0 + du, v0 + du), (u0, v0 + du)], INK, width=1.0, fill=INK, fill_op=0.18,
         close=True)
    line(f, pn, [(u0, v0), (u0 + du, v0)], BLUE, width=2.6)
    line(f, pn, [(u0, v0), (u0, v0 + du)], ORANGE, width=2.6)
    lab(f, pn, u0 + du / 2, v0 - 0.25, [("du", "i")], size=13, color=BLUE)
    lab(f, pn, u0 - 0.08, v0 + du / 2, [("dv", "i")], size=13, color=ORANGE, anchor="end", dy=4)
    lab(f, pn, 2.25, 2.65, [("D", "i")], size=16, color=BLUE)
    title(f, pn.sx(1.3), 24, "uv 평면")
    arrow(f, "M268,165 L326,165", INK, width=1.8)
    T(f, 297, 155, rich([("r", "b"), "(", ("u", "i"), ", ", ("v", "i"), ")"], 13), size=13)
    # 오른쪽 — 휘어진 곡면
    V = View(az=-30, el=28)
    pn2 = Panel(330, 10, 360, 300, xmin=-2.3, xmax=2.5, ymin=-1.4, ymax=2.6)

    def S(u, v):
        X, Y = 1.5 * (u - U0), 1.35 * (v - V0)
        return (X, Y, 0.95 - 0.12 * X * X - 0.16 * Y * Y + 0.08 * X)
    bd3 = [V(S(*p)) for p in bd]
    line(f, pn2, bd3, "none", width=0, fill=ORANGE, fill_op=0.12, close=True)
    clip_begin(f, pn2, bd3)
    for k in range(13):
        uu = 0.3 + 2.2 * k / 12
        line(f, pn2, [V(S(uu, 0.2 + 2.6 * j / 40)) for j in range(41)], INK, width=0.8, opacity=0.25)
        vv = 0.2 + 2.6 * k / 12
        line(f, pn2, [V(S(0.3 + 2.2 * j / 40, vv)) for j in range(41)], INK, width=0.8, opacity=0.25)
    f.end_clip()
    line(f, pn2, bd3, BLUE, width=2.0)
    for i in (20, 60, 100):
        head(f, pn2, bd3, i, BLUE, width=2.0)
    h = 1e-4
    P0 = S(u0, v0)
    ru = mul(1 / (2 * h), sub3(S(u0 + h, v0), S(u0 - h, v0)))
    rv = mul(1 / (2 * h), sub3(S(u0, v0 + h), S(u0, v0 - h)))
    k = 0.5
    A_, B_ = mul(k, ru), mul(k, rv)
    line(f, pn2, [V(P0), V(add(P0, A_)), V(add(P0, A_, B_)), V(add(P0, B_))], INK, width=1.0, fill=INK, fill_op=0.2,
         close=True)
    nrm = mul(0.95, unit(cross(ru, rv)))
    arr(f, pn2, V(P0), V(add(P0, nrm)), AQUA, width=2.6)
    arr(f, pn2, V(P0), V(add(P0, A_)), BLUE, width=2.6)
    arr(f, pn2, V(P0), V(add(P0, B_)), ORANGE, width=2.6)
    lab(f, pn2, *add(V(add(P0, A_)), (0.06, -0.2)), [("r", "b"), ("u", "i_"), " ", ("du", "i")], size=13, color=BLUE,
        anchor="start")
    lab(f, pn2, *add(V(add(P0, B_)), (-0.02, 0.12)), [("r", "b"), ("v", "i_"), " ", ("dv", "i")], size=13,
        color=ORANGE, anchor="end")
    lab(f, pn2, *add(V(add(P0, nrm)), (0.08, 0.05)), [("r", "b"), ("u", "i_"), " × ", ("r", "b"), ("v", "i_")],
        size=13, color=AQUA, anchor="start", weight="600")
    lab(f, pn2, *add(V(S(2.3, 2.6)), (0.1, 0.05)), [("S", "i")], size=16, color=ORANGE, anchor="start")
    lab(f, pn2, *add(bd3[95], (0.0, -0.22)), [("P", "i")], size=15, color=BLUE)
    title(f, pn2.sx(0.1), 24, "곡면 S")
    cap = ("<b>그림 12</b> — 왼쪽 <i>uv</i> 평면의 영역 <i>D</i> 가 <b>r</b>(<i>u</i>, <i>v</i>) 로 휘어진 곡면 "
           "<i>S</i> 가 되고, <i>D</i> 의 반시계 테두리는 <i>S</i> 의 테두리 <i>P</i> 가 된다. 작은 직사각형 "
           "<i>du dv</i> 는 곡면 위의 작은 평행사변형이 되는데, 두 변이 <b>r</b><sub><i>u</i></sub> <i>du</i> 와 "
           "<b>r</b><sub><i>v</i></sub> <i>dv</i> 이므로 넓이 벡터는 (<b>r</b><sub><i>u</i></sub> × "
           "<b>r</b><sub><i>v</i></sub>) <i>du dv</i> 다.")
    FIGS["stokes"] = f.render(cap)


# ---------------------------------------------------------------- 그림 13: 곡선좌표의 미소 상자와 고리
def fig_curvi():
    f = Fig("curvi", 700, 300)
    V = View(az=-28, el=20)

    def box3(pn, e1, e2, e3, edge_cols):
        P = lambda i, j, k: V(add(mul(i, e1), mul(j, e2), mul(k, e3)))
        area(f, pn, [P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)], INK, op=0.05)
        area(f, pn, [P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)], INK, op=0.07)
        area(f, pn, [P(1, 0, 0), P(1, 1, 0), P(1, 1, 1), P(1, 0, 1)], INK, op=0.10)
        for a_, b_ in [((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1))]:
            line(f, pn, [P(*a_), P(*b_)], INK, width=1.0, dash="3 3", opacity=0.45)
        for a_, b_ in [((1, 0, 0), (1, 1, 0)), ((1, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1)), ((0, 0, 1), (1, 0, 1)),
                       ((1, 0, 1), (1, 1, 1)), ((1, 1, 1), (0, 1, 1)), ((0, 1, 1), (0, 0, 1))]:
            line(f, pn, [P(*a_), P(*b_)], INK, width=1.1, opacity=0.6)
        for e, c in zip((e1, e2, e3), edge_cols):
            arr(f, pn, V((0, 0, 0)), V(e), c, width=2.6)
        return P

    # (a) 일반 좌표
    pn = Panel(5, 30, 230, 250, xmin=-1.15, xmax=2.35, ymin=-0.95, ymax=2.85)
    e1, e2, e3 = (1.1, 0.12, 0.08), (0.45, 1.05, 0.15), (0.32, 0.28, 1.05)
    for e, k, nm in ((e1, (0.0, 0.15, 0.25), "1"), (e2, (0.2, 0.0, 0.2), "2"), (e3, (0.25, -0.15, 0.0), "3")):
        cv = [V(add(mul(s, e), mul(s * s, k))) for s in [-0.5 + 2.25 * j / 40 for j in range(41)]]
        line(f, pn, cv, INK, width=1.0, opacity=0.45)
        lab(f, pn, *add(cv[-1], (0.0, 0.1)), [("u", "i"), (nm, "_"), " 선"], size=11, opacity=0.75)
    box3(pn, e1, e2, e3, (BLUE, ORANGE, AQUA))
    f.dot(pn, 0, 0, INK, r=3)
    title(f, pn.sx(0.6), 22, "(a) 일반 좌표 — 비스듬한 상자")
    T(f, pn.sx(0.6), 290, rich(["세 변 = (∂", ("r", "b"), "/∂", ("u", "i"), ("i", "i_"), ") ", ("du", "i"),
                                ("i", "i_")], 12), size=12, opacity=0.85)
    # (b) 직교 좌표 — 직육면체와 유량
    pn = Panel(240, 30, 230, 250, xmin=-1.15, xmax=2.35, ymin=-0.95, ymax=2.85)
    e1, e2, e3 = (1.25, 0, 0), (0, 1.15, 0), (0, 0, 1.05)
    P = box3(pn, e1, e2, e3, (BLUE, ORANGE, AQUA))
    area(f, pn, [P(1, 0, 0), P(1, 1, 0), P(1, 1, 1), P(1, 0, 1)], AQUA, op=0.25)
    area(f, pn, [P(0, 0, 0), P(0, 1, 0), P(0, 1, 1), P(0, 0, 1)], ORANGE, op=0.18)
    cyz = (0, 0.5 * 1.15, 0.5 * 1.05)
    arr(f, pn, V(add(cyz, (-0.75, 0, 0))), V(cyz), ORANGE, width=2.4)
    arr(f, pn, V(add(cyz, (1.25, 0, 0))), V(add(cyz, (2.0, 0, 0))), AQUA, width=2.4)
    lab(f, pn, *add(V(mul(0.5, e1)), (0.0, -0.24)), [("h", "i"), ("1", "_"), ("du", "i"), ("1", "_")], size=12,
        color=BLUE)
    lab(f, pn, *add(V(add(e1, mul(0.5, e2))), (0.1, -0.1)), [("h", "i"), ("2", "_"), ("du", "i"), ("2", "_")],
        size=12, color=ORANGE, anchor="start")
    lab(f, pn, *add(V(mul(0.3, e3)), (-0.08, 0)), [("h", "i"), ("3", "_"), ("du", "i"), ("3", "_")], size=12,
        color=AQUA, anchor="end")
    title(f, pn.sx(0.6), 22, "(b) 직교 좌표 — 직육면체")
    T(f, pn.sx(0.6), 290, "유량: 주황 면 → 초록 면", size=12, opacity=0.85)
    # (c) u1 = 일정한 면 위의 고리
    pn = Panel(475, 30, 220, 250, xmin=-0.75, xmax=2.55, ymin=-0.6, ymax=3.15)
    x0, y0, L = 0.15, 0.45, 1.65
    c = [(x0, y0), (x0 + L, y0), (x0 + L, y0 + L), (x0, y0 + L)]
    line(f, pn, c, BLUE, width=0, fill=BLUE, fill_op=0.08, close=True)
    for (p, q), nm, off in zip(((c[0], c[1]), (c[1], c[2]), (c[2], c[3]), (c[3], c[0])), "①②③④",
                               ((0, 0.2), (-0.22, 0), (0, -0.28), (0.22, 0))):
        line(f, pn, [p, q], BLUE, width=2.2)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        arr(f, pn, p, (m[0] + (q[0] - p[0]) * 0.06, m[1] + (q[1] - p[1]) * 0.06), BLUE, width=2.2)
        lab(f, pn, m[0] + off[0], m[1] + off[1], nm, size=14, color=BLUE, weight="700", dy=5)
    lab(f, pn, x0 + L / 2, y0 - 0.3, [("u", "i"), ("3", "_")], size=12, opacity=0.8)
    lab(f, pn, x0 + L / 2, y0 + L + 0.15, [("u", "i"), ("3", "_"), " + ", ("du", "i"), ("3", "_")], size=12,
        opacity=0.8)
    lab(f, pn, x0 - 0.08, y0 + L / 2, [("u", "i"), ("2", "_")], size=12, opacity=0.8, anchor="end", dy=4)
    lab(f, pn, x0 + L + 0.08, y0 + L / 2 + 0.25, [("u", "i"), ("2", "_"), " +"], size=12, opacity=0.8, anchor="start")
    lab(f, pn, x0 + L + 0.08, y0 + L / 2 - 0.05, [("du", "i"), ("2", "_")], size=12, opacity=0.8, anchor="start")
    cx, cy = pn.p(x0 + L / 2, y0 + L / 2)
    f.raw('<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="%s" stroke-width="1.5"/>'
          '<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (cx, cy, BLUE, cx, cy, BLUE))
    T(f, cx, cy + 22, rich([("û", "b"), ("1", "_")], 13), size=13, color=BLUE)
    arr(f, pn, (-0.55, -0.4), (0.1, -0.4), ORANGE, width=1.8)
    arr(f, pn, (-0.55, -0.4), (-0.55, 0.25), AQUA, width=1.8)
    lab(f, pn, 0.15, -0.47, [("û", "b"), ("2", "_")], size=12, color=ORANGE, anchor="start")
    lab(f, pn, -0.55, 0.35, [("û", "b"), ("3", "_")], size=12, color=AQUA)
    title(f, pn.sx(0.9), 22, "(c) u₁ = 일정한 면의 고리")
    T(f, pn.sx(0.9), 290, rich([("û", "b"), ("1", "_"), " 은 지면에서 나오는 방향"], 12), size=12, opacity=0.85)
    cap = ("<b>그림 13</b> — (a) 일반 좌표에서는 좌표선 세 개가 비스듬히 만나고, 미소 부피는 세 벡터 "
           "(∂<b>r</b>/∂<i>u<sub>i</sub></i>) <i>du<sub>i</sub></i> 가 만드는 평행육면체다. (b) 직교 좌표에서는 상자가 "
           "직육면체가 되고 세 변이 <i>h<sub>i</sub> du<sub>i</sub></i> 다. <i>u</i><sub>1</sub> 면(주황)으로 들어오고 "
           "<i>u</i><sub>1</sub> + <i>du</i><sub>1</sub> 면(초록)으로 나가는 유량의 차이가 발산의 한 항이 된다. (c) "
           "<i>u</i><sub>1</sub> 이 일정한 면 위의 작은 고리. ① → ② → ③ → ④ 로 돌면 오른손 규칙으로 법선이 "
           "<b>û</b><sub>1</sub> 이다.")
    FIGS["curvi"] = f.render(cap)


# ---------------------------------------------------------------- 그림 14: 구면좌표와 원통좌표
def fig_sphcyl():
    f = Fig("sphcyl", 700, 360)

    def axes3(pn, V, L=(1.7, 1.7, 2.0)):
        for e, nm in (((L[0], 0, 0), "x"), ((0, L[1], 0), "y"), ((0, 0, L[2]), "z")):
            arr(f, pn, V((0, 0, 0)), V(e), INK, width=1.2, opacity=0.55)
            lab(f, pn, *add(V(e), (0.06, 0.06)), [(nm, "i")], size=13, opacity=0.75, anchor="start")

    def elbox(pn, V, P, es, cols, names):
        Q = lambda i, j, k: V(add(P, mul(i, es[0]), mul(j, es[1]), mul(k, es[2])))
        area(f, pn, [Q(0, 0, 0), Q(1, 0, 0), Q(1, 1, 0), Q(0, 1, 0)], INK, op=0.10)
        area(f, pn, [Q(0, 0, 0), Q(1, 0, 0), Q(1, 0, 1), Q(0, 0, 1)], INK, op=0.10)
        area(f, pn, [Q(0, 0, 0), Q(0, 1, 0), Q(0, 1, 1), Q(0, 0, 1)], INK, op=0.10)
        for a_, b_ in [((1, 0, 0), (1, 1, 0)), ((1, 0, 0), (1, 0, 1)), ((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)),
                       ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 1, 1)), ((1, 1, 0), (1, 1, 1)), ((1, 0, 1), (1, 1, 1)),
                       ((0, 1, 1), (1, 1, 1))]:
            line(f, pn, [Q(*a_), Q(*b_)], INK, width=0.9, opacity=0.45)
        for i, (c, nm) in enumerate(zip(cols, names)):
            idx = [0, 0, 0]
            idx[i] = 1
            line(f, pn, [Q(0, 0, 0), Q(*idx)], c, width=3.2)

    # 왼쪽 — 구면좌표
    V = View(az=-35, el=18)
    pn = Panel(10, 10, 340, 340, xmin=-1.55, xmax=2.45, ymin=-1.25, ymax=2.75)
    axes3(pn, V)
    r, th, ph = 1.55, math.radians(52), math.radians(38)
    sp = lambda r_, t_, p_: (r_ * math.sin(t_) * math.cos(p_), r_ * math.sin(t_) * math.sin(p_), r_ * math.cos(t_))
    P = sp(r, th, ph)
    Pxy = (P[0], P[1], 0)
    zc = (0, 0, P[2])
    lat = [V((r * math.sin(th) * math.cos(t), r * math.sin(th) * math.sin(t), P[2])) for t in
           [2 * math.pi * k / 90 for k in range(91)]]
    line(f, pn, lat, INK, width=1.0, dash="4 3", opacity=0.5)
    line(f, pn, [V(zc), V(P)], INK, width=1.0, dash="4 3", opacity=0.7)
    lab(f, pn, *add(V(mul(0.5, add(zc, P))), (0.0, 0.1)), [("r", "i"), " sin ", ("θ", "i")], size=12, opacity=0.9)
    line(f, pn, [V(P), V(Pxy)], INK, width=1.0, dash="3 3", opacity=0.5)
    line(f, pn, [V((0, 0, 0)), V(Pxy)], INK, width=1.0, dash="3 3", opacity=0.5)
    line(f, pn, [V((0, 0, 0)), V(P)], INK, width=1.8)
    lab(f, pn, *add(V(mul(0.6, P)), (-0.06, 0.08)), [("r", "i")], size=14, anchor="end")
    tha = [V(sp(0.5, t, ph)) for t in [th * k / 30 for k in range(31)]]
    line(f, pn, tha, INK, width=1.2)
    lab(f, pn, *add(V(sp(0.72, th * 0.35, ph)), (0.03, 0.0)), [("θ", "i")], size=13, anchor="start")
    pha = [V((0.55 * math.cos(p_), 0.55 * math.sin(p_), 0)) for p_ in [ph * k / 30 for k in range(31)]]
    line(f, pn, pha, INK, width=1.2)
    lab(f, pn, *add(V((0.75 * math.cos(ph / 2), 0.75 * math.sin(ph / 2), 0)), (0.02, -0.1)), [("φ", "i")], size=13)
    rh = unit(P)
    thh = (math.cos(th) * math.cos(ph), math.cos(th) * math.sin(ph), -math.sin(th))
    phh = (-math.sin(ph), math.cos(ph), 0)
    elbox(pn, V, P, (mul(0.26, rh), mul(0.24, thh), mul(0.24, phh)), (BLUE, ORANGE, AQUA), ())
    for e, c, nm in ((rh, BLUE, [("r̂", "b")]), (thh, ORANGE, [("θ", "b"), ("ˆ", "h")]),
                     (phh, AQUA, [("φ", "b"), ("ˆ", "h")])):
        arr(f, pn, V(P), V(add(P, mul(0.85, e))), c, width=1.6)
        lab(f, pn, *add(V(add(P, mul(0.85, e))), (0.07, 0.04)), nm, size=15, color=c, anchor="start")
    f.dot(pn, *V(P), INK, r=3)
    lab(f, pn, -1.5, -0.75, "미소 부피의 세 변", size=12, anchor="start", weight="600", opacity=0.85)
    lab(f, pn, -1.5, -0.95, [("dr", "i")], size=12, color=BLUE, anchor="start", weight="600")
    lab(f, pn, -1.05, -0.95, [("r dθ", "i")], size=12, color=ORANGE, anchor="start", weight="600")
    lab(f, pn, -0.42, -0.95, [("r", "i"), " sin ", ("θ dφ", "i")], size=12, color=AQUA, anchor="start", weight="600")
    title(f, pn.sx(0.45), 22, "구면좌표 (r, θ, φ)")
    # 오른쪽 — 원통좌표
    V = View(az=-35, el=18)
    pn = Panel(360, 10, 330, 340, xmin=-1.5, xmax=2.38, ymin=-1.25, ymax=2.75)
    axes3(pn, V)
    s, ph, z = 1.3, math.radians(38), 1.25
    P = (s * math.cos(ph), s * math.sin(ph), z)
    Pxy = (P[0], P[1], 0)
    ring = [V((s * math.cos(t), s * math.sin(t), z)) for t in [2 * math.pi * k / 90 for k in range(91)]]
    line(f, pn, ring, INK, width=1.0, dash="4 3", opacity=0.5)
    line(f, pn, [V((0, 0, z)), V(P)], INK, width=1.6)
    lab(f, pn, *add(V(mul(0.5, add((0, 0, z), P))), (0.0, 0.1)), [("s", "i")], size=14)
    line(f, pn, [V(P), V(Pxy)], INK, width=1.0, dash="3 3", opacity=0.6)
    lab(f, pn, *add(V(mul(0.5, add(P, Pxy))), (0.07, 0)), [("z", "i")], size=13, anchor="start")
    line(f, pn, [V((0, 0, 0)), V(Pxy)], INK, width=1.0, dash="3 3", opacity=0.6)
    pha = [V((0.55 * math.cos(p_), 0.55 * math.sin(p_), 0)) for p_ in [ph * k / 30 for k in range(31)]]
    line(f, pn, pha, INK, width=1.2)
    lab(f, pn, *add(V((0.75 * math.cos(ph / 2), 0.75 * math.sin(ph / 2), 0)), (0.02, -0.1)), [("φ", "i")], size=13)
    sh = (math.cos(ph), math.sin(ph), 0)
    phh = (-math.sin(ph), math.cos(ph), 0)
    zh = (0, 0, 1)
    elbox(pn, V, P, (mul(0.26, sh), mul(0.24, phh), mul(0.24, zh)), (BLUE, AQUA, ORANGE), ())
    for e, c, nm in ((sh, BLUE, [("ŝ", "b")]), (phh, AQUA, [("φ", "b"), ("ˆ", "h")]), (zh, ORANGE, [("ẑ", "b")])):
        arr(f, pn, V(P), V(add(P, mul(0.85, e))), c, width=1.6)
        lab(f, pn, *add(V(add(P, mul(0.85, e))), (0.07, 0.04)), nm, size=15, color=c, anchor="start")
    f.dot(pn, *V(P), INK, r=3)
    lab(f, pn, -1.45, -0.75, "미소 부피의 세 변", size=12, anchor="start", weight="600", opacity=0.85)
    lab(f, pn, -1.45, -0.95, [("ds", "i")], size=12, color=BLUE, anchor="start", weight="600")
    lab(f, pn, -1.0, -0.95, [("s dφ", "i")], size=12, color=AQUA, anchor="start", weight="600")
    lab(f, pn, -0.42, -0.95, [("dz", "i")], size=12, color=ORANGE, anchor="start", weight="600")
    title(f, pn.sx(0.45), 22, "원통좌표 (s, φ, z)")
    cap = ("<b>그림 14</b> — 왼쪽: 구면좌표. 점 P 에서의 세 단위벡터 " r"\(\hat{r}\), \(\hat{\theta}\), \(\hat{\phi}\)" " 와 미소 부피(굵은 세 변). "
           "<i>θ</i> 가 <i>dθ</i> 변하면 반지름 <i>r</i> 인 원을 따라 <i>r dθ</i> 를 가고, <i>φ</i> 가 <i>dφ</i> 변하면 "
           "반지름 <i>r</i> sin <i>θ</i> 인 위도선(점선 원)을 따라 <i>r</i> sin <i>θ dφ</i> 를 간다. 오른쪽: 원통좌표. "
           "<i>φ</i> 방향 변은 반지름 <i>s</i> 인 원 위에 있어 <i>s dφ</i> 다.")
    FIGS["sphcyl"] = f.render(cap)


# ---------------------------------------------------------------- 그림 15: 델타 함수로 가는 수열
def fig_delta():
    f = Fig("delta", 700, 280)
    pn = Panel(10, 20, 440, 240, xmin=-3.0, xmax=3.0, ymin=-0.28, ymax=1.85)
    line(f, pn, [(-2.95, 0), (2.95, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    lab(f, pn, 2.9, -0.2, [("x", "i")], size=13, anchor="end", opacity=0.7)
    for sg, col, nm in ((1.0, BLUE, "1"), (0.5, ORANGE, "1/2"), (0.25, AQUA, "1/4")):
        g = lambda x: math.exp(-x * x / (2 * sg * sg)) / (sg * math.sqrt(2 * math.pi))
        cv = samp(lambda x: (x, g(x)), -2.9, 2.9, 240)
        area(f, pn, cv + [(2.9, 0), (-2.9, 0)], col, op=0.10)
        line(f, pn, cv, col, width=2.0)
        pk = g(0)
        lab(f, pn, 0.12 + sg * 0.55, pk * 0.92, [("σ", "i"), " = " + nm], size=12.5, color=col, anchor="start",
            weight="600")
    lab(f, pn, -2.9, 1.6, "넓이는 모두 1", size=13, anchor="start", weight="600")
    arrow(f, "M462,140 L522,140", INK, width=1.8)
    T(f, 492, 128, rich([("σ", "i"), " → 0"], 13), size=13)
    pn = Panel(530, 20, 160, 240, xmin=-1.2, xmax=1.2, ymin=-0.28, ymax=1.85)
    line(f, pn, [(-1.15, 0), (1.15, 0)], INK, width=1.1, opacity=0.6, arrow=True)
    arr(f, pn, (0, 0), (0, 1.65), INK, width=2.6)
    lab(f, pn, 0.1, 1.55, [("δ", "i"), "(", ("x", "i"), ")"], size=15, anchor="start", weight="600")
    lab(f, pn, 0.1, 1.3, "넓이 1", size=12, anchor="start", opacity=0.8)
    lab(f, pn, 0, -0.2, "0", size=12, opacity=0.7)
    cap = ("<b>그림 15</b> — 폭 <i>σ</i> 를 줄일수록 높이 1/(<i>σ</i>√2π) 가 커지는 가우시안. 넓이는 모두 1 로 같다. "
           "<i>σ</i> → 0 의 극한이 <i>δ</i>(<i>x</i>) 다 — 한 점에만 몰려 있고 넓이가 1 이다.")
    FIGS["delta"] = f.render(cap)


# ---------------------------------------------------------------- 그림 16: r̂/r² 과 두 구면
def fig_radial():
    f = Fig("radial", 700, 300)
    pn = Panel(10, 10, 300, 280, xmin=-2.45, xmax=2.45, ymin=-2.28, ymax=2.28)
    R1, R2 = 0.95, 1.76
    for R, col in ((R1, BLUE), (R2, ORANGE)):
        circ = samp(lambda t: (R * math.cos(t), R * math.sin(t)), 0, 2 * math.pi, 120)
        line(f, pn, circ, col, width=1.8, dash="5 4", fill=col, fill_op=0.05, close=True)
    # 화살표 길이 ∝ 1/r² (가까운 곳은 잘라서 그린다)
    for r0, n, off in ((0.5, 8, 0.0), (1.3, 12, 15.0), (2.05, 16, 0.0)):
        L = min(0.4, 0.6 / (r0 * r0))
        for k in range(n):
            t = math.radians(off + 360.0 * k / n)
            c, s = math.cos(t), math.sin(t)
            arr(f, pn, (r0 * c, r0 * s), ((r0 + L) * c, (r0 + L) * s), INK, width=1.5, opacity=0.65)
    f.dot(pn, 0, 0, INK, r=4)
    t1, t2 = math.radians(30), math.radians(-34)      # 화살표 사이 빈 각도
    lab(f, pn, 1.03 * math.cos(t1), 1.03 * math.sin(t1), [("R", "i"), ("1", "_")], size=13, color=BLUE,
        anchor="start", weight="600", dy=4)
    lab(f, pn, 1.84 * math.cos(t2), 1.84 * math.sin(t2), [("R", "i"), ("2", "_")], size=13, color=ORANGE,
        anchor="start", weight="600", dy=4)
    # 오른쪽: 유량 장부
    x0 = 345
    T(f, x0, 52, "구면을 뚫고 나가는 유량", size=13, anchor="start", weight="700", opacity=0.85)
    T(f, x0, 92, rich(["반지름 ", ("R", "i"), ("1", "_"), " :  4π", ("R", "i"), ("1", "_"), ("2", "^"),
                       " × 1/", ("R", "i"), ("1", "_"), ("2", "^"), " = 4π"], 14), size=14, anchor="start",
      color=BLUE, weight="600")
    T(f, x0, 124, rich(["반지름 ", ("R", "i"), ("2", "_"), " :  4π", ("R", "i"), ("2", "_"), ("2", "^"),
                        " × 1/", ("R", "i"), ("2", "_"), ("2", "^"), " = 4π"], 14), size=14, anchor="start",
      color=ORANGE, weight="600")
    T(f, x0, 150, "(넓이)  ×  (장의 세기)", size=11.5, anchor="start", opacity=0.7)
    T(f, x0, 192, rich(["두 구면 사이에서는 ∇·", ("v", "b"), " = 0"], 13), size=13, anchor="start")
    T(f, x0, 214, "— 들어온 만큼 나간다", size=12, anchor="start", opacity=0.75)
    T(f, x0, 252, "아무리 작은 구면이어도 4π", size=13, anchor="start", weight="600")
    T(f, x0, 274, "→ 4π 전부가 원점 한 점에서 나온다", size=13, anchor="start", weight="600")
    cap = ("<b>그림 16</b> — <b>v</b> = <i>r̂</i>/<i>r</i><sup>2</sup> 의 단면. 화살표 길이는 1/<i>r</i><sup>2</sup> 에 "
           "비례한다(원점 가까이는 잘라서 그렸다). 반지름이 다른 두 구면(점선)을 지나는 유량은 모두 4π 다. 넓이가 "
           "<i>R</i><sup>2</sup> 로 커지는 만큼 장이 1/<i>R</i><sup>2</sup> 로 약해지기 때문이다.")
    FIGS["radial"] = f.render(cap)


# ---------------------------------------------------------------- 그림 17: 경로에 무관, 면에 무관
def fig_indep():
    f = Fig("indep", 700, 285)
    # (a) 두 경로
    pn = Panel(10, 30, 330, 210, xmin=-1.75, xmax=1.75, ymin=-1.15, ymax=1.15)
    A, B = (-1.3, -0.55), (1.3, 0.55)

    def bez(p0, p1, p2, t):
        return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])

    c1 = samp(lambda t: bez(A, (-0.6, 1.35), B, t), 0, 1, 60)
    c2 = samp(lambda t: bez(A, (0.6, -1.35), B, t), 0, 1, 60)
    area(f, pn, c1 + c2[::-1], INK, op=0.05)
    line(f, pn, c1, BLUE, width=2.2)
    line(f, pn, c2, ORANGE, width=2.2)
    head(f, pn, c1, 33, BLUE, width=2.2)
    head(f, pn, c2, 33, ORANGE, width=2.2)
    f.dot(pn, *A, INK, r=4)
    f.dot(pn, *B, INK, r=4)
    lab(f, pn, A[0] - 0.1, A[1] - 0.05, [("a", "i")], size=14, anchor="end")
    lab(f, pn, B[0] + 0.1, B[1] - 0.05, [("b", "i")], size=14, anchor="start")
    lab(f, pn, -0.35, 0.82, "경로 1", size=12.5, color=BLUE, weight="600")
    lab(f, pn, 0.35, -0.98, "경로 2", size=12.5, color=ORANGE, weight="600")
    title(f, pn.sx(0), 22, "(a) 끝점이 같은 두 경로")
    T(f, pn.sx(0), 262, rich(["∫", ("경로 1", "_"), " − ∫", ("경로 2", "_"), " = ∮", ("닫힌 경로", "_")], 14),
      size=14, weight="600")
    # (b) 테두리가 같은 두 면
    V = View(az=-25, el=22)
    pn = Panel(360, 30, 330, 215, xmin=-1.75, xmax=1.75, ymin=-1.17, ymax=1.12)
    a_ = 1.05
    hd, hb = 0.58, 0.82      # 돔 높이, 그릇 깊이
    w3 = (math.cos(math.radians(-25)), -math.sin(math.radians(-25)), 0)   # 화면 가로 방향
    dome = [V(add(mul(a_ * math.cos(t), w3), (0, 0, hd * math.sin(t)))) for t in
            [math.pi * k / 40 for k in range(41)]]
    bowl = [V(add(mul(a_ * math.cos(t), w3), (0, 0, -hb * math.sin(t)))) for t in
            [math.pi * k / 40 for k in range(41)]]
    front = [V((a_ * math.cos(t), a_ * math.sin(t), 0)) for t in [math.radians(205 + 180 * k / 60) for k in range(61)]]
    back = [V((a_ * math.cos(t), a_ * math.sin(t), 0)) for t in [math.radians(25 + 180 * k / 60) for k in range(61)]]
    area(f, pn, bowl + front, ORANGE, op=0.14)
    area(f, pn, dome + front, BLUE, op=0.14)
    line(f, pn, bowl, ORANGE, width=1.5)
    line(f, pn, dome, BLUE, width=1.5)
    line(f, pn, back, INK, width=1.3, opacity=0.45, dash="3 3")
    line(f, pn, front, INK, width=2.2)
    head(f, pn, front, 36, INK, width=2.2)
    arr(f, pn, V((0, 0, hd)), V((0, 0, hd + 0.38)), BLUE, width=2.2)
    arr(f, pn, V((0, 0, -hb)), V((0, 0, -hb + 0.34)), ORANGE, width=2.2)
    arr(f, pn, V((0, 0, -hb - 0.03)), V((0, 0, -hb - 0.36)), ORANGE, width=1.6, dash="4 3")
    lab(f, pn, *add(V((0, 0, hd + 0.38)), (0.1, -0.05)), [("d", "i"), ("a", "b")], size=13, color=BLUE, anchor="start")
    lab(f, pn, -1.13, 0.42, "면 1", size=12.5, color=BLUE, weight="600", anchor="end")
    lab(f, pn, -1.13, -0.62, "면 2", size=12.5, color=ORANGE, weight="600", anchor="end")
    lab(f, pn, *add(V((0, 0, -hb - 0.33)), (0.12, 0.0)), "뒤집으면 바깥쪽", size=11, color=ORANGE, anchor="start")
    lab(f, pn, *add(V((a_, 0, 0)), (0.06, -0.06)), "공통 테두리", size=11, anchor="start", opacity=0.85)
    title(f, pn.sx(0), 22, "(b) 테두리가 같은 두 면")
    T(f, pn.sx(0), 262, rich(["∫", ("면 1", "_"), " − ∫", ("면 2", "_"), " = ∮", ("닫힌 면", "_")], 14),
      size=14, weight="600")
    cap = ("<b>그림 17</b> — (a) <i>a</i> 에서 <i>b</i> 로 가는 두 경로 중 하나를 거꾸로 이으면 닫힌 경로가 된다. "
           "(b) 테두리를 공유하는 두 면은 테두리 방향(검정)이 같으면 <i>d</i><b>a</b> 도 같은 쪽(위)을 향한다. 면 2 를 "
           "뒤집어 붙이면 바깥쪽을 향하는 닫힌 면이 된다. 그래서 ‘닫힌 것에 대한 적분이 0’ 과 ‘경로·면에 무관’ 이 "
           "같은 말이다.")
    FIGS["indep"] = f.render(cap)


# ---------------------------------------------------------------- 원고에 끼워 넣기
def embed(md_path):
    s = io.open(md_path, encoding="utf-8").read()
    n = 0
    for fid, svg in FIGS.items():
        # 표식 사이를 통째로 바꾼다. 앞뒤 빈 줄은 kramdown 이 SVG 를 HTML 블록으로 읽게 하려는 것.
        pat = re.compile(r"(<!-- fig:%s -->\n).*?(<!-- /fig:%s -->)" % (fid, fid), re.S)
        s, k = pat.subn(lambda m: m.group(1) + "\n" + svg.strip() + "\n\n" + m.group(2), s)
        n += k
    io.open(md_path, "w", encoding="utf-8", newline="\n").write(s)
    print("embedded %d figure(s) into %s" % (n, md_path))


fig_dotcross()
fig_triple()
fig_sep()
fig_grad()
fig_div()
fig_curl()
fig_second()
fig_orient()
fig_flow()
fig_green()
fig_divthm()
fig_stokes()
fig_curvi()
fig_sphcyl()
fig_delta()
fig_radial()
fig_indep()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        embed(sys.argv[1])
    else:
        out = os.path.join(HERE, "figs-preview.html")
        css = io.open(os.path.join(HERE, "griffiths-r.css"), encoding="utf-8").read()
        io.open(out, "w", encoding="utf-8").write(
            '<html><head><meta charset="utf-8"><style>' + css + "</style></head>"
            '<body style="background:#252a34;color:#eaeaea;font-family:\'Segoe UI\',\'Malgun Gothic\',sans-serif;'
            'max-width:700px;margin:0 auto;font-size:15px">'
            + "".join('<div id="f-%s">%s</div>' % (k, v) for k, v in FIGS.items()) + "</body></html>")
        print("wrote", out)
