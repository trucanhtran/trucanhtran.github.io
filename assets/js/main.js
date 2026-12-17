(function () {
  'use strict';

  var root = document.documentElement;

  /* ---------- Day / night toggle ---------- */
  var themeBtn = document.getElementById('theme-toggle');
  function syncThemeLabel() {
    if (!themeBtn) return;
    var dark = root.getAttribute('data-theme') === 'dark';
    themeBtn.setAttribute('aria-label', dark ? 'Switch to day mode' : 'Switch to night mode');
  }
  if (themeBtn) {
    syncThemeLabel();
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      syncThemeLabel();
    });
  }

  /* ---------- Mobile menu ---------- */
  var menuBtn = document.getElementById('menu-toggle');
  var navLinks = document.getElementById('nav-links');

  function closeMenu() {
    if (!navLinks) return;
    navLinks.classList.remove('open');
    if (menuBtn) {
      menuBtn.setAttribute('aria-expanded', 'false');
      menuBtn.setAttribute('aria-label', 'Open menu');
    }
  }

  if (menuBtn && navLinks) {
    menuBtn.addEventListener('click', function () {
      var open = navLinks.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    navLinks.addEventListener('click', function (e) {
      if (e.target.closest('a')) closeMenu();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeMenu();
    });
  }

  /* ---------- Credly badge: fall back to a link if the embed never loads ---------- */
  var badgeFrame = document.getElementById('badge-frame');
  if (badgeFrame) {
    var hasEmbed = function () { return !!badgeFrame.querySelector('iframe'); };
    new MutationObserver(function () {
      if (hasEmbed()) badgeFrame.classList.remove('no-embed');
    }).observe(badgeFrame, { childList: true, subtree: true });
    window.addEventListener('load', function () {
      setTimeout(function () {
        if (!hasEmbed()) badgeFrame.classList.add('no-embed');
      }, 3000);
    });
  }

  /* ---------- Pixel chibi: hops in when its section is on screen, talks, reacts to clicks ---------- */
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function setupChibi(el) {
    var lines = (el.getAttribute('data-lines') || '').split('|').filter(Boolean);
    var bubble = el.querySelector('.chibi-bubble');
    var line = 0, talkTimer, actTimer, happyTimer;

    function say(text, ms) {
      if (!bubble || !text) return;
      bubble.textContent = text;
      el.classList.add('is-talking');
      clearTimeout(talkTimer);
      talkTimer = setTimeout(function () { el.classList.remove('is-talking'); }, ms || 3400);
    }
    function act(ms) {
      el.classList.add('is-acting');
      clearTimeout(actTimer);
      actTimer = setTimeout(function () { el.classList.remove('is-acting'); }, ms || 2400);
    }
    function heart() {
      var h = document.createElement('img');
      h.src = 'assets/img/px/heart.svg';
      h.alt = '';
      h.className = 'sprite chibi-heart';
      el.appendChild(h);
      setTimeout(function () { h.remove(); }, 1000);
    }

    var mode = el.getAttribute('data-enter') || 'hop';
    el.enter = function () {
      if (el.classList.contains('is-in')) return;
      el.classList.add('is-in');
      if (reduceMotion) { say(lines[0], 3800); return; }
      if (mode === 'walk') {
        el.classList.add('is-walking');
        setTimeout(function () {
          el.classList.remove('is-walking');
          say(lines[0], 3800);
        }, 1800);
        return;
      }
      el.classList.add('is-hopping');
      setTimeout(function () { el.classList.remove('is-hopping'); }, 700);
      setTimeout(function () { act(2400); say(lines[0], 3800); }, 500);
    };

    el.addEventListener('click', function () {
      line = (line + 1) % Math.max(lines.length, 1);
      el.classList.remove('is-acting');
      el.classList.add('is-happy');
      clearTimeout(happyTimer);
      happyTimer = setTimeout(function () { el.classList.remove('is-happy'); }, 900);
      say(lines[line], 3200);
      if (!reduceMotion) heart();
    });
  }

  var chibis = Array.prototype.slice.call(document.querySelectorAll('.chibi'));
  chibis.forEach(setupChibi);
  if ('IntersectionObserver' in window) {
    // watch each character itself: long sections never get 35% on screen at once on phones
    var chibiObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.enter();
        chibiObserver.unobserve(entry.target);
      });
    }, { threshold: 0.6, rootMargin: '0px 0px -8% 0px' });
    chibis.forEach(function (c) { chibiObserver.observe(c); });
  } else {
    chibis.forEach(function (c) { c.enter(); });
  }

  /* ---------- Years of experience, computed from start dates ---------- */
  var now = new Date();
  document.querySelectorAll('[data-years-since]').forEach(function (el) {
    var parts = el.getAttribute('data-years-since').split('-');
    var start = new Date(Number(parts[0]), Number(parts[1]) - 1, 1);
    var years = Math.floor((now - start) / (365.25 * 24 * 3600 * 1000));
    if (years >= 1) el.textContent = years;
  });

  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = now.getFullYear();

  /* ---------- Reveal on scroll ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { revealObserver.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* ---------- Active nav link ---------- */
  var links = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  var sections = links
    .map(function (a) { return document.querySelector(a.getAttribute('href')); })
    .filter(Boolean);

  if ('IntersectionObserver' in window && sections.length) {
    var navObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var id = '#' + entry.target.id;
        links.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { navObserver.observe(s); });
  }
})();
