/* PizarraPad "My classes": save a class list once and use it in every tool.
   Everything stays in this browser (localStorage key pp-classes). Nothing is sent anywhere. */
(function () {
  var K = 'pp-classes';
  function load() {
    try { var d = JSON.parse(localStorage.getItem(K) || 'null'); if (d && d.list) return d; } catch (e) {}
    return { list: [], active: '' };
  }
  function save(d) { try { localStorage.setItem(K, JSON.stringify(d)); } catch (e) {} }
  function uid() { return 'c' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function names(text) { return String(text).split('\n').map(function (s) { return s.trim(); }).filter(Boolean); }
  function find(d, id) { for (var i = 0; i < d.list.length; i++) if (d.list[i].id === id) return d.list[i]; return null; }
  window.PPClasses = { load: load, save: save, uid: uid, esc: esc, names: names, find: find };

  // remember the tools a teacher uses, for the Today screen
  try {
    var p = location.pathname;
    if (/^\/tools\/[a-z-]+\/$/.test(p) && p !== '/tools/whiteboard-backgrounds/') {
      var r = JSON.parse(localStorage.getItem('pp-recent') || '[]').filter(function (x) { return x !== p; });
      r.unshift(p); localStorage.setItem('pp-recent', JSON.stringify(r.slice(0, 8)));
    }
  } catch (e) {}

  // a "Class" bar above a tool's list of names: <div class="clsbar" data-for="textareaId" data-max="12"></div>
  function bar(el) {
    var ta = document.getElementById(el.dataset.for); if (!ta) return;
    var max = +el.dataset.max || 0, msg = '';
    function use(c) {
      ta.value = (max ? c.names.slice(0, max) : c.names).join('\n');
      ta.dispatchEvent(new Event('input', { bubbles: true }));
      msg = 'Loaded ' + c.name + ': ' + c.names.length + ' names' + (max && c.names.length > max ? ' (the first ' + max + ' race)' : '');
    }
    function render(saving) {
      var d = load();
      var opts = d.list.map(function (c) { return '<option value="' + c.id + '"' + (c.id === d.active ? ' selected' : '') + '>' + esc(c.name) + ' (' + c.names.length + ')</option>'; }).join('');
      el.innerHTML = saving
        ? '<input type="text" class="clsName" maxlength="40" placeholder="Class name, e.g. Grade 5 Rizal"><button type="button" class="clsOk">Save class</button><button type="button" class="clsNo">Cancel</button>'
        : '<label>👥 <select aria-label="Load a saved class"><option value="">' + (d.list.length ? 'Load a class…' : 'No saved classes yet') + '</option>' + opts + '</select></label>'
          + '<button type="button" class="clsSave">Save these names as a class</button><a href="/today/#classes">Manage classes</a>'
          + (msg ? '<span class="clsMsg">' + esc(msg) + '</span>' : '');
      if (saving) {
        var inp = el.querySelector('.clsName'); inp.focus();
        var ok = function () {
          var n = names(ta.value), nm = inp.value.trim();
          if (!nm) { inp.focus(); return; }
          var d2 = load(), ex = null;
          for (var i = 0; i < d2.list.length; i++) if (d2.list[i].name.toLowerCase() === nm.toLowerCase()) ex = d2.list[i];
          if (ex) ex.names = n; else { ex = { id: uid(), name: nm, names: n }; d2.list.push(ex); }
          d2.active = ex.id; save(d2); msg = 'Saved ' + nm + ' (' + n.length + ' names). It’s ready in every tool.'; render(false);
        };
        el.querySelector('.clsOk').onclick = ok;
        inp.onkeydown = function (e) { if (e.key === 'Enter') ok(); if (e.key === 'Escape') render(false); };
        el.querySelector('.clsNo').onclick = function () { render(false); };
        return;
      }
      el.querySelector('select').onchange = function () {
        var d2 = load(), c = find(d2, this.value); if (!c) return;
        use(c); d2.active = c.id; save(d2); render(false);
      };
      el.querySelector('.clsSave').onclick = function () {
        if (!names(ta.value).length) { msg = 'Type or paste the names first.'; render(false); return; }
        msg = ''; render(true);
      };
    }
    var q = new URLSearchParams(location.search).get('class');
    if (q) { var d = load(), c = find(d, q); if (c) { use(c); d.active = c.id; save(d); } history.replaceState(null, '', location.pathname); }
    render(false);
  }
  function init() { var b = document.querySelectorAll('.clsbar'); for (var i = 0; i < b.length; i++) bar(b[i]); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
