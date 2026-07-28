# -*- coding: utf-8 -*-
"""벡터공간 그림용 최소 SVG 라이브러리.

색은 dataviz 스킬의 dark 카테고리 팔레트 앞 3슬롯만 쓴다
(#3987e5 / #d95926 / #199e70 — dark surface #252a34 에서 all-pairs 검증 통과).
축·격자·글자는 currentColor 라서 스킨이 바뀌어도 따라온다.
"""

BLUE   = "#3987e5"   # 슬롯1 — 첫 번째 벡터 / e1 / 1열
ORANGE = "#d95926"   # 슬롯2 — 두 번째 벡터 / e2 / 2열
AQUA   = "#199e70"   # 슬롯3 — 결과(합·상·고유벡터)

INK  = "currentColor"


class Panel:
    """하나의 좌표평면. 화면 사각형 (x0,y0,w,h) 에 월드 창 (xmin,xmax,ymin,ymax) 를 대응."""

    def __init__(self, x0, y0, w, h, xmin=-3.4, xmax=3.4, ymin=-2.4, ymax=2.4):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax

    def sx(self, x):
        return self.x0 + (x - self.xmin) / (self.xmax - self.xmin) * self.w

    def sy(self, y):
        return self.y0 + (self.ymax - y) / (self.ymax - self.ymin) * self.h

    def p(self, x, y):
        return self.sx(x), self.sy(y)


