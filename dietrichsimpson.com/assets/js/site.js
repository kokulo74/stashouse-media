(function () {
  document.documentElement.classList.remove('no-js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header border on scroll
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Mobile nav
  var toggle = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      links.classList.toggle('open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && links.classList.contains('open')) {
        toggle.setAttribute('aria-expanded', 'false');
        links.classList.remove('open');
        toggle.focus();
      }
    });
  }

  // Fade-ups
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  // Work filters
  document.querySelectorAll('[data-filters]').forEach(function (group) {
    var scope = document.getElementById(group.getAttribute('data-filters'));
    if (!scope) return;
    var cards = scope.querySelectorAll('[data-category]');
    var empty = scope.parentNode.querySelector('.filter-empty');
    group.addEventListener('click', function (e) {
      var btn = e.target.closest('.filter');
      if (!btn) return;
      var value = btn.getAttribute('data-filter');
      group.querySelectorAll('.filter').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      var shown = 0;
      cards.forEach(function (card) {
        var match = value === 'all' || card.getAttribute('data-category').split(' ').indexOf(value) !== -1;
        card.hidden = !match;
        if (match) { shown++; card.classList.add('in'); }
      });
      if (empty) empty.hidden = shown !== 0;
    });
  });

  // Year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Contact form: posts to a form service (e.g. Formspree) so no email
  // address appears on the site. Set data-endpoint on #contact-form.
  var form = document.getElementById('contact-form');
  if (form) {
    var status = form.querySelector('.form-status');
    var service = new URLSearchParams(window.location.search).get('service');
    if (service && form.elements.service) {
      form.elements.service.value = service;
      if (!form.elements.message.value) form.elements.message.value = 'About: ' + service + '\n\n';
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var endpoint = form.getAttribute('data-endpoint');
      if (!endpoint) {
        status.textContent = 'The form isn\u2019t connected yet. Please reach out on LinkedIn for now.';
        return;
      }
      var btn = form.querySelector('button[type="submit"]');
      btn.disabled = true;
      status.textContent = 'Sending\u2026';
      fetch(endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.reset();
          status.textContent = 'Thanks. Your message was sent.';
        })
        .catch(function () {
          status.textContent = 'Something went wrong. Please try again, or reach out on LinkedIn.';
        })
        .then(function () { btn.disabled = false; });
    });
  }
})();
