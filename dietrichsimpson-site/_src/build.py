#!/usr/bin/env python3
"""Generate the static site from _src/content.py.

Usage (from the site folder):   python3 _src/build.py
Writes index.html, work.html, services.html, contact.html, 404.html,
work/<slug>.html and sitemap.xml.
"""
import json
import os
import sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C  # noqa: E402

E = lambda s: escape(str(s), quote=True)  # noqa: E731
BY_SLUG = {w["slug"]: w for w in C.WORK}
NUM = {w["slug"]: i for i, w in enumerate(C.WORK, 1)}
LI = C.LINKEDIN


def ext(href, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{E(href)}" target="_blank" rel="noopener">{label}</a>'


def picture(name, alt, cls="", w=None, h=None, lazy=True):
    """<picture> with a WebP source when assets/img/<name>.webp exists, JPG fallback."""
    base = os.path.splitext(name)[0]
    webp = os.path.exists(os.path.join(ROOT, "assets", "img", base + ".webp"))
    src = f'<source srcset="/assets/img/{E(base)}.webp" type="image/webp">' if webp else ""
    size = f' width="{w}" height="{h}"' if w else ""
    c = f' class="{cls}"' if cls else ""
    load = ' loading="lazy"' if lazy else ""
    return f'<picture>{src}<img{c} src="/assets/img/{E(name)}" alt="{E(alt)}"{size}{load} decoding="async"></picture>'


def has_image(w):
    return bool(w.get("image")) and os.path.exists(os.path.join(ROOT, "assets", "img", w["image"]))


def embed_url(link):
    """Turn a YouTube or Vimeo link into its embeddable player URL ('' if not recognised)."""
    from urllib.parse import urlparse, parse_qs
    if not link:
        return ""
    u = urlparse(link.strip())
    host = u.netloc.lower().removeprefix("www.").removeprefix("m.")
    parts = [x for x in u.path.split("/") if x]
    if host == "youtu.be" and parts:
        return f"https://www.youtube-nocookie.com/embed/{parts[0]}"
    if host.endswith("youtube.com") or host.endswith("youtube-nocookie.com"):
        vid = parse_qs(u.query).get("v", [""])[0] or (parts[1] if len(parts) > 1 and parts[0] in ("embed", "shorts", "live") else "")
        return f"https://www.youtube-nocookie.com/embed/{vid}" if vid else ""
    if host.endswith("vimeo.com") or host == "vimeopro.com":
        nums = [i for i, x in enumerate(parts) if x.isdigit()]
        if not nums:
            return ""
        i = nums[-1]
        h = parse_qs(u.query).get("h", [""])[0]
        if not h and host == "vimeo.com" and i + 1 < len(parts) and parts[i + 1].isalnum():
            h = parts[i + 1]  # unlisted link: vimeo.com/ID/HASH
        return f"https://player.vimeo.com/video/{parts[i]}" + (f"?h={h}" if h else "")
    return ""


def color(w):
    return C.TAPE[w["slug"]][0]


def chip(w):
    return C.TAPE[w["slug"]][1]


def screen_art(w):
    """Project screenshot in a CRT screen, or a typographic title card when the doc gives a cover."""
    if has_image(w):
        inner = picture(w["image"], w["image_alt"])
    else:
        inner = (f'<div class="card-art" role="img" aria-label="{E(w["title"])}">'
                 f'<span class="card-art__top">{E(w["cover_top"])}</span>'
                 f'<span class="card-art__title">{E(w["title"])}</span>'
                 f'<span class="card-art__bottom">{E(w["cover_bottom"])}</span></div>')
    return f'<div class="crt" style="--c:{color(w)}">{inner}<span class="crt__glass" aria-hidden="true"></span></div>'


# ---------------------------------------------------------------- layout
def page(path, body, active="", title=None, desc=None):
    t, d = C.META.get(path, (title, desc))
    t, d = title or t, desc or d
    canon = C.SITE + ("/" if path == "/" else path)

    def nav(href, label, key):
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t)}</title>
<meta name="description" content="{E(d)}">
<link rel="canonical" href="{E(canon)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dietrich Simpson">
<meta property="og:title" content="{E(t)}">
<meta property="og:description" content="{E(d)}">
<meta property="og:url" content="{E(canon)}">
<meta property="og:image" content="{C.SITE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c0d14">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/bungee.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/archivo-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script defer src="/assets/js/site.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="scan" aria-hidden="true"></div>
<div class="roll" aria-hidden="true"></div>
<header class="hdr">
  <div class="wrap hdr__in">
    <a class="logo" href="/"><span class="rec" aria-hidden="true"></span>Dietrich Simpson</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="sr">Menu</span><i></i><i></i><i></i></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {nav("/work", "Work", "work")}
      {nav("/services", "Services", "services")}
      {nav("/contact", "Contact", "contact")}
      <a class="btn btn--sm" href="/contact">Let’s Talk</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<div class="signoff" aria-hidden="true">
  <div class="signoff__bars"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <div class="signoff__msg"><span>Thanks for watching</span></div>
