/* 수식 설정 (MathJax 4) — 블로그의 모든 글이 함께 쓴다. _includes/head/custom.html 이 MathJax 보다 먼저 읽는다.

   화면보다 긴 별도 줄 수식을 옆으로 밀지 않고 다음 줄로 넘긴다. 화면에 다 들어가는 식은 건드리지 않는다.
     1. 끊는 자리    등호 → 덧셈·뺄셈 → 쉼표 → 곱셈 순으로 고른다. ket, bra, commutator, 함수의 인수 안에서는 끊지 않는다.
     2. \bbox        상자 안에서도 줄을 바꾼다 (MathJax 는 바꾸지 않는다). 색과 여백은 그대로다.
     3. aligned      왼쪽 변이 길면 정렬을 풀고 한 줄로 이어 쓴 뒤 줄을 바꾼다.
     4. \tag         한 줄에 같이 못 들어가면 식 번호를 식 아래 오른쪽에 둔다.
     5. 나눌 수 없는 식 (행렬 등)   MIN_SCALE(링크 전용 노트는 NOTE_SCALE) 까지만 줄여 보고, 그래도 넘치면 원래 크기로 두어 그 식만 옆으로 밀린다.
   MathJax 의 안쪽 코드를 쓰므로 판을 올릴 때는 이 파일이 그대로 되는지 다시 확인할 것 (지금은 4.1.3). */
