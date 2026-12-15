# -*- coding: utf-8 -*-
"""대학원 노트 원고(documents/21_대학원_QM/NN_*.md) → 블로그 글(_grad/qm-NN.md).

원고가 원본이다. 블로그 쪽 파일은 이 스크립트가 만들므로 직접 고치지 않는다.

    python publish.py 04         04편만 검사하고 변환한다
    python publish.py 04 07      여러 편
    python publish.py all        원고가 있는 편을 모두 변환하고, 열 편이 다 있으면 빠진 그림과 문제를 찾는다

검사에 하나라도 걸리면 줄 번호를 알리고 아무것도 쓰지 않는다.
변환과 강조·이중 프라임 검사는 학부생용 publish.py 의 함수를 불러 쓴다(그 파일은 고치지 않는다).

아직 없는 편으로 가는 링크는 글자만 남기고 "(준비 중)"을 붙인다.
새 편을 만든 뒤 all 로 다시 돌리면 링크가 살아난다.
"""
import glob, importlib.util, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
DRAFTS = os.path.normpath(os.path.join(SITE, "..", "documents", "21_대학원_QM"))
OUT = os.path.join(SITE, "_grad")
BASE = "/g/lphr6svo0euh/"
IMG = "/assets" + BASE + "qm/"

_spec = importlib.util.spec_from_file_location(
    "ugrad_publish", os.path.join(HERE, "..", "ugrad-notes", "publish.py"))
ugrad = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ugrad)
ugrad.NOTICE = "<!-- 원고 {src} 에서 _tools/grad-notes/publish.py 로 만든 파일. 여기서 고치지 말 것 -->"

sys.path.insert(0, HERE)
from capture import CROPS  # noqa: E402

PROBLEMS = ["2.14", "2.15", "2.24", "2.28", "2.29", "2.35", "2.39", "2.49",
            "3.2", "3.6", "3.10", "3.19", "3.20", "3.21", "3.22"]
NO_SOURCE = ("들어가며", "연습문제", "정리")           # 출처 줄이 없어도 되는 소절


def blank(m):
    """길이와 줄바꿈을 그대로 두고 지운다. 뒤의 검사에서 줄 번호가 밀리지 않는다."""
    return re.sub(r"[^\n]", " ", m.group(0))


def math_problems(text):
    """블로그에서만 깨지는 수식 표기를 찾는다 (계획서 §9.5)."""
    hits = []
    at = lambda i: text.count("\n", 0, i) + 1
    add = lambda i, why: hits.append((at(i), why, text[max(0, i - 12):i + 28].replace("\n", " ")))

    for m in re.finditer(r"\{\{|\{%", text):
        add(m.start(), "{{ 나 {% 는 Liquid 가 읽어 빌드가 멈춘다. { { 로 띄울 것")

    body = re.sub(r"<!--.*?-->|<svg.*?</svg>|<code>.*?</code>", blank, text, flags=re.S)
    for m in re.finditer(r"(?<!`)`[^`\n]+`(?!`)", body):
        body = body[:m.start()] + " " * len(m.group(0)) + body[m.end():]

    # $$ 블록: 앞뒤가 빈 줄이면 홀로 있는 수식, 아니면 문장 속 수식
    def display(m):
        s, e, inner = m.start(), m.end(), m.group(1)
        for p in re.finditer(r"\\begin\{aligned\}\s*\[", inner):
            add(s + 2 + p.start(), r"\begin{aligned} 바로 뒤의 [ 는 사라진다. \begin{aligned}{}[ 로 쓸 것")
        for p in re.finditer(r"\\\\\s*\[(?!\d*\.?\d+\s*(?:pt|em|ex|mm|cm|px)\])", inner):
            add(s + 2 + p.start(), r"\\ 바로 뒤의 [ 는 오류가 난다. \\{}[ 로 쓸 것")
        line_start = body.rfind("\n", 0, s) + 1
        alone = re.fullmatch(r"[ \t>]*", body[line_start:s]) and re.match(r"[ \t]*(?:\n|$)", body[e:])
        if not alone and "|" in inner:
            add(s + 2 + inner.index("|"), r"문장 속 수식의 | 는 표로 읽힌다. \lvert \rvert \vert 를 쓸 것")
        if alone:
            prev = body[:line_start].rstrip("\n").rsplit("\n", 1)[-1]
            nxt = body[e:].lstrip(" \t")[1:].split("\n", 1)[0]
            if body[:line_start].endswith("\n\n") is False and prev.strip(" \t>"):
                add(s, "$$ 블록 앞에 빈 줄이 없다")
            if nxt.strip(" \t>"):
                add(s, "$$ 블록 뒤에 빈 줄이 없다")
        return blank(m)

    body = re.sub(r"\$\$(.*?)\$\$", display, body, flags=re.S)

    for m in re.finditer(r"(?<![\\$])\$([^$\n]+?)\$", body):
        s, inner = m.start() + 1, m.group(1)
        for pat, why in [
            (r"\|", r"홑 $ 안의 | 는 문단을 표로 바꾼다. \lvert \rvert \vert 를 쓸 것"),
            (r"\\\\", r"홑 $ 안의 \\ 는 사라진다. 문장 속이라도 $$…$$ 로 쓸 것"),
            (r"\\[{}]", r"홑 $ 안의 \{ \} 는 사라진다. \lbrace \rbrace 를 쓸 것"),
            (r"\\[!:]", r"홑 $ 안의 \! 와 \: 는 글자로 찍힌다"),
            (r"\]\(", "] 바로 뒤의 ( 는 링크로 읽힌다. 순서를 바꾸거나 띄울 것"),
            (r"\^\{'", "x^{'} 는 따옴표로 바뀐다. x' 로 쓸 것"),
            (r"[<>]", r"홑 $ 안의 < > 는 태그로 읽힐 수 있다. \lt \gt 를 쓸 것"),
        ]:
            for p in re.finditer(pat, inner):
                add(s + p.start(), why)
    for m in re.finditer(r"(?<!\\)\$", re.sub(r"(?<![\\$])\$[^$\n]+?\$", blank, body)):
        add(m.start(), "짝이 맞지 않는 $")

    hits += [(line, "kramdown 이 _ * '' 를 바꾼다 (학부생용 publish.py 의 kramdown_traps 설명 참고)", snip)
             for line, snip in ugrad.kramdown_traps(text)]
    return sorted(hits)


