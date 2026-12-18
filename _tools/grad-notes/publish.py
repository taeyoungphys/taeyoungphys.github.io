# -*- coding: utf-8 -*-
"""대학원 노트 원고(documents/02_대학원_양자역학/번호_이름_*.md) → 블로그 글(_grad/*.md).

원고가 원본이다. 블로그 쪽 파일은 이 스크립트가 만들므로 직접 고치지 않는다.

    python publish.py ch1-4      1-4편만 검사하고 변환한다
    python publish.py 04 07      여러 편
    python publish.py all        원고가 있는 편을 모두 변환하고, 빠진 그림과 문제를 찾는다

원고 파일의 이름은 「번호_이름_제목.md」이다. 앞의 번호는 읽는 순서이고(01_ch1-1 … 25_ref-2), 00_ 과 90~99_ 의
md(계획서, 옛 계획)는 원고가 아니라서 읽지 않는다 (documents/00_규칙/01_파일_넘버링_규칙.md).
이름은 세 가지이다. 편 번호와 제목은 아래 PARTS 에 적힌 것과 같아야 한다.
    ch1-1 …, 01 … 10    본문. 01 … 10 은 먼저 쓴 열 편(2-3 … 3-5편)이고 주소는 qm-01 … qm-10 그대로이다.
                        이 열 편의 파일에는 실제 편 번호를 쓴다(12_ch2-3_… 는 01 로 읽는다)
    ch1-ex …            장 끝 연습문제. 문제마다 영어 지문, 우리말 지문, 접은 풀이가 차례로 있어야 한다
    ref-1, ref-2        참고 문제. 저장소 밖의 목록(WORDS)에 있는 말이나 그림 파일이 나오면 멈춘다.
                        목록 파일이 없어도 멈춘다 (계획서 22 §6.1)

검사에 하나라도 걸리면 줄 번호를 알리고 아무것도 쓰지 않는다.
변환과 강조·이중 프라임 검사는 학부생용 publish.py 의 함수를 불러 쓴다(그 파일은 고치지 않는다).

연습문제와 참고 문제의 영어 지문은 이름표 없이 인용 블록(>)에 넣고, 바로 아래에 우리말 지문을 이어 쓴다.
변환할 때 이 블록에 {: .note-stmt} 를, 본문의 편 번호(1-7편)에 줄이 갈라지지 않는 표시(.nb)를 붙인다.

아직 없는 편으로 가는 링크는 글자만 남기고 "(준비 중)"을 붙인다.
새 편을 만든 뒤 all 로 다시 돌리면 링크가 살아난다.
"""
import glob, importlib.util, io, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
DRAFTS = os.path.normpath(os.path.join(SITE, "..", "documents", "02_대학원_양자역학"))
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

# 원고 이름 → (편 번호, 제목). 적은 순서가 곧 목차의 순서이다 (계획서 22 §2)
PARTS = {
    "ch1-1": ("1-1", "Stern–Gerlach experiment와 spin state"),
    "ch1-2": ("1-2", "Ket, bra, operator"),
    "ch1-3": ("1-3", "Base ket과 matrix representation"),
    "ch1-4": ("1-4", "Measurement와 spin 1/2"),
    "ch1-5": ("1-5", "Compatible observable과 uncertainty relation"),
    "ch1-6": ("1-6", "Change of basis와 diagonalization"),
    "ch1-7": ("1-7", "Position, momentum, translation"),
    "ch1-8": ("1-8", "Position space와 momentum space의 wave function"),
    "ch1-ex": ("", "Chapter 1 연습문제"),
    "ch2-1": ("2-1", "Time evolution과 Schrödinger equation"),
    "ch2-2": ("2-2", "Schrödinger picture와 Heisenberg picture"),
    "01": ("2-3", "Harmonic oscillator와 ladder operator"),
    "02": ("2-4", "Harmonic oscillator의 time development"),
    "03": ("2-5", "Schrödinger equation과 probability flux"),
    "04": ("2-6", "Free particle과 density of states"),
    "05": ("2-7", "Gauge transformation과 Aharonov–Bohm effect"),
    "ch2-ex": ("", "Chapter 2 연습문제"),
    "06": ("3-1", "Rotation과 angular momentum의 commutation relation"),
    "07": ("3-2", "Spin 1/2와 finite rotation"),
    "08": ("3-3", "SO(3)와 SU(2)"),
    "09": ("3-4", "Angular momentum의 eigenvalue와 matrix element"),
    "10": ("3-5", "Orbital angular momentum과 spherical coordinate"),
    "ch3-ex": ("", "Chapter 3 연습문제"),
    "ref-1": ("", "참고 문제 1"),
    "ref-2": ("", "참고 문제 2"),
}
FIRST_TEN = ["%02d" % i for i in range(1, 11)]
OLD_TEN = {"ch" + PARTS[k][0]: k for k in FIRST_TEN}   # 원고 파일의 ch2-3 → 01

