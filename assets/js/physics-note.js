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
    markReferences(body);
    zoomFigures(body);
    contentsButton(body);
    foldLongSolutions(body);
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

  /* ── 1-카. 대학원의 안내 상자 가운데 머리말이 「참고」인 것을 표시한다 (회색으로 보인다. 「질문」은 파랑 그대로) ── */
  function markReferences(body) {
    body.querySelectorAll('.notice--info.grad-box').forEach(function (box) {
      if (/^\s*참고/.test(box.textContent)) box.classList.add('note-ref');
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
        if (box.open) return;                                  // 닫자마자 다시 열었다. 이 알림은 앞의 창의 것이다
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
      view.textContent = '';                                   // 앞의 사본이 아직 남아 있으면 먼저 지운다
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

  /* ── 3-가. 글 중간에서 여는 목차 (1023px 이하. PC 는 오른쪽에 목차가 늘 있다) ──
     맨 위 목차가 화면에서 사라지면 오른쪽 아래에 단추가 나온다. 누르면 지금 절이 표시된 전체 목차가 뜬다 */
  function contentsButton(body) {
    var top = body.querySelector('.toc'), menu = top && top.querySelector('.toc__menu');
    if (!menu || !window.HTMLDialogElement || !window.IntersectionObserver) return;
    var box, btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'note-toc-btn';
    btn.textContent = '목차';
    btn.setAttribute('aria-haspopup', 'dialog');
    btn.hidden = true;
    document.body.appendChild(btn);
    new IntersectionObserver(function (list) {
      var e = list[list.length - 1];
      btn.hidden = e.isIntersecting || e.boundingClientRect.top > 0;
    }).observe(top);

    function target(a) {
      return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
    }

    function make() {
      box = document.createElement('dialog');
      box.className = 'note-toc';
      box.setAttribute('aria-label', '목차');
      box.innerHTML = '<div class="note-toc__head"><span>목차</span><button type="button" class="note-toc__close" aria-label="닫기">✕</button></div>';
      var nav = document.createElement('nav'), list = menu.cloneNode(true);
      list.className = 'note-toc__list';
      list.querySelectorAll('.active').forEach(function (e) { e.classList.remove('active'); });
      nav.appendChild(list);
      box.appendChild(nav);
      document.body.appendChild(box);
      box.addEventListener('click', function (e) {
        var a = e.target.closest('a[href^="#"]');
        if (e.target === box || e.target.closest('.note-toc__close')) box.close();     // 바깥과 닫기 단추
        if (!a) return;
        e.preventDefault();
        e.stopPropagation();                                   // 테마의 천천히 미는 동작과 겹치지 않게
        box.close();
        goTo(target(a), a.getAttribute('href'));
      });
    }

    // 창을 연 채 PC 폭으로 넓어지면 단추가 사라진다. 창을 닫고, 초점은 오른쪽 목차의 같은 줄로 옮긴다.
    // 목차가 길어서 그 줄이 화면 밖에 있으면 읽던 절의 제목으로 옮긴다
    window.matchMedia('(min-width: 64em)').addEventListener('change', function (e) {
      if (!e.matches || !box || !box.open) return;
      var links = Array.from(box.querySelectorAll('.note-toc__list a')), i = links.indexOf(document.activeElement);
      var now = links.findIndex(function (a) { return a.hasAttribute('aria-current'); });
      var row = menu.querySelectorAll('a')[i < 0 ? Math.max(0, now) : i];
      box.close();
      row.focus({ preventScroll: true });
      if (now < 0) return;
      requestAnimationFrame(function () {                      // 목차의 자리는 화면을 한 번 그린 뒤에 정해진다
        requestAnimationFrame(function () {
          var r = row.getBoundingClientRect(), h = target(links[now]);
          if (document.activeElement !== row || (r.top >= 0 && r.bottom <= window.innerHeight)) return;
          h.tabIndex = -1;
          h.focus({ preventScroll: true });
        });
      });
    });

    btn.addEventListener('click', function () {
      if (!box) make();
      // 화면 위쪽을 지난 마지막 제목이 지금 절이다. 접힌 글 안의 제목은 자리가 없으므로 건너뛴다
      var now = null;
      box.querySelectorAll('.note-toc__list a').forEach(function (a) {
        var h = target(a);
        a.removeAttribute('aria-current');
        if (h && h.getClientRects().length && !h.closest('details:not([open])') && h.getBoundingClientRect().top < 90) now = a;
      });
      box.showModal();
      if (!now) return;
      now.setAttribute('aria-current', 'true');
      now.focus({ preventScroll: true });
      now.scrollIntoView({ block: 'center', behavior: 'instant' });
    });
  }

  /* 절로 간다. 접힌 글 안의 제목이면 먼저 펼친다. 펼친 글의 수식이 다시 그려져 자리가 밀리면 한 번 더 맞춘다 */
  function goTo(h, hash) {
    if (!h) return;
    var opened = unfold(h);
    if (hash && location.hash !== hash) history.pushState(null, '', hash);
    h.tabIndex = -1;
    h.focus({ preventScroll: true });
    h.scrollIntoView({ block: 'start', behavior: 'instant' });
    if (!opened) return;
    var y = window.scrollY;
    setTimeout(function () {
      if (Math.abs(window.scrollY - y) < 2) h.scrollIntoView({ block: 'start', behavior: 'instant' });   // 그사이 손으로 밀었으면 두고
    }, 400);
  }
  function unfold(e) {
    var opened = false;
    for (var d = e.closest('details'); d; d = d.parentElement.closest('details')) if (!d.open) d.open = opened = true;
    return opened;
  }

  /* ── 3-다. 펼친 풀이가 한 화면보다 길면 끝에 「접기」를 둔다. 누르면 접고 그 풀이의 제목으로 간다 ── */
  function foldLongSolutions(body) {
    var all = body.querySelectorAll('details');
    if (!window.ResizeObserver || !all.length) return;
    // 한 화면의 높이는 innerHeight 대신 자(.note-screen)로 잰다. innerHeight 는 휴대폰의 주소창이 움직일 때마다 변한다
    var ruler = document.createElement('div'), checks = [];
    ruler.className = 'note-screen';
    document.body.appendChild(ruler);
    new ResizeObserver(function () { checks.forEach(function (f) { f(); }); }).observe(ruler);
    all.forEach(function (d) {
      var head = d.querySelector('summary'), btn = document.createElement('button');
      if (!head) return;
      btn.type = 'button';
      btn.className = 'note-fold-btn';
      btn.textContent = '접기';
      btn.hidden = true;
      d.appendChild(btn);
      btn.addEventListener('click', function () {
        d.open = false;
        head.focus({ preventScroll: true });
        head.scrollIntoView({ block: 'start', behavior: 'instant' });
      });
      var check = function () { btn.hidden = !d.open || d.offsetHeight < ruler.offsetHeight; };
      checks.push(check);
      d.addEventListener('toggle', check);
      new ResizeObserver(check).observe(d);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready);
  else ready();
})();