</div>
<footer class="ftr">
  <div class="wrap ftr__in">
    <p>© <span data-year>2026</span> Dietrich Simpson · Columbus, OH</p>
    <nav aria-label="Footer">
      <a href="/work">Work</a><a href="/services">Services</a><a href="/contact">Contact</a>
      {ext(LI, "LinkedIn ↗")}
    </nav>
  </div>
</footer>
</body>
</html>
"""


def pill(text):
    return f'<span class="pill">{E(text)}</span>'


def water(word):
    return f'<span class="water" aria-hidden="true">{E(word)}</span>'


def osd(left, mid):
    return (f'<div class="osd" aria-hidden="true"><span class="osd__play">{E(left)}</span>'
            f'<span>{E(mid)}</span><span data-timecode>00:00:00:00</span></div>')


def closing_cta(eyebrow="Start a conversation",
                body="If this looks like the kind of work you need, I am available for select consulting projects."):
    return f"""<section class="cta">
  <div class="wrap">
    <div class="cta__box">
      <div>
        <p class="eyebrow">{E(eyebrow)}</p>
        <h2 class="cta__h">Let’s talk<span class="y">.</span></h2>
        <p class="cta__p">{E(body)}</p>
      </div>
      <div class="cta__btns">
        <a class="btn" href="/contact">Get in touch →</a>
        {ext(LI, "LinkedIn", "btn btn--ghost")}
      </div>
    </div>
  </div>
</section>"""


def contact_form():
    chips = "".join(
        f'<label class="chip"><input type="checkbox" name="topics" value="{E(t)}"><span>{E(t)}</span></label>'
        for t in C.TOPICS)
    # EMAIL ENDPOINT: set data-endpoint to your form service URL (Formspree, Basin, a Vercel
    # function, etc.). While it is empty, submitting shows the "not yet connected" message.
    return f"""<form class="form" data-contact-form data-endpoint="" novalidate>
  <div class="form__grid">
    <label class="field"><span>Name</span><input id="cf-name" name="name" type="text" placeholder="Your name" autocomplete="name" required></label>
    <label class="field"><span>Company</span><input id="cf-company" name="company" type="text" placeholder="Company" autocomplete="organization"></label>
    <label class="field"><span>Email</span><input id="cf-email" name="email" type="email" placeholder="you@example.com" autocomplete="email" required></label>
    <label class="field"><span>Phone</span><input id="cf-phone" name="phone" type="tel" placeholder="Optional" autocomplete="tel"></label>
    <label class="field field--full"><span>Project details</span><textarea id="cf-details" name="details" placeholder="What are you working on?" rows="5" required></textarea></label>
  </div>
  <fieldset class="chips">
    <legend>I’m interested in</legend>
    <div class="chips__row">{chips}</div>
  </fieldset>
  <div class="form__foot">
    <button class="btn" type="submit">Let’s Talk ↗</button>
    <p class="form__status" role="status" aria-live="polite" data-form-status></p>
  </div>
