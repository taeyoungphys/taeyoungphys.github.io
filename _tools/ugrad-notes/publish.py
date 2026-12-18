# -*- coding: utf-8 -*-
"""원고(documents/01_학부_노트/*/*.md) → 블로그 글(_ugrad/*.md).

원고가 원본이다. 블로그 쪽 파일은 이 스크립트가 만들므로 직접 고치지 않는다.

    python publish.py ../../../documents/01_학부_노트/02_전자기학2/99_ED_0A_초안.md ed-0a

하는 일
  0. 홑 $ 수식 속 _ * 를 kramdown 이 강조로 바꿔 버릴 자리가 있으면 줄 번호를 알리고 멈춘다
     (미리보기 preview.py 에서는 멀쩡해 보여도 블로그에서만 깨지는 자리다)
  1. 맨 앞의 집필용 HTML 주석을 떼어 front matter 가 파일 첫 줄에 오게 한다
     (Jekyll 은 첫 줄이 --- 가 아니면 front matter 로 읽지 않는다)
  2. 본문 안의 HTML 주석(집필 메모, 그림 표식 <!-- fig:ID -->)을 지운다. 그림 SVG 는 남는다
  3. 주석을 지우고 빈 인용 줄(">")만 남으면 그 줄도 지운다
  4. 인용 블록(">")에 모양을 나누는 표시를 붙인다. 정해진 머리말로 시작하는 것만 저절로 붙고, 문장은 바뀌지 않는다
       참고 자료 · 출처 · 더 공부하려면  →  {: .note-src}    작은 글씨의 안내
       원문 (…)                          →  {: .note-stmt}   옅은 판
     정의는 머리말이 없어 알아볼 수 없으므로, 원고에서 그 블록 바로 다음 줄에 {: .note-stmt} 를 직접 적는다.
     표시가 없는 블록은 테마의 인용 모양 그대로 나온다
  5. griffiths-r.css(분리 벡터 기호 글꼴)를 assets/css/ 로 복사한다
"""
import io, os, re, shutil, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
DOCS = os.path.normpath(os.path.join(SITE, "..", "documents"))

NOTICE = "<!-- 원고 {src} 에서 _tools/ugrad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->"


# 인용 블록의 첫 줄(강조 기호 ** 를 뺀 글)로 알아보는 머리말
QUOTE_KINDS = [
    (re.compile(r"이 (?:편|문서)의 (?:참고 자료|출처)|(?:참고 자료|출처|더 공부하려면) —"), "{: .note-src}"),
    (re.compile(r"원문 \("), "{: .note-stmt}"),
]


def mark_quotes(lines):
    """머리말이 정해진 인용 블록 바로 다음 줄에 모양 표시를 넣는다. 이미 {: …} 가 있으면 그대로 둔다."""
    out, i = [], 0
    while i < len(lines):
        j = i
        while j < len(lines) and lines[j].startswith(">"):
            j += 1
        if j == i:
            out.append(lines[i])
            i += 1
            continue
        out += lines[i:j]
        head = lines[i][1:].strip().replace("**", "")
        mark = next((m for pat, m in QUOTE_KINDS if pat.match(head)), None)
        if mark and not (j < len(lines) and lines[j].startswith("{:")):
            out.append(mark)
        i = j
    return out


def convert(text, src_name):
    text = text.replace("\r\n", "\n")
    # 1. front matter 앞의 모든 것(집필용 주석, 빈 줄)을 뗀다
    m = re.search(r"^---\n.*?\n---\n", text, flags=re.S | re.M)
    if not m:
        sys.exit("front matter(--- ... ---)를 찾지 못했다")
    front, body = m.group(0), text[m.end():]

    # 2. 본문의 HTML 주석 제거 (여러 줄 주석 포함)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)

    # 3. 인용 블록 맨 끝에 남은 빈 ">" 줄 지우기
    #    (인용 블록 중간의 빈 ">" 는 $$ 수식을 문단으로 떼어 놓는 줄이라 남긴다)
    lines = [l.rstrip() for l in body.split("\n")]
    while True:
        drop = {i for i, s in enumerate(lines)
                if s.strip() == ">" and not (i + 1 < len(lines) and lines[i + 1].lstrip().startswith(">"))}
        if not drop:
            break
        lines = [s for i, s in enumerate(lines) if i not in drop]
    # 4. 인용 블록에 모양 표시
    body = "\n".join(mark_quotes(lines))
    # 빈 줄이 셋 이상 이어지면 둘로
    body = re.sub(r"\n{3,}", "\n\n", body).strip("\n") + "\n"

    return front + "\n" + NOTICE.format(src=src_name) + "\n\n" + body


