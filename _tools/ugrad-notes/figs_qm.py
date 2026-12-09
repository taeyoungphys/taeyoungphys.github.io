# -*- coding: utf-8 -*-
"""학부생 노트 — 양자역학 1 삽화 생성기 (얇은 실행기).

그림 코드는 편별 모듈에 있다 (2026-12-09 분할).
    figs_qm_common.py              공통 도우미 (gauss, axis, rho_mix, bars, embed, 미리보기)
    figs_qm0a.py, figs_qm01.py … figs_qm10.py   편마다 하나. 각 모듈은 자기 편 원고에만 끼워 넣는다.
이 파일은 모든 편 모듈을 불러 한꺼번에 실행한다. 그림 함수는 여기에 두지 않는다.

    python figs_qm.py --all          → 모든 편 원고에 각자의 그림을 끼워 넣는다
    python figs_qm.py <원고.md>      → 그 원고에 (모든 편의) 그림을 끼워 넣는다. 표식이 있는 것만 바뀐다
    python figs_qm.py                → figs-qm-preview.html (모든 그림)

그림 id 는 주제 이름이다 (qm-born, qm-ensemble …). 원고 md 안의 표식 사이에 인라인 SVG 로 들어간다.

    <!-- fig:qm-born -->
    ...이 사이가 통째로 바뀐다...
    <!-- /fig:qm-born -->
"""
import importlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figs_qm_common as common  # noqa: E402

EPISODES = ["0a", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10"]
MODULES = [importlib.import_module("figs_qm" + e) for e in EPISODES]

FIGS = {}
for _m in MODULES:
    _dup = set(FIGS) & set(_m.FIGS)
    if _dup:
        sys.exit("그림 id 가 겹친다: %s (%s)" % (", ".join(sorted(_dup)), _m.__name__))
    FIGS.update(_m.FIGS)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        for _m in MODULES:
            common.embed(_m.FIGS, os.path.join(common.DOCS, _m.MANUSCRIPT))
    elif len(sys.argv) > 1:
        common.embed(FIGS, sys.argv[1])
    else:
        common.write_preview(FIGS, "figs-qm-preview.html")