</form>"""


def contact_block(h_tag, body_text):
    return f"""<div class="wrap contact">
    <div class="contact__side">
      {pill("Get in Touch")}
      <{h_tag} class="h2">Let’s Make an <span class="o">—</span> <span class="y">Impact</span></{h_tag}>
      <p class="contact__p">{E(body_text)}</p>
      {ext(LI, "↗ LinkedIn", "btn btn--ghost")}
    </div>
    {contact_form()}
  </div>"""


def tape(w, as_link=True):
    n = NUM[w["slug"]]
    sticker = f'<span class="tape__chip">{E(chip(w))}</span>' if chip(w) else ""
    drawer = f' data-drawer-lede="{E(w["drawer_lede"])}"' if w.get("drawer_lede") else ""
    return f"""<a class="tape" href="/work/{w["slug"]}" data-filters="{" ".join(w["filters"])}" data-drawer{drawer} style="--c:{color(w)}">
  {sticker}
  <span class="tape__label"><span class="tape__no"><span>T-{n:02d}</span><span>SP ▶</span></span>
  <span class="tape__t">{E(w["title"])}</span><span class="tape__tag">{E(w["tag"])}</span></span>
  <span class="tape__reels" aria-hidden="true"><span class="reel"></span><span class="reel"></span></span>
</a>"""


def filters():
    return ('<div class="filters" role="group" aria-label="Filter projects">' + "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(v)}</button>'
        for k, v in C.FILTERS) + "</div>")


def drawer_dialog():
    return """<dialog class="drawer" data-drawer-dialog aria-label="Case study preview">
  <div class="drawer__bar"><span class="eyebrow">▶ Now playing</span><button class="drawer__x" type="button" data-drawer-close aria-label="Close preview">✕</button></div>
  <div class="drawer__body" data-drawer-body></div>
</dialog>"""


# ---------------------------------------------------------------- pages
def home():
    crawl = "".join(f'<span class="crawl__item">{t}</span>' for t in C.CRAWL)
    stats = "".join(f"""<a class="stat" href="/work/{s["slug"]}">
  <span class="stat__go" aria-hidden="true">↗</span>
  <span class="stat__lbl">{E(s["label"])}</span>
  <span class="stat__val" data-count="{E(s["value"])}">{E(s["value"])}</span>
  <span class="stat__note">{E(s["note"])}</span>
</a>""" for s in C.STATS)
    guide = "".join(f"""<li><button type="button" data-ch="{i}" aria-pressed="{"true" if i == 0 else "false"}">
  <span class="guide__ch">{c["ch"]}</span><span><span class="guide__t">{E(c["title"])}</span><span class="guide__s">{E(c["call"])} · {E(c["kicker"])}</span></span></button></li>"""
                    for i, c in enumerate(C.CHANNELS))
    first = C.CHANNELS[0]
    chans = []
    for c in C.CHANNELS:
        e = embed_url(c.get("video", ""))
        if c.get("video") and not e:
            raise SystemExit(f"CH {c['ch']}: '{c['video']}' is not a YouTube or Vimeo link")
        chans.append({**c, "embed": e})
    channels_json = json.dumps(chans, ensure_ascii=False).replace("</", "<\\/")
    brands = "".join(f"<li>{E(b)}</li>" for b in C.BRANDS)
    services = "".join(f"""<li class="show" style="--c:{c}">
  <span class="show__slot"><b>{i:02d}</b></span>
  <div class="show__what"><h3>{E(t)}</h3><p>{E(p)}</p></div>
</li>""" for i, ((t, p), c) in enumerate(zip(C.HOME_SERVICES, ["#ffd400", "#ff3d8b", "#38e1ff", "#3ff0a1"]), 1))

    body = f"""
<section class="hero">
  <div class="wrap">
    {osd("PLAY  SP", "CH 03 · COLUMBUS, OH")}
    <p class="hero__hi">Hello, I’m <b>Dietrich Simpson</b></p>
    <h1 class="hero__h" aria-label="Marketing Director.">
      <span class="hero__l1">Marketing <span class="portrait">{picture("headshot.jpg", "", "", 1200, 1200, lazy=False)}</span></span>
      <span class="hero__l2">Director<span class="hero__dot">.</span></span>
    </h1>
    <div class="hero__foot">
      <p class="hero__p">I lead marketing and communications for <em>Rock City Church</em>, across five campuses and a wider media audience. Based in Columbus, Ohio.</p>
      <a class="orb" href="/contact" aria-label="Let’s Talk">
        <svg viewBox="0 0 148 148" aria-hidden="true"><defs><path id="orb-path" d="M74,74 m-58,0 a58,58 0 1,1 116,0 a58,58 0 1,1 -116,0"/></defs>
          <text><textPath href="#orb-path">LET’S TALK ✦ LET’S TALK ✦ LET’S TALK ✦ </textPath></text></svg>
        <span class="orb__core" aria-hidden="true">↗</span>
      </a>
    </div>
  </div>
