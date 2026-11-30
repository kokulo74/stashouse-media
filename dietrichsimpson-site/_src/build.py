#!/usr/bin/env python3
"""Generate the static site from _src/content.py.

Usage (from the site folder):   python3 _src/build.py
Writes index.html, work.html, services.html, contact.html, 404.html,
work/<slug>.html, sitemap.xml and assets/img/contours.svg.
"""
import math
import os
import sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C  # noqa: E402

E = lambda s: escape(str(s), quote=True)  # noqa: E731
BY_SLUG = {w["slug"]: w for w in C.WORK}
ARROW = '<span class="arr" aria-hidden="true">↗</span>'


def ext(href, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{E(href)}" target="_blank" rel="noopener">{E(label)}</a>'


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


def cover(w, size=""):
    """Project screenshot if present in assets/img, else a typographic cover (as the doc specifies for covers)."""
    if has_image(w):
        return f'<div class="cover cover--img {size}">{picture(w["image"], w["image_alt"])}</div>'
    return (f'<div class="cover cover--type {size}" role="img" aria-label="{E(w["title"])}">'
            f'<span class="cover__top">{E(w["cover_top"])}</span>'
            f'<span class="cover__title">{E(w["title"])}</span>'
            f'<span class="cover__bottom">{E(w["cover_bottom"])}</span></div>')


# ---------------------------------------------------------------- layout
def page(path, body, active="", title=None, desc=None, canonical=None):
    t, d = C.META.get(path, (title, desc))
    t, d = title or t, desc or d
    canon = C.SITE + (canonical if canonical is not None else ("" if path == "/" else path))
    if path == "/":
        canon = C.SITE + "/"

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
<meta name="theme-color" content="#0A0A0B">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/inter-tight-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script defer src="/assets/js/site.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="contours" aria-hidden="true"></div>
<header class="hdr">
  <div class="wrap hdr__in">
    <a class="brand" href="/">Dietrich Simpson</a>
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
<footer class="ftr">
  <div class="wrap ftr__in">
    <p>© <span data-year>2026</span> Dietrich Simpson · Columbus, OH</p>
    <nav aria-label="Footer">
      <a href="/work">Work</a><a href="/services">Services</a><a href="/contact">Contact</a>
      {ext(C.LINKEDIN, "LinkedIn")}
    </nav>
  </div>
</footer>
</body>
</html>
"""


def pill(text):
    return f'<span class="pill">{E(text)}</span>'


def watermark(word):
    return f'<span class="watermark" aria-hidden="true">{E(word)}</span>'


def closing_cta(eyebrow="Start a conversation",
                body="If this looks like the kind of work you need, I am available for select consulting projects."):
    return f"""<section class="cta">
  <div class="wrap cta__in">
    <div>
      <p class="eyebrow">{E(eyebrow)}</p>
      <h2 class="cta__h">Let’s talk<span class="dot">.</span></h2>
      <p class="cta__p">{E(body)}</p>
    </div>
    <div class="cta__btns">
      <a class="btn" href="/contact">Get in touch →</a>
      {ext(C.LINKEDIN, "LinkedIn", "btn btn--ghost")}
    </div>
  </div>
</section>"""


def contact_form(topics_label="I’m interested in"):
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
    <legend>{E(topics_label)}</legend>
    <div class="chips__row">{chips}</div>
  </fieldset>
  <div class="form__foot">
    <button class="btn" type="submit">Let’s Talk</button>
    <p class="form__status" role="status" aria-live="polite" data-form-status></p>
  </div>
</form>"""


# ---------------------------------------------------------------- pages
def home():
    rows = []
    for i, h in enumerate(C.HOME_WORKS, 1):
        w = BY_SLUG[h["slug"]]
        tags = "".join(f"<li>{E(t)}</li>" for t in h["tags"])
        rows.append(f"""<article class="row">
  <span class="row__n">{i:02d}.</span>
  <div class="row__txt">
    <p class="row__cat">• {E(h["category"])}</p>
    <h3 class="row__h"><a href="/work/{w["slug"]}">{E(w["title"])}</a></h3>
    <p class="row__p">{E(h["body"])}</p>
    <ul class="tags">{tags}</ul>
    <a class="row__link" href="/work/{w["slug"]}">{ARROW} View Details</a>
  </div>
  <a class="row__media" href="/work/{w["slug"]}" tabindex="-1" aria-hidden="true">{cover(w)}</a>
</article>""")
    stats = "".join(f"""<a class="stat" href="/work/{s["slug"]}">
  <span class="stat__lbl">{E(s["label"])}</span>
  <span class="stat__val" data-count="{E(s["value"])}">{E(s["value"])}</span>
  <span class="stat__note">{E(s["note"])}</span>
  {ARROW}
</a>""" for s in C.STATS)
    brands = "".join(f"<li>{E(b)}</li>" for b in C.BRANDS)
    services = "".join(f"""<li class="svc">
  <span class="svc__n">{i:02d}.</span>
  <h3 class="svc__h">{E(t)}</h3>
  <p class="svc__p">{E(p)}</p>
</li>""" for i, (t, p) in enumerate(C.HOME_SERVICES, 1))

    body = f"""
<section class="hero">
  <div class="wrap">
    <p class="hero__hi">Hello, I’m Dietrich Simpson</p>
    <h1 class="hero__h" aria-label="Marketing Director.">
      <span class="hero__l1"><span>Marketing</span>{picture("headshot.jpg", "", "badge", 1200, 1200, lazy=False)}</span>
      <span class="hero__l2"><span class="outline">Director</span><span class="dot">.</span></span>
    </h1>
    <div class="hero__foot">
      <p class="hero__p">I lead marketing and communications for Rock City Church, across five campuses and a wider media audience. Based in Columbus, Ohio.</p>
      <a class="orb" href="/contact"><span class="orb__ring" aria-hidden="true"></span><span class="orb__txt">{ARROW} Let’s Talk</span></a>
    </div>
  </div>
</section>

<section class="sec about" id="about">
  <div class="wrap">
    <div class="about__grid">
      <div class="about__img">
        {picture("headshot-dark.jpg", "Dietrich Simpson", "", 1200, 1200)}
        <a class="orb orb--sm" href="{E(C.LINKEDIN)}" target="_blank" rel="noopener"><span class="orb__ring" aria-hidden="true"></span><span class="orb__txt">{ARROW} LinkedIn</span></a>
      </div>
      <div class="about__txt">
        {pill("About Me")}
        <p class="about__p">I’m <b>Dietrich Simpson</b> — a <b>Director of Marketing &amp; Communications</b> leading <b>multi-campus campaigns</b>, <b>broadcast media</b>, and <b>custom web products</b> out of <b>Columbus, Ohio</b>.</p>
      </div>
    </div>
    <div class="stats">{stats}</div>
  </div>
</section>

<section class="sec" id="selected-works">
  {watermark("WORK")}
  <div class="wrap">
    {pill("Portfolio")}
    <h2 class="h2">Selected <span class="outline">Works</span></h2>
    <div class="rows">{"".join(rows)}</div>
    <p class="more"><a class="link" href="/work">See all work →</a></p>
  </div>
</section>

<section class="sec sec--tight" id="brands">
  {watermark("BRANDS")}
  <div class="wrap">
    {pill("Brands")}
    <h2 class="h2">Trusted By <span class="outline">Brands</span></h2>
  </div>
  <div class="strip">
    <ul class="strip__track" aria-label="Brands">{brands}</ul>
    <ul class="strip__track" aria-hidden="true">{brands}</ul>
  </div>
</section>

<section class="sec" id="services">
  {watermark("SERVICES")}
  <div class="wrap">
    {pill("Services")}
    <h2 class="h2">How I <span class="rule" aria-hidden="true"></span><span class="sr">—</span> <span class="outline">Help</span><span class="dot">.</span></h2>
    <ul class="svcs">{services}</ul>
    <p class="more"><a class="link" href="/services">Services and quick quiz →</a></p>
  </div>
</section>

<section class="sec contact-sec" id="contact">
  <div class="wrap contact">
    <div class="contact__side">
      {pill("Get in Touch")}
      <h2 class="h2">Let’s Make an <span class="rule" aria-hidden="true"></span><span class="sr">—</span> <span class="outline">Impact</span></h2>
      <p class="contact__p">Based in Columbus, Ohio. Available for select consulting projects.</p>
      {ext(C.LINKEDIN, "LinkedIn ↗", "btn btn--ghost")}
    </div>
    {contact_form()}
  </div>
</section>
"""
    return page("/", body)


def work_index():
    cards = []
    for i, w in enumerate(C.WORK, 1):
        hover = f'<span class="card__stat">{E(w["hover_stat"])}</span>' if w.get("hover_stat") else ""
        result = f'<p class="card__result">{E(w["result"])}</p>' if w.get("result") else ""
        drawer = f' data-drawer-lede="{E(w["drawer_lede"])}"' if w.get("drawer_lede") else ""
        cards.append(f"""<article class="card" data-filters="{" ".join(w["filters"])}">
  <a class="card__media" href="/work/{w["slug"]}" data-drawer{drawer} tabindex="-1" aria-hidden="true">
    {cover(w)}
    <span class="card__over">{hover}<span>View case study →</span></span>
  </a>
  <div class="card__txt">
    <p class="card__tag"><span class="card__n">{i:02d}</span> {E(w["tag"])}</p>
    <h2 class="card__h"><a href="/work/{w["slug"]}" data-drawer{drawer}>{E(w["title"])}</a></h2>
    <p class="card__p">{E(w["card_body"])}</p>
    {result}
    <a class="link" href="/work/{w["slug"]}" data-drawer{drawer}>Read the case study →</a>
  </div>
</article>""")
    filters = "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(v)}</button>'
        for k, v in C.FILTERS)
    body = f"""
<section class="sec page-intro">
  {watermark("WORK")}
  <div class="wrap">
    {pill("Portfolio")}
    <h1 class="h1">Selected <span class="outline">Works</span></h1>
    <p class="lede">Campaigns, sites, and communications systems. Here is the work I can show.</p>
    <div class="filters" role="group" aria-label="Filter projects">{filters}</div>
  </div>
</section>
<section class="sec sec--flush">
  <div class="wrap">
    <div class="cards" data-cards>{"".join(cards)}</div>
    <p class="empty" data-empty hidden>Nothing in this category here yet. <a class="link" href="/work">See all work.</a></p>
  </div>
</section>
<dialog class="drawer" data-drawer-dialog aria-label="Case study preview">
  <div class="drawer__bar"><span class="eyebrow">Case study</span><button class="drawer__x" type="button" data-drawer-close aria-label="Close preview">✕</button></div>
  <div class="drawer__body" data-drawer-body></div>
</dialog>
{closing_cta()}
"""
    return page("/work", body, active="work")


