/* Dietrich Simpson — site behavior (no dependencies) */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const LINKEDIN = "https://www.linkedin.com/in/dietrich-simpson-317a29451/";
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  $$("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });

  /* VCR timecode */
  const tcs = $$("[data-timecode]");
  if (tcs.length) {
    const t0 = performance.now(), pad = n => String(n).padStart(2, "0");
    const tick = () => {
      const f = Math.floor((performance.now() - t0) / 1000 * 30);
      const s = `${pad(Math.floor(f / 108000))}:${pad(Math.floor(f / 1800) % 60)}:${pad(Math.floor(f / 30) % 60)}:${pad(f % 30)}`;
      tcs.forEach(el => { el.textContent = s; });
      if (!reduce) requestAnimationFrame(tick);
    };
    tick();
  }

  /* mobile menu */
  const menuBtn = $(".menu-btn"), nav = $("#site-nav");
  if (menuBtn && nav) {
    const set = open => { menuBtn.setAttribute("aria-expanded", String(open)); nav.classList.toggle("is-open", open); };
    menuBtn.addEventListener("click", () => set(menuBtn.getAttribute("aria-expanded") !== "true"));
    nav.addEventListener("click", e => { if (e.target.closest("a")) set(false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") set(false); });
    window.addEventListener("resize", () => { if (window.innerWidth > 720) set(false); });
  }

  /* scroll reveal (only for elements that start below the fold) */
  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }), { rootMargin: "0px 0px -6% 0px" });
    $$(".stat, .show, .offer, .case-card, .tvzone, .quiz, .form, .facts, .case__did").forEach(el => {
      if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("rv"); io.observe(el); }
    });
  }

  /* scoreboard counters: final values are in the HTML; this replays them counting up */
  const fmt = {
    "300→1K+": p => p >= 1 ? "300→1K+" : "300→" + Math.round(300 + 700 * p),
    "22.2M+": p => p >= 1 ? "22.2M+" : (22.2 * p).toFixed(1) + "M",
    "11K+": p => p >= 1 ? "11K+" : Math.round(11 * p) + "K"
  };
  if (!reduce && "IntersectionObserver" in window) {
    const co = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      co.unobserve(en.target);
      const f = fmt[en.target.dataset.count]; if (!f) return;
      const t0 = performance.now();
      const step = now => { const p = Math.min(1, (now - t0) / 1500); en.target.textContent = f(1 - Math.pow(1 - p, 3)); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }), { threshold: 0.6 });
    $$("[data-count]").forEach(el => co.observe(el));
  }

  /* TV: flip channels with a burst of static */
  const screen = $("[data-screen]"), host = $("[data-chan-host]"), data = $("#channels");
  if (screen && host && data) {
    const CH = JSON.parse(data.textContent);
    const cv = $("[data-static]", screen), cx = cv.getContext("2d");
    let cur = 0, raf = 0;
    const noise = () => {
      const img = cx.createImageData(cv.width, cv.height), d = img.data;
      for (let i = 0; i < d.length; i += 4) { const v = Math.random() * 255; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255; }
      cx.putImageData(img, 0, 0); raf = requestAnimationFrame(noise);
    };
    const render = i => {
      const c = CH[i];
      const still = c.still && !c.embed
        ? `<picture class="chan__still"><source srcset="/assets/img/${esc(c.still.replace(/\.jpg$/, ".webp"))}" type="image/webp"><img src="/assets/img/${esc(c.still)}" alt="${esc(c.still_alt || "")}"></picture>` : "";
      host.innerHTML = `<div class="chan${still ? " chan--still" : ""}" style="--bg:${esc(c.bg)}">${still}
        <div class="chan__ticker" aria-hidden="true"><span>${esc(c.ticker.repeat(6))}</span></div>
        <span class="chan__call">${esc(c.call)}</span><span class="chan__num">CH ${esc(c.ch)}</span>
        <div class="chan__kicker">${esc(c.kicker)}</div>
        <div class="chan__ttl">${esc(c.title)}</div>
        <div class="chan__sub">${esc(c.sub)}</div>
        <div class="chan__acts">
          ${c.embed ? `<button class="btn" type="button" data-play>▶ Play</button>` : `<a class="btn" href="${esc(c.watch)}" target="_blank" rel="noopener">▶ Watch on ${esc(c.source)} ↗</a>`}
          <a class="btn btn--ghost" href="/work/${esc(c.slug)}">Case study</a>
        </div></div>`;
      const pb = $("[data-play]", host);
      if (pb) pb.addEventListener("click", () => {
        const f = document.createElement("iframe");
        f.src = c.embed + (c.embed.includes("?") ? "&" : "?") + "autoplay=1"; f.title = c.title;
        f.allow = "autoplay; fullscreen; picture-in-picture"; f.allowFullscreen = true;
        host.appendChild(f);
      });
      $$(".guide button").forEach((b, j) => b.setAttribute("aria-pressed", String(j === i)));
    };
    const tune = i => {
      cur = (i + CH.length) % CH.length;
      if (reduce) return render(cur);
      screen.classList.add("is-switching"); cancelAnimationFrame(raf); noise();
      setTimeout(() => render(cur), 180);
      setTimeout(() => { screen.classList.remove("is-switching"); cancelAnimationFrame(raf); }, 480);
    };
    render(0);
    $$(".guide [data-ch]").forEach(b => b.addEventListener("click", () => tune(+b.dataset.ch)));
    $$("[data-ch-step]").forEach(b => b.addEventListener("click", () => tune(cur + +b.dataset.chStep)));
  }

  /* category filters (tape shelf on home, tape cases on /work) */
  const grid = $("[data-cards]");
  if (grid) {
    const items = Array.from(grid.children), empty = $("[data-empty]");
    $$("[data-filter]").forEach(btn => btn.addEventListener("click", () => {
      const f = btn.dataset.filter; let shown = 0;
      $$("[data-filter]").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      items.forEach(el => { const ok = f === "all" || el.dataset.filters.split(" ").includes(f); el.hidden = !ok; shown += ok; });
      if (empty) empty.hidden = shown > 0;
    }));
  }

  /* preview drawer: loads the case study page and shows its content */
  const dlg = $("[data-drawer-dialog]");
  if (dlg && typeof dlg.showModal === "function") {
    const body = $("[data-drawer-body]", dlg);
    $("[data-drawer-close]", dlg).addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", e => { if (e.target === dlg) dlg.close(); });
    document.addEventListener("click", async e => {
      const a = e.target.closest("a[data-drawer]");
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      const href = a.getAttribute("href");
      try {
        const res = await fetch(href, { headers: { Accept: "text/html" } });
        if (!res.ok) throw new Error(res.status);
        const doc = new DOMParser().parseFromString(await res.text(), "text/html");
        const art = doc.querySelector("article.case"), src = doc.querySelector("[data-case]");
        if (!src) throw new Error("no case content");
        const h1 = src.querySelector("h1");
        if (h1) { const h = document.createElement("h2"); h.className = h1.className; h.innerHTML = h1.innerHTML; h1.replaceWith(h); }
        const lede = src.querySelector("[data-case-lede]");
        if (lede && a.dataset.drawerLede) lede.textContent = a.dataset.drawerLede;
        if (art) dlg.style.setProperty("--c", art.style.getPropertyValue("--c"));
        body.replaceChildren(...Array.from(src.childNodes).map(n => document.importNode(n, true)));
        const full = document.createElement("a");
        full.className = "btn drawer__full"; full.href = href; full.textContent = "View full case study →";
        body.appendChild(full);
        dlg.showModal(); dlg.scrollTop = 0;
      } catch (err) { window.location.href = href; }
    });
  }

  /* services quiz */
  const qb = $("[data-quiz-body]");
  if (qb) {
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
    const bar = $("[data-quiz-bar]"), stepEl = $("[data-quiz-step]");
    let step = 0, score = {};
    const draw = () => {
      if (step < Q.length) {
        stepEl.textContent = `Question ${step + 1} of 3`; bar.style.width = `${(step + 1) / 3 * 100}%`;
        qb.innerHTML = `<fieldset><legend>${esc(Q[step].q)}</legend><div class="qopts">${Q[step].o.map(([t, k], i) =>
          `<button type="button" data-k="${k}"><kbd>${"ABCD"[i]}</kbd>${esc(t)}</button>`).join("")}</div></fieldset>`;
      } else {
        const best = ["brand", "web", "systems"].reduce((a, k) => (score[k] || 0) > (score[a] || 0) ? k : a, "brand"), r = R[best];
        stepEl.textContent = "Signal locked"; bar.style.width = "100%";
        qb.innerHTML = `<div><p class="eyebrow eyebrow--pink">Your best fit</p><h3 class="qres__h">${esc(r.t)}</h3><p class="qres__p">${esc(r.d)}</p>
          <div class="qres__acts"><a class="btn" href="/contact?topic=${encodeURIComponent(r.t)}">Get in touch →</a>
          <a class="btn btn--ghost" href="#${best}" data-read="${best}">Read about it</a>
          <button type="button" class="qres__restart" data-restart>Start over</button></div></div>`;
      }
    };
    qb.addEventListener("click", e => {
      const o = e.target.closest("[data-k]");
      if (o) { if (o.dataset.k) score[o.dataset.k] = (score[o.dataset.k] || 0) + 1; step++; draw(); return; }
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
  const TOPIC_FROM_SERVICE = { "Brand & campaign strategy": "Brand Campaigns", "Website build/rebuild": "Web Development", "Communications systems": "Communications" };
  $$("[data-contact-form]").forEach(form => {
    const status = $("[data-form-status]", form);
    const topic = new URLSearchParams(window.location.search).get("topic");
    if (topic) {
      const want = TOPIC_FROM_SERVICE[topic] || topic;
      $$('input[name="topics"]', form).forEach(cb => { if (cb.value === want) cb.checked = true; });
    }
    form.addEventListener("input", e => e.target.removeAttribute("aria-invalid"));
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const req = $$("[required]", form), bad = req.filter(el => !el.value.trim() || !el.checkValidity());
      req.forEach(el => el.toggleAttribute("aria-invalid", bad.includes(el)));
      if (bad.length) {
        const name = bad[0].closest(".field").querySelector("span").textContent.toLowerCase();
        status.textContent = bad[0].type === "email" && bad[0].value.trim() ? "Enter a valid email address." : `Add your ${name} to send.`;
        bad[0].focus(); return;
      }
      /* EMAIL ENDPOINT: put the form service URL in the form's data-endpoint attribute
         (in _src/build.py, contact_form()). It receives a POST of FormData with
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
        form.reset(); status.textContent = "Thanks. Your message was sent.";
      } catch (err) {
        status.innerHTML = `Something went wrong. Please try again, or reach out on <a href="${LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>.`;
      }
    });
  });
})();
