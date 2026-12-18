# -*- coding: utf-8 -*-
"""빌드한 사이트에서 대학원 고체물리 노트가 제대로 숨었는지, 깨진 곳이 없는지 본다.

    python3 check_build_sp.py 빌드한폴더        (생략하면 저장소의 _site)

check_build.py(대학원 양자역학)와 같은 것을 고체물리의 글(/g/…/sp-*/)과 목차(/g/…/sp/)에 대해 본다.
  1. 숨은 주소와 노트 제목이 사이트맵, 피드, robots.txt, 내부 검색 색인, 다른 페이지에 나오지 않는다
     (적어도 되는 곳은 숨은 폴더와 통합 목차뿐이다)
  2. 고체물리의 모든 페이지에 noindex 태그가 있다
  3. 수식 안에 태그가 끼어든 곳이 없고, 링크가 사이트 안의 있는 파일과 제목을 가리킨다
  4. 목차가 publish_sp.py 의 PARTS 와 같고, 있는 편은 모두 링크이며 없는 편은 링크가 아니다
  5. 참고 문제 편에 쓰지 않는 말이 없다 (목록은 publish_sp.py 와 같은 파일. 없으면 이 검사를 건너뛰었다고 알린다)
  6. 그림 파일(<img>)을 쓰지 않는다
"""
import html, os, re, sys
from urllib.parse import unquote

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from publish_sp import PARTS, SUBJECT, kind, load_words, slug  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--drafts")]
OUT = args[0] if args else os.path.join(HERE, "..", "..", "_site")
DRAFTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "documents", "03_대학원_고체물리"))
for a in sys.argv[1:]:
    if a.startswith("--drafts="):
        DRAFTS = a.split("=", 1)[1]
SECRET, ALL_NOTES = "lphr6svo0euh", "ukc20n06az2u"
TEXT = (".html", ".js", ".xml", ".json", ".css", ".txt", ".map")
bad = []


def read(rel):
    return open(os.path.join(OUT, rel), encoding="utf-8", errors="replace").read()


files = sorted(os.path.relpath(os.path.join(r, f), OUT) for r, _, fs in os.walk(OUT) for f in fs)
root = os.path.join("g", SECRET)
mine = [f for f in files if re.match(re.escape(root + os.sep) + r"sp(?:-[^/]+)?" + re.escape(os.sep), f)]
if not mine:
    sys.exit("고체물리의 숨은 페이지가 없다. 빌드가 되었는지 볼 것: " + OUT)
all_notes = os.path.join("n", ALL_NOTES, "index.html")
print("살펴본 파일:", sum(f.endswith(TEXT) for f in files), "개, 고체물리 페이지", len(mine), "개")

for f in files:
    inside = f == all_notes or f.startswith(root + os.sep) or f.startswith(os.path.join("assets", "g", SECRET) + os.sep)
    if not inside and f.endswith(TEXT):
        t = read(f)
        for w in (SECRET, SUBJECT, "/sp-"):
            if w in t and (w != "/sp-" or SECRET in t):
                bad.append("숨은 주소나 제목이 새어 나갔다: %s (%s)" % (f, w))

names = {slug(k): k for k in PARTS}
ids = {f: set(re.findall(r'\bid="([^"]+)"', read(f))) for f in files if f.startswith(root + os.sep) and f.endswith("index.html")}
words = load_words(DRAFTS)
if not words:
    print("주의: 쓰지 않는 말의 목록이 없어 참고 문제의 말 검사를 건너뛰었다")


def check_contents(f, body):
    rows = re.findall(r"<li>(.*?)</li>", "".join(re.findall(r'<ul class="ugrad-list">.*?</ul>', body, flags=re.S)), flags=re.S)
    want = [(num + " " + title).strip() for num, title in PARTS.values()]
    shown = []
    for row in rows:
        row = re.sub(r'<span class="ugrad-list__excerpt">.*?</span>', "", row, flags=re.S)
        link = re.search(r'href="/g/%s/([^"/]+)/"' % SECRET, row)
        text = html.unescape(re.sub(r"<[^>]+>", "", row)).strip()
        waiting = text.endswith(" (준비 중)")
        shown.append(text[:-len(" (준비 중)")] if waiting else text)
        key = list(PARTS)[want.index(shown[-1])] if shown[-1] in want else None
        if key is None:
            continue
        there = os.path.join(root, slug(key), "index.html") in files
        if there != bool(link) or there == waiting or (link and link.group(1) != slug(key)):
            bad.append("%s: 목차의 링크가 맞지 않는다: %s" % (f, text))
    if shown != want:
        bad.append("%s: 목차가 PARTS 와 다르다: %s" % (f, sorted(set(shown) ^ set(want)) or "차례가 다르다"))
    return shown


for f in mine:
    if not f.endswith("index.html"):
        bad.append("숨은 폴더에 다른 파일이 있다: " + f)
        continue
    page = read(f)
    robots = re.findall(r'<meta name="robots" content="([^"]*)"', page)
    if not any("noindex" in r for r in robots):
        bad.append("noindex 태그가 없다: " + f)
    i = page.find('<section class="page__content')
    j = page.find('<footer class="page__meta"', i)
    if i < 0 or j < 0:
        bad.append("본문을 찾지 못해 안을 보지 못했다: " + f)
        continue
    body = page[i:j]
    part = f.split(os.sep)[2]
    if part == "sp":
        shown = check_contents(f, body)
    elif part not in names:
        bad.append("목차에 없는 편이다: " + f)
    elif kind(names[part]) == "ref" and words:
        title = re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)
        text = re.sub(r'(?<=\s)points(?==\s*"[-\d.,\s]*")', "      ", html.unescape(title + "\n" + body))
        for pat, why in words:
            for m in re.finditer(pat, text, flags=re.I):
                bad.append("%s: 참고 문제에 쓰지 않는다: %s: …%s…" % (f, why, text[max(0, m.start() - 12):m.end() + 12]))
    for url, frag in set(re.findall(r'href="(/g/[^"#?]*|)#([^"]+)"', body)):
        there = os.path.join(url.strip("/"), "index.html") if url else f
        if unquote(frag) not in ids.get(there, ()):
            bad.append("%s: 없는 제목으로 가는 링크: %s#%s" % (f, url, unquote(frag)))
    plain = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
    for m in re.finditer(r"(?<![\\$])\$([^$\n]+?)\$|\\\((.+?)\\\)|\\\[(.+?)\\\]", plain, flags=re.S):
        tex = next(g for g in m.groups() if g)
        if re.search(r"</?[a-z]+[ >]", tex):
            bad.append("%s: 수식 안에 태그가 있다: %s" % (f, html.unescape(tex)[:60]))
    if "<img " in body:
        bad.append("%s: 그림 파일을 쓴다" % f)
    for url in sorted(set(re.findall(r'(?:href|src)="(/(?!/)[^"#?]*)', page))):
        target = os.path.join(OUT, unquote(url).strip("/"))
        if not (os.path.isfile(target) or os.path.isfile(target + ".html")
                or os.path.isfile(os.path.join(target, "index.html"))):
            bad.append("%s: 없는 곳으로 가는 링크: %s" % (f, url))
    print("%-34s robots=%s  SVG %d  토글 %d  표 %d" % (
        f, robots, body.count("<svg"), body.count("<details"), body.count("<table")))

if all_notes in files and "/g/%s/sp/" % SECRET not in read(all_notes):
    bad.append("통합 목차에 고체물리 카드가 없다")
print("\n문제 없음" if not bad else "\n고칠 곳 %d개\n  " % len(bad) + "\n  ".join(bad))
sys.exit(bool(bad))