# 장마다 배정된 문제 (계획서 22 §4). 모두 29개이다
PROBLEMS = {
    "ch1-ex": ["1.12", "1.15", "1.23", "1.26", "1.28", "1.32"],
    "ch2-ex": ["2.1", "2.3", "2.5", "2.6", "2.7", "2.8", "2.9", "2.10",
               "2.14", "2.15", "2.24", "2.28", "2.29", "2.35", "2.39", "2.49"],
    "ch3-ex": ["3.2", "3.6", "3.10", "3.19", "3.20", "3.21", "3.22"],
}
# 먼저 쓴 열 편에 풀어 둔 15문제. 장 끝 편으로 옮긴 뒤에도 어딘가에 하나씩 있어야 한다
SOLVED = ["2.14", "2.15", "2.24", "2.28", "2.29", "2.35", "2.39", "2.49"] + PROBLEMS["ch3-ex"]
NO_SOURCE = ("들어가며", "연습문제", "정리")           # 출처 줄이 없어도 되는 소절

# 참고 문제 편에 쓰지 않는 말의 목록. 저장소에는 두지 않고 원고 폴더의 파일에서 읽는다. check_build.py 도 쓴다.
# {"words": [[정규식, 알리는 말], …], "files": 사이트에 없어야 하는 파일 이름의 정규식}
WORDS = os.path.join(DRAFTS, "올리지_않는_말.json")


def load_words():
    """(words, files). 파일이 없거나 비어 있으면 (None, None) 이고, 이때 참고 문제 편은 변환하지 않는다."""
    if not os.path.exists(WORDS):
        return None, None
    data = json.load(io.open(WORDS, encoding="utf-8"))
    return (data.get("words") or None), (data.get("files") or None)


BANNED, BANNED_FILES = load_words()
IMAGES = [
    (r"<img\b|!\[|<image\b|<picture\b|data:image|background-image", "그림을 거는 자리"),
    (r"\.(?:png|jpe?g|gif|webp|bmp|tiff?|heic|svg|pdf)\b", "그림이나 문서 파일의 이름"),
]


def kind(key):
    return "ref" if key.startswith("ref-") else "ex" if key.endswith("-ex") else "body"


def slug(key):
    return "qm-" + key if key.isdigit() else key


def order(key):
    """목차에서 늘어놓는 순서. 1-4편은 104, Chapter 1 연습문제는 190, 참고 문제 1은 901 이다."""
    if kind(key) == "ref":
        return 900 + int(key[4:])
    if kind(key) == "ex":
        return 100 * int(key[2]) + 90
    chapter, n = PARTS[key][0].split("-")
    return 100 * int(chapter) + int(n)


def name_of(key):
    """사람이 읽는 이름. 1-4편, Chapter 1 연습문제."""
    return PARTS[key][0] + "편" if PARTS[key][0] else PARTS[key][1]