(function () {
  'use strict';
  var MIN_SCALE = 0.78;      // 나눌 수 없는 식을 줄이는 한계
  var NOTE_SCALE = 0.68;     // 링크 전용 노트는 휴대폰 글씨가 14px → 16px 로 커졌다. 줄인 뒤의 크기(약 13px)가 전과 같게 한다
  var INDENT = 1.2;         // 다음 줄로 넘어간 부분의 들여쓰기 (em)
  var NO = 1000000;         // MathJax 의 NOBREAK
  var C = { ORD: 0, OP: 1, BIN: 2, REL: 3, OPEN: 4, CLOSE: 5, PUNCT: 6 };
  var measuring = false;    // 줄을 바꾸기 전의 폭을 재는 동안 true

  window.MathJax = {
    tex: {
      inlineMath: [['$', '$'], ['\\(', '\\)']],
      displayMath: [['$$', '$$'], ['\\[', '\\]']],
      processEscapes: true
    },
    output: {
      font: 'mathjax-tex',                       // 3판과 같은 글꼴
      displayOverflow: 'linebreak',
      linebreaks: { inline: false, width: '100%', lineleading: 0.35 }   // 문장 속 수식은 넘칠 때만 끊는다 (before 참고)
    },
    options: {
      skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'],
      // 4판에서 새로 켜진 음성·점자용 처리는 무겁고 식의 구조를 바꾸므로 끈다. 낭독기용 MathML 은 3판처럼 둔다
      menuOptions: { settings: { enrich: false, speech: false, braille: false, assistiveMml: true } },
      renderActions: {
        fitWide: [210, function (doc) { fit(Array.from(doc.math)); }, function (math) { fit([math]); }]
      }
    },
    startup: {
      ready: function () {
        var start = function () {
          try { install(); } catch (e) { console.warn('수식 줄바꿈 설정 실패', e); }
          MathJax.startup.defaultReady();
          try { hook(MathJax.startup.output); } catch (e) { console.warn('수식 줄바꿈 설정 실패', e); }
        };
        // 분리 벡터 기호(𝓇·𝓻)는 MathJax 글꼴에 없어서 MathJax 가 글자 폭을 직접 잰다.
        // GriffithsR 글꼴이 준비되기 전에 재면 간격이 어긋나므로, 글꼴을 먼저 불러 둔다 (학부생 노트만).
        if (window.MATH_SCRIPT_R && document.fonts) {
          document.fonts.load('20px GriffithsR', '\u{1D4C7}\u{1D4FB}').catch(function () {}).then(start);
        } else start();
      }
    }
  };

  /* ---------- 1. 끊는 자리의 값 매기기 (작을수록 먼저 끊는다) ---------- */
  function install() {
    var Base = MathJax._.output.common.LinebreakVisitor.LinebreakVisitor;

    class Breaks extends Base {
      place(cost, depth, short) {
        var s = this.state, r = s.w / s.width, left = (s.mathLeft - s.w) / s.width;
        cost += 1500 * (depth || 0) + 200 * (1 - r) + 4000 * Math.max(0, (short || 0.5) - r);   // 짧은 줄을 피한다
        if (r < 0.15) cost += 1500;
        if (left < 0.15) cost += 500;                                                // 마지막 줄이 너무 짧지 않게
        return cost;
      }
      moPenalty(mo) {
        var n = mo.node, t = n.getText(), cls = n.texClass, how = n.attributes.get('linebreak');
        if (how === 'newline') return 0;
        if (how === 'nobreak' || n.getProperty('mwNo')) return NO;
        var cost = NO;
        if (n.getProperty('mwNext')) cost = 2600;                                    // )( 나 ⟩⟨ 사이
        else if (cls === C.REL) cost = /[\u21D0-\u21D5\u27F8-\u27FA]/.test(t) ? 500 : 1000;
        else if (cls === C.BIN) cost = /^[+\-\u2212\u00B1\u2213]$/.test(t) ? 1300 : 2200;
        else if (cls === C.PUNCT && /[,;]/.test(t)) cost = 1900;
        else if (cls === C.OP && (n.prevClass === C.ORD || n.prevClass === C.CLOSE)) cost = 3300;
        return cost === NO ? NO : this.place(cost, n.getProperty('mwDepth'), cost === 500 && 0.3);
      }
      mspacePenalty(sp) {
        var n = sp.node, w = sp.getBBox().w;
        if (!sp.canBreak || w < 0.1 || n.getProperty('mwNo')) return NO;
        return this.place(w > 0.9 ? 400 : 4000, n.getProperty('mwDepth'), w > 0.9 && 0.3);   // \quad 가 있으면 거기서 먼저
      }
      mtextPenalty() { return this.place(2000, 0); }
      visitMtextNode(w, i) { w.node.getProperty('mwNo') ? this.visitDefault(w, i) : super.visitMtextNode(w, i); }
      /* ---------- 2. \bbox 안에서도 줄을 바꾼다 ---------- */
      visitMpaddedNode(w, i) {
        var extra = boxExtra(w);
        if (extra !== null && w.getOuterBBox().w + borders(w) > this.state.width) {
          this.breakToWidth(w.childNodes[0], this.state.width - extra);
          w.invalidateBBox();
        }
        this.visitDefault(w, i);
      }
    }
    MathJax.config.chtml.linebreaks = Object.assign({}, MathJax.config.chtml.linebreaks, { LinebreakVisitor: Breaks });
  }

  // \bbox[6px,...] 은 폭을 '+12px' 로 적은 mpadded 이다. 좌우 여백과 테두리의 합(em)을 돌려준다
  function boxExtra(w) {
    var width = String(w.node.attributes.get('width'));
    return width.charAt(0) === '+' ? w.length2em(width.slice(1)) + borders(w) : null;
  }
  function borders(w) {
    for (var p = w.parent; p && (p.node.isInferred || p.node.isKind('mstyle')); p = p.parent) {
      var b = p.styleData && p.styleData.border;
      if (b) return b.width[1] + b.width[3];
    }
    return 0;
  }

  /* ---------- MathJax 의 표와 상자 고치기 ---------- */
  function hook(jax) {
    var Table = jax.factory.getNodeClass('mtable').prototype, Pad = jax.factory.getNodeClass('mpadded').prototype;
    var pads = Table.getPadAlignShift, aligns = Table.getAlignShift, wide = Table.adjustWideTable, cols = Table.adjustColumnWidths;
    Table.getAlignShift = function () {
      return this.node.getProperty('mwTag') === 'side' ? ['left', 0] : aligns.call(this);
    };
    Table.getPadAlignShift = function (side) {
      var r = pads.call(this, side);
      if (!this.hasLabels || this.node.getProperty('mwTag') === 'below') r[0] = 0;
      return r;
    };
    Table.adjustWideTable = function () {                  // 표시해 둔 표만 줄인다. 행렬과 cases 의 칸은 나누지 않는다
      if (!measuring && (this.node.getProperty('mwTag') === 'below' || this.node.getProperty('mwAlign'))) wide.call(this);
    };
    Table.adjustColumnWidths = function (W) {
      if (this.node.getProperty('mwAlign') !== 'keep') return cols.call(this, W);
      var d = this.getTableData().W;                       // 왼쪽 변은 그대로 두고 오른쪽 변만 줄인다
      this.cWidths = [d[0], Math.max(1, W - d[0] - this.cSpace.reduce(function (a, b) { return a + b; }, 0))];
    };
    var width = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(Pad), 'containerWidth') ||
                Object.getOwnPropertyDescriptor(Pad, 'containerWidth');
    Object.defineProperty(Pad, 'containerWidth', { configurable: true, get: function () {
      var extra = boxExtra(this);
      return extra === null ? width.get.call(this) : this.parent.containerWidth - extra;
    } });
    // 4판의 글꼴 자료는 괄호 크기가 1.2 대신 1.198 처럼 적혀 있어 \big( 가 한 단계 크게 나온다. 3판의 값으로 맞춘다
    var delims = jax.font.delimiters;
    Object.keys(delims).forEach(function (c) {
      var d = delims[c];
      if (d && d.sizes) d.sizes = d.sizes.map(function (x) { return Math.abs(Math.round(x * 10) / 10 - x) < 0.003 ? Math.round(x * 10) / 10 : x; });
    });
    jax.preFilters.add(function (a) { before(a.math, jax); });
    jax.postFilters.add(function (a) { after(a.math, a.data, jax); });
    watch();
  }

  /* ---------- 식 하나를 그리기 직전: 긴 식이면 끊을 자리를 표시하고 구조를 바꾼다 ---------- */
  function before(math, jax) {
    var root = math.root, m = math.metrics, CW = m.containerWidth / jax.pxPerEm;
    math.mwUndo = [];
    math.mwTag = '';
    math.mwWrap = false;
    if (!math.display && math.math.length < 12) return;
    measuring = true;
    root.attributes.getAllInherited().overflow = 'overflow';
    root.setTeXclass(null);
    var map = jax.nodeMap = new Map(), full, put = function (n, k, v) { n.setProperty(k, v); };
    try { full = jax.factory.wrap(root).getOuterBBox().w; } finally { measuring = false; }
    var wid = function (n) { var w = map.get(n); if (!w) return 0; var b = w.getOuterBBox(); return (b.L + b.w + b.R) * b.rscale; };
    if (!math.display) {
      // 문장 속 수식은 글 폭보다 길 때만, 표 안에서는 글 폭의 절반보다 길 때만 끊을 수 있게 한다 (끊을지는 브라우저가 정한다)
      var el = math.start.node.parentNode, table = el && el.closest && el.closest('table');
      if (table) CW = table.parentNode.clientWidth * 0.5 / jax.pxPerEm;
      if (full > CW) { math.mwWrap = jax.options.linebreaks.inline = true; math.mwUndo.push(function () { jax.options.linebreaks.inline = false; }); }
      jax.nodeMap = null;
      return;
    }
    var body = root.childNodes[0], outer = body.childNodes.length === 1 && body.childNodes[0], need = wid(body), avail = CW;
    if (outer && outer.isKind('mtable') && outer.childNodes.length === 1 && outer.childNodes[0].isKind('mlabeledtr')) {
      var row = outer.childNodes[0], label = wid(row.childNodes[0]) + map.get(outer).length2em(outer.attributes.get('minlabelspacing'));
      body = row.childNodes[1].childNodes[0];
      need = wid(body);
      if (need + 2 * label > CW) {
        math.mwTag = need + label <= CW ? 'side' : 'below';
        put(outer, 'mwTag', math.mwTag);
        math.mwUndo.push(function () { outer.removeProperty('mwTag'); });
      }
      if (need + label <= CW) need = 0;
    }
    if (need > CW) {
      var seen = [];
      mark(body, 0, CW, wid, seen);
      collapse(body, wid, map, math.mwUndo);
      math.mwUndo.push(function () {
        seen.forEach(function (n) { ['mwNo', 'mwNext', 'mwDepth'].forEach(function (k) { n.removeProperty(k); }); });
        root.setInheritedAttributes({}, true, 0, false);
      });
      root.setInheritedAttributes({}, true, 0, false);
      seen.forEach(function (n) { if (!n.getProperty('mwNo')) indent(n); });
    }
    jax.nodeMap = null;
  }
  // 이 자리에서 끊기면 다음 줄을 왼쪽에서 들여 쓴다
  function indent(n) {
    var shift = INDENT;
    for (var p = n.parent; p; p = p.parent) {
      if (p.isKind('mfrac') || p.isKind('msqrt')) return;
      if (p.isKind('mtr') && p.getProperty('mwIn')) shift *= 2;
    }
    Object.assign(n.attributes.getAllInherited(), {
      indentalign: 'left', indentshift: shift + 'em', indentalignfirst: 'left', indentshiftfirst: '0',
      indentalignlast: 'indentalign', indentshiftlast: 'indentshift'
    });
  }
  function after(math, node) {
    while (math.mwUndo && math.mwUndo.length) math.mwUndo.pop()();
    if (math.mwTag) node.setAttribute('data-tag', math.mwTag);
    if (math.mwWrap) node.setAttribute('data-wrap', '');
    // 4판은 글자를 실제 글자로 넣는다. 언어 메뉴(구글 번역)가 수식을 번역하지 않게 한다
    node.setAttribute('translate', 'no');
    node.classList.add('notranslate');
  }

  /* ---------- 괄호 짝을 찾아 끊으면 안 되는 곳을 표시한다 ---------- */
  function core(n) { return n.isEmbellished ? n.coreMO() : null; }
  function mark(row, depth, CW, wid, seen) {
    var kids = row.childNodes, stack = [], groups = [], i, n = kids.length;
    var set = function (x, k, v) { x.setProperty(k, v); seen.push(x); };
    var find = function (f) { for (var j = stack.length - 1; j >= 0; j--) if (f(stack[j])) return j; return -1; };
    var type = function (c) {
      var mo = core(c), t = mo && mo.getText(), cls = mo && (c.isKind('TeXAtom') ? c.texClass : mo.texClass);
      if (!mo) return '';
      if (t === '\u27E8') return 'bra';
      if (t === '\u27E9') return 'ket';
      if (/^[|\u2223\u2016\u2225]$/.test(t)) return cls === C.OPEN ? 'open' : cls === C.CLOSE ? 'close' : 'bar';
      if (/^[([{\u230A\u2308]$/.test(t)) return 'open';
      if (/^[)\]}\u230B\u2309]$/.test(t)) return 'close';
      return '';
    };
    for (i = 0; i < n; i++) {
      var ty = type(kids[i]), j = -1;
      if (ty === 'open' || ty === 'bra' || ty === 'bar') { stack.push({ at: i, ty: ty }); continue; }
      if (ty === 'ket') {
        j = find(function (s) { return s.ty === 'bra'; });
        if (j < 0) j = find(function (s) { return s.ty !== 'bra'; });
      } else if (ty === 'close') j = find(function (s) { return s.ty === 'open'; });
      if (j >= 0) { groups.push([stack[j].at, i, ty === 'ket' ? 'ket' : 'paren']); stack.length = j; }
    }
    // 닫히지 않은 ⟨α| 와, 절댓값 |…|
    for (i = 0; i < stack.length; i++) if (stack[i + 1] && stack[i + 1].ty === 'bar' && stack[i].ty !== 'open') {
      groups.push([stack[i].at, stack[i + 1].at, stack[i].ty === 'bra' ? 'ket' : 'paren']); i++;
    }
    var deep = kids.map(function () { return 0; }), no = kids.map(function () { return false; });
    groups.forEach(function (g) {
      var w = 0, sum = false, list = false, d = 0, k, prev = kids[g[0] - 1];
      for (k = g[0]; k <= g[1]; k++) {
        w += wid(kids[k]);
        var ty = type(kids[k]), mo = core(kids[k]);
        if (ty === 'close' || ty === 'ket') d--;
        if (mo && d === 1) { if (mo.texClass === C.BIN || mo.texClass === C.REL) sum = true; if (mo.getText() === ',') list = true; }
        if (ty === 'open' || ty === 'bra') d++;
      }
      var factor = g[2] === 'paren' && sum && !list && w > 0.35 * CW;      // (긴 합) 은 안에서도 끊을 수 있다
      var keep = !factor && w <= 0.9 * CW;
      for (k = g[0] + 1; k < g[1]; k++) { if (keep) no[k] = true; else deep[k]++; }
      no[g[1]] = true;
      for (k = g[0] + 1; k < g[1]; k++) { no[k] = true; if (wid(kids[k]) > 0.05) break; }   // 여는 괄호 바로 뒤
      var head = core(kids[g[0]]), jux = prev && (/close|ket/.test(type(prev)) || prev.isKind('mfrac') || (prev.isKind('mrow') && !prev.isInferred));
      if (head) set(head, jux ? 'mwNext' : 'mwNo', true);
    });
    kids.forEach(function (c, i) {
      var mo = core(c), prev = kids[i - 1];
      if (c.isKind('mspace') && prev && core(prev) && core(prev).texClass === C.REL) no[i] = true;   // ⇒ 뒤에서는 끊지 않는다
      if (no[i]) { c.walkTree(function (x) { if (x.isToken) set(x, 'mwNo', true); }); return; }
      if (mo || c.isToken) { set(mo || c, 'mwDepth', depth + deep[i]); if (mo) return; }
      if (c.isToken) return;
      inner(c, c.linebreakContainer || c.isKind('msubsup') ? 0 : depth + deep[i], CW, wid, seen);
    });
  }
  function inner(c, depth, CW, wid, seen) {
    if (c.isInferred || c.isKind('mrow')) return mark(c, depth, CW, wid, seen);
    (c.childNodes || []).forEach(function (k) { if (k && !k.isToken && k.childNodes) inner(k, depth, CW, wid, seen); });
  }

  /* ---------- 3. aligned 펼치기 ---------- */
  function collapse(body, wid, map, undo) {
    var tables = [];
    body.walkTree(function (t) {
      if (!t.isKind('mtable') || t.childNodes[0].isKind('mlabeledtr')) return;
      if (/^right left/.test(String(t.attributes.get('columnalign')))) tables.push(t);
      else if (t.attributes.get('displaystyle') === true && map.get(t).numCols === 1) {       // gathered
        t.setProperty('mwAlign', 'one');
        undo.push(function () { t.removeProperty('mwAlign'); });
      }
    });
    tables.forEach(function (table) {
      var w = map.get(table), avail = w.containerWidth, d = w.getTableData().W, F = table.factory;
      if (w.naturalWidth() <= avail) return;
      table.setProperty('mwAlign', 'keep');
      undo.push(function () { table.removeProperty('mwAlign'); });
      if (d.length === 2 && d[0] > 0.05 && d[0] <= 0.16 * avail) return;
      var rows = table.childNodes.map(function (tr) {
        var kids = [], first = true;
        tr.childNodes.forEach(function (td, i) {
          var line = td.childNodes[0];
          // MathJax 가 들여쓰기 값을 적으려고 씌운 mstyle 은 벗긴다
          if (line.childNodes.length === 1 && line.childNodes[0].isKind('mstyle') && line.childNodes[0].attributes.hasExplicit('indentshift')) line = line.childNodes[0].childNodes[0];
          var all = line.childNodes.slice(), own = all, empty = !map.get(td) || map.get(td).getBBox().w < 0.05;
          undo.push(function () { line.setChildren(all); });
          if (i < 2) {                                     // 왼쪽 변이 빈 줄과 \quad 로 시작하는 줄은 조금만 들여 쓴다
            var quad = own.filter(function (k) { return wid(k) > 0.05; })[0];
            if (!quad || !quad.isKind('mspace') || (i && !empty && first && d[0] > 0.05)) quad = null;
            if (quad) own = own.filter(function (k) { return k !== quad; });
            if (first && (quad || (i === 0 && empty && d[0] > 0.05))) {
              var s = F.create('mspace', { width: INDENT + 'em' });
              s.setProperty('mwNo', true);
              kids.push(s);
              first = false;
            }
          }
          else if (i && i % 2 === 0 && !empty) kids.push(F.create('mspace', { width: '2em' }));
          if (i === 1 && !first) { var mo = own.map(core).filter(Boolean)[0]; if (mo) mo.setProperty('mwNo', true); }
          kids.push.apply(kids, own);
        });
        var out = F.create('mtr', {}, [F.create('mtd', {}, kids)]);
        if (!first) out.setProperty('mwIn', true);
        return out;
      });
      var one = F.create('mtable', { columnalign: 'left', displaystyle: true, rowspacing: table.attributes.get('rowspacing'), columnspacing: '0' }, rows);
      one.setProperty('mwAlign', 'one');
      var parent = table.parent;
      parent.replaceChild(one, table);
      undo.push(function () { parent.replaceChild(table, one); });
    });
  }

  /* ---------- 5. 나눌 수 없는 식은 조금 줄여 본다 ---------- */
  function fit(maths) {
    var nodes = maths.filter(function (m) { return m.display && m.typesetRoot && m.typesetRoot.clientWidth; }).map(function (m) { return m.typesetRoot; });
    var over = function (e) { return e.scrollWidth - e.clientWidth > 1; };
    var limit = document.body.classList.contains('physics-note') ? NOTE_SCALE : MIN_SCALE;
    nodes = nodes.filter(over).map(function (e) { return { e: e, size: parseFloat(e.style.fontSize) || 100, r: e.clientWidth / e.scrollWidth }; });
    nodes.forEach(function (x) { if (x.r >= limit) x.e.style.fontSize = (x.size * (x.r * 0.995)).toFixed(1) + '%'; });
    nodes.filter(function (x) { return over(x.e); }).forEach(function (x) { x.e.style.fontSize = x.size + '%'; });
  }

  /* ---------- 접힌 토글을 펼치거나 화면 폭이 바뀌면 다시 맞춘다 ---------- */
  function watch() {
    var METRICS = 110, HIDDEN = 100000;                  // 110 = 폭을 다시 재는 단계
    var now = function () { return document.documentElement.clientWidth; };
    var width = 0, timer, oops = function (e) { console.warn('수식 다시 맞추기 실패', e); };
    MathJax.startup.promise.then(function () { width = now(); });
    // 접힌 토글 안의 폭을 재지 못하는 브라우저가 있다. 처음 펼칠 때 그 안의 식만 다시 그린다
    document.addEventListener('toggle', function (e) {
      var d = e.target;
      if (d.tagName !== 'DETAILS' || !d.open) return;
      var doc = MathJax.startup.document;                // 시작할 때 새로 만들어지므로 그때그때 찾는다
      var inside = doc.getMathItemsWithin(d).filter(function (m) { return m.metrics.containerWidth > HIDDEN; });
      if (!inside.length) return;
      doc.whenReady(function () {
        inside.forEach(function (m) { m.state(METRICS - 1); });
        doc.processed.clear('getMetrics');
        doc.getMetrics();
        return MathJax._.util.Retries.handleRetriesFor(function () {
          inside.forEach(function (m) { if (m.state() < 200) m.rerender(doc, METRICS); });
        });
      }).catch(oops);
    }, true);
    window.addEventListener('resize', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        if (now() === width) return;                     // 휴대폰에서 주소창이 숨는 것은 폭이 그대로다
        width = now();
        MathJax.startup.document.rerenderPromise(METRICS).catch(oops);
      }, 250);
    });
  }
})();
