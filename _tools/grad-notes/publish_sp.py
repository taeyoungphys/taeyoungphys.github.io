# -*- coding: utf-8 -*-
"""대학원 고체물리 원고(documents/03_대학원_고체물리/번호_이름_*.md) → 블로그 글(_grad/sp-*.md).

원고가 원본이다. 블로그 쪽 파일은 이 스크립트가 만들므로 직접 고치지 않는다.

    python3 publish_sp.py all            원고가 있는 편을 모두 검사하고 변환한다
    python3 publish_sp.py ch4-1 ch2-ex   몇 편만
    python3 publish_sp.py --check all    검사만 하고 쓰지 않는다
    --drafts 폴더                        원고 폴더. 생략하면 저장소 옆의 documents/03_대학원_고체물리

원고 파일의 이름은 「번호_이름_제목.md」이고(10_ch4-1_…), 번호는 PARTS 의 자리이다. 00_ 과 90~99_ 의 md 는 원고가 아니라서
읽지 않는다 (documents/00_규칙/01_파일_넘버링_규칙.md). 이름은 ch4-1, ch2-ex, ref1-4 꼴이다. 글의 주소는 sp-4-1, sp-2-ex, sp-ref-1 이다.
참고 문제는 문제마다 원고를 따로 쓸 수 있다(ref1-4 는 참고 문제 1의 4번). 지금은 한 편에 원고가 하나일 때만 변환한다.
편 번호와 제목은 아래 PARTS 와 같아야 하고, PARTS 는 _pages/grad-sp.md 의 목차와 같아야 한다(check_build_sp.py 가 본다).

멈추는 검사(하나라도 걸리면 아무것도 쓰지 않는다)
  - 빌드를 멈추거나 화면을 깨는 것: {{ {% , 짝이 맞지 않는 <details>, markdown="1" 이 없는 토글
  - 올리지 않는 말: 대학원 양자역학의 목록(documents/02_대학원_양자역학/올리지_않는_말.json, 저장소 밖)을 참고 문제 편에 쓴다.
    목록 파일이 없으면 참고 문제 편은 변환하지 않는다. 과제 편과 참고 문제 편에는 지문의 이름표(원문, 번역)도 쓰지 않는다
  - 그림을 거는 자리(<img, 그림 파일 이름). 그림은 원고에 들어 있는 SVG 만 쓴다
  - 제목, 목차에 없는 편으로 가는 링크, 편 번호와 주소가 다른 링크

알리기만 하는 검사: 수식 표기(대학원 양자역학 publish.py 의 math_problems), 아직 SVG 가 없는 그림 표식, 캡션의 출처 표시,
그림 번호의 차례. 쓰다가 멈춘 편도 그대로 올릴 수 있게 하려는 것이다.

바꾸는 것: 집필용 주석을 지우고, 출처 상자와 과제·참고 문제의 지문에 모양 표시를 붙이고, 편 번호에 줄이 갈라지지 않는 표시를
붙인다(대학원 양자역학과 같은 함수). front matter 의 order 와 kind 는 PARTS 의 차례로 다시 적는다.
아직 없는 편으로 가는 링크는 글자만 남기고 "(준비 중)"을 붙인다. 새 편을 만든 뒤 all 로 다시 돌리면 링크가 살아난다.
"""
import glob, io, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(SITE, "_grad")
BASE = "/g/lphr6svo0euh/"
SUBJECT = "대학원 고체물리"

sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import publish as gqm  # noqa: E402  대학원 양자역학 도구. 함수만 빌려 쓰고 고치지 않는다

ugrad = gqm.ugrad