</section>

<div class="crawl" aria-label="Highlights">
  <div class="crawl__tag"><span class="rec" aria-hidden="true"></span>LIVE</div>
  <div class="crawl__win"><div class="crawl__track">{crawl}<span aria-hidden="true" class="crawl__dup">{crawl}</span></div></div>
</div>

<section class="sec" id="about">
  {water("ABOUT")}
  <div class="wrap">
    <div class="about">
      <div class="about__frame">
        {picture("headshot-dark.jpg", "Dietrich Simpson", "", 1200, 1200)}
        <a class="sticker" href="{E(LI)}" target="_blank" rel="noopener">↗<br>LinkedIn</a>
      </div>
      <div>
        {pill("About Me")}
        <p class="about__p">I’m <b>Dietrich Simpson</b> — a <b>Director of Marketing &amp; Communications</b> leading <b>multi-campus campaigns</b>, <b>broadcast media</b>, and <b>custom web products</b> out of <b>Columbus, Ohio</b>.</p>
      </div>
    </div>
    <div class="stats">{stats}</div>
  </div>
</section>

<section class="sec sec--flush" id="on-air">
  <div class="wrap">
    {pill("On the Air")}
    <h2 class="h2">Flip <span class="o">the</span> <span class="y">channel.</span></h2>
    <p class="lede">Campaign spots, broadcast segments, and the streaming platform I built. Pick a channel from the guide or turn the dial.</p>
    <div class="tvzone">
      <div class="tv">
        <div class="screen" data-screen>
          <div class="screen__host" data-chan-host>
            <div class="chan" style="--bg:{first["bg"]}">
              <span class="chan__call">{E(first["call"])}</span><span class="chan__num">CH {first["ch"]}</span>
              <div class="chan__kicker">{E(first["kicker"])}</div>
              <div class="chan__ttl">{E(first["title"])}</div>
              <div class="chan__sub">{E(first["sub"])}</div>
              <div class="chan__acts">{ext(first["watch"], "▶ Watch on " + E(first["source"]) + " ↗", "btn")}<a class="btn btn--ghost" href="/work/{first["slug"]}">Case study</a></div>
            </div>
          </div>
          <canvas class="screen__static" width="160" height="120" data-static aria-hidden="true"></canvas>
          <span class="screen__glass" aria-hidden="true"></span>
        </div>
        <div class="knobs">
          <span class="knobs__brand">DS · CHANNEL SELECT</span>
          <div class="knobs__dial">
            <button type="button" data-ch-step="-1" aria-label="Previous channel">−</button>
            <button type="button" data-ch-step="1" aria-label="Next channel">+</button>
          </div>
        </div>
      </div>
      <div class="guide">
        <h3 class="guide__h">TV Guide · Tonight</h3>
        <ol>{guide}</ol>
      </div>
    </div>
    <script type="application/json" id="channels">{channels_json}</script>
  </div>
</section>

<section class="sec" id="selected-works">
  {water("WORK")}
  <div class="wrap">
    {pill("Portfolio")}
    <h2 class="h2">Selected <span class="o">Works</span></h2>
    <p class="lede">Campaigns, sites, and communications systems. Here is the work I can show. Pull a tape off the shelf to play the full case study.</p>
    {filters()}
    <div class="shelf" data-cards>{"".join(tape(w) for w in C.WORK)}</div>
    <p class="empty" data-empty hidden>Nothing in this category here yet. <a class="link" href="/work">See all work.</a></p>
    <p class="more"><a class="link" href="/work">See all work →</a></p>
  </div>
</section>

<section class="sec sec--flush" id="brands">
  <div class="wrap">
    {pill("Brands")}
    <h2 class="h2">Trusted <span class="o">By</span> Brands</h2>
  </div>
  <div class="brands">
    <ul class="brands__track" aria-label="Brands">{brands}</ul>
    <ul class="brands__track" aria-hidden="true">{brands}</ul>
  </div>
</section>

<section class="sec" id="services">
  {water("SERVICES")}
  <div class="wrap">
    {pill("Services")}
    <h2 class="h2">How I <span class="o">—</span> <span class="y">Help.</span></h2>
    <ul class="prog">{services}</ul>
    <p class="more"><a class="link" href="/services">Services and quick quiz →</a></p>
  </div>
