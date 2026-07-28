# -*- coding: utf-8 -*-
"""단일 포스트를 장별 포스트로 쪼개고 삽화를 끼워 넣는다."""
import io, json, os, re

ROOT = "/Users/puppylab/Library/CloudStorage/Dropbox/claude_project/04_blog/taeyoungphys.github.io"
SRC = os.path.join(ROOT, "_posts", "2026-07-28-linear-algebra-for-freshmen.md")
HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = json.load(io.open(os.path.join(HERE, "figs.json"), encoding="utf-8"))

SERIES = "linear-algebra-notes"
PREFIX = "1학년을 위한 선형대수 노트"

# (slug, 시작줄, 끝줄, 제목, excerpt, tags)
CH = [
 ("ch0", 11, 107, "Ch.0 이 노트를 읽는 법과 복소수 워밍업",
  "여름학교 전에 무엇을 읽어야 하는지, 그리고 뒤의 모든 계산이 딛고 설 복소수 기초.",
  ["선형대수", "양자정보", "복소수"]),
 ("ch1", 108, 249, "Ch.1 벡터공간",
  "벡터는 화살표가 아니라 “더하고 상수배할 수 있는 것”이다. Span, 선형독립, 기저까지.",
  ["선형대수", "벡터공간", "기저", "span"]),
 ("ch2", 250, 350, "Ch.2 행렬은 변환이다",
  "행렬의 열은 기저벡터의 행선지다. 상(image), 핵(kernel), rank 를 그림으로 본다.",
  ["선형대수", "선형변환", "kernel", "rank"]),
 ("ch3", 351, 409, "Ch.3 Determinant",
  "det 는 넓이 배율이다. det = 0 이 왜 “역행렬이 없다”와 같은 말인지 그림으로 확인한다.",
  ["선형대수", "determinant", "역행렬"]),
 ("ch4", 410, 505, "Ch.4 Eigenvalue와 eigenvector",
  "고유벡터는 “크기만 변하는 벡터”가 아니라 자기 직선 위에 머무는 벡터다. 대각화까지.",
  ["선형대수", "고유값", "고유벡터", "대각화"]),
 ("bridge", 506, 591, "Bridge: 왜 복소수인가",
  "실수 공간에서는 고유값이 없을 수 있고, 위상은 실험으로 확인되는 실체다. 무대를 옮기는 이유.",
  ["선형대수", "복소수", "위상", "간섭"]),
 ("ch5", 592, 678, "Ch.5 복소벡터공간과 ket",
  "Dirac notation, 큐빗, computational basis — 그리고 “어느 기저에 대해 중첩인가”라는 질문.",
  ["양자정보", "Dirac-notation", "큐빗", "중첩"]),
 ("ch6", 679, 784, "Ch.6 Inner product와 bra",
  "복소수 공간에서 길이를 재려면 켤레가 필요하다. Bra 는 무엇이고 직교는 무슨 뜻인가.",
  ["양자정보", "내적", "bra-ket", "직교"]),
 ("ch7", 785, 899, "Ch.7 Outer product와 completeness",
  "외적은 행렬이고, 사영 연산자이며, 그것들을 전부 더하면 항등원이 된다.",
  ["양자정보", "외적", "사영연산자", "completeness"]),
 ("ch8", 900, 1032, "Ch.8 Hermitian과 unitary",
  "관측량과 게이트의 정체. Spectral theorem 과 “왜 게이트는 전부 unitary 인가”.",
  ["양자정보", "Hermitian", "unitary", "spectral-theorem"]),
 ("ch9", 1033, 1136, "Ch.9 Pauli matrices",
  "X, Y, Z — 양자정보에서 가장 자주 쓰는 세 행렬과 비가환성의 의미.",
  ["양자정보", "Pauli", "비가환성"]),
 ("ch10", 1137, 1289, "Ch.10 Tensor product",
  "큐빗을 합치면 차원이 더해지는 것이 아니라 곱해진다. 그리고 거기서 얽힘이 나온다.",
  ["양자정보", "텐서곱", "얽힘", "CNOT"]),
 ("ch11", 1290, 1375, "Ch.11 Operator function",
  "행렬의 지수함수. Hermitian 과 unitary 가 exp 로 연결되는 지점.",
  ["양자정보", "연산자함수", "행렬지수"]),
 ("appendix", 1376, None, "부록: 연습문제 해답 · 기호 대조표 · 다음 단계",
  "모든 장의 연습문제 해답, 표기 대조표, 그리고 이 노트 다음에 읽을 것들.",
  ["선형대수", "양자정보", "연습문제", "참고문헌"]),
]

