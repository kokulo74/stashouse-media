/* sixonefor designs — page interactions */
(function () {
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.classList.add('js');

  // Intro: headline, then the 6-1-4 bars, then stickers slap on.
  requestAnimationFrame(function () {
    requestAnimationFrame(function () { document.body.classList.add('is-ready'); });
  });
  var bars = document.getElementById('bars');
  if (bars && !reduce) {
    [2150, 2400, 2650].forEach(function (t) {
      setTimeout(function () {
        bars.classList.remove('shake'); void bars.offsetWidth; bars.classList.add('shake');
      }, t);
    });
  }

  // Nav: border on scroll + mobile menu
  var nav = document.getElementById('nav');
  var onScroll = function () { nav.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  var toggle = nav.querySelector('.nav__toggle');
  var menu = document.getElementById('nav-menu');
  toggle.addEventListener('click', function () {
    var open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.classList.toggle('is-open', open);
  });
  menu.addEventListener('click', function (e) {
    if (e.target.closest('a')) {
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open menu');
      menu.classList.remove('is-open');
    }
  });

  // Scroll reveals
  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('is-in');
        io.unobserve(e.target);
      });
    }, { threshold: 0.2, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  }

  // Stat counters
  var nums = document.querySelectorAll('[data-count]');
  if (!reduce && 'IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        cio.unobserve(e.target);
        var el = e.target, raw = el.getAttribute('data-count');
        var end = parseFloat(raw), dec = (raw.split('.')[1] || '').length;
        var t0 = performance.now(), dur = 1600;
        (function step(t) {
          var k = Math.min((t - t0) / dur, 1), eased = 1 - Math.pow(1 - k, 4);
          el.textContent = (end * eased).toFixed(dec) + '%';
          if (k < 1) requestAnimationFrame(step);
        })(t0);
      });
    }, { threshold: 0.6 });
    nums.forEach(function (el) {
      var dec = (el.getAttribute('data-count').split('.')[1] || '').length;
      el.textContent = (0).toFixed(dec) + '%';
      cio.observe(el);
    });
  }

  // Mobile sticky CTA: show after the hero, hide over the request form
  var cta = document.getElementById('mobile-cta');
  var hero = document.getElementById('top');
  var req = document.getElementById('request');
  if (cta && hero && req && 'IntersectionObserver' in window) {
    var heroOut = false, reqIn = false;
    var sync = function () { cta.classList.toggle('is-on', heroOut && !reqIn); };
    new IntersectionObserver(function (e) { heroOut = !e[0].isIntersecting; sync(); }).observe(hero);
    new IntersectionObserver(function (e) { reqIn = e[0].isIntersecting; sync(); }, { threshold: 0.05 }).observe(req);
  }

  // Form success: earn the first sticker
  var success = document.getElementById('form-success');
  var earned = document.getElementById('earned');
  var card = document.getElementById('form-card');
  if (success && earned && card && 'MutationObserver' in window) {
    new MutationObserver(function () {
      if (success.hidden) return;
      earned.hidden = false;
      card.classList.add('is-done');
      card.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    }).observe(success, { attributes: true, attributeFilter: ['hidden'] });
  }

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