</section>

<section class="sec sec--flush" id="contact">
  {contact_block("h2", "Based in Columbus, Ohio. Available for select consulting projects.")}
</section>
{drawer_dialog()}
"""
    return page("/", body)


def work_index():
    cards = []
    for w in C.WORK:
        n = NUM[w["slug"]]
        drawer = f' data-drawer-lede="{E(w["drawer_lede"])}"' if w.get("drawer_lede") else ""
        hover = f'<span class="case-card__stat">{E(w["hover_stat"])}</span>' if w.get("hover_stat") else ""
        result = f'<p class="case-card__result">{E(w["result"])}</p>' if w.get("result") else ""
        cards.append(f"""<article class="case-card" data-filters="{" ".join(w["filters"])}" style="--c:{color(w)}">
  <a class="case-card__art" href="/work/{w["slug"]}" data-drawer{drawer} tabindex="-1" aria-hidden="true">
    {screen_art(w)}
    <span class="case-card__over">{hover}<span>View case study →</span></span>
  </a>
  <div class="case-card__label">
    <p class="case-card__no"><span>T-{n:02d}</span><span>{E(w["tag"])}</span></p>
    <h2 class="case-card__h"><a href="/work/{w["slug"]}" data-drawer{drawer}>{E(w["title"])}</a></h2>
    <p class="case-card__p">{E(w["card_body"])}</p>
    {result}
    <a class="link" href="/work/{w["slug"]}" data-drawer{drawer}>Read the case study →</a>
  </div>
</article>""")
    body = f"""
<section class="sec page-intro">
  {water("WORK")}
  <div class="wrap">
    {osd("PLAY  SP", "TAPE LIBRARY · 12 TITLES")}
    {pill("Portfolio")}
    <h1 class="h1">Selected <span class="o">Works</span></h1>
    <p class="lede">Campaigns, sites, and communications systems. Here is the work I can show.</p>
    {filters()}
  </div>
</section>
<section class="sec sec--flush">
  <div class="wrap">
    <div class="case-grid" data-cards>{"".join(cards)}</div>
    <p class="empty" data-empty hidden>Nothing in this category here yet. <a class="link" href="/work">See all work.</a></p>
  </div>
</section>
{drawer_dialog()}
{closing_cta()}
"""
    return page("/work", body, active="work")


def case_page(i):
    w = C.WORK[i]
    n = i + 1
    nxt = C.WORK[(i + 1) % len(C.WORK)]
    if w.get("video"):
        media = f"""<figure class="case__media">
  <div class="tv tv--wide"><div class="screen screen--video"><iframe src="{C.VIMEO_EMBED}" title="{E(C.VIMEO_TITLE)}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe></div></div>
  <figcaption>{E(w["video_caption"])}</figcaption>
</figure>"""
    else:
        media = f'<figure class="case__media">{screen_art(w)}</figure>'
    facts = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in w["facts"])
    result = (f'<div class="case__result"><p class="eyebrow">Results</p><p>{E(w["result"])}</p></div>'
              if w.get("result") else "")
    links = ""
    if w.get("links"):
        links = ('<div class="case__links"><p class="eyebrow">Links</p><div class="case__btns">' +
                 "".join(ext(u, E(l), "btn" if j == 0 else "btn btn--ghost") for j, (l, u) in enumerate(w["links"])) +
                 "</div></div>")
    body = f"""
<article class="sec case" style="--c:{color(w)}">
  <div class="wrap">
    <a class="back" href="/work">← All work</a>
    <div data-case>
      <header class="case__label">
        <p class="case__no"><span>T-{n:02d}</span><span>{E(w["tag"])}</span></p>
        <h1 class="case__h">{E(w["title"])}</h1>
        <p class="case__lede" data-case-lede>{E(w["lede"])}</p>
      </header>
      {media}
      <dl class="facts">{facts}</dl>
      {result}
      <div class="case__did"><p class="eyebrow">What I did</p><p>{E(w["did"])}</p></div>
      {links}
    </div>
    <nav class="case__nav" aria-label="Case studies">
      <a href="/work">← All work</a>
      <a class="case__next" href="/work/{nxt["slug"]}"><span>Next ▶▶</span>{E(nxt["title"])} →</a>
    </nav>
  </div>
