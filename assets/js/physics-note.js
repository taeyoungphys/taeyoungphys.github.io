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
    zoomFigures(body);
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

  /* ── 2-나. 원래보다 작게 보이는 그림을 누르면 원래 크기로 띄운다 ──
     원래 크기는 그림에 적힌 max-width 이다(없으면 viewBox 나 파일의 폭). 그보다 5% 넘게 줄었을 때만 단추가 나온다.
     창은 <dialog> 라서 Esc 로 닫히고, 떠 있는 동안 키보드 초점이 창 안에 머문다 */
  function zoomFigures(body) {
    if (!window.HTMLDialogElement || !window.ResizeObserver) return;
    var box, opener, at;

    function fullWidth(pic) {
      return parseFloat(pic.style.maxWidth) ||
             (pic.viewBox && pic.viewBox.baseVal ? pic.viewBox.baseVal.width : pic.naturalWidth) || 0;
    }

    // SVG 의 id 는 글 전체에서 하나뿐이어야 한다. 사본의 id 와 그것을 가리키는 곳을 함께 바꾼다
    function copy(pic) {
      var c = pic.cloneNode(true), ids = {};
      c.removeAttribute('class');
      [c].concat(Array.from(c.querySelectorAll('*'))).forEach(function (e) {
        if (e.id) { ids[e.id] = 'zoom-' + e.id; e.id = ids[e.id]; }
      });
      [c].concat(Array.from(c.querySelectorAll('*'))).forEach(function (e) {
        Array.from(e.attributes).forEach(function (a) {
          var v = a.value.replace(/url\((["']?)#([^"')]+)\1\)/g, function (all, q, id) { return ids[id] ? 'url(#' + ids[id] + ')' : all; });
          if (/(^|:)href$/.test(a.name) && v.charAt(0) === '#' && ids[v.slice(1)]) v = '#' + ids[v.slice(1)];
          if (v !== a.value) a.value = v;
        });
      });
      c.style.width = c.style.maxWidth = fullWidth(pic) + 'px';
      if (c.loading) c.loading = 'eager';
      return c;
    }

    function make() {
      box = document.createElement('dialog');
      box.className = 'note-zoom';
      box.innerHTML = '<button type="button" class="note-zoom__close" aria-label="닫기">✕</button><div class="note-zoom__view" tabindex="0"></div>';
      document.body.appendChild(box);
      box.addEventListener('click', function (e) {              // 닫기 단추와 그림 바깥
        if (!e.target.closest('svg, img')) box.close();
      });
      box.addEventListener('close', function () {
        box.lastChild.textContent = '';
        if (Math.abs(window.scrollY - at) > 1) window.scrollTo({ top: at, behavior: 'instant' });
        opener.focus({ preventScroll: true });
      });
    }

    function open(pic, btn, e) {
      if (!box) make();
      var view = box.lastChild, r = pic.getBoundingClientRect(), x = e ? (e.clientX - r.left) / r.width : 0, y = e ? (e.clientY - r.top) / r.height : 0;
      opener = btn;
      at = window.scrollY;
      var name = pic.closest('figure') && pic.closest('figure').querySelector('figcaption b');
      box.setAttribute('aria-label', (name ? name.textContent + ' ' : '') + '크게 보기');
      view.appendChild(copy(pic));
      box.showModal();
      view.focus({ preventScroll: true });
      view.scrollLeft = x * view.scrollWidth - view.clientWidth / 2;       // 누른 곳이 가운데에 오게
      view.scrollTop = y * view.scrollHeight - view.clientHeight / 2;
    }

    body.querySelectorAll('.lanote-fig figure > svg, .lanote-fig figure > img').forEach(function (pic) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'note-zoom-btn';
      btn.textContent = '그림 크게 보기';
      btn.hidden = true;
      pic.after(btn);
      btn.addEventListener('click', function () { open(pic, btn); });
      pic.addEventListener('click', function (e) { if (!btn.hidden) open(pic, btn, e); });
      var check = function () {
        var w = pic.getBoundingClientRect().width;
        if (!w) return;                                          // 접힌 글 안에서는 펼칠 때 다시 잰다
        btn.hidden = w >= 0.95 * fullWidth(pic);
        pic.classList.toggle('note-zoomable', !btn.hidden);
      };
      check();
      new ResizeObserver(check).observe(pic);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready);
  else ready();
})();
