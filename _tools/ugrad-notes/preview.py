# -*- coding: utf-8 -*-
"""원고(md) → 블로그와 비슷하게 보이는 미리보기 HTML.

Jekyll 없이 원고를 확인하려는 도구다. 블로그와 같은 MathJax 3 설정에
griffiths-r.css(분리 벡터 기호 글꼴)를 붙이고, kramdown 의 {: .notice--xxx} 를 흉내 낸다.

    python preview.py ../../../documents/01_학부_노트/02_전자기학2/99_ED_0A_초안.md      → 같은 폴더에 99_ED_0A_초안.html
"""
import html, io, os, re, sys
import mistune

HERE = os.path.dirname(os.path.abspath(__file__))

MD = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])

TEMPLATE = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ (미리보기)</title>
<style>
@@FONTCSS@@
body { background:#252a34; color:#eaeaea; font-family: -apple-system, "Segoe UI", "Malgun Gothic", sans-serif;
       line-height:1.75; font-size:17px; margin:0; }
main { max-width: 860px; margin: 0 auto; padding: 2em 1.2em 6em; }
h1 { font-size:1.7em; } h2 { border-bottom:1px solid #444; padding-bottom:.2em; margin-top:2.2em; }
a { color:#7ab4ff; }
blockquote { border-left:4px solid #555; margin:1.2em 0; padding:.2em 1em; color:#cfd3da; }
table { border-collapse: collapse; margin:1em 0; display:block; overflow-x:auto; }
th, td { border:1px solid #4a505c; padding:.35em .7em; }
th { background:#2e3440; }
code, pre { background:#1e222a; }
.notice--danger, .notice--info, .notice--warning, .notice--primary {
  margin:1.4em 0; padding:.8em 1em; border-radius:4px; font-size:.95em; }
.notice--danger  { background:rgba(238,95,91,.12);  border-left:4px solid #ee5f5b; }
.notice--info    { background:rgba(58,163,229,.12); border-left:4px solid #3a9fe5; }
.notice--warning { background:rgba(240,173,78,.12); border-left:4px solid #f0ad4e; }
.notice--primary { background:rgba(120,130,150,.15); border-left:4px solid #7a8396; }
.notice--danger p, .notice--info p, .notice--primary p { margin:0; }
.lanote-fig { margin:2em auto; } .lanote-fig figure { margin:0; }
.lanote-fig figcaption { font-size:.85em; color:#b8bdc7; margin-top:.6em; text-align:center; }
mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; padding:.2em 0; }
.draftnote { background:#3a3320; border:1px dashed #a08a40; padding:.6em 1em; font-size:.85em; white-space:pre-wrap; }
</style>
<script>
MathJax = {
  tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
         processEscapes: true, tags: 'none' },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] },
  startup: { ready() {
    document.fonts.load('20px GriffithsR', '\\u{1D4C7}\\u{1D4FB}').finally(() => MathJax.startup.defaultReady());
  } }
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js" async></script>
</head><body><main>
<h1>@@TITLE@@</h1>
@@BODY@@
</main></body></html>
"""


def convert(md_text):
    # 맨 앞의 집필 메모(HTML 주석)와 front matter
    note = ""
    m = re.match(r"\s*<!--(.*?)-->\s*", md_text, re.S)
    if m:
        note, md_text = m.group(1).strip(), md_text[m.end():]
    title = "미리보기"
    m = re.match(r"---\n(.*?)\n---\n", md_text, re.S)
    if m:
        t = re.search(r'^title:\s*"(.*)"', m.group(1), re.M)
        if t:
            title = t.group(1)
        md_text = md_text[m.end():]

    # 수식을 자리표시자로 빼 둔다 (마크다운이 _ * \ 를 건드리지 않게)
    maths = []

    def keep(s):
        maths.append(s)
        return "MATHPH%dX" % (len(maths) - 1)

    md_text = re.sub(r"\$\$(.+?)\$\$", lambda m: keep("$$" + m.group(1) + "$$"), md_text, flags=re.S)
    md_text = re.sub(r"(?<![\\$])\$(?!\$)(.+?)(?<![\\$])\$", lambda m: keep("$" + m.group(1) + "$"), md_text)
    # 인용 블록 안의 $$ 는 줄머리 '> ' 가 끼어 있으므로 위에서 이미 통째로 잡힌다.

    # {: .notice--xxx } 가 달린 문단은 따로 렌더링해서 div 로 감싼다
    blocks = re.split(r"\n\s*\n", md_text)
    out, buf = [], []
    for b in blocks:
        lines = b.rstrip().split("\n")
        ial = re.match(r"^\{:\s*\.([\w-]+)\s*\}\s*$", lines[-1].strip()) if lines else None
        if ial:
            if buf:
                out.append(MD("\n\n".join(buf))); buf = []
            inner = MD("\n".join(lines[:-1]))
            out.append('<div class="%s">%s</div>' % (ial.group(1), inner))
        else:
            buf.append(b)
    if buf:
        out.append(MD("\n\n".join(buf)))
    body = "\n".join(out)

    def restore(m):
        s = maths[int(m.group(1))]
        # 인용 블록 안 display 수식의 '> ' 줄머리 제거
        s = re.sub(r"\n>\s?", "\n", s)
        return html.escape(s, quote=False)

    for _ in range(2):
        body = re.sub(r"MATHPH(\d+)X", restore, body)
    if note:
        body = '<div class="draftnote">' + html.escape(note) + "</div>\n" + body
    return title, body


def main(path):
    md_text = io.open(path, encoding="utf-8").read()
    title, body = convert(md_text)
    css = io.open(os.path.join(HERE, "griffiths-r.css"), encoding="utf-8").read()
    page = (TEMPLATE.replace("@@TITLE@@", html.escape(title))
            .replace("@@FONTCSS@@", css).replace("@@BODY@@", body))
    out = os.path.splitext(path)[0] + ".html"
    io.open(out, "w", encoding="utf-8").write(page)
    print("wrote", out)
    return out


if __name__ == "__main__":
    main(sys.argv[1])