</article>
{closing_cta()}
"""
    return page(f"/work/{w['slug']}", body, active="work", title=w["meta_title"], desc=w["meta_desc"])


def services():
    cols = ["#ffd400", "#38e1ff", "#ff3d8b"]
    offers = "".join(f"""<article class="offer" id="{o["anchor"]}" style="--c:{cols[i - 1]}">
  <div class="offer__slot"><b>{i:02d}</b></div>
  <div class="offer__what"><h2>{E(o["title"])}</h2><p>{E(o["body"])}</p></div>
  <ul class="offer__list">{"".join(f"<li>{E(x)}</li>" for x in o["includes"])}</ul>
</article>""" for i, o in enumerate(C.OFFERINGS, 1))
    body = f"""
<section class="sec page-intro">
  {water("SERVICES")}
  <div class="wrap">
    {osd("PLAY  SP", "PROGRAM GUIDE")}
    {pill("Services")}
    <h1 class="h1">How I <span class="o">—</span> <span class="y">Help.</span></h1>
    <p class="lede">Available for select consulting projects. Brand and campaign strategy, website build or rebuild, and communications systems.</p>
    <p class="intro-btn"><a class="btn btn--ghost" href="#quiz">Not sure? Take the quiz →</a></p>
  </div>
</section>
<section class="sec sec--flush">
  <div class="wrap offers">{offers}</div>
</section>
<section class="sec" id="quiz">
  <div class="wrap">
    <div class="quiz">
      <div>
        <p class="eyebrow eyebrow--pink">Quick quiz</p>
        <h2 class="quiz__h">Which service fits you?</h2>
        <p class="quiz__sub">Three quick questions.</p>
        <div class="quiz__bar" aria-hidden="true"><i data-quiz-bar></i></div>
        <p class="quiz__step" data-quiz-step>Question 1 of 3</p>
      </div>
      <div class="quiz__body" data-quiz-body aria-live="polite">
        <noscript><p>The quiz needs JavaScript. You can <a class="link" href="/contact">get in touch</a> directly instead.</p></noscript>
      </div>
    </div>
  </div>
</section>
{closing_cta("Start a project", "Send a short note about the project or the question you want to work through.")}
"""
    return page("/services", body, active="services")


def contact():
    body = f"""
<section class="sec page-intro">
  <div class="wrap">{osd("REC  ●", "CH 03 · COLUMBUS, OH")}</div>
  {contact_block("h1", "Based in Columbus, Ohio. Available for select consulting projects. Tell me what you are working on. I will write back.")}
</section>
"""
    return page("/contact", body, active="contact")


def not_found():
    body = """
<section class="sec nf">
  <div class="wrap">
    <div class="nf__tv">
      <div class="nf__bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <span class="nf__sig" aria-hidden="true">NO SIGNAL</span>
    </div>
    <p class="eyebrow">404</p>
    <h1 class="h1">That page isn’t here.</h1>
    <p class="intro-btn"><a class="btn" href="/">Back home →</a></p>
  </div>
</section>
"""
    return page("/404", body)


# ---------------------------------------------------------------- write
def sitemap():
    urls = ["/", "/work", "/services", "/contact"] + [f"/work/{w['slug']}" for w in C.WORK]
    items = "".join(f"<url><loc>{C.SITE}{u}</loc></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n'


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    nexts = [C.WORK[(i + 1) % len(C.WORK)]["slug"] for i in range(len(C.WORK))]
    assert sorted(nexts) == sorted(w["slug"] for w in C.WORK) and len(set(nexts)) == 12, "Next links must cycle"
    assert set(C.TAPE) == set(BY_SLUG), "Every project needs a tape color"
    write("index.html", home())
    write("work.html", work_index())
    for i in range(len(C.WORK)):
        write(f"work/{C.WORK[i]['slug']}.html", case_page(i))
    write("services.html", services())
    write("contact.html", contact())
    write("404.html", not_found())
    write("sitemap.xml", sitemap())
    missing = [w["image"] for w in C.WORK if w.get("image") and not has_image(w)]
    print(f"Built {5 + len(C.WORK)} pages.")
    if missing:
        print("Using title cards until these screenshots are added to assets/img/:\n  " + "\n  ".join(missing))


if __name__ == "__main__":
    main()
