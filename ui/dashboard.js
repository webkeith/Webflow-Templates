(function () {
  var AVAIL = JSON.parse(document.getElementById('lib-avail').textContent);
  var STORE = 'blocklib:image-urls';
  var urls = {};
  try { urls = JSON.parse(localStorage.getItem(STORE) || '{}'); } catch (e) {}

  var toast = document.querySelector('.toast');
  var toastTimer;
  function say(msg) {
    toast.textContent = msg;
    toast.classList.add('is-visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('is-visible'); }, 2800);
  }

  var inCopy = false;
  function copy(mime, text) {
    var done = false;
    function h(e) { e.clipboardData.setData(mime, text); e.preventDefault(); done = true; }
    document.addEventListener('copy', h);
    inCopy = true;
    try { document.execCommand('copy'); } finally { inCopy = false; document.removeEventListener('copy', h); }
    return done;
  }

  function imageUrl(key) {
    if (urls[key]) return urls[key];
    if (urls.placeholder) return urls.placeholder;
    return new URL(AVAIL[key] || AVAIL.placeholder, location.href).href;
  }
  function withImages(text) {
    return text
      .replace(/__LIBIMG:([A-Za-z0-9_-]+)__/g, function (m, k) { return imageUrl(k); })
      .replace(/lib-image:([A-Za-z0-9_-]+)/g, function (m, k) { return imageUrl(k); });
  }

  var MODE_KEY = 'blocklib:modes';
  var modes = {};
  try { modes = JSON.parse(localStorage.getItem(MODE_KEY) || '{}') || {}; } catch (e) {}
  function modeOf(k) { return modes[k] === 'static' && document.getElementById('wfs-' + k) ? 'static' : 'interactive'; }
  function sourceId(k, mode) { return (mode === 'static' ? 'wfs-' : 'wf-') + k; }
  function modeLabel(mode) { return mode === 'static' ? 'static version' : 'interactive version'; }

  var CALIB_KEY = 'blocklib:ix-calibration';
  var calib = null;
  try { calib = JSON.parse(localStorage.getItem(CALIB_KEY) || 'null'); } catch (e) {}

  function adaptForWebflow(text) {
    if (!calib || calib.targetIdFormat !== 'prefixed' || text.indexOf('"ix2"') === -1) return text;
    var d;
    try { d = JSON.parse(text); } catch (e) { return text; }
    var ids = {};
    d.payload.nodes.forEach(function (n) { ids[n._id] = true; });
    function fix(t) { if (t && t.id && ids[t.id]) t.id = calib.prefix + '|' + t.id; }
    (d.payload.ix2.events || []).forEach(function (ev) { fix(ev.target); (ev.targets || []).forEach(fix); });
    (d.payload.ix2.actionLists || []).forEach(function (a) {
      (a.actionItemGroups || []).forEach(function (g) { g.actionItems.forEach(function (it) { fix(it.config.target); }); });
    });
    return JSON.stringify(d);
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy], [data-copy-html], [data-copy-text]');
    if (!b) return;
    if (b.dataset.copy) {
      var card = b.closest('.block[data-block]');
      var mode = card ? modeOf(card.dataset.block) : 'interactive';
      var raw = document.getElementById(card ? sourceId(card.dataset.block, mode) : b.dataset.copy).textContent;
      var ok = copy('application/json', adaptForWebflow(withImages(raw)));
      if (card) { selectBlock(card); setClip(raw, card.dataset.block, card.querySelector('.block_title').textContent, card.dataset.tplName, mode); }
      var r = document.querySelector('[data-result="' + b.dataset.copy + '"]');
      if (r) r.textContent = ok ? 'Copied. Paste in Webflow' : 'Copy blocked';
      if (!ok) return say('Copy blocked. Open this page directly in Chrome or Edge');
      if (raw.indexOf('__LIBIMG:') !== -1 && !Object.keys(urls).length) return say('Copied. Image URLs aren’t set yet, so images point at local files.');
      return say(card ? 'Copied the ' + modeLabel(mode) + '. Paste in the Webflow Designer or on the Page view' : 'Copied. Paste in the Webflow Designer');
    }
    if (b.dataset.copyHtml) {
      var hc = b.closest('.block[data-block]');
      var hid = hc && modeOf(hc.dataset.block) === 'static' ? 'htmls-' + hc.dataset.block : b.dataset.copyHtml;
      return say(copy('text/plain', withImages(JSON.parse(document.getElementById(hid).textContent))) ? 'HTML copied' : 'Copy blocked');
    }
    say(copy('text/plain', b.dataset.copyText) ? 'Prompt copied' : 'Copy blocked');
  });

  var imgStatus = document.querySelector('[data-img-status]');
  var imgCount = document.querySelector('[data-img-count]');
  function refreshImages() {
    var total = Object.keys(AVAIL).length;
    var set = Object.keys(AVAIL).filter(function (k) { return urls[k]; }).length;
    imgStatus.textContent = set ? set + ' of ' + total + ' image URLs set.' : 'No image URLs set yet. Copied blocks will point at local files.';
    imgCount.textContent = set + '/' + total;
  }
  document.querySelectorAll('[data-img-key]').forEach(function (inp) {
    inp.value = urls[inp.dataset.imgKey] || '';
    inp.addEventListener('change', function () {
      var v = inp.value.trim();
      if (v) urls[inp.dataset.imgKey] = v; else delete urls[inp.dataset.imgKey];
      try { localStorage.setItem(STORE, JSON.stringify(urls)); } catch (e) {}
      refreshImages();
      say('Image URL saved');
    });
  });
  refreshImages();

  var insp = document.querySelector('.inspector');
  var inspOut = document.querySelector('.inspector_out');
  insp.addEventListener('paste', function (e) {
    e.preventDefault();
    var types = Array.prototype.slice.call(e.clipboardData.types || []);
    var json = e.clipboardData.getData('application/json');
    var msg;
    if (!json) msg = 'No Webflow data on the clipboard (types: ' + (types.join(', ') || 'none') + '). The browser blocked the copy.';
    else {
      try {
        var d = JSON.parse(json);
        msg = 'OK: Webflow data found: ' + d.payload.nodes.length + ' elements, ' + d.payload.styles.length + ' classes, ' + ((d.payload.ix2 && d.payload.ix2.events.length) || 0) + ' interaction triggers.';
      } catch (err) { msg = 'Clipboard has data but it is not valid JSON: ' + err.message; }
    }
    inspOut.textContent = msg;
    insp.textContent = '';
  });

  var calBox = document.querySelector('[data-calibrate]');
  var calReport = document.querySelector('[data-calib-report]');
  var calDownload = document.querySelector('[data-calib-download]');
  var calReset = document.querySelector('[data-calib-reset]');
  var captured = null;

  function li(kind, text) { var el = document.createElement('li'); el.className = 'is-' + kind; el.textContent = text; calReport.appendChild(el); }

  function analyse(d) {
    calReport.textContent = '';
    var p = d.payload || {};
    var nodes = p.nodes || [], styles = p.styles || [], ix = p.ix2 || {};
    var nodeIds = {}, byId = {};
    nodes.forEach(function (n) { nodeIds[n._id] = true; });
    styles.forEach(function (s) { byId[s._id] = s; });
    li('info', nodes.length + ' elements, ' + styles.length + ' classes, ' + (ix.events || []).length + ' interaction events, ' + (ix.actionLists || []).length + ' action lists.');

    var multi = nodes.filter(function (n) { return (n.classes || []).length > 1; });
    if (multi.length) {
      var allCombo = true, linked = true;
      multi.forEach(function (n) {
        n.classes.forEach(function (id, i) {
          var s = byId[id]; if (!s) return;
          if (i > 0 && s.comb !== '&') allCombo = false;
          if (i > 0 && byId[n.classes[i - 1]] && (byId[n.classes[i - 1]].children || []).indexOf(id) === -1) linked = false;
        });
      });
      li(allCombo ? 'ok' : 'diff', allCombo ? 'Every class after the first is a combo (comb "&"). Matches the library.' : 'Webflow stored a non-combo class after the first one, the library will need an update. Please send the sample.');
      li(linked ? 'ok' : 'diff', linked ? 'Each combo is listed in the previous class’s children. Matches the library.' : 'Combos are not listed in the previous class’s children, the library adds that link. Please send the sample.');
    } else {
      li('info', 'No element with a combo class in this copy, so combo encoding could not be checked.');
    }

    var events = ix.events || [];
    if (!events.length) {
      li('diff', 'This copy has no classic interaction data. Select an element whose class has a Mouse hover interaction (Classic Interactions panel) and copy again.');
      return null;
    }
    var idPat = events.every(function (e) { return /^e(-\d+)?$/.test(e.id); }) && (ix.actionLists || []).every(function (a) { return /^a(-\d+)?$/.test(a.id); });
    li(idPat ? 'ok' : 'diff', idPat ? 'Event and action-list ids use e-N / a-N. Matches the library.' : 'Interaction ids use a different pattern: ' + events[0].id + ' / ' + ((ix.actionLists || [])[0] || {}).id + '. Please send the sample.');

    var formats = {}, prefix = null;
    events.forEach(function (e) {
      var t = e.target || {};
      var id = t.id || '';
      if (nodeIds[id]) formats.bare = true;
      else if (id.indexOf('|') > 0 && nodeIds[id.split('|')[1]]) { formats.prefixed = true; prefix = id.split('|')[0]; }
      else formats.other = (formats.other || []).concat([t.appliesTo + ':' + (id || t.selector || '?')]);
    });
    var result = null;
    if (formats.prefixed && !formats.bare) {
      result = { targetIdFormat: 'prefixed', prefix: prefix };
      li('diff', 'Webflow references pasted elements as "pageId|elementId". Saved: future copies will use that format.');
    } else if (formats.bare && !formats.prefixed) {
      result = { targetIdFormat: 'bare' };
      li('ok', 'Webflow references pasted elements by their element id. Matches the library.');
    }
    if (formats.other) li('diff', 'Some triggers point outside the copied elements (' + formats.other.slice(0, 3).join(', ') + '). Page triggers are expected here; they are never pasted.');

    var cls = events.filter(function (e) { return e.target && e.target.appliesTo === 'CLASS'; });
    if (cls.length) {
      var chainOk = cls.every(function (e) { return (e.target.styleBlockIds || []).every(function (g) { return byId[g]; }); });
      li(chainOk ? 'ok' : 'diff', chainOk ? 'Class triggers list the class chain in styleBlockIds. Matches the library.' : 'Class triggers reference classes that are not in the copy. Please send the sample.');
    } else {
      li('info', 'No class-based trigger in this copy (element triggers only).');
    }
    var guidsOk = true;
    (ix.actionLists || []).forEach(function (a) { (a.actionItemGroups || []).forEach(function (g) { g.actionItems.forEach(function (it) { var t = it.config.target || {}; (t.selectorGuids || []).forEach(function (x) { if (!byId[x]) guidsOk = false; }); }); }); });
    li(guidsOk ? 'ok' : 'diff', guidsOk ? 'Action targets use selector + selectorGuids from the copied classes. Matches the library.' : 'Action targets reference classes outside the copy.');
    return result;
  }

  function showCalib() {
    calReset.hidden = !calib;
    if (calib && !calReport.children.length) li(calib.targetIdFormat === 'prefixed' ? 'diff' : 'ok', 'Calibration saved: interaction targets use the ' + (calib.targetIdFormat === 'prefixed' ? '"pageId|elementId"' : 'element id') + ' format.');
  }
  calBox.addEventListener('paste', function (e) {
    e.preventDefault();
    var json = e.clipboardData.getData('application/json') || e.clipboardData.getData('text/plain');
    calBox.textContent = '';
    try {
      var d = JSON.parse(json);
      if (d.type !== '@webflow/XscpData') throw new Error('not Webflow data');
      captured = json;
      var r = analyse(d);
      if (r) { calib = r; try { localStorage.setItem(CALIB_KEY, JSON.stringify(r)); } catch (err) {} }
      calDownload.hidden = false;
      showCalib();
    } catch (err) {
      calReport.textContent = '';
      li('diff', 'That paste was not copied from the Webflow Designer (' + err.message + ').');
    }
  });
  calDownload.addEventListener('click', function () {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([captured], { type: 'application/json' }));
    a.download = 'webflow-ix2-sample.json';
    a.click();
  });
  calReset.addEventListener('click', function () {
    calib = null;
    try { localStorage.removeItem(CALIB_KEY); } catch (e) {}
    calReport.textContent = '';
    showCalib();
    say('Calibration reset');
  });
  showCalib();

  var state = { view: 'blocks', cat: '', tpl: '' };
  var title = document.getElementById('view-title');
  var meta = document.getElementById('view-meta');
  var tplControl = document.querySelector('[data-tpl-control]');
  var blocks = Array.prototype.slice.call(document.querySelectorAll('.block[data-block]'));
  var empty = document.querySelector('[data-empty]');
  var TITLES = { pages: 'Full pages', images: 'Images', checks: 'Paste checks', page: 'Page' };

  function render(moveFocus) {
    document.querySelectorAll('[data-view-panel]').forEach(function (p) { p.hidden = p.dataset.viewPanel !== state.view; });
    tplControl.hidden = state.view !== 'blocks';
    document.querySelectorAll('.side_item').forEach(function (s) {
      var current = s.dataset.view === state.view && (state.view !== 'blocks' || (s.dataset.cat || '') === state.cat);
      if (current) s.setAttribute('aria-current', 'true'); else s.removeAttribute('aria-current');
    });
    document.querySelectorAll('[data-tpl]').forEach(function (b) {
      if (b.classList.contains('segmented_btn')) b.setAttribute('aria-pressed', String(b.dataset.tpl === state.tpl));
    });
    if (state.view === 'blocks') {
      var n = 0;
      blocks.forEach(function (b) {
        var show = (!state.cat || b.dataset.cat === state.cat) && (!state.tpl || b.dataset.tplSlug === state.tpl);
        b.hidden = !show;
        if (show) n++;
      });
      empty.hidden = n > 0;
      title.textContent = state.cat || 'All blocks';
      meta.textContent = n + ' block' + (n === 1 ? '' : 's');
      observeVisible();
    } else {
      title.textContent = TITLES[state.view];
      meta.textContent = state.view === 'page' ? page.length + ' block' + (page.length === 1 ? '' : 's') : state.view === 'pages' ? fullCards.length + ' templates' : '';
      if (state.view === 'pages') fullCards.forEach(function (c) { var st = c.querySelector('.preview_stage'); if (!st.querySelector('.preview_frame').dataset.loaded) io.observe(st); });
    }
    if (moveFocus) { title.focus(); window.scrollTo({ top: 0 }); }
  }

  document.querySelectorAll('.side_item').forEach(function (s) {
    s.addEventListener('click', function () {
      state.view = s.dataset.view;
      if (state.view === 'blocks') state.cat = s.dataset.cat || '';
      render(true);
    });
  });
  tplControl.querySelectorAll('.segmented_btn').forEach(function (b) {
    b.addEventListener('click', function () { state.tpl = b.dataset.tpl; render(false); });
  });

  var WIDTHS = { desktop: 1440, tablet: 820, mobile: 390 };

  function layout(stage) {
    var frame = stage.querySelector('.preview_frame');
    if (!frame || !frame.dataset.loaded) return;
    var w = WIDTHS[stage.dataset.vp || 'desktop'];
    var avail = stage.clientWidth;
    var scale = Math.min(1, avail / w);
    frame.style.width = w + 'px';
    var docH = 900;
    if (frame.dataset.full) docH = { desktop: 900, tablet: 1024, mobile: 760 }[stage.dataset.vp || 'desktop'];
    else try { docH = Math.min(Math.max(Math.ceil(frame.contentDocument.body.getBoundingClientRect().height), 120), 4000); } catch (e) {}
    frame.style.width = w + 'px';
    frame.style.height = docH + 'px';
    frame.style.transform = 'scale(' + scale + ')';
    frame.style.left = Math.max(0, (avail - w * scale) / 2) + 'px';
    stage.style.height = Math.ceil(docH * scale) + 'px';
  }

  function previewDoc(frame) {
    var doc = JSON.parse(document.getElementById(frame.dataset.preview).textContent);
    if (frame.dataset.full) {
      if (frame.dataset.mode !== 'static') return doc;
      var at = doc.indexOf('<div class="page-wrapper">');
      return doc.slice(0, at) + '<div class="page-wrapper">' + fullIds(frame.dataset.full).map(function (id) {
        return JSON.parse(document.getElementById('htmls-' + id).textContent).replace(/lib-image:([A-Za-z0-9_-]+)/g, function (m, key) { return AVAIL[key] || AVAIL.placeholder; });
      }).join('') + '</div></body></html>';
    }
    var k = frame.dataset.preview.slice(3), still = document.getElementById('htmls-' + k), open = '<div class="page-wrapper">';
    if (frame.dataset.mode !== 'static' || !still || doc.indexOf(open) === -1) return doc;
    var html = JSON.parse(still.textContent).replace(/lib-image:([A-Za-z0-9_-]+)/g, function (m, key) { return AVAIL[key] || AVAIL.placeholder; });
    return doc.slice(0, doc.indexOf(open)) + open + html + '</div></body></html>';
  }
  function reloadPreview(stage, mode) {
    var frame = stage && stage.querySelector('.preview_frame');
    if (!frame) return;
    frame.dataset.mode = mode;
    if (frame.dataset.loaded) frame.srcdoc = previewDoc(frame);
  }

  var ro = new ResizeObserver(function (entries) { entries.forEach(function (en) { layout(en.target); }); });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var stage = en.target;
      io.unobserve(stage);
      var frame = stage.querySelector('.preview_frame');
      if (!frame || frame.dataset.loaded) return;
      frame.addEventListener('load', function () {
        frame.dataset.loaded = '1';
        layout(stage);
        setTimeout(function () { layout(stage); }, 900);
      });
      frame.srcdoc = previewDoc(frame);
      ro.observe(stage);
    });
  }, { rootMargin: '800px 0px' });

  function observeVisible() {
    blocks.forEach(function (b) {
      if (b.hidden) return;
      var stage = b.querySelector('.preview_stage');
      var frame = stage && stage.querySelector('.preview_frame');
      if (frame && !frame.dataset.loaded) io.observe(stage);
    });
  }

  document.querySelectorAll('[data-vp-control]').forEach(function (group) {
    var stage = group.closest('.preview').querySelector('.preview_stage');
    group.querySelectorAll('.segmented_btn').forEach(function (b) {
      b.addEventListener('click', function () {
        group.querySelectorAll('.segmented_btn').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        stage.dataset.vp = b.dataset.vp;
        layout(stage);
        setTimeout(function () { layout(stage); }, 400);
      });
    });
  });

  var PAGE_KEY = 'blocklib:page';
  var KNOWN_ACTIONS = { STYLE_OPACITY: 1, TRANSFORM_MOVE: 1, TRANSFORM_SCALE: 1, TRANSFORM_ROTATE: 1, STYLE_SIZE: 1 };
  var ALL_MEDIA = ['main', 'medium', 'small', 'tiny'];
  var page = [];
  var clip = null;
  var selected = null;
  var pageSel = null;
  var pageList = document.querySelector('[data-page-list]');
  var pageEmpty = document.querySelector('[data-page-empty]');
  var pageReport = document.querySelector('[data-page-report]');
  var pageCount = document.querySelector('[data-page-count]');
  var clipStatus = document.querySelector('[data-clip-status]');
  var pageFile = document.querySelector('[data-page-file]');

  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function (c) { var r = Math.random() * 16 | 0; return (c === 'x' ? r : (r & 3 | 8)).toString(16); });
  }
  function plural(n, word) { return n + ' ' + word + (n === 1 ? '' : /s$/.test(word) ? 'es' : 's'); }

  function setClip(text, src, name, tpl, mode) {
    clip = { text: text, src: src || null, name: name || 'Pasted block', tpl: tpl || '', mode: mode || 'interactive', sent: adaptForWebflow(withImages(text)) };
    clipStatus.textContent = 'On the clipboard: ';
    clipStatus.appendChild(el('strong', '', clip.name));
    clipStatus.appendChild(document.createTextNode((clip.tpl ? ', ' + clip.tpl : '') + ', ' + modeLabel(clip.mode)));
  }
  function selectBlock(card) {
    if (selected && selected !== card) { selected.classList.remove('is-selected'); selected.querySelector('.block_selected').hidden = true; }
    selected = card;
    if (card) { card.classList.add('is-selected'); card.querySelector('.block_selected').hidden = false; }
  }

  function renumber(ix, used) {
    var base, n = ix.events.length * 2 + ix.actionLists.length + 2, clash = true;
    while (clash) {
      base = 100000 + Math.floor(Math.random() * 800000);
      clash = false;
      for (var i = 0; i <= n; i++) if (used['e-' + (base + i)] || used['a-' + (base + i)]) { clash = true; break; }
    }
    var ev = {}, li = {}, k = 0;
    ix.events.forEach(function (e) { ev[e.id] = 'e-' + (base + (++k)); });
    function evId(old) { if (!old) return old; if (!ev[old]) ev[old] = 'e-' + (base + (++k)); return ev[old]; }
    k = 0;
    ix.actionLists.forEach(function (a) { li[a.id] = 'a-' + (base + (++k)); });
    k = ix.events.length;
    ix.actionLists.forEach(function (a) {
      var old = a.id; a.id = li[old];
      a.actionItemGroups.forEach(function (g) { g.actionItems.forEach(function (it) { it.id = String(it.id).indexOf(old) === 0 ? a.id + String(it.id).slice(old.length) : a.id + '-n-' + uuid().slice(0, 4); }); });
      used[a.id] = true;
    });
    ix.events.forEach(function (e) {
      e.id = ev[e.id];
      var c = e.action.config;
      c.actionListId = li[c.actionListId];
      if (c.autoStopEventId) c.autoStopEventId = evId(c.autoStopEventId);
      used[e.id] = true;
    });
    Object.keys(ev).forEach(function (o) { used[ev[o]] = true; });
  }

  function usedIds(except) {
    var used = {};
    page.forEach(function (it) {
      if (it === except) return;
      var ix = it.data.payload.ix2;
      ix.events.forEach(function (e) { used[e.id] = true; if (e.action.config.autoStopEventId) used[e.action.config.autoStopEventId] = true; });
      ix.actionLists.forEach(function (a) { used[a.id] = true; });
    });
    return used;
  }

  function instantiate(text) {
    var d = JSON.parse(text);
    if (!d || d.type !== '@webflow/XscpData' || !d.payload || !Array.isArray(d.payload.nodes)) throw new Error('not block data');
    var p = d.payload, skipped = [], unverified = 0;
    p.styles = p.styles || [];
    var ix = p.ix2 && typeof p.ix2 === 'object' ? p.ix2 : {};
    ix = p.ix2 = { interactions: ix.interactions || [], events: ix.events || [], actionLists: ix.actionLists || [] };
    var ids = {}, styleIds = {};
    p.nodes.forEach(function (n) { ids[n._id] = uuid(); });
    p.styles.forEach(function (s) { styleIds[s._id] = true; });
    p.nodes.forEach(function (n) {
      n._id = ids[n._id];
      if (n.children) n.children = n.children.filter(function (c) { return ids[c]; }).map(function (c) { return ids[c]; });
      if (n.classes) n.classes = n.classes.filter(function (c) { return styleIds[c]; });
    });
    function nodeId(id) { id = String(id || ''); return ids[id] || ids[id.split('|').pop()] || null; }
    function hasClasses(list) { return (list || []).every(function (g) { return styleIds[g]; }); }
    function firstWith(chain) {
      for (var i = 0; i < p.nodes.length; i++) {
        var c = p.nodes[i].classes || [];
        if (chain.length && chain.every(function (g, j) { return c[j] === g; })) return p.nodes[i]._id;
      }
      return null;
    }
    ix.actionLists = ix.actionLists.filter(function (a) {
      a.actionItemGroups = (a.actionItemGroups || []).map(function (g) {
        g.actionItems = (g.actionItems || []).filter(function (it) {
          var t = it.config && it.config.target;
          if (!t) { skipped.push('animation step without a target'); return false; }
          if (t.selectorGuids && !hasClasses(t.selectorGuids)) { skipped.push('animation step whose target class is not in the block'); return false; }
          if (t.id) { var id = nodeId(t.id); if (!id) { skipped.push('animation step whose target element is not in the block'); return false; } t.id = id; }
          if (!KNOWN_ACTIONS[it.actionTypeId]) unverified++;
          return true;
        });
        return g;
      }).filter(function (g) { return g.actionItems.length; });
      return a.actionItemGroups.length;
    });
    var lists = {};
    ix.actionLists.forEach(function (a) { lists[a.id] = true; });
    ix.events = ix.events.filter(function (e) {
      var c = e.action && e.action.config;
      if (!c || !lists[c.actionListId]) { skipped.push('trigger with no usable animation'); return false; }
      var t = e.target || (e.targets || [])[0];
      if (!t) { skipped.push('trigger without a target'); return false; }
      var id = nodeId(t.id);
      if (t.appliesTo === 'CLASS') {
        if (!(t.styleBlockIds || []).length || !hasClasses(t.styleBlockIds)) { skipped.push('trigger whose class is not in the block'); return false; }
        id = id || firstWith(t.styleBlockIds);
      }
      if (!id) { skipped.push('trigger outside the block (page or missing element)'); return false; }
      t.id = id;
      e.target = t;
      e.targets = [JSON.parse(JSON.stringify(t))];
      if (!Array.isArray(e.mediaQueries) || !e.mediaQueries.length) e.mediaQueries = ALL_MEDIA.slice();
      return true;
    });
    var live = {};
    ix.events.forEach(function (e) { live[e.action.config.actionListId] = true; });
    ix.actionLists = ix.actionLists.filter(function (a) { return live[a.id]; });
    renumber(ix, usedIds());
    return { data: d, report: { nodes: p.nodes.length, styles: p.styles.length, kept: ix.events.length, skipped: skipped, unverified: unverified } };
  }

  function styleKeys(styles) {
    var parent = {}, byId = {}, keys = {};
    styles.forEach(function (s) { byId[s._id] = s; (s.children || []).forEach(function (c) { parent[c] = s._id; }); });
    function key(id, depth) { var s = byId[id]; return (parent[id] && depth < 8 ? key(parent[id], depth + 1) + '&' : '') + s.name; }
    styles.forEach(function (s) { keys[s._id] = key(s._id, 0); });
    return keys;
  }

  function mergePage(list) {
    var page = list || pageItems();
    var first = page[0].data;
    var out = { type: first.type, payload: { nodes: [], styles: [], assets: [], ix1: [], ix2: { interactions: [], events: [], actionLists: [] } }, meta: first.meta || {} };
    var kept = {}, clashes = {}, sigs = {}, assets = {}, dupes = 0;
    page.forEach(function (it) {
      var p = JSON.parse(JSON.stringify(it.data.payload));
      var keys = styleKeys(p.styles), map = {};
      p.styles.forEach(function (s) {
        var k = keys[s._id], have = kept[k];
        if (!have) { kept[k] = s; map[s._id] = s._id; out.payload.styles.push(s); return; }
        map[s._id] = have._id;
        if (have.styleLess !== s.styleLess || JSON.stringify(have.variants || {}) !== JSON.stringify(s.variants || {})) clashes[s.name] = true;
      });
      p.styles.forEach(function (s) {
        var target = kept[keys[s._id]];
        (s.children || []).forEach(function (c) { var m = map[c]; if (m && target.children.indexOf(m) === -1) target.children.push(m); });
      });
      p.styles.forEach(function (s) { if (kept[keys[s._id]] === s) s.children = (s.children || []).map(function (c) { return map[c] || c; }).filter(function (c, i, a) { return a.indexOf(c) === i; }); });
      function mapAll(list) { return (list || []).map(function (g) { return map[g] || g; }); }
      p.nodes.forEach(function (n) { if (n.classes) n.classes = mapAll(n.classes); out.payload.nodes.push(n); });
      (p.assets || []).forEach(function (a) { var k = a._id || JSON.stringify(a); if (!assets[k]) { assets[k] = true; out.payload.assets.push(a); } });
      var listById = {}, drop = {};
      p.ix2.actionLists.forEach(function (a) {
        listById[a.id] = a;
        a.actionItemGroups.forEach(function (g) { g.actionItems.forEach(function (x) { var t = x.config.target; if (t.selectorGuids) t.selectorGuids = mapAll(t.selectorGuids); }); });
      });
      p.ix2.events.forEach(function (e) {
        [e.target].concat(e.targets || []).forEach(function (t) { if (t && t.styleBlockIds) t.styleBlockIds = mapAll(t.styleBlockIds); });
        if (e.target.appliesTo !== 'CLASS') return;
        var a = listById[e.action.config.actionListId];
        var sig = e.eventTypeId + '|' + e.target.styleBlockIds.join(',') + '|' + (e.mediaQueries || []).join(',') + '|' + JSON.stringify(a.actionItemGroups.map(function (g) { return g.actionItems.map(function (x) { return [x.actionTypeId, x.config]; }); }));
        if (sigs[sig]) { drop[e.id] = true; dupes++; } else sigs[sig] = true;
      });
      var live = {};
      p.ix2.events.forEach(function (e) { if (!drop[e.id]) { live[e.action.config.actionListId] = true; out.payload.ix2.events.push(e); } });
      p.ix2.actionLists.forEach(function (a) { if (live[a.id]) out.payload.ix2.actionLists.push(a); });
    });
    return { data: out, clashes: Object.keys(clashes), dupes: dupes };
  }

  function pageItems() { return page; }
  var FULL_KEY = 'blocklib:full-modes';
  var fullModes = {};
  try { fullModes = JSON.parse(localStorage.getItem(FULL_KEY) || '{}') || {}; } catch (e) {}
  var fullCards = [].slice.call(document.querySelectorAll('[data-page-tpl]'));
  function fullIds(slug) { return JSON.parse(document.getElementById('tplp-' + slug).textContent); }
  function fullMode(slug) { return fullModes[slug] === 'static' ? 'static' : 'interactive'; }
  function setFullMode(slug, mode, announce) {
    if (mode === 'static') fullModes[slug] = 'static'; else delete fullModes[slug];
    try { localStorage.setItem(FULL_KEY, JSON.stringify(fullModes)); } catch (e) {}
    var card = document.getElementById('p-' + slug);
    if (!card) return;
    card.querySelectorAll('[data-full-mode] .segmented_btn').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.mode === fullMode(slug))); });
    reloadPreview(card.querySelector('.preview_stage'), fullMode(slug));
    if (announce) say(mode === 'static' ? 'Static page: no scripts, interactions or motion' : 'Interactive page');
  }
  function fullItems(slug) {
    var mode = fullMode(slug), name = document.getElementById('p-' + slug).dataset.tplName;
    return fullIds(slug).map(function (id) {
      var made = instantiate(document.getElementById(sourceId(id, mode)).textContent);
      return { uid: uuid(), src: id, name: document.getElementById('t-' + id).textContent, tpl: name, mode: mode, data: made.data, report: made.report };
    });
  }

  function note(kind, text) { var el = document.createElement('li'); el.className = 'is-' + kind; el.textContent = text; pageReport.appendChild(el); }
  function resultText(r) {
    var t = 'Pasted: ' + plural(r.nodes, 'element') + ', ' + plural(r.styles, 'class') + ', ' + plural(r.kept, 'interaction trigger') + ' kept';
    if (r.skipped.length) t += '; ' + r.skipped.length + ' skipped (' + r.skipped.filter(function (s, i, a) { return a.indexOf(s) === i; }).join('; ') + ')';
    if (r.unverified) t += '; ' + plural(r.unverified, 'animation step') + ' of a type this library does not generate, kept as is';
    return t + '.';
  }

  function savePage() {
    try { localStorage.setItem(PAGE_KEY, JSON.stringify(page)); }
    catch (e) { say('Page is too large to save in this browser. Use Download page to keep it'); }
  }

  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
  function action(label, name, uid, disabled) {
    var b = el('button', 'link-btn', label);
    b.type = 'button'; b.dataset.pageAct = name; b.dataset.uid = uid; b.disabled = !!disabled;
    return b;
  }

  function renderPage() {
    pageList.textContent = '';
    page.forEach(function (it, i) {
      var card = el('article', 'block' + (it.uid === pageSel ? ' is-selected' : ''));
      card.dataset.uid = it.uid; card.tabIndex = 0;
      card.setAttribute('aria-label', 'Position ' + (i + 1) + ': ' + it.name);
      var top = el('div', 'block_top'), info = el('div'), eyebrow = el('p', 'block_eyebrow', 'Position ' + (i + 1) + (it.tpl ? ' · ' + it.tpl : ''));
      var badge = el('span', 'block_selected', 'Selected'); badge.hidden = it.uid !== pageSel; eyebrow.appendChild(badge);
      info.appendChild(eyebrow); info.appendChild(el('h2', 'block_title', it.name));
      info.appendChild(el('p', 'block_result' + (it.report.skipped.length ? ' is-warn' : ''), resultText(it.report)));
      var acts = el('div', 'block_actions'), more = el('div', 'block_more');
      more.className = 'block_tools';
      var canSwitch = it.src && document.getElementById('wfs-' + it.src);
      var seg = el('div', 'segmented');
      seg.setAttribute('role', 'group');
      seg.setAttribute('aria-label', 'Interactions for ' + it.name);
      if (!canSwitch) seg.title = 'Fixed: this block was pasted from outside the library';
      [['interactive', 'Interactive'], ['static', 'Static']].forEach(function (m) {
        var sb = el('button', 'segmented_btn', m[1]);
        sb.type = 'button'; sb.dataset.pageAct = 'mode'; sb.dataset.uid = it.uid; sb.dataset.mode = m[0];
        sb.setAttribute('aria-pressed', String(it.mode === m[0]));
        sb.disabled = !canSwitch;
        seg.appendChild(sb);
      });
      more.appendChild(seg);
      more.appendChild(el('span', 'block_sep'));
      more.appendChild(action('Move up', 'up', it.uid, i === 0));
      more.appendChild(action('Move down', 'down', it.uid, i === page.length - 1));
      more.appendChild(action('Duplicate', 'dup', it.uid));
      more.appendChild(action('Copy', 'copy', it.uid));
      more.appendChild(el('span', 'block_sep'));
      var rm = action('Remove', 'remove', it.uid);
      rm.classList.add('is-danger');
      more.appendChild(rm);
      acts.appendChild(more); top.appendChild(info); top.appendChild(acts); card.appendChild(top);
      var prev = el('div', 'preview');
      if (it.src && document.getElementById('pv-' + it.src)) {
        var stage = el('div', 'preview_stage'); stage.dataset.vp = 'desktop';
        var frame = el('iframe', 'preview_frame'); frame.title = it.name + ' preview'; frame.tabIndex = -1; frame.dataset.preview = 'pv-' + it.src; frame.dataset.mode = it.mode;
        stage.appendChild(frame); prev.appendChild(stage); card.appendChild(prev);
        io.observe(stage);
      } else {
        prev.appendChild(el('p', 'preview_empty', it.src ? 'No visual output.' : 'No preview: this block was pasted from outside the library.'));
        card.appendChild(prev);
      }
      pageList.appendChild(card);
    });
    pageEmpty.hidden = page.length > 0;
    pageCount.textContent = page.length || '';
    if (state.view === 'page') meta.textContent = plural(page.length, 'block');
  }

  function indexOf(uid) { for (var i = 0; i < page.length; i++) if (page[i].uid === uid) return i; return -1; }

  function pasteInto(text, src, name, tpl, mode) {
    var made;
    try { made = instantiate(text); }
    catch (e) { say('Nothing to paste: the clipboard does not hold a block'); return false; }
    var item = { uid: uuid(), src: src || null, name: name || 'Pasted block', tpl: tpl || '', mode: mode || (text.indexOf('"data-interactions"') !== -1 ? 'static' : 'interactive'), data: made.data, report: made.report };
    var at = indexOf(pageSel);
    page.splice(at === -1 ? page.length : at + 1, 0, item);
    pageSel = item.uid;
    pageReport.textContent = '';
    savePage(); renderPage();
    say('Pasted at position ' + (indexOf(item.uid) + 1) + (made.report.skipped.length ? '. ' + plural(made.report.skipped.length, 'interaction part') + ' skipped' : ''));
    return true;
  }
  function pasteClip() {
    if (!clip) return say('Clipboard is empty. Select a block in the library and copy it first');
    pasteInto(clip.text, clip.src, clip.name, clip.tpl, clip.mode);
  }
  function sourceText(it) { return JSON.stringify(it.data); }

  document.addEventListener('click', function (e) {
    var fm = e.target.closest('[data-full-mode] .segmented_btn');
    if (fm) return setFullMode(fm.closest('[data-full-mode]').dataset.fullMode, fm.dataset.mode, true);
    var cf = e.target.closest('[data-copy-full]');
    if (cf) {
      var items = fullItems(cf.dataset.copyFull), merged = mergePage(items), mp = merged.data.payload;
      var okf = copy('application/json', adaptForWebflow(withImages(JSON.stringify(merged.data))));
      return say(okf ? 'Copied the ' + modeLabel(fullMode(cf.dataset.copyFull)) + ' of the full page: ' + plural(items.length, 'section') + ', ' + plural(mp.nodes.length, 'element') + ', ' + plural(mp.ix2.events.length, 'interaction trigger') + '. Paste Global styles first' : 'Copy blocked. Open this page directly in Chrome or Edge');
    }
    var of = e.target.closest('[data-open-full]');
    if (of) {
      var added = fullItems(of.dataset.openFull);
      page = page.concat(added);
      pageSel = null; pageReport.textContent = '';
      savePage(); renderPage();
      state.view = 'page'; render(true);
      return say('Added ' + plural(added.length, 'section') + ' to the Page view' + (page.length > added.length ? ', after the blocks already there' : ''));
    }
    var sb = e.target.closest('[data-show-blocks]');
    if (sb) { state.view = 'blocks'; state.cat = ''; state.tpl = sb.dataset.showBlocks; return render(true); }
    var go = e.target.closest('[data-goto]');
    if (go) {
      state.view = 'blocks'; state.cat = ''; state.tpl = ''; render(false);
      var target = document.getElementById('c-' + go.dataset.goto);
      if (target) { selectBlock(target); target.scrollIntoView({ block: 'start' }); target.focus({ preventScroll: true }); }
      return;
    }
    var add = e.target.closest('[data-add-page]');
    if (add) {
      var c = add.closest('.block');
      selectBlock(c);
      var am = modeOf(add.dataset.addPage), at = document.getElementById(sourceId(add.dataset.addPage, am)).textContent;
      setClip(at, add.dataset.addPage, c.querySelector('.block_title').textContent, c.dataset.tplName, am);
      pageSel = null;
      if (pasteInto(at, add.dataset.addPage, c.querySelector('.block_title').textContent, c.dataset.tplName, am)) say('Added the ' + modeLabel(am) + ' to the end of the page');
      return;
    }
    var act = e.target.closest('[data-page-act]');
    if (act) {
      var i = indexOf(act.dataset.uid), it = page[i], kind = act.dataset.pageAct;
      if (!it) return;
      pageSel = it.uid;
      if (kind === 'copy') {
        var okc = copy('application/json', adaptForWebflow(withImages(sourceText(it))));
        setClip(sourceText(it), it.src, it.name, it.tpl, it.mode);
        renderPage();
        return say(okc ? 'Copied. Paste here or in the Webflow Designer' : 'Copied inside the app only: the browser blocked the system clipboard');
      }
      if (kind === 'dup') return void pasteInto(sourceText(it), it.src, it.name, it.tpl, it.mode);
      if (kind === 'mode') {
        var next = act.dataset.mode, made;
        if (next === it.mode) return;
        try { made = instantiate(document.getElementById(sourceId(it.src, next)).textContent); } catch (err) { return say('This block has no ' + modeLabel(next)); }
        it.mode = next; it.data = made.data; it.report = made.report;
        say('Switched to the ' + modeLabel(next) + '. Content and classes are unchanged');
      }
      if (kind === 'remove') { page.splice(i, 1); pageSel = (page[i] || page[i - 1] || {}).uid || null; say('Removed'); }
      if (kind === 'up' || kind === 'down') { var j = kind === 'up' ? i - 1 : i + 1; page.splice(j, 0, page.splice(i, 1)[0]); say('Moved to position ' + (j + 1)); }
      pageReport.textContent = '';
      savePage(); renderPage();
      var again = pageList.querySelector('[data-uid="' + it.uid + '"][data-page-act="' + kind + '"]' + (kind === 'mode' ? '[data-mode="' + it.mode + '"]' : ''));
      if (again && !again.disabled) again.focus();
      return;
    }
    if (e.target.closest('[data-page-paste]')) return pasteClip();
    if (e.target.closest('[data-page-copy]')) {
      if (!page.length) return say('The page is empty');
      var m = mergePage(), ok = copy('application/json', adaptForWebflow(withImages(JSON.stringify(m.data)))), p = m.data.payload;
      pageReport.textContent = '';
      note(ok ? 'ok' : 'diff', ok ? 'Copied ' + plural(page.length, 'block') + ' as one paste: ' + plural(p.nodes.length, 'element') + ', ' + plural(p.styles.length, 'class') + ', ' + plural(p.ix2.events.length, 'interaction trigger') + '.' : 'The browser blocked the copy. Open this page directly in Chrome or Edge.');
      if (m.dupes) note('info', plural(m.dupes, 'repeated class interaction') + ' merged, so a class does not animate twice.');
      if (m.clashes.length) note('diff', 'Classes with the same name but different styles (first one kept): ' + m.clashes.slice(0, 12).join(', ') + (m.clashes.length > 12 ? ' and ' + (m.clashes.length - 12) + ' more' : '') + '. This happens when blocks from different templates share a page.');
      return say(ok ? 'Page copied. Paste in the Webflow Designer' : 'Copy blocked');
    }
    if (e.target.closest('[data-page-download]')) {
      if (!page.length) return say('The page is empty');
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([JSON.stringify({ type: 'blocklib/page', version: 1, items: page })], { type: 'application/json' }));
      a.download = 'block-library-page.json';
      a.click();
      return;
    }
    if (e.target.closest('[data-page-import]')) return pageFile.click();
    if (e.target.closest('[data-page-clear]')) {
      if (!page.length) return;
      page = []; pageSel = null; pageReport.textContent = '';
      savePage(); renderPage();
      return say('Page cleared');
    }
    var inst = e.target.closest('[data-page-list] .block');
    if (inst && !e.target.closest('button, a, summary')) { pageSel = inst.dataset.uid; renderPage(); return; }
    var mb = e.target.closest('[data-mode-control] .segmented_btn');
    if (mb) return setMode(mb.closest('[data-mode-control]').dataset.modeControl, mb.dataset.mode, true);
    var card = e.target.closest('.block[data-block]');
    if (card && !e.target.closest('button, a, summary, input')) selectBlock(card);
  });

  function setMode(k, mode, announce) {
    if (mode === 'static') modes[k] = 'static'; else delete modes[k];
    try { localStorage.setItem(MODE_KEY, JSON.stringify(modes)); } catch (e) {}
    var card = document.getElementById('c-' + k);
    if (!card) return;
    mode = modeOf(k);
    card.querySelectorAll('[data-mode-control] .segmented_btn').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.mode === mode)); });
    var note = card.querySelector('[data-mode-note]');
    if (note) note.textContent = mode === 'static' ? note.dataset.noteOff : note.dataset.noteOn;
    var link = card.querySelector('[data-json]');
    if (link) link.setAttribute('href', 'json/' + k + (mode === 'static' ? '-static' : '') + '.json');
    reloadPreview(card.querySelector('.preview_stage'), mode);
    if (announce) say(mode === 'static' ? 'Static version: no scripts, interactions or motion' : 'Interactive version');
  }
  Object.keys(modes).forEach(function (k) { setMode(k, modes[k], false); });
  Object.keys(fullModes).forEach(function (k) { setFullMode(k, fullModes[k], false); });

  document.addEventListener('focusin', function (e) {
    var card = e.target.closest && e.target.closest('.block[data-block]');
    if (card && e.target === card) selectBlock(card);
  });

  function loadItems(items) {
    var n = 0, bad = 0;
    items.forEach(function (it) {
      try {
        var made = instantiate(JSON.stringify(it.data || it));
        page.push({ uid: uuid(), src: it.src && document.getElementById('wf-' + it.src) ? it.src : null, name: it.name || 'Imported block', tpl: it.tpl || '', mode: it.mode === 'static' ? 'static' : 'interactive', data: made.data, report: made.report });
        n++;
      } catch (e) { bad++; }
    });
    return { n: n, bad: bad };
  }
  pageFile.addEventListener('change', function () {
    var f = pageFile.files[0];
    if (!f) return;
    var r = new FileReader();
    r.onload = function () {
      var res;
      try {
        var d = JSON.parse(r.result);
        res = loadItems(d.type === 'blocklib/page' && Array.isArray(d.items) ? d.items : [d]);
      } catch (e) { res = { n: 0, bad: 1 }; }
      pageFile.value = '';
      savePage(); renderPage();
      say(res.n ? 'Imported ' + plural(res.n, 'block') + (res.bad ? ', ' + res.bad + ' not readable' : '') : 'That file does not contain blocks');
    };
    r.readAsText(f);
  });

  function editable(t) { return t && t.closest && t.closest('input, textarea, [contenteditable="true"]'); }
  document.addEventListener('copy', function (e) {
    if (inCopy || editable(e.target) || String(window.getSelection())) return;
    var text, src, name, tpl, mode;
    if (state.view === 'page' && indexOf(pageSel) !== -1) {
      var it = page[indexOf(pageSel)];
      text = sourceText(it); src = it.src; name = it.name; tpl = it.tpl; mode = it.mode;
    } else if (state.view === 'blocks' && selected && !selected.hidden) {
      mode = modeOf(selected.dataset.block);
      text = document.getElementById(sourceId(selected.dataset.block, mode)).textContent;
      src = selected.dataset.block; name = selected.querySelector('.block_title').textContent; tpl = selected.dataset.tplName;
    } else return;
    setClip(text, src, name, tpl, mode);
    e.clipboardData.setData('application/json', clip.sent);
    e.preventDefault();
    say('Copied ' + name + ' (' + modeLabel(mode) + '). Paste on the Page view or in the Webflow Designer');
  });
  document.addEventListener('paste', function (e) {
    if (state.view !== 'page' || editable(e.target)) return;
    e.preventDefault();
    var sys = e.clipboardData.getData('application/json') || e.clipboardData.getData('text/plain');
    if (clip && (!sys || sys === clip.sent)) return pasteClip();
    if (sys) return void pasteInto(sys, null, 'Pasted block', '');
    pasteClip();
  });

  try {
    var saved = JSON.parse(localStorage.getItem(PAGE_KEY) || '[]');
    if (Array.isArray(saved)) page = saved.filter(function (it) { return it && it.uid && it.data && it.data.payload && it.report; });
    page.forEach(function (it) { it.mode = it.mode === 'static' ? 'static' : 'interactive'; });
  } catch (e) {}
  clipStatus.textContent = 'Nothing copied yet. Select a block in the library and copy it.';
  renderPage();

  render(false);
})();
