# -*- coding: utf-8 -*-
"""빌드한 사이트에서 대학원 노트가 제대로 숨었는지, 깨진 곳이 없는지 본다 (계획서 §11.4).

    python check_build.py 빌드한폴더        (생략하면 저장소의 _site)

  1. 숨은 주소와 노트 제목이 사이트맵, 피드, robots.txt, 내부 검색 색인, 다른 페이지에 나오지 않는다
  2. /g/ 안의 모든 페이지에 noindex 태그가 있다
  3. 숨은 폴더 안에 HTML 이 아닌 파일이 섞이지 않았다 (PDF 가 있으면 사이트맵에 실린다)
  4. 수식 안에 태그가 끼어들거나 그림 파일이 빠진 곳이 없다
  5. 링크와 스타일이 이 사이트 안의 있는 파일을 가리키고, #으로 가리킨 제목이 그 글에 있다
  6. 목차가 publish.py 의 PARTS 와 같고, 있는 편은 모두 링크이며 없는 편은 링크가 아니다
  7. 참고 문제 편에 쓰지 않는 말과 그림이 없고, 사이트 어디에도 올리지 않을 파일이 없다 (목록은 publish.py 의 WORDS)

숨은 주소를 적어도 되는 곳은 /g/ 밖에 통합 목차(ALL_NOTES) 한 쪽뿐이다. 그쪽도 주소를 아는 사람만 열 수 있어야
하므로 noindex 태그가 있는지, 그 주소가 다른 곳에 나오지 않는지를 함께 본다.

로컬에서는 JEKYLL_ENV=production 을 주지 않는다. github-pages 가 모든 주소 앞에 /pages/사용자이름 을 붙여
로컬에서 스타일과 링크가 모두 끊긴다. 실제 배포에는 생기지 않는 문제이다.
"""
import html, os, re, sys, unicodedata
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from publish import BANNED_FILES, PARTS, WORDS, banned_problems, kind, slug  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "_site")
SECRET, TITLE = "lphr6svo0euh", "대학원 양자역학"
ALL_NOTES = "ukc20n06az2u"
TEXT = (".html", ".js", ".xml", ".json", ".css", ".txt", ".map")
bad = []


def read(rel):
    return open(os.path.join(OUT, rel), encoding="utf-8", errors="replace").read()


files = sorted(os.path.relpath(os.path.join(r, f), OUT) for r, _, fs in os.walk(OUT) for f in fs)
hidden = [f for f in files if f.startswith(os.path.join("g", SECRET) + os.sep)]
if not hidden:
    sys.exit("숨은 폴더가 없다. 빌드가 되었는지 볼 것: " + OUT)

for must in ("sitemap.xml", "feed.xml", "robots.txt"):
    if must not in files:
        bad.append(must + " 이 없다")
if not BANNED_FILES:
    bad.append("올리지 않을 파일의 목록이 없다: " + WORDS)
index = [f for f in files if "lunr" in f and f.endswith(".js")]
print("살펴본 파일:", sum(f.endswith(TEXT) for f in files), "개 (검색 색인", len(index), "개 포함)")
all_notes = os.path.join("n", ALL_NOTES, "index.html")
if all_notes in files and not re.search(r'<meta name="robots" content="[^"]*noindex', read(all_notes)):
    bad.append("통합 목차에 noindex 태그가 없다: " + all_notes)
for f in files:
    if f != all_notes and (ALL_NOTES in f or (f.endswith(TEXT) and ALL_NOTES in read(f))):
        bad.append("통합 목차의 주소가 새어 나갔다: " + f)
    if BANNED_FILES and re.search(BANNED_FILES, unicodedata.normalize("NFC", f), flags=re.I):
        bad.append("올리면 안 되는 파일: " + f)
    inside = f == all_notes or f in hidden or f.startswith(os.path.join("assets", "g", SECRET) + os.sep)
    if not inside and (SECRET in f or (f.endswith(TEXT) and any(w in read(f) for w in (SECRET, TITLE)))):
        bad.append("숨은 주소나 제목이 새어 나갔다: " + f)

names = {slug(k): k for k in PARTS}
ids = {f: set(re.findall(r'\bid="([^"]+)"', read(f))) for f in hidden if f.endswith("index.html")}


def check_contents(f, body):
    """목차의 줄이 PARTS 와 차례까지 같은지, 있는 편만 링크인지 본다."""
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
        there = os.path.join("g", SECRET, slug(key), "index.html") in files
        if there != bool(link) or there == waiting or (link and link.group(1) != slug(key)):
            bad.append("%s: 목차의 링크가 맞지 않는다: %s" % (f, text))
    if shown != want:
        bad.append("%s: 목차가 PARTS 와 다르다: %s" % (f, sorted(set(shown) ^ set(want)) or "차례가 다르다"))


for f in hidden:
    if re.match(r"sp(?:-[^/]+)?$", f.split(os.sep)[2]): continue  # 대학원 고체물리(sp, sp-*)는 check_build_sp.py 가 본다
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
    if part == "index.html":
        check_contents(f, body)
    elif part not in names:
        bad.append("목차에 없는 편이다: " + f)
    elif kind(names[part]) == "ref":
        # 테마가 넣는 부분(목차 상자, 홑 아이콘)이 아니라 글의 제목과 본문만 본다
        title = re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)
        for line, why, snip in banned_problems(html.unescape(title + "\n" + body)):
            bad.append("%s: %s: …%s…" % (f, why, snip))
    for url, frag in set(re.findall(r'href="(/g/[^"#?]*|)#([^"]+)"', body)):
        there = os.path.join(url.strip("/"), "index.html") if url else f
        if unquote(frag) not in ids.get(there, ()):
            bad.append("%s: 없는 제목으로 가는 링크: %s#%s" % (f, url, unquote(frag)))
    plain = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
    for m in re.finditer(r"(?<![\\$])\$([^$\n]+?)\$|\\\((.+?)\\\)|\\\[(.+?)\\\]", plain, flags=re.S):
        tex = next(g for g in m.groups() if g)
        if re.search(r"</?[a-z]+[ >]", tex):
            bad.append("%s: 수식 안에 태그가 있다: %s" % (f, html.unescape(tex)[:60]))
    for src in re.findall(r'<img src="(/assets/[^"]+)"', body):
        if not os.path.exists(os.path.join(OUT, src.lstrip("/"))):
            bad.append("%s: 그림 파일이 없다: %s" % (f, src))
    for url in sorted(set(re.findall(r'(?:href|src)="(/(?!/)[^"#?]*)', page))):
        target = os.path.join(OUT, unquote(url).strip("/"))
        if not (os.path.isfile(target) or os.path.isfile(target + ".html")
                or os.path.isfile(os.path.join(target, "index.html"))):
            bad.append("%s: 없는 곳으로 가는 링크: %s" % (f, url))
    print("%-32s robots=%s  그림 %d  SVG %d  토글 %d  표 %d" % (
        f, robots, body.count("<img "), body.count("<svg"), body.count("<details"), body.count("<table")))

print("\n문제 없음" if not bad else "\n고칠 곳 %d개\n  " % len(bad) + "\n  ".join(bad))
sys.exit(bool(bad))
