/* "Keep PizarraPad one tap away": shown once a teacher has visited on 3 different days. Dismissed for good with ✕.
   Visit days are counted in this browser only (localStorage key pp-visits). */
(function () {
  var K = 'pp-visits', d, today = new Date().toISOString().slice(0, 10), deferred = null;
  try { d = JSON.parse(localStorage.getItem(K) || '{}'); } catch (e) { return; }
  d.days = (d.days || []).filter(function (x) { return x !== today; }).concat(today).slice(-10);
  try { localStorage.setItem(K, JSON.stringify(d)); } catch (e) {}
  var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone;
  addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; var b = document.querySelector('#ppPin .pin-go'); if (b) b.hidden = false; });
  if (d.pinDone || standalone || d.days.length < 3) return;
  var ua = navigator.userAgent, ios = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1),
      mac = /Mac/.test(navigator.platform || ua), android = /Android/.test(ua);
  var how = ios ? 'On iPad or iPhone, tap the Share button <b>⬆</b>, then <b>Add to Home Screen</b>.'
    : android ? 'Tap <b>Install</b>, or open your browser menu <b>⋮</b> and choose <b>Add to Home screen</b>.'
    : 'Click the install icon in your browser’s address bar, or press <b>' + (mac ? '⌘' : 'Ctrl') + ' + D</b> to bookmark it.';
  function show() {
    var el = document.createElement('div'); el.id = 'ppPin'; el.setAttribute('role', 'note');
    el.innerHTML = '<style>#ppPin{position:fixed;left:12px;right:12px;bottom:12px;z-index:50;max-width:560px;margin:0 auto;background:#1B3328;color:#F2F0E4;border-radius:16px;padding:14px 44px 14px 16px;box-shadow:0 10px 30px rgba(0,0,0,.25);font-size:15px;line-height:1.45}'
      + '#ppPin b{color:#FFE16B}#ppPin .pin-x{position:absolute;top:6px;right:6px;width:34px;height:34px;border:0;background:none;color:#F2F0E4;opacity:.6;font-size:18px;cursor:pointer}'
      + '#ppPin .pin-go{margin-top:10px;background:#FFE16B;color:#1B3328;border:0;border-radius:10px;padding:9px 16px;font:inherit;font-weight:700;cursor:pointer}#ppPin .pin-go[hidden]{display:none}@media print{#ppPin{display:none}}</style>'
      + '<strong style="font-size:16px">📌 Keep PizarraPad one tap away</strong><div>You’ve used PizarraPad on ' + d.days.length + ' days. Pin it to your ' + (ios || android ? 'home screen' : 'desktop') + ' so it’s ready every morning. It works offline too, even when the school Wi-Fi drops. ' + how + '</div>'
      + '<button type="button" class="pin-go"' + (deferred ? '' : ' hidden') + '>Install PizarraPad</button><button type="button" class="pin-x" aria-label="Close">✕</button>';
    document.body.appendChild(el);
    function done() { d.pinDone = 1; try { localStorage.setItem(K, JSON.stringify(d)); } catch (e) {} el.remove(); }
    el.querySelector('.pin-x').onclick = done;
    el.querySelector('.pin-go').onclick = function () { if (!deferred) return; deferred.prompt(); deferred.userChoice.then(function () { deferred = null; done(); }); };
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(show, 1500); }); else setTimeout(show, 1500);
})();