class Fig:
    def __init__(self, fid, width, height):
        self.fid = fid
        self.width, self.height = width, height
        self.body = []
        self.markers = {}
        self.defs = []
        self._nclip = 0

    # ---------- 저수준 ----------
    def raw(self, s):
        self.body.append(s)
        return self

    def _marker(self, color):
        key = color.lstrip("#")
        mid = "ah-%s-%s" % (self.fid, key)
        if key not in self.markers:
            self.markers[key] = (
                '<marker id="%s" viewBox="0 0 10 10" refX="8.5" refY="5" '
                'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                '<path d="M0,0.6 L10,5 L0,9.4 z" fill="%s"/></marker>' % (mid, color)
            )
        return mid

    # ---------- 좌표계 ----------
    def grid(self, pn, step=1, opacity=0.16):
        g = []
        x = int(pn.xmin)
        while x <= pn.xmax:
            if abs(x) > 1e-9:
                g.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                         % (pn.sx(x), pn.sy(pn.ymin), pn.sx(x), pn.sy(pn.ymax)))
            x += step
        y = int(pn.ymin)
        while y <= pn.ymax:
            if abs(y) > 1e-9:
                g.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                         % (pn.sx(pn.xmin), pn.sy(y), pn.sx(pn.xmax), pn.sy(y)))
            y += step
        self.raw('<g stroke="%s" stroke-width="1" opacity="%.2f">%s</g>'
                 % (INK, opacity, "".join(g)))
        return self

    def axes(self, pn, opacity=0.45):
        self.raw('<g stroke="%s" stroke-width="1.2" opacity="%.2f">'
                 '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                 '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>'
                 % (INK, opacity,
                    pn.sx(pn.xmin), pn.sy(0), pn.sx(pn.xmax), pn.sy(0),
                    pn.sx(0), pn.sy(pn.ymin), pn.sx(0), pn.sy(pn.ymax)))
        return self

    def frame(self, pn):
        """패널 테두리 — 두 패널을 나란히 놓을 때만."""
        self.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" '
                 'stroke="%s" stroke-width="1" opacity="0.18" rx="6"/>'
                 % (pn.x0, pn.y0, pn.w, pn.h, INK))
        return self

    # ---------- 마크 ----------
    def vec(self, pn, x, y, color, label=None, lx=0.0, ly=0.0, x0=0.0, y0=0.0,
            dash=None, width=2.4, anchor="middle"):
        mid = self._marker(color)
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="%.1f"%s marker-end="url(#%s)"/>'
                 % (pn.sx(x0), pn.sy(y0), pn.sx(x), pn.sy(y), color, width, d, mid))
        if label:
            self.label(pn, x + lx, y + ly, label, color=color, anchor=anchor)
        return self

    def seg(self, pn, x1, y1, x2, y2, color=INK, width=1.6, dash=None, opacity=1.0):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="%.1f" opacity="%.2f"%s/>'
                 % (pn.sx(x1), pn.sy(y1), pn.sx(x2), pn.sy(y2), color, width, opacity, d))
        return self

    def poly(self, pn, pts, fill, fill_op=0.22, stroke=None, width=1.6, dash=None):
        pstr = " ".join("%.1f,%.1f" % pn.p(x, y) for x, y in pts)
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.raw('<polygon points="%s" fill="%s" fill-opacity="%.2f" stroke="%s" '
                 'stroke-width="%.1f"%s/>'
                 % (pstr, fill, fill_op, stroke or fill, width, d))
        return self

    def dot(self, pn, x, y, color, r=3.6):
        self.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
                 % (pn.sx(x), pn.sy(y), r, color))
        return self

    def label(self, pn, x, y, text, color=INK, anchor="middle", size=13,
              weight="600", opacity=1.0, dy=0):
        self.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" font-weight="%s" '
                 'text-anchor="%s" opacity="%.2f" dy="%d">%s</text>'
                 % (pn.sx(x), pn.sy(y), color, size, weight, anchor, opacity, dy, text))
        return self

    def stext(self, x, y, text, color=INK, anchor="middle", size=13, weight="600",
              opacity=0.8):
        """화면 좌표 글자 (패널 제목 등)."""
        self.raw('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" font-weight="%s" '
                 'text-anchor="%s" opacity="%.2f">%s</text>'
                 % (x, y, color, size, weight, anchor, opacity, text))
        return self

    def arc_arrow(self, cx, cy, r, a0, a1, color, width=2.0):
        """화면 좌표계 원호 화살표 (각도 단위: 도, 반시계 양수, 화면 y 반전 반영)."""
        import math
        mid = self._marker(color)
        x0 = cx + r * math.cos(math.radians(a0))
        y0 = cy - r * math.sin(math.radians(a0))
        x1 = cx + r * math.cos(math.radians(a1))
        y1 = cy - r * math.sin(math.radians(a1))
        large = 1 if abs(a1 - a0) > 180 else 0
        sweep = 0 if a1 > a0 else 1
        self.raw('<path d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f" fill="none" '
                 'stroke="%s" stroke-width="%.1f" marker-end="url(#%s)"/>'
                 % (x0, y0, r, r, large, sweep, x1, y1, color, width, mid))
        return self

    # ---------- 클리핑 ----------
    def begin_clip(self, pn, pad=2):
        self._nclip += 1
        cid = "clip-%s-%d" % (self.fid, self._nclip)
        self.defs.append('<clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" '
                         'height="%.1f" rx="6"/></clipPath>'
                         % (cid, pn.x0 - pad, pn.y0 - pad, pn.w + 2 * pad, pn.h + 2 * pad))
        self.raw('<g clip-path="url(#%s)">' % cid)
        return self

    def end_clip(self):
        self.raw("</g>")
        return self

    # ---------- 출력 ----------
    def render(self, caption):
        alld = list(self.markers.values()) + self.defs
        defs = "<defs>%s</defs>" % "".join(alld) if alld else ""
        return (
            '<div class="lanote-fig"><figure>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
            'width="100%%" role="img" aria-label="%s" '
            'style="max-width:%dpx;height:auto;display:block;margin:0 auto;'
            'font-family:inherit;overflow:visible">\n%s\n%s\n</svg>\n'
            '<figcaption>%s</figcaption>\n</figure></div>'
            % (self.width, self.height, _plain(caption), self.width,
               defs, "\n".join(self.body), caption)
        )


def _plain(s):
    import re
    return re.sub(r"<[^>]+>", "", s).replace('"', "'")