def case_page(i):
    w = C.WORK[i]
    nxt = C.WORK[(i + 1) % len(C.WORK)]
    if w.get("video"):
        media = f"""<figure class="case__media">
  <div class="video"><iframe src="{C.VIMEO_EMBED}" title="{E(C.VIMEO_TITLE)}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>
  <figcaption>{E(w["video_caption"])}</figcaption>
</figure>"""
    else:
        media = f'<figure class="case__media">{cover(w, "cover--wide")}</figure>'
    facts = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in w["facts"])
    result = (f'<div class="case__result"><p class="eyebrow">Results</p><p>{E(w["result"])}</p></div>'
              if w.get("result") else "")
    links = ""
    if w.get("links"):
        links = ('<div class="case__links"><p class="eyebrow">Links</p><ul>' +
                 "".join(f"<li>{ext(u, l)}</li>" for l, u in w["links"]) + "</ul></div>")
    body = f"""
<article class="sec case">
  <div class="wrap">
    <a class="back" href="/work">← All work</a>
    <div data-case>
      <p class="case__tag">{E(w["tag"])}</p>
      <h1 class="case__h">{E(w["title"])}</h1>
      <p class="case__lede" data-case-lede>{E(w["lede"])}</p>
      {media}
      <dl class="facts">{facts}</dl>
      <div class="case__cols">
        <div class="case__did"><p class="eyebrow">What I did</p><p>{E(w["did"])}</p></div>
        <div class="case__aside">{result}{links}</div>
      </div>
    </div>
    <nav class="case__nav" aria-label="Case studies">
      <a href="/work">← All work</a>
      <a class="case__next" href="/work/{nxt["slug"]}"><span>Next</span> {E(nxt["title"])} →</a>
    </nav>
  </div>
</article>
{closing_cta()}
"""
    return page(f"/work/{w['slug']}", body, active="work", title=w["meta_title"], desc=w["meta_desc"])