def key_of(arg):
    """명령에 적은 이름을 원고 이름으로 바꾼다. 4, 04, qm-04, 2-6 은 모두 04 이다."""
    arg = re.sub(r"^qm-", "", arg)
    arg = arg.zfill(2) if arg.isdigit() else arg
    return next((k for k, (num, _) in PARTS.items() if num == arg), arg)


def banned_problems(text):
    """참고 문제 편에 쓰지 않는 말과 그림을 찾는다. 주석과 front matter 까지 모두 본다."""
    if not BANNED:
        return [(1, "참고 문제에 쓰지 않는 말의 목록이 없다. 이 파일이 있어야 변환한다", WORDS)]
    # SVG 의 좌표 속성 points="1,2 3,4" 는 글이 아니므로 이름만 지운다 (값이 숫자일 때만, 글자 수는 그대로)
    text = re.sub(r'(?<=\s)points(?==\s*"[-\d.,\s]*")', "      ", text)
    return sorted((text.count("\n", 0, m.start()) + 1, "참고 문제에 쓰지 않는다: " + why,
                   text[max(0, m.start() - 12):m.end() + 12].replace("\n", " "))
                  for pat, why in BANNED + IMAGES for m in re.finditer(pat, text, flags=re.I))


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
            (r"--", "홑 $ 안의 -- 는 대시로 바뀐다. S_{-}-S_{-} 처럼 떼어 쓸 것"),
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


def statements(part):
    """문제의 지문. [(자리, 영어 지문, 바로 아래의 우리말 지문), …]. 영어 지문은 출처 줄이 아닌 인용 블록이다."""
    out = []
    for m in re.finditer(r"^>.*(?:\n>.*)*", part, flags=re.M):
        if m.group(0).startswith("> **출처**"):
            continue
        rest = part[m.end():]
        stop = re.search(r"^(?:>|<details|\*\*먼저 읽을 편\.\*\*|---$)", rest, flags=re.M)
        out.append((m.start(), re.sub(r"^> ?", "", m.group(0), flags=re.M).strip(),
                    rest[:stop.start() if stop else len(rest)].strip()))
    return out


def statement_problems(part):
    """지문이 있는지, 영어 다음에 우리말이 오는지 본다."""
    found, why = statements(part), []
    if not found:
        return ["영어 지문(> 인용 블록)이 없다"]
    for at, en, ko in found:
        if re.search(r"[가-힣]", en) or not re.search(r"[A-Za-z]{3}", en):
            why.append("인용 블록이 영어 지문이 아니다")
        if not re.search(r"[가-힣]", ko):
            why.append("영어 지문 바로 아래에 우리말 지문이 없다")
        if "<details" in part[:at] and "</details>" not in part[:at]:
            why.append("영어 지문이 풀이 안에 있다")
    return why


def problem_parts(lines, i):
    """i 번째 줄의 제목부터 다음 제목 앞까지."""
    return re.split(r"^#{2,3} ", "\n".join(lines[i + 1:]), flags=re.M)[0]


