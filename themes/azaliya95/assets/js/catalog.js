/* Catalog listing (Hugo): plant cards are rendered by Hugo; this filters them in place.
   Template behaviour (catalog/index.html catalogPage): search + category chips, featured/alphabetical order kept from the build,
   plus the plant filters (height, light, frost zone) and the gallery's "Показать ещё" paging.
   ?cat=<slug> preselects a category, ?q= a search. Defined globally before main.js starts Alpine. */
function catalogPage(fixedCat) {
  var HEIGHTS = [[0, 0.5], [0.5, 1], [1, 3], [3, 10], [10, Infinity]];
  var ZONES = [[3, 4], [5, 5], [6, 7]];
  var STEP = 24;
  return {
    cat: fixedCat || 'all', q: '', heights: [], lights: [], zones: [], items: [], list: [], page: [], shown: 0, visible: STEP, step0: STEP, more: false,
    init: function () {
      var self = this;
      this.$watch('visible', function () { self.slice(); });
      var params = new URLSearchParams(location.search);
      if (!fixedCat && params.get('cat')) this.cat = params.get('cat');
      if (params.get('q')) this.q = params.get('q');
      var tag = this.$el.querySelector('script[data-plants]');
      this.items = tag ? JSON.parse(tag.textContent) : [];
      this.recount();
      ['cat', 'q', 'heights', 'lights', 'zones'].forEach(function (k) { self.$watch(k, function () { self.visible = STEP; self.recount(); }); });
    },
    get active() { return this.heights.length + this.lights.length + this.zones.length; },
    toggle: function (key, v) {
      var a = this[key].slice(), i = a.indexOf(v);
      if (i > -1) a.splice(i, 1); else a.push(v);
      this[key] = a;
    },
    on: function (key, v) { return this[key].indexOf(v) > -1; },
    ok: function (d) {
      if (this.cat !== 'all' && d.c !== this.cat) return false;
      var q = this.q.trim().toLowerCase();
      if (q && d.s.indexOf(q) === -1) return false;
      if (this.heights.length) {
        var lo = parseFloat(d.hmin), hi = parseFloat(d.hmax);
        if (isNaN(lo) || isNaN(hi)) return false;
        if (!this.heights.some(function (i) { var b = HEIGHTS[i]; return lo < b[1] && hi > b[0]; })) return false;
      }
      if (this.lights.length) {
        var l = (d.light || '').split('/');
        if (!this.lights.some(function (x) { return l.indexOf(x) !== -1; })) return false;
      }
      if (this.zones.length) {
        var z = parseInt(d.zone, 10);
        if (isNaN(z) || !this.zones.some(function (i) { return z >= ZONES[i][0] && z <= ZONES[i][1]; })) return false;
      }
      return true;
    },
    recount: function () {
      var self = this;
      this.list = this.items.filter(function (d) { return self.ok(d); });
      this.shown = this.list.length;
      this.slice();
    },
    slice: function () { this.page = this.list.slice(0, this.visible); },
    reset: function () { this.heights = []; this.lights = []; this.zones = []; this.q = ''; if (!fixedCat) this.cat = 'all'; }
  };
}

/* Plant page: photo gallery with lightbox, size picker and a WhatsApp order link. */
function plantPage(cfg) {
  return {
    images: cfg.images || [], name: cfg.name, wa: cfg.wa, sizes: cfg.sizes || [], i: 0, size: 0, lb: false, opener: null,
    get href() {
      var s = this.sizes[this.size];
      return this.wa + '?text=' + encodeURIComponent('Здравствуйте! Хочу заказать: ' + this.name + (s ? ' (' + s.label + ')' : ''));
    },
    get price() { var s = this.sizes[this.size]; return s && s.price ? this.fmt(s.price) : (cfg.priceLabel || 'Цена по запросу'); },
    fmt: function (p) { return p ? Number(p).toLocaleString('ru-RU') + ' ₽' : 'по запросу'; },
    next: function () { this.i = (this.i + 1) % this.images.length; },
    prev: function () { this.i = (this.i - 1 + this.images.length) % this.images.length; },
    open: function (ev) {
      this.opener = ev && ev.currentTarget; this.lb = true; document.documentElement.style.overflow = 'hidden';
      var self = this; this.$nextTick(function () { if (self.$refs.closeBtn) self.$refs.closeBtn.focus(); });
    },
    close: function () {
      if (!this.lb) return;
      this.lb = false; document.documentElement.style.overflow = '';
      if (this.opener && this.opener.focus) this.opener.focus();
    }
  };
}