def structure_problems(text, num):
    """출처 줄, 문제의 꼴, 토글, 그림을 검사한다 (계획서 §11.3)."""
    hits = []
    lines = text.split("\n")

    front = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not front:
        return [(1, "첫 줄이 front matter(---)가 아니다", "")]
    for key in ("title", "excerpt", "subject", "order"):
        if not re.search(rf"^{key}:", front.group(1), flags=re.M):
            hits.append((1, f"front matter 에 {key} 가 없다", ""))
    if not re.search(rf'^title: "대학원 양자역학 — {num} .+"$', front.group(1), flags=re.M):
        hits.append((2, f'제목은 "대학원 양자역학 — {num} …" 꼴이어야 한다', ""))
    if not re.search(rf"^order: {int(num)}$", front.group(1), flags=re.M):
        hits.append((2, f"order 가 {int(num)} 이 아니다", ""))

    def first_after(i):
        return next((l for l in lines[i + 1:] if l.strip()), "")

    if "> **이 편의 출처**" not in text:
        hits.append((1, "맨 앞에 '이 편의 출처' 상자가 없다", ""))
    for i, l in enumerate(lines):
        head = re.match(r"(##|###) (.+)", l)
        if not head:
            continue
        name = re.sub(r"[ ★]+$", "", head.group(2))
        needs = (head.group(1) == "##" and name not in NO_SOURCE) or name.startswith("Problem")
        if needs and not first_after(i).startswith("> **출처**"):
            hits.append((i + 1, "제목 바로 다음에 출처 줄이 없다", l))
        if name.startswith("Problem"):
            rest = "\n".join(lines[i + 1:])
            part = re.split(r"^#{2,3} ", rest, flags=re.M)[0]
            for need, why in [('<details class="qm-sol" markdown="1">', "풀이 토글이 없다"),
                              ("<summary>풀이</summary>", "<summary>풀이</summary> 가 없다"),
                              ("<svg", "SVG 그림이 없다"),
                              (r"\bbox[", "답에 상자가 없다")]:
                if need not in part:
                    hits.append((i + 1, why, l))

    n_open, n_close = len(re.findall(r"<details\b", text)), text.count("</details>")
    if n_open != n_close:
        hits.append((1, f"<details> {n_open}개, </details> {n_close}개", ""))
    for m in re.finditer(r"<details\b[^>]*>", text):
        if 'markdown="1"' not in m.group(0):
            hits.append((text.count("\n", 0, m.start()) + 1, 'markdown="1" 이 없는 토글', m.group(0)))

    for m in re.finditer(r"<figure>.*?</figure>", text, flags=re.S):
        line = text.count("\n", 0, m.start()) + 1
        fig = m.group(0)
        cap = re.search(r"<figcaption>(.*?)</figcaption>", fig, flags=re.S)
        if not cap or not re.search(r"\((?:출처: .+|직접 그림.*)\)\s*$", cap.group(1), flags=re.S):
            hits.append((line, "캡션이 (출처: …) 나 (직접 그림) 으로 끝나지 않는다", (cap.group(1) if cap else "")[-40:]))
        for src in re.findall(r'<img src="([^"]+)"', fig):
            if not src.startswith(IMG):
                hits.append((line, "그림 주소가 숨은 폴더를 벗어났다", src))
            elif not os.path.exists(os.path.join(SITE, src.lstrip("/"))):
                hits.append((line, "그림 파일이 없다", src))
            if not re.search(r'alt="[^"]+"', fig):
                hits.append((line, "alt 가 없다", src))
    nums = [int(n) for n in re.findall(r"<figcaption><b>그림 (\d+)\.</b>", text)]
    if nums != list(range(1, len(nums) + 1)):
        hits.append((1, "그림 번호가 차례대로가 아니다", str(nums)))
    for m in re.finditer(r"<!-- fig:(\S+) -->\s*<!-- /fig:\1 -->", text):
        hits.append((text.count("\n", 0, m.start()) + 1, "SVG 가 아직 들어가지 않은 표식", m.group(1)))

    i = text.find("\n## 정리")
    if i < 0:
        hits.append((1, "'## 정리' 가 없다", ""))
    elif r"\bbox[" in text[i:]:
        hits.append((text.count("\n", 0, i) + 2, "정리에는 상자를 쓰지 않는다", ""))
    return sorted(hits)


