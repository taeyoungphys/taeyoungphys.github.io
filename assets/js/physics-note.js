/* 링크 전용 물리 노트에서만 쓰는 작은 도우미. _includes/head/custom.html 이 physics-note 페이지에만 넣는다.
   - 글의 문장과 절 주소는 바꾸지 않는다. 이 파일이 없거나 JS 가 꺼져 있어도 글은 그대로 읽힌다.
   - MathJax 보다 먼저 돌아야 하므로 defer 를 붙이지 않고, DOMContentLoaded 에서 시작한다. */
(function () {
  'use strict';

  function ready() {
    var body = document.querySelector('.physics-note .page__content');
    if (!body) return;
    keepStars(body);
    keepBrackets(body);
  }

  function textNodes(root, skip) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), list = [], n;
    while ((n = walker.nextNode())) if (!skip || !n.parentElement.closest(skip)) list.push(n);
    return list;
  }

  /* ── 1-다. 제목 끝의 ★ 이 혼자 다음 줄로 가지 않게, 앞의 빈칸을 줄이 바뀌지 않는 빈칸으로 바꾼다 ── */
  function keepStars(body) {
    body.querySelectorAll('h2, h3, h4, .toc__menu a').forEach(function (h) {
      textNodes(h).forEach(function (n) {
        if (/ ★/.test(n.data)) n.data = n.data.replace(/ (?=★)/g, ' ');
      });
    });
  }

  /* ── 1-나. 여는 괄호와 수식, 수식과 바로 붙은 닫는 괄호·조사가 줄 끝에서 갈라지지 않게 묶는다 ──
     수식이 길면(MAX 글자 넘게) 묶지 않는다. 별도 줄 수식 \[…\] 은 건너뛴다 */
  var MAX = 26;
  var MATH = /\\\[[\s\S]*?\\\]|(\(?)(\$(?:\\[\s\S]|[^$\\])+\$|\\\([\s\S]*?\\\))(\)|[가-힣]{1,3}(?![가-힣]))?/g;

  function keepBrackets(body) {
    textNodes(body, 'aside, svg, script, style, textarea, pre, code').forEach(function (n) {
      var s = n.data, at = 0, out = null, m;
      if (s.indexOf('$') < 0 && s.indexOf('\\(') < 0) return;
      MATH.lastIndex = 0;
      while ((m = MATH.exec(s))) {
        if (!m[2] || !(m[1] || m[3])) continue;
        if (m[2].replace(/^\$|\$$|^\\\(|\\\)$/g, '').replace(/\\[a-zA-Z]+|[{}\\,\s]/g, 'x').length > MAX) continue;
        out = out || document.createDocumentFragment();
        out.appendChild(document.createTextNode(s.slice(at, m.index)));
        var span = document.createElement('span');
        span.className = 'nb';
        span.textContent = m[0];
        out.appendChild(span);
        at = m.index + m[0].length;
      }
      if (!out) return;
      out.appendChild(document.createTextNode(s.slice(at)));
      n.parentNode.replaceChild(out, n);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready);
  else ready();
})();
