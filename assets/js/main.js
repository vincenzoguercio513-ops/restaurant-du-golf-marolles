/* Le Restaurant du Golf — interactions légères, sans dépendance */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- Header : passe en plein au scroll --- */
  var header = document.querySelector('[data-header]');
  var fab = document.querySelector('[data-fab]');
  var hero = document.querySelector('.hero');
  function onScroll() {
    var y = window.scrollY;
    if (header && !header.classList.contains('site-header--solid')) {
      header.classList.toggle('is-solid', y > 40);
    }
    if (fab && hero) {
      fab.classList.toggle('is-hidden', y < hero.offsetHeight * 0.6);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* --- Menu mobile --- */
  var toggle = document.querySelector('[data-nav-toggle]');
  var nav = document.querySelector('[data-nav]');
  function closeNav() {
    if (!nav) return;
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Ouvrir le menu');
    toggle.querySelector('use').setAttribute('href', '#i-menu');
    if (header && window.scrollY <= 40 && !header.classList.contains('site-header--solid')) header.classList.remove('is-solid');
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = !nav.classList.contains('is-open');
      if (!open) return closeNav();
      nav.classList.add('is-open');
      header.classList.add('is-solid');
      toggle.setAttribute('aria-expanded', 'true');
      toggle.setAttribute('aria-label', 'Fermer le menu');
      toggle.querySelector('use').setAttribute('href', '#i-x');
    });
    nav.addEventListener('click', function (ev) { if (ev.target.closest('a')) closeNav(); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && nav.classList.contains('is-open')) { closeNav(); toggle.focus(); } });
  }

  /* --- Photos qui bougent au défilement : chaque type a son mouvement --- */
  var FX = {
    'kb-up':        function (t) { return 'translate3d(0,' + (t * -9) + '%,0) scale(1.2)'; },
    'kb-in':        function (t) { return 'scale(' + (1.04 + (t + 1) * 0.09) + ')'; },
    'kb-out':       function (t) { return 'scale(' + (1.24 - (t + 1) * 0.1) + ')'; },
    'kb-left':      function (t) { return 'translate3d(' + (t * -7) + '%,0,0) scale(1.18)'; },
    'kb-right':     function (t) { return 'translate3d(' + (t * 7) + '%,0,0) scale(1.18)'; },
    'slow--drift':  function (t) { return 'translate3d(' + (t * -4) + '%,' + (t * -7) + '%,0) scale(1.2)'; },
    'slow--pan':    function (t) { return 'translate3d(' + (t * -6) + '%,0,0) scale(1.16)'; },
    'slow--settle': function (t) { return 'scale(' + (1.25 - (t + 1) * 0.12) + ')'; },
    'slow--breathe':function (t) { return 'translate3d(0,' + (Math.max(0, t) * 14) + '%,0) scale(1.15)'; }
  };
  var fxItems = [];
  if (!reduce) {
    document.querySelectorAll('.slow').forEach(function (box) {
      var img = box.querySelector('img');
      if (!img) return;
      for (var k in FX) {
        if (box.classList.contains(k)) { fxItems.push({ box: box, img: img, fn: FX[k] }); break; }
      }
    });
    if (fxItems.length) document.documentElement.classList.add('fx-scroll');
  }
  var fxTick = false;
  function runFx() {
    var vh = window.innerHeight;
    fxItems.forEach(function (it) {
      var r = it.box.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      /* t va de -1 (la photo entre par le bas) à 1 (elle sort par le haut) */
      var p = (vh - r.top) / (vh + r.height);
      var t = Math.max(-1, Math.min(1, p * 2 - 1));
      it.img.style.transform = it.fn(t);
    });
    fxTick = false;
  }
  if (fxItems.length) {
    window.addEventListener('scroll', function () { if (!fxTick) { fxTick = true; requestAnimationFrame(runFx); } }, { passive: true });
    window.addEventListener('resize', runFx);
    runFx();
  }

  /* --- Apparition au scroll --- */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en, i) {
        if (en.isIntersecting) {
          en.target.style.transitionDelay = Math.min(i * 60, 240) + 'ms';
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* --- Ouvert / fermé (heure de Paris) --- */
  function parisNow() {
    var parts = new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false })
      .formatToParts(new Date());
    var map = {}; parts.forEach(function (p) { map[p.type] = p.value; });
    var days = ['lun.', 'mar.', 'mer.', 'jeu.', 'ven.', 'sam.', 'dim.'];
    return { day: days.indexOf(map.weekday), min: parseInt(map.hour, 10) * 60 + parseInt(map.minute, 10) };
  }
  function toMin(t) { var a = t.split(':'); return +a[0] * 60 + +a[1]; }
  function fmt(t) { return t.replace(':', 'h').replace('h00', 'h').replace(/^0/, ''); }
  var rows = document.querySelectorAll('.hours tr[data-day]');
  if (rows.length) {
    try {
      var now = parisNow();
      var today = rows[now.day];
      if (today) {
        today.classList.add('is-today');
        var o = toMin(today.dataset.open), c = toMin(today.dataset.close);
        var open = now.min >= o && now.min < c;
        var label = open ? 'Ouvert jusqu\'à ' + fmt(today.dataset.close)
          : (now.min < o ? 'Fermé, ouvre à ' + fmt(today.dataset.open) : 'Fermé, ouvre demain à 8h');
        document.querySelectorAll('[data-status]').forEach(function (s) {
          s.textContent = label; s.classList.add(open ? 'is-open' : 'is-closed');
        });
        var heroStatus = document.querySelector('[data-open-status]');
        if (heroStatus) heroStatus.textContent = label;
      }
    } catch (err) { /* garde le texte par défaut */ }
  }

  /* --- Page carte : rubrique active + recherche --- */
  var chips = document.querySelectorAll('[data-chip]');
  var sections = document.querySelectorAll('[data-menu-section]');
  if (chips.length && 'IntersectionObserver' in window) {
    var chipBar = document.querySelector('[data-chips]');
    var current = null;
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id;
        if (id === current) return;
        current = id;
        chips.forEach(function (c) {
          var on = c.dataset.chip === id;
          c.classList.toggle('is-active', on);
          if (on) {
            c.setAttribute('aria-current', 'true');
            var left = c.offsetLeft - chipBar.clientWidth / 2 + c.clientWidth / 2;
            chipBar.scrollTo({ left: left, behavior: reduce ? 'auto' : 'smooth' });
          } else c.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    sections.forEach(function (s) { so.observe(s); });
  }

  var input = document.querySelector('[data-search-input]');
  if (input) {
    var empty = document.querySelector('[data-search-empty]');
    var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
    var timer;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var q = norm(input.value.trim());
        var total = 0;
        sections.forEach(function (sec) {
          var items = sec.querySelectorAll('[data-search]');
          var visible = 0;
          items.forEach(function (it) {
            var ok = !q || norm(it.dataset.search).indexOf(q) !== -1;
            it.hidden = !ok; if (ok) visible++;
          });
          sec.hidden = q && visible === 0;
          total += visible;
        });
        empty.classList.toggle('is-visible', !!q && total === 0);
      }, 120);
    });
  }

  /* --- Google Maps : rien n'est chargé sans accord explicite --- */
  var KEY = 'rdg-consent-gmaps';
  var MAX_AGE = 1000 * 60 * 60 * 24 * 182; /* l'accord expire au bout de 6 mois, puis on redemande */
  function getConsent() {
    try {
      var t = parseInt(localStorage.getItem(KEY), 10);
      if (t && Date.now() - t < MAX_AGE) return true;
      localStorage.removeItem(KEY); /* ancien format ou accord expiré */
    } catch (e) {}
    return false;
  }
  function setConsent(v) { try { v ? localStorage.setItem(KEY, String(Date.now())) : localStorage.removeItem(KEY); } catch (e) {} }
  var mapBox = document.querySelector('[data-map]');
  function loadMap() {
    if (!mapBox || mapBox.querySelector('iframe')) return;
    var f = document.createElement('iframe');
    f.src = mapBox.dataset.src;
    f.title = "Plan d'accès au Restaurant du Golf, Marolles-en-Brie";
    f.loading = 'lazy';
    f.referrerPolicy = 'no-referrer-when-downgrade';
    mapBox.appendChild(f);
    mapBox.classList.add('is-loaded');
  }
  if (mapBox) {
    if (getConsent()) loadMap();
    var accept = mapBox.querySelector('[data-map-accept]');
    if (accept) accept.addEventListener('click', function () { setConsent(true); loadMap(); });
  }
  function revoke() {
    setConsent(false);
    if (mapBox) {
      var f = mapBox.querySelector('iframe');
      if (f) f.remove();
      mapBox.classList.remove('is-loaded');
    }
  }
  if (mapBox) {
    var hide = mapBox.querySelector('[data-map-hide]');
    if (hide) hide.addEventListener('click', revoke);
  }
  document.querySelectorAll('[data-map-revoke]').forEach(function (btn) {
    btn.addEventListener('click', function () { revoke(); btn.textContent = 'Accord retiré'; });
  });

  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