def links(text, existing):
    """아직 없는 편으로 가는 링크를 글자로 바꾼다."""
    def repl(m):
        return m.group(0) if m.group(2) in existing else m.group(1) + " (준비 중)"
    return re.sub(r"\[([^\]\n]+)\]\(" + re.escape(BASE) + r"qm-(\d\d)/(?:#[^)\s]*)?\)", repl, text)


def drafts():
    found = {}
    for p in sorted(glob.glob(os.path.join(DRAFTS, "[0-9][0-9]_*.md"))):
        num = os.path.basename(p)[:2]
        if num in found:
            sys.exit(f"{num}편 원고가 둘이다: {found[num]}, {p}")
        found[num] = p
    return found


def main(args):
    if not args:
        sys.exit(__doc__)
    have = drafts()
    todo = sorted(have) if args == ["all"] else [a.zfill(2) for a in args]
    missing = [n for n in todo if n not in have]
    if missing:
        sys.exit("원고가 없다: " + ", ".join(missing))

    texts, bad = {}, False
    for num in todo:
        text = texts[num] = io.open(have[num], encoding="utf-8").read().replace("\r\n", "\n")
        hits = math_problems(text) + structure_problems(text, num)
        for line, why, snip in hits:
            bad = True
            print(f"{num}편 {line}줄: {why}\n      …{snip}…")
    if bad:
        sys.exit("원고를 고친 뒤 다시 실행할 것. 아무것도 쓰지 않았다")

    os.makedirs(OUT, exist_ok=True)
    existing = {m.group(1) for p in glob.glob(os.path.join(OUT, "qm-*.md"))
                if (m := re.fullmatch(r"qm-(\d\d)\.md", os.path.basename(p)))} | set(todo)
    for num in todo:
        out = ugrad.convert(links(texts[num], existing),
                            "documents/21_대학원_QM/" + os.path.basename(have[num]))
        path = os.path.join(OUT, f"qm-{num}.md")
        io.open(path, "w", encoding="utf-8", newline="\n").write(out)
        print("→", os.path.relpath(path, SITE), f"({len(out.splitlines())}줄)")

    whole = {n: io.open(p, encoding="utf-8").read() for n, p in have.items()}
    used = set(re.findall(re.escape(IMG) + r"([\w-]+)\.png", "\n".join(whole.values())))
    done = set(re.findall(r"^### Problem (\d\.\d+)", "\n".join(whole.values()), flags=re.M))
    left_img = [n for n in CROPS if n not in used]
    left_prob = [p for p in PROBLEMS if p not in done]
    print(f"캡처 {len(CROPS) - len(left_img)}/{len(CROPS)}장, 문제 {len(PROBLEMS) - len(left_prob)}/{len(PROBLEMS)}개를 썼다")
    if len(have) == 10 and (left_img or left_prob):
        sys.exit("열 편이 다 있는데 빠진 것이 있다: " + ", ".join(left_img + left_prob))


if __name__ == "__main__":
    main(sys.argv[1:])