def structure_problems(text, key):
    """출처 줄, 문제의 꼴, 토글, 그림을 검사한다 (계획서 §11.3).

    장 끝 연습문제(ex)는 영어 지문과 우리말 지문을 더 보고, 참고 문제(ref)는 출처 줄 대신 쓰지 않는 말과 그림을 본다.
    """
    hits = banned_problems(text) if kind(key) == "ref" else []
    num, want = PARTS[key]
    want = num + " " + want if num else want
    lines = text.split("\n")

    front = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not front:
        return [(1, "첫 줄이 front matter(---)가 아니다", "")]
    for field in ("title", "excerpt", "subject", "order"):
        if not re.search(rf"^{field}:", front.group(1), flags=re.M):
            hits.append((1, f"front matter 에 {field} 가 없다", ""))
    if f'title: "대학원 양자역학 — {want}"' not in front.group(1).split("\n"):
        hits.append((2, f'제목이 "대학원 양자역학 — {want}" 가 아니다', ""))
    if not re.search(rf"^order: {order(key)}$", front.group(1), flags=re.M):
        hits.append((2, f"order 가 {order(key)} 이 아니다", ""))
    if (kind(key) != "body") != bool(re.search(r"^kind: exercise$", front.group(1), flags=re.M)):
        hits.append((2, "kind: exercise 는 연습문제와 참고 문제 편에만, 빠짐없이 적는다", ""))

    def first_after(i):
        return next((l for l in lines[i + 1:] if l.strip()), "")

    if kind(key) != "ref" and "> **이 편의 출처**" not in text:
        hits.append((1, "맨 앞에 '이 편의 출처' 상자가 없다", ""))
    for i, l in enumerate(lines):
        head = re.match(r"(##|###) (.+)", l)
        if not head:
            continue
        name = re.sub(r"[ ★]+$", "", head.group(2))
        needs = (kind(key) != "ref" and head.group(1) == "##" and name not in NO_SOURCE) or name.startswith("Problem")
        if needs and not first_after(i).startswith("> **출처**"):
            hits.append((i + 1, "제목 바로 다음에 출처 줄이 없다", l))
        if name.startswith("Problem"):
            part = problem_parts(lines, i)
            needed = [('<details class="qm-sol" markdown="1">', "풀이 토글이 없다"),
                      ("<summary>풀이</summary>", "<summary>풀이</summary> 가 없다"),
                      ("<svg", "SVG 그림이 없다"),
                      (r"\bbox[", "답에 상자가 없다")]
            if kind(key) == "ex":
                needed += [("\n**먼저 읽을 편.** ", "먼저 읽을 편이 없다")]
                hits += [(i + 1, why, l) for why in statement_problems(part)]
            for need, why in needed:
                if need not in part:
                    hits.append((i + 1, why, l))
            shown = part.split("<details", 1)[0]
            if kind(key) == "ex" and ("<svg" in shown or r"\bbox[" in shown):
                hits.append((i + 1, "그림이나 답이 토글 밖에 있다", l))
            first = statements(part)
            at = [first[0][0] if first else -1, part.find("**먼저 읽을 편.**"), part.find("<details")]
            if kind(key) == "ex" and at != sorted(at):
                hits.append((i + 1, "영어 지문, 우리말 지문, 먼저 읽을 편, 풀이의 순서가 아니다", l))
        if kind(key) == "ref" and name.startswith("문제 "):
            part = problem_parts(lines, i)
            sols = re.findall(r"<summary>(.*?)</summary>", part)
            hits += [(i + 1, why, l) for why in statement_problems(part)]
            if key == "ref-1" and statements(part) and statements(part)[0][0] > part.find("<details"):
                hits.append((i + 1, "영어 지문, 우리말 지문, 풀이의 순서가 아니다", l))
            if key == "ref-1" and sols != ["풀이 1", "풀이 2"]:
                hits.append((i + 1, "풀이 1과 풀이 2가 차례로 접혀 있어야 한다", str(sols)))
            if key == "ref-2" and re.search(r"<details|풀이|준비 중", part):
                hits.append((i + 1, "참고 문제 2에는 풀이나 빈 토글을 두지 않는다", l))

    if kind(key) != "body":
        for m in re.finditer("원문|번역", re.sub(r"<!--.*?-->", blank, text, flags=re.S)):
            hits.append((text.count("\n", 0, m.start()) + 1, "지문에 이름표를 달지 않는다", text[max(0, m.start() - 12):m.end() + 12]))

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

    found = re.findall(r"^### Problem (\S+)", text, flags=re.M)
    if kind(key) == "ex" and found != PROBLEMS[key]:
        hits.append((1, "배정된 문제가 차례대로 모두 있지 않다", str(found)))

    i = text.find("\n## 정리")
    if i < 0:
        if kind(key) == "body":
            hits.append((1, "'## 정리' 가 없다", ""))
    elif r"\bbox[" in text[i:]:
        hits.append((text.count("\n", 0, i) + 2, "정리에는 상자를 쓰지 않는다", ""))
    return sorted(hits)