def services():
    offers = "".join(f"""<article class="offer" id="{o["anchor"]}">
  <span class="offer__n">{i:02d}</span>
  <div class="offer__main">
    <h2 class="offer__h">{E(o["title"])}</h2>
    <p class="offer__p">{E(o["body"])}</p>
  </div>
  <ul class="offer__list">{"".join(f"<li>{E(x)}</li>" for x in o["includes"])}</ul>
</article>""" for i, o in enumerate(C.OFFERINGS, 1))
    body = f"""
<section class="sec page-intro">
  {watermark("SERVICES")}
  <div class="wrap">
    {pill("Services")}
    <h1 class="h1">How I <span class="rule" aria-hidden="true"></span><span class="sr">—</span> <span class="outline">Help</span><span class="dot">.</span></h1>
    <p class="lede">Available for select consulting projects. Brand and campaign strategy, website build or rebuild, and communications systems.</p>
    <a class="btn btn--ghost" href="#quiz">Not sure? Take the quiz →</a>
  </div>
</section>
<section class="sec sec--flush">
  <div class="wrap offers">{offers}</div>
</section>
<section class="sec" id="quiz">
  <div class="wrap">
    <div class="quiz" data-quiz>
      <div class="quiz__head">
        <p class="eyebrow">Quick quiz</p>
        <h2 class="h2 h2--sm">Which service fits you?</h2>
        <p class="lede">Three quick questions.</p>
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
<section class="sec page-intro contact-sec">
  <div class="wrap contact">
    <div class="contact__side">
      {pill("Get in Touch")}
      <h1 class="h1">Let’s Make an <span class="rule" aria-hidden="true"></span><span class="sr">—</span> <span class="outline">Impact</span></h1>
      <p class="contact__p">Based in Columbus, Ohio. Available for select consulting projects. Tell me what you are working on. I will write back.</p>
      {ext(C.LINKEDIN, "LinkedIn ↗", "btn btn--ghost")}
    </div>
    {contact_form()}
  </div>
</section>
"""
    return page("/contact", body, active="contact")


