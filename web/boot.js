/* ES5 boot: polyfills + visible load diagnostics for old WebViews */
(function () {
  var g = typeof window !== 'undefined' ? window : this;
  if (!g.globalThis) g.globalThis = g;
  if (!Array.prototype.includes) Array.prototype.includes = function (x) { return this.indexOf(x) !== -1; };
  if (!Array.prototype.flat) Array.prototype.flat = function () { return [].concat.apply([], this); };
  if (!Object.entries) Object.entries = function (o) { return Object.keys(o).map(function (k) { return [k, o[k]]; }); };
  if (!Object.fromEntries) Object.fromEntries = function (a) { var o = {}; for (var i = 0; i < a.length; i++) o[a[i][0]] = a[i][1]; return o; };
  if (!String.prototype.replaceAll) String.prototype.replaceAll = function (a, b) { return this.split(a).join(b); };
  if (!String.prototype.padStart) String.prototype.padStart = function (n, s) { var r = String(this); s = s || ' '; while (r.length < n) r = s + r; return r; };
  var step = 'boot', errs = [];
  g.__bootStep = function (s) { step = s; var e = document.getElementById('bs'); if (e) e.textContent = s; };
  g.addEventListener('error', function (e) { errs.push((e.message || 'error') + ' @' + (e.filename || '').split('/').pop() + ':' + (e.lineno || 0)); show(); });
  function show() {
    var b = document.getElementById('boot'), d = document.getElementById('bd'); if (!b || !d) return;
    var gl = ''; try { gl = document.createElement('canvas').getContext('webgl2') ? 'webgl2' : 'no-webgl2'; } catch (x) { gl = 'webgl?'; }
    d.textContent = 'Step: ' + step + '\n' + errs.join('\n') + '\nUA: ' + navigator.userAgent + '\nGL: ' + gl + '\nSize: ' + g.innerWidth + 'x' + g.innerHeight;
  }
  setTimeout(function () { if (!g.__appReady) show(); }, 12000);
  g.__bootHide = function () { g.__appReady = true; var b = document.getElementById('boot'); if (b) b.style.display = 'none'; };
})();
