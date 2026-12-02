/* Azaliya95 — shared bootstrap.
   1) every <div data-component="name"></div> is replaced by /components/name.html
   2) ONE init function runs after all components are in the page
   3) Alpine.js is started last, so it sees the finished DOM
   Needs an HTTP server (hugo server, python3 -m http.server, GitHub Pages): fetch() does not work from file://. */
(function () {
  'use strict';

  var COMPONENT_PATH = '/components/';
  var ALPINE_SRC = 'https://cdn.jsdelivr.net/npm/alpinejs@3.14.1/dist/cdn.min.js';

  function loadComponent(slot) {
    var name = slot.getAttribute('data-component');
    return fetch(COMPONENT_PATH + name + '.html')
      .then(function (r) { if (!r.ok) { throw new Error('HTTP ' + r.status); } return r.text(); })
      .then(function (html) { slot.insertAdjacentHTML('beforebegin', html); slot.remove(); })
      .catch(function (err) { console.error('[azaliya] component "' + name + '" failed to load:', err); });
  }

  function loadAlpine() {
    var s = document.createElement('script');
    s.src = ALPINE_SRC;
    document.head.appendChild(s);
  }

  function boot() {
    var slots = Array.prototype.slice.call(document.querySelectorAll('[data-component]'));
    Promise.all(slots.map(loadComponent)).then(function () { init(); loadAlpine(); });
  }

  /* ------------------------------------------------------------------ */
  function init() {
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var rand = function (a, b) { return a + Math.random() * (b - a); };
    var $$ = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };
    var header = document.getElementById('siteHeader');
    var hero = document.getElementById('hero');

    /* ---- Hero: petals, fireflies, bokeh, pollen ---- */
    var box = document.getElementById('drifters');
    if (box && !reduce) {
      var colors = ['#eab656', '#f1cf7e', '#8fa05a', '#d9a441'], k;
      for (k = 0; k < 18; k++) {
        var p = document.createElement('span'), s = rand(10, 24);
        p.className = 'petal';
        p.style.cssText = 'left:' + rand(30, 110) + '%;width:' + s + 'px;height:' + (s * .55) + 'px;background:' + colors[k % 4] +
          ';opacity:.8;animation-duration:' + rand(16, 32) + 's;animation-delay:-' + rand(0, 32) + 's';
        box.appendChild(p);
      }
      for (k = 0; k < 28; k++) {
        var f = document.createElement('span'), z = rand(6, 16);
        f.className = 'firefly';
        f.style.cssText = 'left:' + rand(2, 98) + '%;top:' + rand(25, 85) + '%;width:' + z + 'px;height:' + z + 'px;animation-duration:' + rand(4, 9) + 's;animation-delay:-' + rand(0, 9) + 's';
        box.appendChild(f);
      }
      for (k = 0; k < 9; k++) {
        var b = document.createElement('span'), bs = rand(60, 180);
        b.className = 'bokeh';
        b.style.cssText = 'left:' + rand(0, 95) + '%;top:' + rand(5, 80) + '%;width:' + bs + 'px;height:' + bs + 'px;animation-duration:' + rand(12, 24) + 's;animation-delay:-' + rand(0, 20) + 's';
        box.appendChild(b);
      }
      for (k = 0; k < 40; k++) {
        var d = document.createElement('span'), ds = rand(1.5, 3.5);
        d.className = 'dust';
        d.style.cssText = 'left:' + rand(0, 100) + '%;top:' + rand(20, 95) + '%;width:' + ds + 'px;height:' + ds + 'px;animation-duration:' + rand(6, 14) + 's;animation-delay:-' + rand(0, 14) + 's';
        box.appendChild(d);
      }
    }

    /* ---- Dark sections: any [data-sparkle] container gets fireflies, bokeh and pollen ---- */
    if (!reduce) {
      $$('[data-sparkle]').forEach(function (sv) {
        var q;
        for (q = 0; q < 26; q++) {
          var sf = document.createElement('span'), sz = rand(6, 15);
          sf.className = 'firefly';
          sf.style.cssText = 'left:' + rand(2, 98) + '%;top:' + rand(8, 92) + '%;width:' + sz + 'px;height:' + sz + 'px;animation-duration:' + rand(4, 9) + 's;animation-delay:-' + rand(0, 9) + 's';
          sv.appendChild(sf);
        }
        for (q = 0; q < 6; q++) {
          var sb = document.createElement('span'), sbs = rand(80, 200);
          sb.className = 'bokeh';
          sb.style.cssText = 'left:' + rand(0, 90) + '%;top:' + rand(5, 85) + '%;width:' + sbs + 'px;height:' + sbs + 'px;animation-duration:' + rand(14, 26) + 's;animation-delay:-' + rand(0, 20) + 's';
          sv.appendChild(sb);
        }
        for (q = 0; q < 34; q++) {
          var sd = document.createElement('span'), sds = rand(1.5, 3.5);
          sd.className = 'dust';
          sd.style.cssText = 'left:' + rand(0, 100) + '%;top:' + rand(10, 95) + '%;width:' + sds + 'px;height:' + sds + 'px;animation-duration:' + rand(6, 14) + 's;animation-delay:-' + rand(0, 14) + 's';
          sv.appendChild(sd);
        }
      });
    }

    /* ---- Scroll reveal ---- */
    var rv = $$('.rv');
    if ('IntersectionObserver' in window && !reduce) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { threshold: .15, rootMargin: '0px 0px -8% 0px' });
      rv.forEach(function (el) { io.observe(el); });
    } else { rv.forEach(function (el) { el.classList.add('in'); }); }

    /* ---- Section parallax: [data-par] drifts relative to its parent's distance from the viewport centre ---- */
    var pars = $$('[data-par]');
    function sectionParallax() {
      if (reduce) return;
      var vh = window.innerHeight;
      pars.forEach(function (el) {
        var r = el.parentElement.getBoundingClientRect();
        if (r.bottom < -300 || r.top > vh + 300) return;
        el.style.transform = 'translate3d(0,' + ((r.top + r.height / 2 - vh / 2) * parseFloat(el.dataset.par)).toFixed(1) + 'px,0)';
      });
    }
    sectionParallax();

    /* ---- Header ---- */
    function headerState() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 40); }
    headerState();

    var path = location.pathname.replace(/index\.html$/, '').replace(/\/+$/, '') || '/';
    function isCurrent(href) { href = (href || '').replace(/\/+$/, ''); return href && href.charAt(0) === '/' && (path === href || path.indexOf(href + '/') === 0); }
    $$('#siteHeader nav a[href]').forEach(function (a) { if (isCurrent(a.getAttribute('href'))) a.setAttribute('aria-current', 'page'); });

    var nav = document.getElementById('mainNav'), blob = document.getElementById('navBlob');
    if (nav && blob) {
      var links = Array.prototype.slice.call(nav.querySelectorAll('.nav-link'));
      var current = links.filter(function (l) { return l.getAttribute('aria-current') === 'page'; })[0];
      var go = function (l) {
        links.forEach(function (x) { x.classList.toggle('is-active', x === l); });
        blob.style.left = l.offsetLeft + 'px'; blob.style.width = l.offsetWidth + 'px'; blob.style.opacity = 1;
      };
      var rest = function () {
        if (current) { go(current); return; }
        blob.style.opacity = 0; links.forEach(function (l) { l.classList.remove('is-active'); });
      };
      links.forEach(function (l) { l.addEventListener('mouseenter', function () { go(l); }); l.addEventListener('focus', function () { go(l); }); });
      nav.addEventListener('mouseleave', rest);
      nav.addEventListener('focusout', function (e) { if (!nav.contains(e.relatedTarget)) rest(); });
      rest();
      window.addEventListener('load', rest);
      window.addEventListener('resize', rest);
    }

    /* ---- Back to top (footer) ---- */
    $$('[data-scroll-top]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
    });

    /* ---- Walk-through hero: layers scale and spread as you scroll; pointer adds parallax and a following light ---- */
    var layers = $$('.walk');
    var mx = 0, my = 0, tx = 0, ty = 0, sy = window.scrollY, ticking = false;

    function paint() {
      tx += (mx - tx) * .06; ty += (my - ty) * .06;
      var vh = window.innerHeight, p = Math.min(sy / vh, 1.4);
      if (sy < vh * 1.5) {
        layers.forEach(function (el) {
          var dp = parseFloat(el.dataset.depth || 0), zoom = parseFloat(el.dataset.zoom || 0),
              spread = parseFloat(el.dataset.spread || 0), rise = parseFloat(el.dataset.rise || 0), fade = parseFloat(el.dataset.fade || 0);
          el.style.transform = 'translate3d(' + (spread * p + tx * dp * -60).toFixed(1) + 'px,' + (rise * p + sy * dp * -.4 + ty * dp * -40).toFixed(1) + 'px,0) scale(' + (1 + zoom * p).toFixed(3) + ')';
          if (fade) el.style.opacity = Math.max(0, 1 - p * fade).toFixed(3);
        });
      }
      ticking = Math.abs(mx - tx) > .002 || Math.abs(my - ty) > .002;
      if (ticking) requestAnimationFrame(paint);
    }
    function kick() { if (!ticking) { ticking = true; requestAnimationFrame(paint); } }

    window.addEventListener('scroll', function () { sy = window.scrollY; headerState(); sectionParallax(); if (!reduce && layers.length) kick(); }, { passive: true });

    if (!reduce && hero && layers.length) {
      hero.addEventListener('pointermove', function (e) {
        var r = hero.getBoundingClientRect();
        mx = (e.clientX / window.innerWidth - .5) * 2; my = (e.clientY / window.innerHeight - .5) * 2;
        hero.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%');
        hero.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%');
        kick();
      }, { passive: true });
      kick();
    }

    /* ---- Jump to #hash now that late-inserted components are in place ---- */
    if (location.hash.length > 1) {
      try { var t = document.querySelector(location.hash); if (t) t.scrollIntoView(); } catch (e) { /* invalid selector */ }
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