LINK = re.compile(r"\[([^\]\n]+)\]\(" + re.escape(BASE) + r"([^/)\s]+)/(?:#[^)\s]*)?\)")


def link_problems(text):
    """목차에 없는 편으로 가는 링크와, 글자에 적은 편 번호가 주소와 다른 링크를 찾는다."""
    names, hits = {slug(k): k for k in PARTS}, []
    for m in LINK.finditer(text):
        key, shown = names.get(m.group(2)), re.match(r"\d-\d", m.group(1))
        if key is None:
            why = "목차에 없는 편으로 가는 링크"
        elif shown and shown.group(0) != PARTS[key][0]:
            why = "편 번호와 주소가 다른 링크"
        else:
            continue
        hits.append((text.count("\n", 0, m.start()) + 1, why, m.group(0)))
    body = re.sub(r"<svg.*?</svg>", blank, text, flags=re.S)
    for m in re.finditer(r"(?<![\d.\-])(?:0[1-9]|10)편", body):
        hits.append((text.count("\n", 0, m.start()) + 1, "예전 편 번호", body[m.start() - 10:m.end() + 10]))
    return hits


def links(text, existing):
    """아직 없는 편으로 가는 링크를 글자로 바꾼다."""
    return LINK.sub(lambda m: m.group(0) if m.group(2) in existing else m.group(1) + " (준비 중)", text)


# 편 번호를 묶을 때 건드리지 않는 곳: front matter, 제목 줄, 주석, 그림, 수식, 코드, 태그, 링크 주소, {: …}
KEEP = re.compile(r"\A---\n.*?\n---\n|^#{1,6} [^\n]*|<!--.*?-->|<svg\b.*?</svg>|\$\$.*?\$\$|(?<![\\$])\$[^$\n]+?\$"
                  r"|```.*?```|`[^`\n]+`|<[^>]+>|\]\([^)\n]*\)|\{:[^}\n]*\}", flags=re.S | re.M)
PART_NO = re.compile(r"(?<![\w.\-–])\d-\d편|(?<=\[)\d-\d(?= )")


def glue_numbers(text):
    """1-7편, [1-2 Ket, …] 의 편 번호가 붙임표에서 줄이 갈라지지 않게 묶는다. 글자와 글꼴은 바뀌지 않는다."""
    glue = lambda s: PART_NO.sub(r'<span class="nb">\g<0></span>', s)
    out, at = [], 0
    for m in KEEP.finditer(text):
        out += [glue(text[at:m.start()]), m.group(0)]
        at = m.end()
    return "".join(out + [glue(text[at:])])


def mark_statements(text):
    """표시가 없는 인용 블록(영어 지문)에 옅은 판의 표시를 붙인다. 출처와 정의에는 이미 표시가 있다."""
    return re.sub(r"^>.*(?:\n>.*)*(?=\n(?!\{:|>))", r"\g<0>\n{: .note-stmt}", text, flags=re.M)


def manuscripts(folder):
    """폴더의 원고 (파일, 번호를 뗀 이름). 이름은 「번호_이름_제목.md」이다.
    번호 00 과 90~99 의 md 는 계획서와 참고 문서라 읽지 않는다. 번호가 없는 md 가 있으면 멈춘다."""
    out = []
    for p in sorted(glob.glob(os.path.join(folder, "*_*.md"))):
        m = re.match(r"(\d\d)_(.+)", unicodedata.normalize("NFC", os.path.basename(p)))
        if not m:
            sys.exit(f"번호가 없는 원고이다 (documents/00_규칙/01_파일_넘버링_규칙.md): {p}")
        if m.group(1) == "00" or m.group(1) >= "90":
            continue
        out.append((p, m.group(2)))
    return out