def kramdown_traps(text):
    """홑 $...$ 수식에서 kramdown 이 글자를 바꿔 버릴 자리 두 가지를 찾는다.

    [1] _ 나 * 가 강조(<em>)로 바뀌는 자리

    kramdown 에서 홑 $ 는 수식이 아니라 그냥 글자라서, 그 안의 _ * 도 마크다운으로 읽힌다.
    (블로그의 MathJax 가 나중에 $ 를 수식으로 읽지만, 그때는 이미 <em> 이 끼어 있다.)
    kramdown 의 강조 규칙 (parser/kramdown/emphasis.rb):
      여는 _ : 바로 앞이 글자(알파벳·한글)가 아니고, 바로 뒤가 공백이 아님   예) \\hat{u}_1  의 }_
      닫는 _ : 바로 앞이 공백이 아니고, 바로 뒤가 글자·숫자가 아님          예) \\rvert_{  의 _{
      * 는 앞뒤 글자 조건이 없다
    한 문단 안에서 수식 속 '여는' 기호 뒤에 '닫는' 기호가 오면 걸린다.
    고치는 법: \\hat{u}_1 → \\hat u_1, \\mathbf{r}_{uv} → \\mathbf r_{uv} 처럼 _ 바로 앞을 글자로 만든다.

    [2] 이중 프라임 '' 가 따옴표로 바뀌는 자리
    kramdown 은 글자 속의 ' 를 둥근 따옴표로 바꾼다. 홑 프라임은 ’ 가 되어 MathJax 가 프라임으로 읽지만,
    '' 는 뒤의 것이 여는 따옴표 ‘ 가 되는 일이 있어 모양이 깨진다. $$ 안은 안전하다.
    고치는 법: F'' → F^{\\prime\\prime}
    """
    # kramdown 은 문단·목록 항목·표 칸마다 따로 강조를 찾는다 → 그 단위로 자른다
    segs, cur, off = [], None, 0          # segs: (원고에서의 시작 위치, 글)
    for line in text.split("\n"):
        body = line.lstrip(" \t>")
        if not body.strip() or body.startswith("|") or re.match(r"(?:[-*+]|\d+\.)[ \t]", body):
            if cur:
                segs.append(cur)
            cur = None
        if body.startswith("|"):          # 표: 칸마다 따로
            c = off
            for cell in line.split("|"):
                segs.append((c, cell))
                c += len(cell) + 1
        elif body.strip():
            cur = (cur[0], cur[1] + "\n" + line) if cur else (off, line)
        off += len(line) + 1
    if cur:
        segs.append(cur)
    hits = []
    for start, block in segs:
        if "$" not in block or block.lstrip().startswith("<"):
            continue
        b = re.sub(r"\$\$.*?\$\$", lambda m: " " * len(m.group(0)), block, flags=re.S)  # kramdown 수식은 안전
        spans = [(m.start(), m.end()) for m in re.finditer(r"(?<![\\$])\$[^$\n]+?\$", b)]
        in_math = lambda i: any(s < i < e for s, e in spans)
        for i, ch in enumerate(b):
            if ch not in "_*" or not in_math(i):
                continue
            prev, nxt = b[i - 1] if i else " ", b[i + 1] if i + 1 < len(b) else " "
            if nxt.isspace() or (ch == "_" and prev.isalpha()):
                continue                      # 여는 기호가 될 수 없다
            for j in range(i + 1, len(b)):
                if b[j] != ch or b[j - 1].isspace():
                    continue
                after = b[j + 1] if j + 1 < len(b) else " "
                if ch == "_" and after.isalnum():
                    continue                  # 닫는 기호가 될 수 없다
                line = text.count("\n", 0, start + i) + 1
                hits.append((line, b[max(0, i - 25):j + 15].replace("\n", " ")))
                break
        for s, e in spans:
            for m in re.finditer(r"''+", b[s:e]):
                i = s + m.start()
                line = text.count("\n", 0, start + i) + 1
                hits.append((line, b[max(0, i - 25):i + 15].replace("\n", " ")))
    return sorted(hits)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, name = sys.argv[1], sys.argv[2]
    if name.startswith("_") or name in ("ed", "qm", "order"):
        sys.exit(f"글 이름으로 쓸 수 없다: {name}")
    text = io.open(src, encoding="utf-8").read()
    rel = os.path.relpath(os.path.realpath(src), os.path.realpath(DOCS))   # documents 안의 경로 (01_학부_노트/01_양자역학1/…)
    src_name = "documents/" + unicodedata.normalize("NFC", rel if not rel.startswith("..") else os.path.basename(src))
    hits = kramdown_traps(text)
    if hits:
        print("kramdown 이 홑 $ 수식 속 _ * '' 를 바꿔 버릴 자리 (원고 줄 번호):")
        for line, snip in hits:
            print(f"  {line}: …{snip}…")
        sys.exit("원고를 고친 뒤 다시 실행할 것 (고치는 법은 kramdown_traps 설명 참고)")
    out = convert(text, src_name)

    dst = os.path.join(SITE, "_ugrad", name + ".md")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    io.open(dst, "w", encoding="utf-8", newline="\n").write(out)
    print("→", os.path.relpath(dst, SITE), f"({len(out.splitlines())}줄)")

    css_src = os.path.join(HERE, "griffiths-r.css")
    css_dst = os.path.join(SITE, "assets", "css", "griffiths-r.css")
    shutil.copyfile(css_src, css_dst)
    print("→", os.path.relpath(css_dst, SITE))


if __name__ == "__main__":
    main()
