/* Six One For Design — interactions */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* ---------- Split hero letters ---------- */
  let ci = 0;
  $$('[data-split]').forEach(el => {
    const txt = el.textContent;
    el.textContent = '';
    [...txt].forEach(ch => {
      const s = document.createElement('span');
      s.className = 'char';
      s.style.setProperty('--i', ci++);
      s.textContent = ch;
      s.setAttribute('aria-hidden', 'true');
      el.appendChild(s);
    });
  });

  /* ---------- Loader: split-flap to 6 1 4 ---------- */
  const loader = $('#loader');
  const flaps = $$('.flap', loader);
  const sub = $('#loaderSub');
  const target = ['6', '1', '4'];
  const glyphs = '0123456789';
  let finished = false;

  const finish = () => {
    if (finished) return;
    finished = true;
    loader.classList.add('is-done');
    document.body.classList.remove('is-loading');
    setTimeout(() => document.body.classList.add('is-ready'), 250);
    setTimeout(() => loader.classList.add('is-gone'), 1200);
  };

  if (reduce) {
    flaps.forEach((f, i) => (f.textContent = target[i]));
    finish();
  } else {
    flaps.forEach((f, i) => {
      let n = 0;
      const stopAt = 14 + i * 7;
      const t = setInterval(() => {
        n++;
        f.textContent = n >= stopAt ? target[i] : glyphs[(Math.random() * 10) | 0];
        if (n >= stopAt) clearInterval(t);
      }, 55);
    });
    const words = ['WARMING UP', 'TAKING THE FIELD', 'KICKOFF!'];
    words.forEach((w, i) => setTimeout(() => (sub.textContent = w), i * 520));
    setTimeout(finish, 1900);
    loader.addEventListener('click', finish);
  }

  /* ---------- Falling leaves + buckeyes (canvas) ---------- */
  const canvas = $('#leaves');
  const ctx = canvas.getContext('2d');
  let W = 0, H = 0, dpr = 1, items = [], mouseX = 0, heroVisible = true;
  const colors = ['#bb0000', '#c9a46a', '#d9822b', '#8c949a', '#a33b1e', '#6f7d3c'];

  const resize = () => {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  const make = (initial) => {
    const nut = Math.random() < 0.18;
    return {
      nut,
      x: Math.random() * W,
      y: initial ? Math.random() * H : -40,
      s: nut ? 7 + Math.random() * 6 : 10 + Math.random() * 16,
      vy: 0.35 + Math.random() * 0.9,
      sway: Math.random() * Math.PI * 2,
      swaySpeed: 0.008 + Math.random() * 0.02,
      rot: Math.random() * Math.PI * 2,
      vr: (Math.random() - 0.5) * 0.03,
      flip: Math.random() * Math.PI * 2,
      c: colors[(Math.random() * colors.length) | 0],
      depth: 0.4 + Math.random() * 0.8,
    };
  };
  const drawLeaf = (p) => {
    ctx.fillStyle = p.c;
    const leaflets = [[0, 1], [-0.7, 0.88], [0.7, 0.88], [-1.4, 0.7], [1.4, 0.7]];
    leaflets.forEach(([a, l]) => {
      ctx.save();
      ctx.rotate(a);
      ctx.beginPath();
      const len = p.s * 2.2 * l, w = p.s * 0.32;
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(w, -len * 0.3, w, -len * 0.75, 0, -len);
      ctx.bezierCurveTo(-w, -len * 0.75, -w, -len * 0.3, 0, 0);
      ctx.fill();
      ctx.restore();
    });
    ctx.fillRect(-1, 0, 2, p.s * 1.1);
  };
  const drawNut = (p) => {
    const g = ctx.createRadialGradient(-p.s * 0.3, -p.s * 0.4, 1, 0, 0, p.s);
    g.addColorStop(0, '#8a4f2a'); g.addColorStop(1, '#22100a');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(0, 0, p.s, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#d6b07a';
    ctx.beginPath(); ctx.ellipse(0, -p.s * 0.3, p.s * 0.55, p.s * 0.42, 0, 0, Math.PI * 2); ctx.fill();
  };
  const tick = () => {
    if (heroVisible) {
      ctx.clearRect(0, 0, W, H);
      const parallax = (mouseX / (W || 1) - 0.5) * 30;
      for (const p of items) {
        p.y += p.vy * p.depth;
        p.sway += p.swaySpeed;
        p.rot += p.vr;
        p.flip += 0.03;
        const x = p.x + Math.sin(p.sway) * 30 + parallax * p.depth;
        ctx.save();
        ctx.globalAlpha = 0.35 + p.depth * 0.5;
        ctx.translate(x, p.y);
        ctx.rotate(p.rot);
        if (!p.nut) ctx.scale(Math.cos(p.flip), 1);
        p.nut ? drawNut(p) : drawLeaf(p);
        ctx.restore();
        if (p.y > H + 50) Object.assign(p, make(false));
      }
    }
    requestAnimationFrame(tick);
  };
  resize();
  const count = Math.round(Math.min(46, Math.max(18, W / 32)));
  items = Array.from({ length: reduce ? 14 : count }, () => make(true));
  window.addEventListener('resize', resize);
  window.addEventListener('pointermove', e => (mouseX = e.clientX), { passive: true });
  new IntersectionObserver(([e]) => (heroVisible = e.isIntersecting)).observe(canvas);
  if (reduce) {
    heroVisible = true;
    ctx.clearRect(0, 0, W, H);
    items.forEach(p => { ctx.save(); ctx.globalAlpha = .6; ctx.translate(p.x, p.y); ctx.rotate(p.rot); p.nut ? drawNut(p) : drawLeaf(p); ctx.restore(); });
  } else {
    requestAnimationFrame(tick);
  }

  /* ---------- Nav state ---------- */
  const nav = $('#nav');
  let lastY = 0;
  const onScroll = () => {
    const y = window.scrollY;
    nav.classList.toggle('is-scrolled', y > 40);
    nav.classList.toggle('is-hidden', y > 600 && y > lastY + 4);
    if (y < lastY - 4 || y < 600) nav.classList.remove('is-hidden');
    lastY = y;
  };
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- Scroll reveals ---------- */
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { threshold: 0.18, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal, .board, .footer__big').forEach(el => io.observe(el));

  // measure chalk routes for draw-on animation
  $$('.route').forEach(p => p.style.setProperty('--len', Math.ceil(p.getTotalLength()) + 2));

  /* ---------- Scoreboard counters + clock ---------- */
  const counterIO = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      counterIO.unobserve(e.target);
      const el = e.target;
      const end = +el.dataset.count;
      const pad = Math.max(String(end).length, 2);
      const dur = reduce ? 0 : 1800;
      const t0 = performance.now();
      const step = (t) => {
        const k = dur ? Math.min((t - t0) / dur, 1) : 1;
        const eased = 1 - Math.pow(1 - k, 4);
        el.textContent = String(Math.round(end * eased)).padStart(pad, '0');
        if (k < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  }, { threshold: 0.5 });
  $$('[data-count]').forEach(el => counterIO.observe(el));

  const clock = $('#clock');
  let secs = 15 * 60;
  setInterval(() => {
    secs = secs <= 0 ? 15 * 60 : secs - 1;
    clock.textContent = `${String((secs / 60) | 0).padStart(2, '0')}:${String(secs % 60).padStart(2, '0')}`;
  }, 1000);

  /* ---------- Eras horizontal scroll ---------- */
  const eras = $('#eras');
  const track = $('#erasTrack');
  const bar = $('#erasBar');
  const sizeEras = () => {
    const dist = Math.max(0, track.scrollWidth - window.innerWidth);
    eras.style.height = `${window.innerHeight + dist}px`;
    eras.dataset.dist = dist;
  };
  const scrollEras = () => {
    const dist = +eras.dataset.dist || 0;
    const top = eras.getBoundingClientRect().top;
    const k = Math.min(Math.max(-top / (dist || 1), 0), 1);
    track.style.transform = `translate3d(${-k * dist}px,0,0)`;
    bar.style.width = `${k * 100}%`;
  };
  sizeEras();
  window.addEventListener('resize', () => { sizeEras(); scrollEras(); });
  window.addEventListener('scroll', scrollEras, { passive: true });
  document.fonts && document.fonts.ready.then(() => { sizeEras(); scrollEras(); });

  /* ---------- Program cover 3D tilt ---------- */
  $$('.tilt').forEach(card => {
    if (!finePointer || reduce) return;
    card.addEventListener('pointermove', e => {
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      card.style.transform = `rotateY(${x * 18}deg) rotateX(${-y * 18}deg)`;
    });
    card.addEventListener('pointerleave', () => (card.style.transform = ''));
  });

  /* ---------- Magnetic buttons ---------- */
  if (finePointer && !reduce) {
    $$('.magnetic').forEach(btn => {
      btn.addEventListener('pointermove', e => {
        const r = btn.getBoundingClientRect();
        const x = e.clientX - r.left - r.width / 2;
        const y = e.clientY - r.top - r.height / 2;
        btn.style.transform = `translate(${x * 0.25}px, ${y * 0.35}px)`;
      });
      btn.addEventListener('pointerleave', () => {
        btn.style.transition = 'transform .5s cubic-bezier(.2,.8,.2,1), box-shadow .25s';
        btn.style.transform = '';
        setTimeout(() => (btn.style.transition = ''), 500);
      });
    });
  }

  /* ---------- Buckeye cursor ---------- */
  const cursor = $('#cursor');
  if (finePointer && !reduce) {
    document.body.classList.add('has-cursor');
    let cx = 0, cy = 0, tx = 0, ty = 0;
    window.addEventListener('pointermove', e => { tx = e.clientX; ty = e.clientY; cursor.classList.add('is-on'); }, { passive: true });
    document.addEventListener('pointerleave', () => cursor.classList.remove('is-on'));
    const follow = () => {
      cx += (tx - cx) * 0.22; cy += (ty - cy) * 0.22;
      cursor.style.transform = `translate(${cx}px, ${cy}px)`;
      requestAnimationFrame(follow);
    };
    follow();
    document.addEventListener('pointerover', e => {
      cursor.classList.toggle('is-big', !!e.target.closest('a, button, .ticket, .tilt'));
    });
  }

  /* ---------- O-H I-O chant ---------- */
  const ohio = $('#ohio');
  const msg = $('#ohioMsg');
  const order = ['O', 'H', 'I', 'O2'];
  let step = 0;
  const burst = (x, y) => {
    if (reduce) return;
    for (let i = 0; i < 36; i++) {
      const el = document.createElement('div');
      el.className = 'burst';
      const leaf = Math.random() < 0.7;
      el.innerHTML = leaf
        ? `<svg viewBox="-80 -80 160 160" style="color:${['#bb0000', '#b0b7bc', '#f3ead8', '#c9a46a'][i % 4]}"><use href="#leaf"/></svg>`
        : '<svg viewBox="0 0 100 100"><use href="#nut"/></svg>';
      document.body.appendChild(el);
      const a = Math.random() * Math.PI * 2;
      const v = 160 + Math.random() * 320;
      const dx = Math.cos(a) * v, dy = Math.sin(a) * v - 200;
      el.animate([
        { transform: `translate(${x}px, ${y}px) rotate(0) scale(.4)`, opacity: 1 },
        { transform: `translate(${x + dx}px, ${y + dy + 500}px) rotate(${Math.random() * 900 - 450}deg) scale(1)`, opacity: 0 },
      ], { duration: 1600 + Math.random() * 900, easing: 'cubic-bezier(.15,.7,.4,1)' }).onfinish = () => el.remove();
    }
  };
  ohio.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.l === order[step]) {
      b.classList.add('is-lit');
      step++;
      const calls = ['O…', 'O-H!', 'O-H… I…'];
      msg.textContent = calls[step - 1] || '';
      if (step === order.length) {
        msg.textContent = 'O-H, I-O! Welcome to the family.';
        const r = b.getBoundingClientRect();
        burst(r.left + r.width / 2, r.top + r.height / 2);
        setTimeout(() => {
          $$('button', ohio).forEach(x => x.classList.remove('is-lit'));
          step = 0;
        }, 4000);
      }
    } else {
      msg.textContent = 'Wrong call, ref! Start with O.';
      $$('button', ohio).forEach(x => x.classList.remove('is-lit'));
      step = 0;
    }
  });

  /* ---------- Contact form → mailto ---------- */
  $('#contactForm').addEventListener('submit', e => {
    e.preventDefault();
    const f = new FormData(e.target);
    const subject = `New project: ${f.get('type')} — ${f.get('name')}`;
    const body = `${f.get('msg') || ''}\n\n— ${f.get('name')} (${f.get('email')})`;
    window.location.href = `mailto:hello@sixonefor.design?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });

  $('#year').textContent = new Date().getFullYear();
})();