def not_found():
    body = """
<section class="sec nf">
  <div class="wrap">
    <p class="nf__code" aria-hidden="true">404</p>
    <p class="eyebrow">404</p>
    <h1 class="h1">That page isn’t here.</h1>
    <a class="btn" href="/">Back home →</a>
  </div>
</section>
"""
    return page("/404", body, canonical="/404")


# ---------------------------------------------------------------- assets
def contours_svg():
    """Subtle topographic wave lines for the page background."""
    W, H, paths = 1600, 1000, []
    for k in range(26):
        y0 = 40 + k * 38
        pts = []
        for x in range(0, W + 41, 40):
            y = (y0 + 22 * math.sin(x / 210 + k * .55) + 14 * math.sin(x / 95 - k * .3)
                 + 30 * math.exp(-((x - 1150) ** 2 + (y0 - 380) ** 2) / 90000))
            pts.append(f"{x},{y:.1f}")
        paths.append(f'<polyline points="{" ".join(pts)}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
            f'<g fill="none" stroke="#ffffff" stroke-opacity=".055" stroke-width="1.2" stroke-linejoin="round">'
            + "".join(paths) + "</g></svg>")


def sitemap():
    urls = ["/", "/work", "/services", "/contact"] + [f"/work/{w['slug']}" for w in C.WORK]
    items = "".join(f"<url><loc>{C.SITE}{'' if u == '/' else u}{'/' if u == '/' else ''}</loc></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n'


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    # Next-link cycle check: every project appears exactly once as a "Next" target.
    nexts = [C.WORK[(i + 1) % len(C.WORK)]["slug"] for i in range(len(C.WORK))]
    assert sorted(nexts) == sorted(w["slug"] for w in C.WORK) and len(set(nexts)) == 12, "Next links must cycle"
    write("index.html", home())
    write("work.html", work_index())
    for i in range(len(C.WORK)):
        write(f"work/{C.WORK[i]['slug']}.html", case_page(i))
    write("services.html", services())
    write("contact.html", contact())
    write("404.html", not_found())
    write("assets/img/contours.svg", contours_svg())
    write("sitemap.xml", sitemap())
    missing = [w["image"] for w in C.WORK if w.get("image") and not has_image(w)]
    print(f"Built {5 + len(C.WORK)} pages.")
    if missing:
        print("Using typographic covers until these screenshots are added to assets/img/:\n  " + "\n  ".join(missing))


if __name__ == "__main__":
    main()