# 앵커(그 줄 바로 뒤에 삽입) → 그림 id
ANCHORS = [
 ("**선형결합은 우리가 할 수 있는 전부**다.", ["fig-vecadd"]),
 ("\\text{ 전체 (평면)}", ["fig-span"]),
 ("있으나 없으나 span이 같다.", ["fig-lindep"]),
 ("화살표는 그 자리에 그대로 있다.", ["fig-basis"]),
 ("**모든 벡터가 어디로 가는지 알 수 있기 때문이다.**", ["fig-gridtrans"]),
 ("**이것이 행렬이다.**", ["fig-columns"]),
 ("**납작하게 눌러버린다.**", ["fig-rank"]),
 ("따라서 되돌아올 수 없다는 뜻이다. 즉 역행렬이 없다.", ["fig-kernel"]),
 ("이때 변환은 가역(invertible)이다.", ["fig-ranknullity"]),
 ("즉 **넓이 배율**이다.", ["fig-detarea"]),
 ("**부호의 의미.**", ["fig-detsign", "fig-detmult"]),
 ("그래서 역행렬이 없다.", ["fig-detzero"]),
 ("이 정의를 외워둘 것.", ["fig-eigen"]),
 ("여전히 **같은 직선 위에** 있으므로 고유벡터가 맞다.", ["fig-eigenlambda"]),
 ("**대각행렬이 되었다.**", ["fig-diag"]),
 ("그 방향이 그대로 유지되는 화살표가 존재하지 않기 때문이다.", ["fig-rotnoeigen"]),
 ("즉 두 경로가 서로를 강화할 수도, 상쇄시킬 수도 있다.", ["fig-interfere"]),
 ("그 절댓값 제곱은 항상 0 이상의 실수이므로 확률로 쓸 수 있다.", ["fig-amplitude"]),
 ("를 물어야 한다.", ["fig-bloch"]),
 ("이 보장된다.", ["fig-projection"]),
 ("**resolution of the identity**라 한다.", ["fig-completeness"]),
 ("내적이 보존되면 길이도 보존된다", ["fig-unihermit"]),
 ("**더하기가 아니라 곱하기다.**", ["fig-tensor"]),
]


def main():
    lines = io.open(SRC, encoding="utf-8").read().split("\n")

    used = set()
    out_files = []
    for idx, (slug, a, b, title, excerpt, tags) in enumerate(CH):
        body = lines[a - 1: (b if b else len(lines))]

        # --- 헤딩 정리: 장 제목은 포스트 제목이 되므로 본문에서 뺀다 ---
        clean = []
        for ln in body:
            if re.match(r'^### \d+장\.', ln) or ln.startswith("## Bridge.") \
               or ln.startswith("## Part I.") or ln.startswith("## Part II."):
                continue
            if ln.startswith("#### "):
                ln = "## " + ln[5:]
            elif re.match(r'^### [B]\.\d', ln):
                ln = "## " + ln[4:]
            clean.append(ln)
        body = clean

        # 앞뒤 빈 줄·구분선 정리
        while body and body[0].strip() in ("", "---"):
            body.pop(0)
        while body and body[-1].strip() in ("", "---"):
            body.pop()

        # --- 삽화 삽입 ---
        res = []
        for ln in body:
            res.append(ln)
            for anchor, figs in ANCHORS:
                if anchor in ln and anchor not in used and ln.strip():
                    used.add(anchor)
                    for fid in figs:
                        res.append("")
                        res.append(FIGS[fid])
        body = res

        # --- 앞뒤 내비게이션 ---
        prev_c = CH[idx - 1] if idx > 0 else None
        next_c = CH[idx + 1] if idx + 1 < len(CH) else None
        nav = ["", "---", ""]
        bits = []
        if prev_c:
            bits.append("← 이전 · [%s](/notes/%s-%s/)" % (prev_c[3], SERIES, prev_c[0]))
        bits.append("[전체 목차](/notes/)")
        if next_c:
            bits.append("[%s](/notes/%s-%s/) · 다음 →" % (next_c[3], SERIES, next_c[0]))
        nav.append(" ｜ ".join(bits))
        nav.append("")
        nav.append("{: .notice--primary}")

        hh, mm = divmod(idx * 7, 60)
        fm = [
            "---",
            'title: "%s — %s"' % (PREFIX, title),
            'excerpt: "%s"' % excerpt,
            "date: 2026-07-28 %02d:%02d:00 +0900" % (9 + hh, mm),
            "categories: [notes]",
            "tags: [%s]" % ", ".join(tags),
            'series: "%s"' % SERIES,
            "order: %d" % idx,
            "toc: true",
            "toc_sticky: true",
            "---",
            "",
        ]
        path = os.path.join(ROOT, "_posts", "2026-07-28-%s-%s.md" % (SERIES, slug))
        io.open(path, "w", encoding="utf-8").write("\n".join(fm + body + nav) + "\n")
        out_files.append((path, len(body)))

    missing = [a for a, _ in ANCHORS if a not in used]
    print("posts:", len(out_files))
    for p, n in out_files:
        print("  %-72s %4d lines" % (os.path.basename(p), n))
    print("anchors used:", len(used), "/", len(ANCHORS))
    if missing:
        print("!! MISSING ANCHORS:")
        for m in missing:
            print("   ", m)


if __name__ == "__main__":
    main()
