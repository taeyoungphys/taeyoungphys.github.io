# -*- coding: utf-8 -*-
"""학부생 노트 — 양자역학 1 그림 모듈의 공통 도우미.

편별 그림 모듈(figs_qm0a.py, figs_qm01.py … figs_qm10.py)이 이 파일을 불러 쓴다.
그리기 도우미(line, area, lab, T, rich …)와 원고 끼워 넣기(embed)는 figs.py 의 것을 그대로 쓴다.
figs.py 는 고치지 않는다.

이 파일은 여러 편이 함께 쓰므로 편별 작성 worker 는 고치지 않는다.
한 편에서만 쓰는 도우미는 그 편 모듈 안에 둔다.

그림 id 는 편 번호가 아니라 주제 이름이다 (qm-born, qm-ensemble …). 편 번호가 바뀌어도 id 는 그대로 둔다.

그림의 크기 (2026-12 부터 새로 그리는 학부 그림의 규칙. 이미 그린 그림은 그대로 둔다)
  폭은 480, 글씨는 14 이상으로 그린다 — Fig("이름", 480, 높이), size=14 이상. 첨자와 눈금 숫자도 같다.
  휴대폰의 글 칸은 약 362px 이라서, 폭 700 에 글씨 13 이면 7px 로 줄어 읽을 수 없다. 480 에 14 이면 약 10.5px 이다.
  그림 안에 쓸 말이 많아 좁으면 글씨를 줄이지 말고 설명글(figcaption)로 옮기거나 그림을 둘로 나눈다.
"""
import io, math, os, random, sys  # noqa: F401  (편 모듈이 from figs_qm_common import * 로 받는다)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figs  # noqa: E402  (불러오면 ED 그림도 만들어지지만 쓰지 않는다)
from figs import Fig, Panel, BLUE, ORANGE, AQUA, INK  # noqa: E402,F401
from figs import line, area, arr, lab, samp, T, rich, arrow  # noqa: E402,F401

figs.FIGS.clear()

DOCS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "documents"))


def gauss(x, mu, sg):
    return math.exp(-(x - mu) ** 2 / (2 * sg * sg)) / (sg * math.sqrt(2 * math.pi))


def axis(f, pn, x0, x1, name="x", opacity=0.6):
    line(f, pn, [(x0, 0), (x1, 0)], INK, width=1.1, opacity=opacity, arrow=True)
    yl = pn.ymin + 0.35 * (0 - pn.ymin)
    lab(f, pn, x1 - 0.02 * (pn.xmax - pn.xmin), yl, [(name, "i")], size=13, anchor="end", opacity=0.7, dy=4)


# ---------------------------------------------------------------- 여러 편이 쓰는 도우미
# rho_mix: qm-born, qm-collapse (02편), qm-ensemble (04편)
# bars   : qm-ages, qm-spread (03편). 히스토그램 그림에 쓴다.
def rho_mix(x):
    return 0.62 * gauss(x, -0.9, 0.75) + 0.38 * gauss(x, 1.6, 0.55)


def bars(f, pn, data, color, width=0.72, op=0.55):
    for j, n in data.items():
        x0, x1 = j - width / 2, j + width / 2
        line(f, pn, [(x0, 0), (x0, n), (x1, n), (x1, 0)], color, width=1.2, fill=color, fill_op=op, close=True)


# ---------------------------------------------------------------- 원고 끼워 넣기 · 미리보기
def embed(figs_dict, md_path):
    """figs_dict 의 그림만 md_path 원고의 표식 사이에 끼워 넣는다 (figs.embed 를 그대로 쓴다)."""
    figs.FIGS.clear()
    figs.FIGS.update(figs_dict)
    try:
        figs.embed(md_path)
    finally:
        figs.FIGS.clear()


def write_preview(figs_dict, filename, title="양자역학 1 그림"):
    out = os.path.join(HERE, filename)
    io.open(out, "w", encoding="utf-8").write(
        '<html><head><meta charset="utf-8"><title>' + title + '</title></head>'
        '<body style="background:#252a34;color:#eaeaea;font-family:\'Segoe UI\',\'Malgun Gothic\',sans-serif;'
        'max-width:700px;margin:0 auto;font-size:15px">'
        + "".join('<div id="f-%s" style="margin:2em 0">%s</div>' % (k, v) for k, v in figs_dict.items())
        + "</body></html>")
    print("wrote", out)


def main(figs_dict, preview_name, manuscript=None, title="양자역학 1 그림"):
    """편 모듈의 __main__ 에서 부른다.

    python figs_qmNN.py <원고.md>   → 그 원고에 이 편 그림만 끼워 넣는다
    python figs_qmNN.py --own       → 이 편 원고(manuscript)에 끼워 넣는다
    python figs_qmNN.py             → 이 편 전용 미리보기 HTML
    """
    if len(sys.argv) > 1:
        path = os.path.join(DOCS, manuscript) if sys.argv[1] == "--own" else sys.argv[1]
        embed(figs_dict, path)
    else:
        write_preview(figs_dict, preview_name, title)
