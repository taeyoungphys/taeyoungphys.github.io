# -*- coding: utf-8 -*-
"""대학원 노트 — 편별 그림 모듈(figs_gqm01.py … figs_gqm10.py)의 공통 도우미.

그리기 함수는 학부생 노트의 figs_qm_common.py 것을 그대로 불러 쓴다. 그쪽 파일은 고치지 않는다.

    python figs_gqm04.py                    이 편 원고의 표식 <!-- fig:ID --> … <!-- /fig:ID --> 사이에 끼워 넣는다
    python figs_gqm04.py --preview 파일.html  그림만 모은 미리보기를 만든다 (저장소 밖에 만들 것)

그림 폭(viewBox)은 480 이고 글자는 16 이상으로 쓴다. 390 px 화면에서 12 px 가까이로 보인다.
그림 속 글자는 영어와 수식만 쓴다. 캡션은 "(직접 그림)" 으로 끝낸다.
"""
import glob, io, math, os, sys  # noqa: F401  (편 모듈이 from gqm_common import * 로 받는다)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ugrad-notes"))
from figs_qm_common import (  # noqa: E402,F401
    Fig, Panel, BLUE, ORANGE, AQUA, INK, line, area, arr, lab, samp, T, rich, arrow, embed)
from figs import View  # noqa: E402,F401

DRAFTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "documents", "02_대학원_양자역학"))
# 먼저 쓴 열 편(01 … 10)의 원고 파일에는 실제 편 번호를 쓴다 (01 → 12_ch2-3_….md). publish.py 의 PARTS 와 같다
FIRST_TEN = {"01": "ch2-3", "02": "ch2-4", "03": "ch2-5", "04": "ch2-6", "05": "ch2-7",
             "06": "ch3-1", "07": "ch3-2", "08": "ch3-3", "09": "ch3-4", "10": "ch3-5"}
W, FS = 480, 16                 # 그림 폭, 글자 크기


def sub(name, idx, style="i"):
    """k_x 처럼 아래첨자가 붙은 글자 조각 (rich 에 넘긴다)."""
    return [(name, style), (idx, "i_")]


def darrow(f, pn, p, q, color=INK, width=1.3, opacity=0.85):
    """양쪽 화살표. 길이나 간격을 나타낼 때 쓴다."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    arr(f, pn, m, p, color, width=width, opacity=opacity)
    arr(f, pn, m, q, color, width=width, opacity=opacity)


def cap(n, text, source="직접 그림"):
    return "<b>그림 %d.</b> %s (%s)" % (n, text, source)


def main(figs_dict, num):
    if sys.argv[1:2] == ["--preview"]:
        io.open(sys.argv[2], "w", encoding="utf-8").write(
            '<html><head><meta charset="utf-8"><style>figcaption{font-size:.85em;opacity:.8;line-height:1.6;'
            'margin-top:.6em}</style></head><body style="background:#252a34;color:#eaeaea;'
            'font-family:-apple-system,sans-serif;max-width:700px;margin:0 auto;font-size:15px">'
            + "".join('<div style="margin:2em 0">%s</div>' % v for v in figs_dict.values()) + "</body></html>")
        print("wrote", sys.argv[2])
        return
    paths = glob.glob(os.path.join(DRAFTS, "[0-9][0-9]_" + FIRST_TEN.get(num, num) + "_*.md"))
    if len(paths) != 1:
        sys.exit("원고를 하나로 정할 수 없다: %s" % paths)
    text = io.open(paths[0], encoding="utf-8").read()
    missing = [k for k in figs_dict if "<!-- fig:%s -->" % k not in text]
    if missing:
        print("원고에 표식이 없는 그림:", ", ".join(missing))
    embed(figs_dict, paths[0])