def drafts():
    """원고 이름 → 파일. PARTS 에 없는 이름의 파일은 읽지 않는다."""
    found = {}
    for p, name in manuscripts(DRAFTS):
        key = name.split("_", 1)[0]
        key = OLD_TEN.get(key, key)
        if key not in PARTS:
            sys.exit(f"목차에 없는 이름의 원고이다: {p}")
        if key in found:
            sys.exit(f"{name_of(key)} 원고가 둘이다: {found[key]}, {p}")
        found[key] = p
    return {k: found[k] for k in PARTS if k in found}


def check(text, key):
    return sorted(math_problems(text) + structure_problems(text, key) + link_problems(text))


def main(args):
    if not args:
        sys.exit(__doc__)
    have = drafts()
    todo = list(have) if args == ["all"] else [key_of(a) for a in args]
    missing = [n for n in todo if n not in have]
    if missing:
        sys.exit("원고가 없다: " + ", ".join(missing))

    texts, bad = {}, False
    for key in todo:
        text = texts[key] = io.open(have[key], encoding="utf-8").read().replace("\r\n", "\n")
        hits = check(text, key)
        if kind(key) == "ref":                              # 파일 이름도 본다. 변환한 글의 주석에 들어간다
            hits += [(0, why, os.path.basename(have[key])) for _, why, _ in banned_problems(
                re.sub(r"\.md$", "", unicodedata.normalize("NFC", os.path.basename(have[key]))).replace("_", " "))]
        for line, why, snip in hits:
            bad = True
            print(f"{name_of(key)} {line}줄: {why}\n      …{snip}…")
    if bad:
        sys.exit("원고를 고친 뒤 다시 실행할 것. 아무것도 쓰지 않았다")

    os.makedirs(OUT, exist_ok=True)
    existing = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(OUT, "*.md"))} | {slug(k) for k in todo}
    for key in todo:
        # Mac 의 파일 이름은 한글이 자모로 풀려 있을 수 있다. 컴퓨터마다 결과가 달라지지 않게 모아 쓴다
        out = ugrad.convert(links(texts[key], existing), "documents/02_대학원_양자역학/"
                            + unicodedata.normalize("NFC", os.path.basename(have[key])))
        out = glue_numbers(mark_statements(out) if kind(key) != "body" else out)
        path = os.path.join(OUT, slug(key) + ".md")
        io.open(path, "w", encoding="utf-8", newline="\n").write(out)
        print("→", os.path.relpath(path, SITE), f"({len(out.splitlines())}줄)")

    whole = "\n".join(io.open(p, encoding="utf-8").read() for p in have.values())
    used = set(re.findall(re.escape(IMG) + r"([\w-]+)\.png", whole))
    done = re.findall(r"^### Problem (\d\.\d+)", whole, flags=re.M)
    every = sum(PROBLEMS.values(), [])
    twice = sorted({p for p in done if done.count(p) > 1})
    # 아직 쓰지 않은 본문의 캡처와 문제는 빠진 것으로 보지 않는다
    left_img = [n for n in CROPS if n not in used and (n[1:3] > "08" or all(k in have for k in PARTS if k[:2] == "ch"))]
    left_prob = [p for p in every if p not in done and (p in SOLVED or any(p in PROBLEMS[k] for k in have if k in PROBLEMS))]
    print(f"캡처 {len(used & set(CROPS))}/{len(CROPS)}장, 문제 {len(set(done))}/{len(every)}개를 썼다")
    if twice:
        sys.exit("두 편에 겹쳐 있는 문제: " + ", ".join(twice))
    if all(k in have for k in FIRST_TEN) and (left_img or left_prob):
        sys.exit("빠진 것이 있다: " + ", ".join(left_img + left_prob))


if __name__ == "__main__":
    main(sys.argv[1:])