# 편 이름 → (편 번호, 제목). 적은 순서가 곧 목차의 순서이다 (계획서 23 §2). 모두 31편
PARTS = {
    "ch1-1": ("1-1", "Symmetry와 2차원 lattice"),
    "ch1-2": ("1-2", "Point group과 space group"),
    "ch1-3": ("1-3", "Miller index와 대표적인 결정 구조"),
    "ch1-ex": ("", "Chapter 1 과제"),
    "ch2-1": ("2-1", "Bragg law, reciprocal lattice, Brillouin zone"),
    "ch2-2": ("2-2", "Laue condition과 structure factor"),
    "ch2-ex": ("", "Chapter 2 과제"),
    "ch3-1": ("3-1", "Inert gas와 van der Waals–London interaction"),
    "ch3-2": ("3-2", "Ionic, covalent, metallic bonding"),
    "ch4-1": ("4-1", "Harmonic approximation과 monatomic chain"),
    "ch4-2": ("4-2", "Diatomic chain과 phonon의 양자화"),
    "ch4-3": ("4-3", "Kohn anomaly와 Fermi surface"),
    "ch4-4": ("4-4", "Γ점의 phonon과 IR, Raman"),
    "ch4-ex": ("", "Chapter 4 과제"),
    "ch5-1": ("5-1", "Heat capacity와 Planck distribution"),
    "ch5-2": ("5-2", "Density of states와 van Hove singularity"),
    "ch5-3": ("5-3", "Debye model과 Einstein model"),
    "ch5-4": ("5-4", "Thermal conductivity와 anharmonic effect"),
    "ch6-1": ("6-1", "Fermi sphere와 density of states"),
    "ch6-2": ("6-2", "Electron heat capacity"),
    "ch6-3": ("6-3", "Drude conductivity와 Hall effect"),
    "ch6-ex": ("", "Chapter 6 과제"),
    "ch7-1": ("7-1", "Bloch function과 zone scheme"),
    "ch7-2": ("7-2", "Band gap의 기원, metal과 insulator"),
    "ch7-ex": ("", "Chapter 7 과제"),
    "ch8-1": ("8-1", "Zone folding과 Fermi surface"),
    "ch8-2": ("8-2", "Wannier function과 tight binding"),
    "ch8-3": ("8-3", "H₂의 bonding과 antibonding"),
    "ch8-4": ("8-4", "Hole, effective mass, Bloch oscillation"),
    "ref-1": ("", "참고 문제 1"),
    "ref-2": ("", "참고 문제 2"),
}


def kind(key):
    return "ref" if key.startswith("ref-") else "ex" if key.endswith("-ex") else "body"


def slug(key):
    """ch4-1 → sp-4-1, ch2-ex → sp-2-ex, ref-1 → sp-ref-1."""
    return "sp-" + (key if kind(key) == "ref" else key[2:])


def order(key):
    """목차에서 늘어놓는 순서. 4-1편은 401, Chapter 2 과제는 290, 참고 문제 1은 901 이다."""
    if kind(key) == "ref":
        return 900 + int(key[4:])
    if kind(key) == "ex":
        return 100 * int(key[2]) + 90
    chapter, n = PARTS[key][0].split("-")
    return 100 * int(chapter) + int(n)


def name_of(key):
    return PARTS[key][0] + "편" if PARTS[key][0] else PARTS[key][1]


def key_of(arg):
    """명령에 적은 이름을 편 이름으로 바꾼다. 4-1, ch4-1, sp-4-1, ref1-4, sp-ref-1 은 모두 받는다."""
    arg = re.sub(r"^sp-", "", arg)
    m = re.fullmatch(r"ref-?(\d)(?:-\d+)?", arg)
    if m:
        return "ref-" + m.group(1)
    if re.fullmatch(r"\d-(?:\d|ex)", arg):
        return "ch" + arg
    return arg


def drafts(folder):
    """편 이름 → 원고 파일. PARTS 에 없는 이름이거나 한 편에 원고가 둘이면 멈춘다."""
    found = {}
    for p, name in gqm.manuscripts(folder):
        key = key_of(name.split("_", 1)[0])
        if key not in PARTS:
            sys.exit(f"목차에 없는 이름의 원고이다: {p}")
        if key in found:
            sys.exit(f"{name_of(key)} 원고가 둘이다 (참고 문제를 문제마다 나눈 원고는 아직 합치지 못한다): {found[key]}, {p}")
        found[key] = p
    return {k: found[k] for k in PARTS if k in found}


def words_file(folder):
    """올리지 않는 말의 목록. 대학원 양자역학의 것을 같이 쓴다. 저장소 밖(원고 폴더 옆)에 있다."""
    return os.path.join(os.path.dirname(folder), "02_대학원_양자역학", "올리지_않는_말.json")


def load_words(folder):
    p = words_file(folder)
    return (json.load(io.open(p, encoding="utf-8")).get("words") or None) if os.path.exists(p) else None


