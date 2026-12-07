# -*- coding: utf-8 -*-
"""Griffiths 전자기학의 분리 벡터 기호(script r)를 본뜬 웹폰트 생성기.

MathJax 3(CHTML)는 수식 안의 𝓇(U+1D4C7)·𝓻(U+1D4FB)를 자기 글꼴에 없는 글자로 보고
<mjx-utext> 안에 원래 문자 그대로 출력한다. 그런데 브라우저 기본 글꼴이 그리는 𝓇 은
보통 이탤릭 r 과 거의 같아서 구분이 안 된다.

그래서 이 두 글자만 들어 있는 작은 글꼴 'GriffithsR' 을 만들어, CSS 에서
unicode-range 로 이 두 코드포인트에만 적용한다. 원고(md)에는 𝓇·𝓻 문자를 그대로 쓴다.

    python scriptr_font.py      →  griffiths-r.woff, griffiths-r.css (data URI 포함)

획은 붓글씨처럼 중심선(3차 Bézier) + 굵기로 정의하고, 원·사각형 조각의 합집합으로
윤곽을 만든다 (TrueType 의 nonzero 채움 규칙이 겹친 부분을 하나로 칠한다).
"""
import base64, math, os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

HERE = os.path.dirname(os.path.abspath(__file__))
UPM = 1000

# ---- 획 정의 (단위: 참고 그림의 px, x 오른쪽 / y 아래, 바닥선 y=64) ----
S = 11.5                 # px → font unit
X0, BASE = 12.0, 64.0
LSB = 34                 # 왼쪽 여백 (font unit)

def T(p):
    x, y = p
    return ((x - X0) * S + LSB, (BASE - y) * S)

# (Bézier 네 점, 시작 굵기, 끝 굵기)  굵기 단위 px
STROKES = [
    # 왼쪽 팔: 왼쪽 아래에서 꼭대기로 올라가는 획
    [((13.2, 49.2), (18.0, 44.0), (24.0, 37.0), (29.4, 28.2)), 2.9, 3.7],
    # 꼭대기 가로획
    [((30.6, 24.4), (35.0, 23.9), (40.0, 23.9), (42.6, 25.2)), 3.4, 3.7],
    # 오른쪽 모서리
    [((42.6, 25.2), (45.3, 26.6), (45.1, 29.6), (43.6, 32.8)), 3.7, 4.2],
    # 내려 긋는 주획
    [((43.6, 32.8), (40.0, 41.0), (33.0, 52.0), (29.6, 59.5)), 4.2, 4.6],
    # 바닥에서 도는 부분
    [((29.6, 59.5), (28.4, 62.3), (30.0, 63.8), (32.8, 62.9)), 4.6, 4.2],
    # 오른쪽 위로 빠지는 꼬리
    [((32.8, 62.9), (40.0, 60.5), (49.0, 52.0), (55.0, 46.8)), 4.0, 2.6],
]
TEARDROP = ((30.4, 20.6), 3.6)     # 꼭대기 물방울: 중심, 반지름(px)

def bez(P, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = P
    u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3,
            u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)

def circle(c, r, n=18):
    return [(c[0] + r*math.cos(2*math.pi*k/n), c[1] + r*math.sin(2*math.pi*k/n)) for k in range(n)]

def area(poly):
    return 0.5 * sum(poly[i][0]*poly[i-1][1] - poly[i-1][0]*poly[i][1] for i in range(len(poly)))

def cw(poly):
    # y 위쪽 좌표계에서 시계방향으로 맞춘다 (모든 조각을 같은 방향으로 → nonzero 합집합)
    return poly if area(poly) < 0 else poly[::-1]

def contours(scale):
    out = []
    for P, w0, w1 in STROKES:
        Q = [T(p) for p in P]
        n = 22
        pts = [bez(Q, k/n) for k in range(n + 1)]
        ws = [(w0 + (w1 - w0)*k/n) * S * scale / 2 for k in range(n + 1)]
        nrm = []
        for k in range(n + 1):
            a = pts[max(k-1, 0)]; b = pts[min(k+1, n)]
            dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1
            nrm.append((-dy/L, dx/L))
        for k in range(n + 1):
            out.append(cw(circle(pts[k], ws[k])))
        for k in range(n):
            (x0, y0), (x1, y1) = pts[k], pts[k+1]
            (nx0, ny0), (nx1, ny1) = nrm[k], nrm[k+1]
            q = [(x0+nx0*ws[k], y0+ny0*ws[k]), (x1+nx1*ws[k+1], y1+ny1*ws[k+1]),
                 (x1-nx1*ws[k+1], y1-ny1*ws[k+1]), (x0-nx0*ws[k], y0-ny0*ws[k])]
            out.append(cw(q))
    c, r = TEARDROP
    out.append(cw(circle(T(c), r * S * (0.85 + 0.15*scale), 28)))
    return out

def glyph(scale):
    pen = TTGlyphPen(None)
    for poly in contours(scale):
        pts = [(round(x), round(y)) for x, y in poly]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()

def build():
    names = [".notdef", "scriptr", "scriptr.bold"]
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap({0x1D4C7: "scriptr", 0x1D4FB: "scriptr.bold"})
    empty = TTGlyphPen(None).glyph()
    fb.setupGlyf({".notdef": empty, "scriptr": glyph(1.12), "scriptr.bold": glyph(1.8)})
    adv = round((56.5 - X0) * S + LSB + 40)
    fb.setupHorizontalMetrics({".notdef": (500, 0), "scriptr": (adv, LSB), "scriptr.bold": (adv + 25, LSB)})
    fb.setupHorizontalHeader(ascent=800, descent=-200)
    fb.setupNameTable({"familyName": "GriffithsR", "styleName": "Regular"})
    fb.setupOS2(sTypoAscender=800, sTypoDescender=-200, usWinAscent=800, usWinDescent=200,
                sxHeight=460, sCapHeight=680)
    fb.setupPost()
    fb.font.flavor = "woff"
    path = os.path.join(HERE, "griffiths-r.woff")
    fb.save(path)
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    css = CSS_TEMPLATE.replace("@@B64@@", b64)
    open(os.path.join(HERE, "griffiths-r.css"), "w", encoding="utf-8").write(css)
    print("wrote", path, os.path.getsize(path), "bytes")

CSS_TEMPLATE = """/* Griffiths 분리 벡터 기호 — scriptr_font.py 가 생성. 직접 고치지 말 것 */
@font-face {
  font-family: "GriffithsR";
  src: url(data:font/woff;base64,@@B64@@) format("woff");
  unicode-range: U+1D4C7, U+1D4FB;
  font-display: block;
}
/* MathJax 3 CHTML: 글꼴에 없는 문자는 <mjx-utext> 로 나온다.
   unicode-range 덕분에 𝓇·𝓻 두 글자만 이 글꼴을 쓰고 나머지는 원래대로 간다. */
mjx-container mjx-utext { font-family: "GriffithsR", serif; }
"""

if __name__ == "__main__":
    build()
