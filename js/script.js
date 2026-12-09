(function () {
  var d = document, root = d.documentElement;
  // dark mode switch
  var tb = d.getElementById('theme');
  function sync() { if (tb) tb.setAttribute('aria-checked', root.dataset.theme === 'dark'); }
  sync();
  if (tb) tb.addEventListener('click', function () {
    var t = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = t; try { localStorage.setItem('theme', t); } catch (e) {} sync();
  });
  // mobile menu
  var mb = d.getElementById('menu');
  if (mb) mb.addEventListener('click', function () {
    var o = d.body.classList.toggle('nav-open'); mb.setAttribute('aria-expanded', o);
  });
  // search (filters the sidebar tree)
  var q = d.getElementById('q');
  if (q) q.addEventListener('input', function () {
    var v = q.value.trim().toLowerCase();
    d.querySelectorAll('.nav-art').forEach(function (li) { li.hidden = v && li.dataset.s.indexOf(v) < 0; });
    d.querySelectorAll('.side details').forEach(function (g) {
      var any = g.querySelector('.nav-art:not([hidden])'); g.hidden = v && !any; if (v) g.open = true;
    });
  });
  // code: highlight + copy button
  if (window.hljs) hljs.highlightAll();
  d.querySelectorAll('.prose pre').forEach(function (pre) {
    var b = d.createElement('button'); b.type = 'button'; b.className = 'copy'; b.textContent = 'Copy';
    b.addEventListener('click', function () {
      var t = pre.querySelector('code').innerText;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
        b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1500);
      }).catch(function () { b.textContent = 'Press Ctrl+C'; });
    });
    pre.appendChild(b);
  });
  // table of contents: highlight current section
  var links = d.querySelectorAll('.toc a');
  if (links.length && 'IntersectionObserver' in window) {
    var map = {}; links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { links.forEach(function (a) { a.classList.remove('on'); }); map[en.target.id].classList.add('on'); } });
    }, { rootMargin: '0px 0px -75% 0px' });
    Object.keys(map).forEach(function (id) { var h = d.getElementById(id); if (h) io.observe(h); });
  }
})();