def at(text, i):
    return text.count("\n", 0, i) + 1


def hard_problems(text, key, words):
    """멈추는 검사. [(줄, 까닭, 앞뒤 글)]."""
    hits = []
    num, want = PARTS[key]
    want = (num + " " + want).strip()
    front = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not front:
        return [(1, "첫 줄이 front matter(---)가 아니다", "")]
    for field in ("title", "excerpt", "subject"):
        if not re.search(rf"^{field}:", front.group(1), flags=re.M):
            hits.append((1, f"front matter 에 {field} 가 없다", ""))
    if f'title: "{SUBJECT} — {want}"' not in front.group(1).split("\n"):
        hits.append((2, f'제목이 "{SUBJECT} — {want}" 가 아니다', ""))
    if f'subject: "{SUBJECT}"' not in front.group(1).split("\n"):
        hits.append((4, f'subject 가 "{SUBJECT}" 가 아니다', ""))
    for m in re.finditer(r"\{\{|\{%", text):
        hits.append((at(text, m.start()), "{{ 나 {% 는 Liquid 가 읽어 빌드가 멈춘다", text[m.start():m.start() + 30]))
    n_open, n_close = len(re.findall(r"<details\b", text)), text.count("</details>")
    if n_open != n_close:
        hits.append((1, f"<details> {n_open}개, </details> {n_close}개", ""))
    for m in re.finditer(r"<details\b[^>]*>", text):
        if 'markdown="1"' not in m.group(0):
            hits.append((at(text, m.start()), 'markdown="1" 이 없는 토글', m.group(0)))
    plain = re.sub(r"<!--.*?-->", gqm.blank, text, flags=re.S)
    for pat, why in gqm.IMAGES:
        for m in re.finditer(pat, plain, flags=re.I):
            hits.append((at(text, m.start()), "그림은 원고 안의 SVG 만 쓴다: " + why, plain[max(0, m.start() - 12):m.end() + 12]))
    if kind(key) == "ref":
        if not words:
            hits.append((1, "참고 문제에 쓰지 않는 말의 목록이 없다. 원고 폴더 옆의 02_대학원_양자역학/올리지_않는_말.json 이 있어야 변환한다", ""))
        else:
            t = re.sub(r'(?<=\s)points(?==\s*"[-\d.,\s]*")', "      ", text)
            for pat, why in words:
                for m in re.finditer(pat, t, flags=re.I):
                    hits.append((at(text, m.start()), "참고 문제에 쓰지 않는다: " + why, t[max(0, m.start() - 12):m.end() + 12]))
    if kind(key) != "body":
        for m in re.finditer("원문|번역", plain):
            hits.append((at(text, m.start()), "지문에 이름표를 달지 않는다", plain[max(0, m.start() - 12):m.end() + 12]))
    hits += link_problems(text)
    return sorted(hits)


def soft_problems(text):
    """알리기만 하는 검사."""
    hits = gqm.math_problems(text)
    for m in re.finditer(r"<figure>.*?</figure>", text, flags=re.S):
        cap = re.search(r"<figcaption>(.*?)</figcaption>", m.group(0), flags=re.S)
        if not cap or not re.search(r"\((?:출처: [^()]+|[^()]*그림[^()]*)\)\s*$", cap.group(1), flags=re.S):
            hits.append((at(text, m.start()), "캡션이 (출처: …) 나 (… 그림) 으로 끝나지 않는다", (cap.group(1) if cap else "")[-40:]))
    nums = [int(n) for n in re.findall(r"<figcaption><b>그림 (\d+)\.</b>", text)]
    if nums != list(range(1, len(nums) + 1)):
        hits.append((1, "그림 번호가 차례대로가 아니다", str(nums)))
    for m in re.finditer(r"<!-- fig:(\S+) -->\s*<!-- /fig:\1 -->", text):
        hits.append((at(text, m.start()), "SVG 가 아직 들어가지 않은 그림 표식", m.group(1)))
    return sorted(hits)


LINK = re.compile(r"\[([^\]\n]+)\]\(" + re.escape(BASE) + r"([^/)\s]+)/(?:#[^)\s]*)?\)")


