/* Dietrich Simpson — site behavior (no dependencies) */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const LINKEDIN = "https://www.linkedin.com/in/dietrich-simpson-317a29451/";

  /* footer year */
  $$("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });

  /* header: border on scroll + mobile menu */
  const hdr = $(".hdr");
  const onScroll = () => hdr && hdr.classList.toggle("is-scrolled", window.scrollY > 8);
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });
  const menuBtn = $(".menu-btn"), nav = $("#site-nav");
  if (menuBtn && nav) {
    const setMenu = open => { menuBtn.setAttribute("aria-expanded", String(open)); nav.classList.toggle("is-open", open); };
    menuBtn.addEventListener("click", () => setMenu(menuBtn.getAttribute("aria-expanded") !== "true"));
    nav.addEventListener("click", e => { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });
    window.addEventListener("resize", () => { if (window.innerWidth > 760) setMenu(false); });
  }

  /* scroll reveal, only for elements that start below the fold */
  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }), { rootMargin: "0px 0px -8% 0px" });
    $$(".row, .svc, .offer, .stat, .facts, .case__cols, .quiz, .form").forEach(el => {
      if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("rv"); io.observe(el); }
    });
  }

  /* stat counters: the final value is in the HTML; this replays it counting up */
  const fmt = {
    "300→1K+": p => p >= 1 ? "300→1K+" : "300→" + Math.round(300 + 700 * p),
    "22.2M+": p => p >= 1 ? "22.2M+" : (22.2 * p).toFixed(1) + "M",
    "11K+": p => p >= 1 ? "11K+" : Math.round(11 * p) + "K"
  };
  if (!reduce && "IntersectionObserver" in window) {
    const co = new IntersectionObserver(entries => entries.forEach(en => {
      if (!en.isIntersecting) return;
      co.unobserve(en.target);
      const f = fmt[en.target.dataset.count]; if (!f) return;
      const t0 = performance.now(), dur = 1500;
      const step = now => {
        const p = Math.min(1, (now - t0) / dur);
        en.target.textContent = f(1 - Math.pow(1 - p, 3));
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }), { threshold: 0.6 });
    $$("[data-count]").forEach(el => co.observe(el));
  }

  /* /work filters */
  const cards = $$("[data-cards] .card");
  if (cards.length) {
    const empty = $("[data-empty]");
    $$("[data-filter]").forEach(btn => btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      $$("[data-filter]").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      let shown = 0;
      cards.forEach(c => {
        const ok = f === "all" || c.dataset.filters.split(" ").includes(f);
        c.hidden = !ok;
        if (ok) { shown++; c.style.animation = "none"; void c.offsetWidth; c.style.animation = ""; }
      });
      if (empty) empty.hidden = shown > 0;
    }));
  }

  /* /work preview drawer: loads the case study page and shows its content */
  const dlg = $("[data-drawer-dialog]");
  if (dlg && typeof dlg.showModal === "function") {
    const body = $("[data-drawer-body]", dlg);
    const close = () => dlg.close();
    $("[data-drawer-close]", dlg).addEventListener("click", close);
    dlg.addEventListener("click", e => { if (e.target === dlg) close(); });
    document.addEventListener("click", async e => {
      const a = e.target.closest("a[data-drawer]");
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      const href = a.getAttribute("href");
      try {
        const res = await fetch(href, { headers: { Accept: "text/html" } });
        if (!res.ok) throw new Error(res.status);
        const doc = new DOMParser().parseFromString(await res.text(), "text/html");
        const src = doc.querySelector("[data-case]");
        if (!src) throw new Error("no case content");
        const h1 = src.querySelector("h1");
        if (h1) { const h = document.createElement("h2"); h.className = h1.className; h.innerHTML = h1.innerHTML; h1.replaceWith(h); }
        const lede = src.querySelector("[data-case-lede]");
        if (lede && a.dataset.drawerLede) lede.textContent = a.dataset.drawerLede;
        body.replaceChildren(...Array.from(src.childNodes).map(n => document.importNode(n, true)));
        const full = document.createElement("a");
        full.className = "btn drawer__full"; full.href = href; full.textContent = "View full case study →";
        body.appendChild(full);
        dlg.showModal(); dlg.scrollTop = 0;
      } catch (err) {
        window.location.href = href;
      }
    });
  }

  /* /services quiz */
  const quiz = $("[data-quiz-body]");
  if (quiz) {
    const Q = [
      { q: "What brings you here?", o: [["We need a clearer message or a campaign plan", "brand"], ["We need a website built or rebuilt", "web"], ["Our email, SMS, web, and app feel disconnected", "systems"], ["Not sure yet", ""]] },
      { q: "What would help most?", o: [["A plan to reach the right people", "brand"], ["A site that works on desktop and mobile", "web"], ["One consistent voice across every channel", "systems"], ["Media targeting, rates, and measurement", "brand"]] },
      { q: "Which of these are you working with?", o: [["Broadcast, radio, or social media", "brand"], ["WordPress or Elementor", "web"], ["Email and SMS tools like Mailchimp or Clearstream", "systems"], ["None of these yet", ""]] }
    ];
    const R = {
      brand: { t: "Brand & campaign strategy", d: "Campaign planning, messaging, and media for organizations that need a clear message and a plan to get it in front of the right people." },
      web: { t: "Website build/rebuild", d: "Websites that are clear, maintained, and usable on desktop and mobile — from a new build to a rebuild of what you have." },
      systems: { t: "Communications systems", d: "Email, SMS, web, and app working as one system, so the message stays consistent and the tools stay in order." }
    };
    let step = 0, score = {};
    const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const draw = () => {
      if (step < Q.length) {
        const q = Q[step];
        quiz.innerHTML = `<div class="qprog"><span class="qprog__lbl">Question ${step + 1} of 3</span><div class="qprog__bar"><i style="width:${(step + 1) / 3 * 100}%"></i></div></div>
          <fieldset style="border:0;margin:0;padding:0;min-width:0"><legend class="qq">${esc(q.q)}</legend>
          <div class="qopts">${q.o.map(([t, k]) => `<button type="button" data-k="${k}">${esc(t)}</button>`).join("")}</div></fieldset>`;
      } else {
        const best = ["brand", "web", "systems"].reduce((a, k) => (score[k] || 0) > (score[a] || 0) ? k : a, "brand");
        const r = R[best];
        quiz.innerHTML = `<div class="qres"><p class="eyebrow">Your best fit</p><h3 class="qres__h">${esc(r.t)}</h3><p class="qres__p">${esc(r.d)}</p>
          <div class="qres__acts"><a class="btn" href="/contact?topic=${encodeURIComponent(r.t)}">Get in touch →</a>
          <a class="btn btn--ghost" href="#${best}" data-read="${best}">Read about it</a>
          <button type="button" class="qres__restart" data-restart>Start over</button></div></div>`;
      }
    };
    quiz.addEventListener("click", e => {
      const o = e.target.closest("[data-k]");
      if (o) { if (o.dataset.k) score[o.dataset.k] = (score[o.dataset.k] || 0) + 1; step++; draw(); quiz.querySelector("button, a")?.focus({ preventScroll: true }); return; }
      if (e.target.closest("[data-restart]")) { step = 0; score = {}; draw(); return; }
      const rd = e.target.closest("[data-read]");
      if (rd) {
        e.preventDefault();
        const el = document.getElementById(rd.dataset.read);
        el.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
        el.classList.add("is-hit"); setTimeout(() => el.classList.remove("is-hit"), 1800);
        history.replaceState(null, "", "#" + rd.dataset.read);
      }
    });
    draw();
  }

  /* contact form */
  const TOPIC_FROM_SERVICE = {
    "Brand & campaign strategy": "Brand Campaigns",
    "Website build/rebuild": "Web Development",
    "Communications systems": "Communications"
  };
  $$("[data-contact-form]").forEach(form => {
    const status = $("[data-form-status]", form);
    const topic = new URLSearchParams(window.location.search).get("topic");
    if (topic) {
      const want = TOPIC_FROM_SERVICE[topic] || topic;
      $$('input[name="topics"]', form).forEach(cb => { if (cb.value === want) cb.checked = true; });
    }
    form.addEventListener("input", e => { if (e.target.matches("[aria-invalid]")) e.target.removeAttribute("aria-invalid"); });
    form.addEventListener("submit", async e => {
      e.preventDefault();
      status.classList.remove("is-ok");
      const bad = $$("[required]", form).filter(el => !el.value.trim() || !el.checkValidity());
      $$("[required]", form).forEach(el => el.toggleAttribute("aria-invalid", bad.includes(el)));
      if (bad.length) {
        const name = bad[0].closest(".field").querySelector("span").textContent.toLowerCase();
        status.textContent = bad[0].type === "email" && bad[0].value.trim() ? "Enter a valid email address." : `Add your ${name} to send.`;
        bad[0].focus();
        return;
      }
      /* EMAIL ENDPOINT: put the form service URL in the form's data-endpoint attribute
         (in _src/build.py, contact_form()). The service receives a POST of FormData with
         name, company, email, phone, details, and one "topics" field per selected pill. */
      const endpoint = form.dataset.endpoint;
      if (!endpoint) {
        status.innerHTML = `The form isn’t connected yet. Please reach out on <a href="${LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> for now.`;
        return;
      }
      status.textContent = "Sending…";
      try {
        const res = await fetch(endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!res.ok) throw new Error(res.status);
        form.reset();
        status.classList.add("is-ok");
        status.textContent = "Thanks. Your message was sent.";
      } catch (err) {
        status.innerHTML = `Something went wrong. Please try again, or reach out on <a href="${LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>.`;
      }
    });
  });
})();