def link_problems(text):
    """목차에 없는 곳으로 가는 숨은 주소의 링크와, 글자에 적은 편 번호가 주소와 다른 링크."""
    names, hits = {slug(k): k for k in PARTS}, []
    for m in LINK.finditer(text):
        if m.group(2) == "sp":
            continue
        key, shown = names.get(m.group(2)), re.match(r"\d-\d", m.group(1))
        if key is None:
            why = "목차에 없는 편으로 가는 링크"
        elif shown and shown.group(0) != PARTS[key][0]:
            why = "편 번호와 주소가 다른 링크"
        else:
            continue
        hits.append((at(text, m.start()), why, m.group(0)))
    return hits


def links(text, existing):
    """아직 없는 편으로 가는 링크를 글자로 바꾼다. 목차(sp/)로 가는 링크는 그대로 둔다."""
    return LINK.sub(lambda m: m.group(0) if m.group(2) in existing | {"sp"} else m.group(1) + " (준비 중)", text)


def front_matter(out, key):
    """order 와 kind 를 PARTS 의 차례로 다시 적는다. 과제와 참고 문제는 kind: exercise 이다 (대학원 양자역학과 같다)."""
    m = re.match(r"---\n(.*?)\n---\n", out, flags=re.S)
    lines = [l for l in m.group(1).split("\n") if not re.match(r"(?:order|kind):", l)]
    lines.append(f"order: {order(key)}")
    if kind(key) != "body":
        lines.append("kind: exercise")
    return "---\n" + "\n".join(lines) + "\n---\n" + out[m.end():]


def main(argv):
    args, folder, only_check = [], os.path.normpath(os.path.join(SITE, "..", "documents", "03_대학원_고체물리")), False
    it = iter(argv)
    for a in it:
        if a == "--drafts":
            folder = os.path.abspath(next(it))
        elif a == "--check":
            only_check = True
        else:
            args.append(a)
    if not args:
        sys.exit(__doc__)
    have = drafts(folder)
    todo = list(have) if args == ["all"] else [key_of(a) for a in args]
    missing = [n for n in todo if n not in have]
    if missing:
        sys.exit("원고가 없다: " + ", ".join(missing))

    words = load_words(folder)
    texts, bad = {}, False
    for key in todo:
        text = texts[key] = io.open(have[key], encoding="utf-8").read().replace("\r\n", "\n")
        fname = unicodedata.normalize("NFC", os.path.basename(have[key]))
        hard = hard_problems(text, key, words)
        if kind(key) == "ref" and words:                   # 파일 이름도 본다. 변환한 글의 주석에 들어간다
            hard += [(0, "파일 이름: " + why, fname) for pat, why in words
                     if re.search(pat, re.sub(r"\.md$", "", fname).replace("_", " "), flags=re.I)]
        for line, why, snip in hard:
            bad = True
            print(f"{name_of(key)} {line}줄: [멈춤] {why}\n      …{snip}…")
        for line, why, snip in soft_problems(text):
            print(f"{name_of(key)} {line}줄: [주의] {why}\n      …{snip}…")
    if bad:
        sys.exit("원고를 고친 뒤 다시 실행할 것. 아무것도 쓰지 않았다")
    if only_check:
        print("검사만 했다")
        return

    ugrad.NOTICE = "<!-- 원고 {src} 에서 _tools/grad-notes/publish_sp.py 로 만든 파일. 여기서 고치지 말 것 -->"
    os.makedirs(OUT, exist_ok=True)
    existing = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(OUT, "sp-*.md"))} | {slug(k) for k in todo}
    for key in todo:
        src = "documents/03_대학원_고체물리/" + unicodedata.normalize("NFC", os.path.basename(have[key]))
        out = ugrad.convert(links(texts[key], existing), src)
        out = gqm.glue_numbers(gqm.mark_statements(out) if kind(key) != "body" else out)
        out = front_matter(out, key)
        path = os.path.join(OUT, slug(key) + ".md")
        io.open(path, "w", encoding="utf-8", newline="\n").write(out)
        print("→", os.path.relpath(path, SITE), f"({len(out.splitlines())}줄)")
    left = [name_of(k) for k in PARTS if k not in have]
    print(f"{len(have)}/{len(PARTS)}편의 원고가 있다. 없는 편: " + ", ".join(left))


if __name__ == "__main__":
    main(sys.argv[1:])
