# -*- coding: utf-8 -*-
"""Static site generator for ALZ Carpentry.
Usage:  python3 _src/build.py      (writes HTML pages into the repository root)
No dependencies beyond the Python 3 standard library."""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import (SITE, SERVICES, REVIEWS, TESTIMONIAL, FAQ_GROUPS, HOME_FAQS, AREAS_PRIMARY,
                     AREAS_SECONDARY, AREAS_ALSO, GALLERY, GALLERY_CATS, TAGLINE, POSITIONING, PROMISES,
                     AUDIENCES, CREDENTIALS)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
E = html.escape
S = SITE
FAQ = {k: (q, a) for _, items in FAQ_GROUPS for k, q, a in items}
SVC = {s["slug"]: s for s in SERVICES}

# ---------------------------------------------------------------- icons
ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "award": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="6"/><path d="M15.5 13.5 17 22l-5-3-5 3 1.5-8.5"/></svg>',
    "hammer": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m15 12-8.5 8.5a2.1 2.1 0 0 1-3-3L12 9"/><path d="M17.6 15 22 10.6M20.9 11.7l-1.3-1.3a2 2 0 0 1 0-2.8l.6-.6-3.4-3.4a5 5 0 0 0-7.1 0l4 4-1.4 1.4 2.8 2.8 1.4-1.4 1.3 1.3"/></svg>',
    "file": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15h6M9 11h2"/></svg>',
    "chev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6c0-.9.6-1 1-1h2V1h-3c-3.3 0-4 2.4-4 4v3H7v4h3v11h4V12h3l.5-4z"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
    "g": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M22.6 12.3c0-.8-.1-1.6-.2-2.3H12v4.3h6a5.1 5.1 0 0 1-2.2 3.4v2.8h3.6c2-1.9 3.2-4.7 3.2-8.2z"/><path fill="#34A853" d="M12 23c3 0 5.5-1 7.4-2.7l-3.6-2.8c-1 .7-2.3 1.1-3.8 1.1-2.9 0-5.4-2-6.3-4.6H2v2.9A11 11 0 0 0 12 23z"/><path fill="#FBBC05" d="M5.7 14a6.6 6.6 0 0 1 0-4.2V7H2a11 11 0 0 0 0 9.9L5.7 14z"/><path fill="#EA4335" d="M12 5.4c1.6 0 3.1.6 4.2 1.7l3.2-3.2A11 11 0 0 0 2 7l3.7 2.9C6.6 7.3 9.1 5.4 12 5.4z"/></svg>',
}


class Page:
    def __init__(self, path, depth):
        self.path, self.depth = path, depth

    def u(self, target):
        """Relative URL from this page to a site path like 'services/decks-pergolas/' or 'assets/css/style.css'."""
        return ("../" * self.depth) + target if target else ("./" if self.depth == 0 else "../" * self.depth)


def stars(n=5):
    return "★" * n


# ---------------------------------------------------------------- shared chunks
def head(p, title, desc, canonical, extra_ld=None, og_img="assets/img/home/hero.jpg"):
    ld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "name": S["name"], "url": S["domain"] + "/", "telephone": S["phone_tel"], "email": S["email"],
        "image": S["domain"] + "/assets/img/logo.png", "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["suburb"],
                    "addressRegion": S["state"], "postalCode": S["postcode"], "addressCountry": "AU"},
        "areaServed": AREAS_PRIMARY + AREAS_SECONDARY,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "17:00"}],
        "sameAs": [S["instagram"], S["facebook"], S["google"]],
    }
    blocks = [ld] + (extra_ld or [])
    lds = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False) for b in blocks)
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{S['domain']}/{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{S['domain']}/{canonical}">
<meta property="og:image" content="{S['domain']}/{og_img}">
<meta name="theme-color" content="#111111">
<link rel="icon" href="{p.u('assets/img/favicon.jpg')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p.u('assets/css/style.css')}">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(p, active="", overlay=True):
    overlay = " overlay" if overlay else ""
    main = [s for s in SERVICES if s.get("main")]
    other = [s for s in SERVICES if not s.get("main")]
    mlinks = "".join(f'<a href="{p.u("services/" + s["slug"] + "/")}">{E(s.get("nav", s["name"]))}</a>' for s in main)
    olinks = "".join(f'<a href="{p.u("services/" + s["slug"] + "/")}">{E(s.get("nav", s["name"]))}</a>' for s in other)

    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{p.u(href)}"{cur}>{label}</a>'

    return f"""<div class="topbar"><div class="wrap">
  <div class="tb-left"><span>{ICON['pin']} Based in {S['suburb']}, VIC</span><span class="hide-sm">{ICON['clock']} Mon–Fri 7am–5pm · Sat 9am–5pm</span><span class="hide-sm">{ICON['shield']} Licensed &amp; fully insured</span></div>
  <div class="tb-right"><span class="hide-sm"><a href="mailto:{S['email']}">{ICON['mail']} {S['email']}</a></span>
    <span class="tb-social"><a href="{S['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ICON['fb']}</a><a href="{S['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ICON['ig']}</a></span></div>
</div></div>
<header class="site-header{overlay}"><div class="progress" aria-hidden="true"></div><div class="wrap">
  <a class="brand" href="{p.u('')}" aria-label="ALZ Carpentry home"><img src="{p.u('assets/img/logo.png')}" alt="ALZ Carpentry" width="220" height="80"></a>
  <nav class="nav" aria-label="Main">
    {nav('', 'Home', 'home')}
    <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true">Services {ICON['chev']}</button>
      <div class="dd-panel">
        <div class="main"><h4>Main services</h4>{mlinks}</div>
        <div><h4>More services</h4>{olinks}<a href="{p.u('services/')}"><b>All services →</b></a></div>
      </div>
    </div>
    {nav('gallery/', 'Our Work', 'gallery')}
    {nav('about/', 'About', 'about')}
    {nav('reviews/', 'Reviews', 'reviews')}
    {nav('faqs/', 'FAQs', 'faqs')}
    {nav('service-areas/', 'Areas', 'areas')}
    {nav('contact/', 'Contact', 'contact')}
  </nav>
  <div class="header-cta">
    <a class="phone" href="tel:{S['phone_tel']}"><span class="ph-ico">{ICON['phone']}</span><span><small>Call Ali today</small>{S['phone']}</span></a>
    <a class="btn btn-yellow btn-sm" href="{p.u('contact/')}#quote">Free Quote {ICON['arrow']}</a>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false">{ICON['menu']}</button>
  </div>
</div></header>
<main id="main">
"""


def footer(p):
    svc = "".join(f'<li><a href="{p.u("services/" + s["slug"] + "/")}">{E(s.get("nav", s["name"]))}</a></li>' for s in SERVICES[:8])
    hours = "".join(f"<li>{d}: {h}</li>" for d, h in S["hours"])
    return f"""</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="logo" href="{p.u('')}"><img src="{p.u('assets/img/logo.png')}" alt="ALZ Carpentry" width="220" height="80" loading="lazy"></a>
      <p class="ft-tag">Building Better Homes.</p>
      <p>Carpentry, extensions and renovations by Ali and the ALZ team. Based in Greensborough, building across Melbourne's north and north-east for {S['years']} years.</p>
      <p><b style="color:#fff">Licensed &amp; fully insured · Workmanship warranty</b></p>
      <div class="socials">
        <a href="{S['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ICON['fb']}</a>
        <a href="{S['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ICON['ig']}</a>
        <a href="{S['google']}" target="_blank" rel="noopener" aria-label="Google Business Profile"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 10.2H12v3.9h5.5c-.5 2.5-2.7 4-5.5 4a6.1 6.1 0 0 1 0-12.2c1.5 0 2.9.5 4 1.5l2.9-2.9A10.2 10.2 0 0 0 12 1.8a10.2 10.2 0 1 0 0 20.4c5.9 0 9.8-4.1 9.8-10 0-.7 0-1.3-.2-2z"/></svg></a>
      </div>
    </div>
    <div><h4>Services</h4><ul>{svc}<li><a href="{p.u('services/')}">All services →</a></li></ul></div>
    <div><h4>Explore</h4><ul>
      <li><a href="{p.u('gallery/')}">Our Work</a></li><li><a href="{p.u('about/')}">About Ali &amp; the team</a></li>
      <li><a href="{p.u('reviews/')}">Reviews</a></li><li><a href="{p.u('faqs/')}">FAQs</a></li>
      <li><a href="{p.u('service-areas/')}">Service Areas</a></li><li><a href="{p.u('contact/')}">Contact</a></li></ul></div>
    <div><h4>Get in touch</h4><ul>
      <li><a href="tel:{S['phone_tel']}"><b style="color:#fff;font-size:1.15rem">Ali {S['phone']}</b></a></li>
      <li><a href="mailto:{S['email']}">{S['email']}</a></li>
      <li>{S['street']}, {S['suburb']} {S['state']} {S['postcode']}</li>
      {hours}</ul></div>
  </div>
  <div class="wrap footer-bottom">
    <span>© <span id="year">2026</span> ALZ Carpentry · ABN {S['abn']}</span>
    <span>Serving Greensborough and Melbourne's north &amp; north-east</span>
  </div>
</footer>
<div class="mobile-bar">
  <a class="call" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali</a>
  <a class="quote" href="{p.u('contact/')}#quote">{ICON['file']} Free Quote</a>
</div>
<script src="{p.u('assets/js/main.js')}" defer></script>
</body>
</html>
"""


def quote_form(p, title="Get a Free Quote", default="", heading_tag="h2", form_id="quote"):
    opts = "".join(f'<option value="{E(s["name"])}">{E(s["name"])}</option>' for s in SERVICES)
    return f"""<div class="quote-card" id="{form_id}">
  <{heading_tag}>{title}</{heading_tag}>
  <div class="qc-who"><span class="qc-av">A</span><span><b>Ali, ALZ Carpentry</b><small><i class="dot"></i> Replies within 1 business day</small></span></div>
  <form action="{S['form_action']}" method="POST">
    <input type="hidden" name="_subject" value="New quote request: alzcarpentrymelb.com.au">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_next" value="{S['domain']}/thank-you/" data-rel="{p.u('thank-you/')}">
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="form-grid">
      <div class="field"><label for="{form_id}-name">Name</label><input id="{form_id}-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="{form_id}-phone">Phone</label><input id="{form_id}-phone" name="phone" type="tel" autocomplete="tel" required></div>
      <div class="field"><label for="{form_id}-email">Email</label><input id="{form_id}-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="{form_id}-suburb">Suburb</label><input id="{form_id}-suburb" name="suburb" autocomplete="address-level2" required></div>
      <div class="field full"><label for="{form_id}-service">Service</label>
        <select id="{form_id}-service" name="service" data-default="{E(default)}" required><option value="">Select a service…</option>{opts}<option value="Other">Something else</option></select></div>
      <div class="field full"><label for="{form_id}-msg">Message</label><textarea id="{form_id}-msg" name="message" placeholder="What are you planning? Rough size, timing, anything we should know."></textarea></div>
    </div>
    <div class="form-foot">
      <button class="btn btn-yellow" type="submit">Request My Free Quote</button>
      <p class="form-note">Prefer to talk? <a href="tel:{S['phone_tel']}">Call Ali on {S['phone']}</a></p>
    </div>
  </form>
</div>"""


def cta_band(p, title="Ready to start your project?", text=None):
    text = text or "Tell us what you're planning and we'll come out, take a look and give you a clear, free quote."
    return f"""<section class="cta-band"><div class="wrap">
  <div><h2>{E(title)}</h2><p>{E(text)}</p></div>
  <div class="btn-row"><a class="btn btn-dark" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali {S['phone']}</a><a class="btn btn-ghost" href="{p.u('contact/')}#quote">Free Quote</a></div>
</div></section>"""


def review_cards(items):
    out = []
    for name, text in items:
        initials = "".join(w[0] for w in name.split()[:2]).upper()
        out.append(f"""<article class="review reveal"><div class="stars" aria-label="5 star Google review">{stars()}</div>
<blockquote>“{E(text)}”</blockquote><footer><span class="av" aria-hidden="true">{initials}</span><span>{E(name)}<small>Google review</small></span></footer></article>""")
    return "".join(out)


def reviews_section(p, cls="on-dark", items=None, head_text="What Our Clients Say"):
    items = items or REVIEWS[:6]
    return f"""<section class="{cls}" id="reviews"><div class="wrap">
  <div class="reviews-head">
    <div class="section-head" style="margin:0"><div class="eyebrow">Google reviews</div><h2>{head_text}</h2>
      <p class="lead">Most of our work comes from referrals. Here's what recent clients have said about working with Ali and the team.</p></div>
    <a class="g-summary" href="{S['google']}" target="_blank" rel="noopener">{ICON['g']}<span><b>{S['rating_label']}</b><span class="stars">★★★★★</span><br><small>Based on {S['review_count']} Google reviews</small></span></a>
  </div>
  <!-- Trustindex Google reviews widget: paste the embed <script> from your Trustindex dashboard here to show the live feed. -->
  <div class="ti-widget-slot"></div>
  <div class="reviews">{review_cards(items)}</div>
  <div class="reviews-more">
    <a class="btn btn-yellow" href="{S['google']}" target="_blank" rel="noopener">Read all reviews on Google</a>
    <a class="btn btn-ghost" href="{p.u('reviews/')}">More client stories</a>
  </div>
</div></section>"""


def gallery_items(p, nums, label=True):
    out = []
    for n in nums:
        cat, alt = GALLERY[n]
        src = p.u(f"assets/img/gallery/project-{n:02d}.jpg")
        tag = f"<span>{E(GALLERY_CATS[cat])}</span>" if label else ""
        out.append(f'<a href="{src}" data-cat="{cat}"><img src="{src}" alt="{E(alt)}" loading="lazy" width="500" height="500">{tag}<i class="zoom" aria-hidden="true">+</i></a>')
    return "".join(out)


def faq_details(keys):
    return "".join(f"<details><summary>{E(FAQ[k][0])}</summary><p>{E(FAQ[k][1])}</p></details>" for k in keys)


def faq_ld(keys):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": FAQ[k][0], "acceptedAnswer": {"@type": "Answer", "text": FAQ[k][1]}} for k in keys]}


def trust_strip():
    items = [
        ("award", f"{S['years']} Years", "Carpentry & building experience"),
        ("shield", "Licensed & Insured", "Fully insured on every job"),
        ("hammer", "Workmanship Warranty", "We stand behind our work"),
        ("file", "Free Quotes", "Clear, fixed pricing upfront"),
    ]
    return '<section class="trust-strip"><div class="wrap">' + "".join(
        f'<div class="trust-item">{ICON[i]}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in items) + "</div></section>"


def marquee():
    items = "".join(f"<span>{E(s.get('nav', s['name']))}</span><i>✦</i>" for s in SERVICES)
    return f'''<div class="marquee" aria-hidden="true"><div class="marquee-track">{items}{items}</div></div>'''


def stats_band():
    n_areas = len(AREAS_PRIMARY) + len(AREAS_SECONDARY) + len(AREAS_ALSO)
    stats = [(S["years"], "", "Years' experience", "On the tools across Melbourne"),
             (S["review_count"], "", "Google reviews", f"Rated {S['rating_label'].lower()} by local clients"),
             (len(SERVICES), "", "Services in-house", "One team from frame to finish"),
             (n_areas, "", "Suburbs serviced", "Across the north and north-east")]
    cells = "".join(f'''<div class="stat reveal"><b><span data-count="{n}">{n}</span>{suf}</b><h3>{t}</h3><p>{d}</p></div>''' for n, suf, t, d in stats)
    return f'<section class="stats on-dark"><div class="wrap stats-grid">{cells}</div></section>'


def process_section(p):
    steps = [("Call or send a request", f"Ring Ali on {S['phone']} or fill in the quote form. We'll get back to you within one business day."),
             ("Free on-site visit", "We come out, measure up, look at what you've got and talk through what you want."),
             ("Clear, fixed quote", "A written scope, price and timeline, with no surprises once we start."),
             ("Build and handover", "One team builds it, keeps you updated, cleans up daily and walks you through the finished job.")]
    cells = "".join(f'''<div class="pstep reveal"><div class="pnum">{i + 1:02d}</div><h3>{E(a)}</h3><p>{E(b)}</p></div>''' for i, (a, b) in enumerate(steps))
    return f'''<section class="process"><div class="wrap">
  <div class="section-head center reveal"><div class="eyebrow">How it works</div><h2>From First Call to Final Clean-Up</h2>
  <p class="lead">Booking ALZ is simple. Four steps, one point of contact, and a quote that doesn't move.</p></div>
  <div class="process-grid"><div class="pline" aria-hidden="true"><span></span></div>{cells}</div>
  <div class="btn-row" style="justify-content:center;margin-top:44px"><a class="btn btn-yellow btn-pulse" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali {S['phone']}</a><a class="btn btn-dark" href="#quote">Book a free quote</a></div>
</div></section>'''


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- pages
def promises_section(p, cls="on-white", compact=False):
    cards = "".join(f"""<div class="promise reveal"><div class="fear"><s>{E(f)}</s></div><h3>{E(h)}</h3><p>{E(d)}</p></div>""" for f, h, d in PROMISES)
    head_txt = "" if compact else """<p class="lead">Hiring a builder shouldn't feel like a gamble. These are the things homeowners tell us they worry about most, and exactly how we handle each one.</p>"""
    return f"""<section class="{cls} promises-sec"><div class="wrap">
  <div class="section-head reveal"><div class="eyebrow">Peace of mind</div><h2>No Surprises. Just a Better Home.</h2>{head_txt}</div>
  <div class="promises">{cards}</div>
</div></section>"""


def credentials_section(p, cls="on-dark"):
    lic = CREDENTIALS.get("licence_no")
    lic_line = f"Registered building practitioner · Licence {E(lic)}" if lic else "Licensed carpenters working to Victorian building standards"
    items = [
        ("shield", "Licensed", lic_line),
        ("file", "Fully insured", "Public liability insurance on every job, so your home and family are protected while we work."),
        ("award", "Workmanship warranty", "Every project is backed by our workmanship warranty. We stand behind what we build."),
        ("hammer", f"{S['years']} years' experience", "Ali has been building and renovating Melbourne homes for over a decade."),
    ]
    cards = "".join(f'<div class="cred reveal">{ICON[i]}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in items)
    return f"""<section class="{cls} creds-sec" id="licensed"><div class="wrap">
  <div class="creds-head reveal"><div><div class="eyebrow">Licensed · Insured · Guaranteed</div><h2>Protected From Start to Finish</h2></div>
    <p class="lead">You're trusting us with your biggest investment. Here's what's in place to protect it.</p></div>
  <div class="creds">{cards}</div>
  <p class="creds-note">ABN {S['abn']} · Certificates of currency and references available on request.</p>
</div></section>"""


def audiences_section(p):
    cards = ""
    for i, (who, txt, slugs) in enumerate(AUDIENCES):
        links = "".join(f'<a href="{p.u("services/" + s + "/")}">{E(SVC[s].get("nav", SVC[s]["name"]))}</a>' for s in slugs)
        cards += f"""<div class="aud reveal"><span class="aud-n">0{i + 1}</span><h3>{E(who)}</h3><p>{E(txt)}</p><div class="aud-links">{links}</div></div>"""
    return f"""<section class="on-paper2"><div class="wrap">
  <div class="section-head reveal"><div class="eyebrow">Who we help</div><h2>A Renovation Partner for Every Stage of Home Life</h2>
  <p class="lead">Whether it's your forever home, your first family home or an investment property, we build like it's our own.</p></div>
  <div class="audiences">{cards}</div>
</div></section>"""


def meet_ali(p):
    return f"""<section class="on-white"><div class="wrap split">
  <div class="split-media reveal"><img src="{p.u('assets/img/gallery/project-35.jpg')}" alt="ALZ Carpentry on site in Melbourne" loading="lazy">
    <div class="stamp"><b>{S['years']}</b>years building<br>Melbourne homes</div></div>
  <div>
    <div class="eyebrow">Meet Ali &amp; the team</div>
    <h2>A Local Builder Who Treats Your Home Like His Own</h2>
    <p class="lead">ALZ Carpentry is run by Ali, a Greensborough carpenter with {S['years']} years on the tools.</p>
    <p>Ali started with decks and general carpentry and has grown ALZ into a full renovation team. What hasn't changed is how he works: he visits every site, gives you straight advice, and stays your point of contact until the last skirting board is fixed.</p>
    <p>Clients mention the same things again and again in their reviews: attention to detail, tidy work sites, quick quotes and fair pricing. That's the standard we hold ourselves to on every job.</p>
    <div class="sig"><span class="sig-name">Ali</span><span>Owner, ALZ Carpentry</span></div>
    <div class="btn-row" style="margin-top:26px"><a class="btn btn-dark" href="{p.u('about/')}">Our story {ICON['arrow']}</a><a class="btn btn-ghost" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali</a></div>
  </div>
</div></section>"""


def final_quote(p, title="Get Your Free, Fixed Quote", default=""):
    pts = ["Free on-site visit and measure", "Clear written quote with a fixed price", "Honest advice, even if it means a smaller job", "Reply within one business day"]
    lis = "".join(f"<li>{ICON['check']} {E(x)}</li>" for x in pts)
    return f"""<section class="final-quote on-dark"><div class="wrap split" style="align-items:center">
  <div>
    <div class="eyebrow">Free quote</div>
    <h2>{E(title)}</h2>
    <p class="lead">Tell us what you're planning. Ali will come out, take a look and give you a clear price, with no pressure and no obligation.</p>
    <ul class="hero-points fq-points">{lis}</ul>
    <a class="fq-phone" href="tel:{S['phone_tel']}"><span class="ph-ico">{ICON['phone']}</span><span><small>Prefer to talk? Call Ali</small>{S['phone']}</span></a>
  </div>
  {quote_form(p, title="Request a Free Quote", default=default, heading_tag="h3", form_id="quote2")}
</div></section>"""


def page_home():
    p = Page("index.html", 0)
    main = [s for s in SERVICES if s.get("main")]
    other = [s for s in SERVICES if not s.get("main")]
    feat = "".join(f"""<a class="feature-card reveal" href="{p.u('services/' + s['slug'] + '/')}">
<img src="{p.u('assets/img/' + s['img'])}" alt="{E(s['name'])} by ALZ Carpentry" loading="lazy">
<div class="fc-body"><div class="num">0{i + 1}</div><h3>{E(s.get('nav', s['name']))}</h3><p>{E(s['short'])}</p><span class="go">View service <em>→</em></span></div></a>"""
                   for i, s in enumerate(main))
    lst = "".join(f'<a href="{p.u("services/" + s["slug"] + "/")}"><span><b>{E(s.get("nav", s["name"]))}</b><span>{E(s["short"])}</span></span><i>→</i></a>' for s in other)
    areas = "".join(f'<a class="primary{" home" if a == "Greensborough" else ""}" href="{p.u("service-areas/")}">{a}</a>' for a in AREAS_PRIMARY)
    areas += "".join(f'<span>{a}</span>' for a in AREAS_SECONDARY)
    gal = gallery_items(p, [15, 29, 6, 24, 18, 3, 33, 38])
    slides = "".join(f'<img class="{"active" if i == 0 else ""}" src="{p.u("assets/img/" + s["img"])}" alt="" {"fetchpriority=high" if i == 0 else "loading=lazy"}>' for i, s in enumerate(main))
    rot = "".join(f'<span class="{"active" if i == 0 else ""}">{E(s.get("nav", s["name"]))}</span>' for i, s in enumerate(main))
    tabs = "".join(f'<a class="htab{" active" if i == 0 else ""}" href="{p.u("services/" + s["slug"] + "/")}" data-i="{i}"><em>0{i + 1}</em><b>{E(s.get("nav", s["name"]))}</b><span class="bar"><span></span></span></a>' for i, s in enumerate(main))
    body = f"""
<section class="hero">
  <div class="hero-slides" aria-hidden="true">{slides}</div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-lines" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <div class="badge-row">
        <div class="exp-badge" role="img" aria-label="{S['years']} years' experience"><b data-count="{S['years']}">{S['years']}</b><span>Years'<br>experience</span></div>
        <a class="rating-chip glass" href="{S['google']}" target="_blank" rel="noopener">{ICON['g']}<span><span class="stars">★★★★★</span><b>{S['rating_label']} on Google</b><small>{S['review_count']} reviews from local clients</small></span></a>
      </div>
      <h1><span class="h1-top">Quality carpentry, extensions &amp; renovations</span>
        <span class="h1-main">Building <em>Better</em> Homes.</span>
        <span class="sr-only">{E(POSITIONING)}</span></h1>
      <div class="rot-line" aria-hidden="true"><span class="rot-label">Specialists in</span><span class="rotator">{rot}</span></div>
      <p class="hero-lead">Your trusted home improvement and renovation partner across Melbourne's north and north-east. Licensed, insured and backed by a workmanship warranty, so you get a better home and complete peace of mind.</p>
      <div class="btn-row">
        <a class="btn btn-yellow btn-lg" href="#quote">Get My Free Quote {ICON['arrow']}</a>
        <a class="btn btn-glass btn-lg" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a>
      </div>
      <ul class="hero-points">
        <li>{ICON['check']} Fixed, written quotes</li>
        <li>{ICON['check']} Licensed &amp; fully insured</li>
        <li>{ICON['check']} Workmanship warranty</li>
      </ul>
    </div>
    {quote_form(p, title="Free Quote", heading_tag="h2")}
  </div>
  <div class="wrap hero-tabs" role="tablist" aria-label="Main services">{tabs}</div>
  <a class="scroll-cue" href="#services" aria-label="Scroll to services"><span></span></a>
</section>
{trust_strip()}
{marquee()}

<section id="services"><div class="wrap">
  <div class="section-head reveal"><div class="eyebrow">What we specialise in</div><h2>Extensions, Renovations &amp; Outdoor Living</h2>
    <p class="lead">From more room for a growing family to a bathroom that finally works or somewhere to entertain outside, we handle the whole job, from first measure to final clean-up.</p></div>
  <div class="feature-grid">{feat}</div>
  <div class="service-list stagger">{lst}</div>
</div></section>

{audiences_section(p)}

<section><div class="wrap">
  <div class="reviews-head"><div class="section-head reveal" style="margin:0"><div class="eyebrow">Our portfolio</div><h2>Real Projects, Real Homes</h2>
    <p class="lead">No stock photos here. These are jobs we've built for homeowners across Melbourne's north and north-east.</p></div>
    <a class="btn btn-dark" href="{p.u('gallery/')}">View full portfolio {ICON['arrow']}</a></div>
  <div class="gallery stagger">{gal}</div>
</div></section>

{reviews_section(p)}

{meet_ali(p)}

{stats_band()}

{credentials_section(p, cls="on-paper2 creds-light")}

{promises_section(p)}

{process_section(p)}

<section class="on-paper2"><div class="wrap split">
  <div>
    <div class="eyebrow">Where we work</div>
    <h2>Proudly Local to Melbourne's North &amp; North-East</h2>
    <p class="lead">Based at {S['street']}, {S['suburb']}. Being close means quicker quotes, faster call-backs and a crew that's on site on time.</p>
    <div class="areas" style="margin:22px 0 26px">{areas}</div>
    <a class="btn btn-dark" href="{p.u('service-areas/')}">All service areas {ICON['arrow']}</a>
  </div>
  <div class="reveal"><iframe class="map-embed" title="ALZ Carpentry location, Greensborough" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
     src="https://www.google.com/maps?q=14+St+Helena+Rd,+Greensborough+VIC+3088&z=11&output=embed"></iframe></div>
</div></section>

<section><div class="wrap split" style="align-items:start">
  <div><div class="eyebrow">FAQs</div><h2>Questions? We're Here to Help</h2>
    <p class="lead">A few of the questions we're asked most often. There are more on our FAQs page, or just give Ali a call.</p>
    <div class="btn-row"><a class="btn btn-dark" href="{p.u('faqs/')}">All 24 FAQs</a><a class="btn btn-ghost" href="tel:{S['phone_tel']}">Call {S['phone']}</a></div></div>
  <div>{faq_details(HOME_FAQS)}</div>
</div></section>

{final_quote(p)}
"""
    write("index.html", head(p, "Building Better Homes | Carpentry, Extensions & Renovations Melbourne | ALZ Carpentry",
                             "Quality carpentry, home extensions and renovations across Melbourne's north and north-east. 14 years' experience, licensed, insured, workmanship warranty. Free fixed quotes: 0403 302 608.",
                             "", [faq_ld(HOME_FAQS)]) + header(p, "home") + body + footer(p))


def block_html(kind, data):
    if kind == "p":
        return f"<p>{E(data)}</p>"
    if kind == "ul":
        return "<ul>" + "".join(f"<li>{E(x)}</li>" for x in data) + "</ul>"
    if kind == "defs":
        return '<div class="def-list stagger">' + "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in data) + "</div>"
    if kind == "steps":
        return '<div class="steps stagger">' + "".join(f"<div><p style='margin:0'><b>{E(a)}</b><span>{E(b)}</span></p></div>" for a, b in data) + "</div>"
    raise ValueError(kind)


def page_service(s):
    p = Page(f"services/{s['slug']}/index.html", 2)
    pts = "".join(f"<li>{ICON['check']} {E(x)}</li>" for x in s["points"])
    prose = ""
    for i, (h2, blocks) in enumerate(s["body"]):
        prose += f"<h2>{E(h2)}</h2>" + "".join(block_html(k, d) for k, d in blocks)
        if i == 1 and s.get("img2"):
            prose += f'<img src="{p.u("assets/img/" + s["img2"])}" alt="Pergola built by ALZ Carpentry" loading="lazy" style="border-radius:4px;margin:10px 0 6px">'
    side_links = "".join(
        f'<li><a href="{p.u("services/" + x["slug"] + "/")}"{" aria-current=page" if x is s else ""}>{E(x.get("nav", x["name"]))}</a></li>' for x in SERVICES)
    gal = ""
    if s["gallery"]:
        gal = f"""<section class="on-white"><div class="wrap">
  <div class="reviews-head"><div class="section-head" style="margin:0"><div class="eyebrow">Recent work</div><h2>{E(s.get('nav', s['name']))} Projects</h2></div>
  <a class="btn btn-dark" href="{p.u('gallery/')}">Full gallery</a></div>
  <div class="gallery strip stagger">{gallery_items(p, s['gallery'][:6], label=False)}</div></div></section>"""
    why = [
        ("Licensed & fully insured", "Licensed carpenters working to Victorian building standards, fully insured on every job."),
        ("Workmanship warranty", "We stand behind what we build. If something isn't right, we come back and fix it."),
        (f"{S['years']} years' experience", "Ali has been building and renovating Melbourne homes for over a decade."),
        ("Tailored to you", "Your preferences, budget and timeline shape the plan, not a one-size-fits-all package."),
        ("Clear communication", "Upfront quotes, regular updates and one point of contact from start to finish."),
        ("Local reputation", "Based in Greensborough, with most new work coming from referrals and repeat clients."),
    ]
    why_html = "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in why)
    crumbs = f'<div class="crumbs"><a href="{p.u("")}">Home</a><span>/</span><a href="{p.u("services/")}">Services</a><span>/</span>{E(s.get("nav", s["name"]))}</div>'
    service_ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": s["name"],
                  "provider": {"@type": "HomeAndConstructionBusiness", "name": S["name"], "telephone": S["phone_tel"]},
                  "areaServed": AREAS_PRIMARY, "description": s["intro"]}
    body = f"""
<section class="page-hero">
  <div class="hero-bg kb"><img src="{p.u('assets/img/' + s['img'])}" alt="" fetchpriority="high"></div>
  <div class="wrap">
    <div>
      {crumbs}
      <div class="tagline">{E(s['tagline'])}</div>
      <h1>{E(s['h1'])}</h1>
      <p class="hero-lead">{E(s['intro'])}</p>
      <ul class="hero-points">{pts}</ul>
      <div class="btn-row"><a class="btn btn-yellow" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali {S['phone']}</a></div>
    </div>
    {quote_form(p, title="Free " + E(s.get('nav', s['name'])) + " Quote", default=s['name'], heading_tag="h2")}
  </div>
</section>
{trust_strip()}
{marquee()}
<section><div class="wrap content-grid">
  <div class="prose">{prose}</div>
  <aside class="sidebar">
    <div class="side-box"><h3>Talk to Ali</h3><p style="color:#cfc9bf">Free on-site quotes across Melbourne's north and north-east.</p>
      <a class="call-big" href="tel:{S['phone_tel']}">{S['phone']}</a>
      <p style="color:#cfc9bf;margin:6px 0 16px;font-size:.9rem">Mon–Fri 7am–5pm · Sat 9am–5pm</p>
      <a class="btn btn-yellow" style="width:100%" href="#quote">Request a quote</a></div>
    <div class="side-box"><h3>Our Services</h3><ul>{side_links}</ul></div>
  </aside>
</div></section>
{gal}
{process_section(p)}
{promises_section(p, cls="on-white", compact=True)}
{credentials_section(p)}
{reviews_section(p, cls="on-paper2", items=REVIEWS[:3])}
<section><div class="wrap split" style="align-items:start">
  <div><div class="eyebrow">FAQs</div><h2>Common Questions</h2><a class="btn btn-dark" href="{p.u('faqs/')}">All FAQs</a></div>
  <div>{faq_details(s['faqs'])}</div>
</div></section>
{final_quote(p, title=s['cta'], default=s['name'])}
"""
    write(p.path, head(p, s["meta_title"], s["meta_desc"], f"services/{s['slug']}/", [service_ld, faq_ld(s["faqs"])], og_img="assets/img/" + s["img"])
          + header(p, "services") + body + footer(p))


def simple_hero(p, crumb, eyebrow, h1, lead, img=None):
    bg = f'<div class="hero-bg kb"><img src="{p.u("assets/img/" + img)}" alt=""></div>' if img else ""
    return f"""<section class="page-hero simple">{bg}<div class="wrap"><div>
<div class="crumbs"><a href="{p.u('')}">Home</a><span>/</span>{crumb}</div>
<div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="hero-lead" style="max-width:46em">{lead}</p>
<div class="btn-row"><a class="btn btn-yellow" href="tel:{S['phone_tel']}">{ICON['phone']} Call Ali {S['phone']}</a><a class="btn btn-ghost" href="{p.u('contact/')}#quote">Free Quote</a></div>
</div></div></section>"""


def page_services():
    p = Page("services/index.html", 1)
    main = [s for s in SERVICES if s.get("main")]
    other = [s for s in SERVICES if not s.get("main")]
    feat = "".join(f"""<a class="feature-card reveal" href="{p.u('services/' + s['slug'] + '/')}"><img src="{p.u('assets/img/' + s['img'])}" alt="" loading="lazy">
<div class="fc-body"><div class="num">0{i + 1}</div><h3>{E(s.get('nav', s['name']))}</h3><p>{E(s['short'])}</p><span class="go">View service →</span></div></a>""" for i, s in enumerate(main))
    grid = "".join(f"""<a class="feature-card reveal" style="min-height:300px" href="{p.u('services/' + s['slug'] + '/')}"><img src="{p.u('assets/img/' + s['img'])}" alt="" loading="lazy">
<div class="fc-body"><h3 style="font-size:1.6rem">{E(s.get('nav', s['name']))}</h3><p>{E(s['short'])}</p><span class="go">View →</span></div></a>""" for s in other)
    body = simple_hero(p, "Services", "Carpentry &amp; building services", "Our Services",
                       "Thirteen services, one team. From framing and fix-out to full extensions and renovations, ALZ Carpentry handles the whole job so you're not juggling trades.", "services/house-renovations.jpg") + trust_strip() + f"""
<section><div class="wrap"><div class="section-head reveal"><div class="eyebrow">Main services</div><h2>What We're Known For</h2></div>
<div class="feature-grid">{feat}</div></div></section>
<section class="on-paper2"><div class="wrap"><div class="section-head reveal"><div class="eyebrow">More services</div><h2>Everything Else We Build</h2></div>
<div class="feature-grid">{grid}</div></div></section>
{cta_band(p)}"""
    write(p.path, head(p, "Carpentry & Renovation Services Melbourne | ALZ Carpentry",
                       "Extensions, renovations, decks, bathrooms, carpentry, flooring, weatherboards, plastering, painting and more across Melbourne's north and north-east.",
                       "services/") + header(p, "services") + body + footer(p))


def page_gallery():
    p = Page("gallery/index.html", 1)
    nums = sorted(GALLERY)
    btns = '<button class="active" data-filter="all">All projects</button>' + "".join(
        f'<button data-filter="{k}">{E(v)}</button>' for k, v in GALLERY_CATS.items())
    body = simple_hero(p, "Our Work", "Project gallery", "Our Work",
                       "A selection of recent jobs by Ali and the team: decks and pergolas, extensions, carports, weatherboards and renovations across Melbourne. Tap any photo to enlarge.", "gallery/project-15.jpg") + f"""
<section><div class="wrap">
  <div class="filters" role="toolbar" aria-label="Filter projects">{btns}</div>
  <div class="gallery stagger">{gallery_items(p, nums)}</div>
  <p style="margin-top:28px">Follow new projects as they happen on <a href="{S['instagram']}" target="_blank" rel="noopener"><b>Instagram @alz_carpentry</b></a>.</p>
</div></section>
{final_quote(p, title="Like What You See? Let's Build Yours.")}"""
    write(p.path, head(p, "Our Work | Project Gallery | ALZ Carpentry Melbourne",
                       "Photos of decks, pergolas, extensions, carports, weatherboards and renovations completed by ALZ Carpentry across Melbourne's north and north-east.",
                       "gallery/") + header(p, "gallery") + body + footer(p))


def page_about():
    p = Page("about/index.html", 1)
    body = simple_hero(p, "About", "Meet the team", "About ALZ Carpentry",
                       f"A Greensborough-based carpentry and renovation business led by Ali, with {S['years']} years' experience building and renovating Melbourne homes.", "home/kitchen.jpg") + trust_strip() + f"""
<section><div class="wrap split">
  <div class="split-media reveal"><img src="{p.u('assets/img/home/about.jpg')}" alt="Staircase and interior carpentry by ALZ Carpentry" loading="lazy"><div class="stamp"><b>{S['years']}</b>years' experience</div></div>
  <div>
    <div class="eyebrow">Our story</div><h2>From Decks to Full Renovations</h2>
    <p>ALZ Carpentry started with decks and general carpentry and has grown into a full renovation team. Today Ali and the crew deliver extensions, bathrooms, flooring and complete home makeovers across Melbourne's north and north-east.</p>
    <p>The goal hasn't changed: turn houses into homes people love living in, and do it with the kind of care that gets us recommended to the neighbours.</p>
  </div>
</div></section>
<section class="on-white"><div class="wrap split flip">
  <div class="split-media reveal"><img src="{p.u('assets/img/gallery/project-35.jpg')}" alt="ALZ carpenter framing on site" loading="lazy"></div>
  <div>
    <div class="eyebrow">How we work</div><h2>A Proper Conversation First</h2>
    <p>Every project starts with a site visit. We look at your home, listen to what you want, and give you a clear quote and timeline before any work begins.</p>
    <p>Once we start, you deal with the same people from day one to handover. We keep you updated, keep the site safe and tidy, and don't consider the job done until you're happy with it.</p>
  </div>
</div></section>
<section class="on-dark"><div class="wrap">
  <div class="section-head reveal"><div class="eyebrow">What we stand for</div><h2>Our Values</h2></div>
  <div class="values">
    <div class="reveal"><div class="n">01</div><h3>Craftsmanship</h3><p>Accurate measurements, square cuts and clean finishes, because the details are what you notice every day.</p></div>
    <div class="reveal"><div class="n">02</div><h3>Reliability</h3><p>We show up on time, return calls and stick to the plan.</p></div>
    <div class="reveal"><div class="n">03</div><h3>Honesty</h3><p>Upfront pricing and straight advice, even if that means telling you what you don't need.</p></div>
    <div class="reveal"><div class="n">04</div><h3>Respect</h3><p>Your home is treated like our own.</p></div>
  </div>
</div></section>
<section><div class="wrap split">
  <div><div class="eyebrow">Licensed, insured, local</div><h2>Built Like the Neighbours Are Watching</h2>
    <p>Our carpenters are licensed and experienced, and we're fully insured on every job. Every project is backed by a workmanship warranty.</p>
    <p>As a local business, our reputation lives in the suburbs we work in, from Greensborough and Eltham to Doncaster and Preston. So we build like our neighbours are watching.</p>
    <p style="color:var(--muted);font-size:.92rem">ABN {S['abn']}</p></div>
  <div class="def-list stagger">
    <div><b>One-stop renovation team</b><span>Extensions, renovations, decks, bathrooms, carpentry, flooring, plastering, painting, weatherboards, doors and windows.</span></div>
    <div><b>Homeowners and builders</b><span>We work directly for homeowners and as the carpentry trade for builders and developers.</span></div>
    <div><b>Based in Greensborough</b><span>{S['street']}, {S['suburb']} {S['state']} {S['postcode']}</span></div>
  </div>
</div></section>
{credentials_section(p)}
{promises_section(p, cls="on-white")}
{reviews_section(p, cls="on-paper2", items=REVIEWS[:3])}
{final_quote(p, title="Talk to Ali About Your Project")}"""
    write(p.path, head(p, "About Ali & the Team | ALZ Carpentry, Building Better Homes",
                       "Meet ALZ Carpentry, a licensed and insured carpentry and renovation team led by Ali, based in Greensborough and servicing Melbourne's north and north-east.",
                       "about/") + header(p, "about") + body + footer(p))


def page_reviews():
    p = Page("reviews/index.html", 1)
    gin = f"""<section class="on-white"><div class="wrap split">
  <div><div class="eyebrow">Client story</div><h2>Weatherboards &amp; Windows Replaced</h2>
  <blockquote style="font-size:1.35rem;line-height:1.5;margin:0 0 18px;border-left:4px solid var(--yellow);padding-left:20px">“{E(TESTIMONIAL[1])}”</blockquote>
  <p><b>{TESTIMONIAL[0]}</b>, happy customer</p></div>
  <div class="split-media reveal"><img src="{p.u('assets/img/gallery/project-11.jpg')}" alt="Weatherboard facade before and after" loading="lazy"></div>
</div></section>"""
    body = simple_hero(p, "Reviews", "Google reviews", "What Our Clients Say",
                       f"Rated {S['rating_label']} on Google from {S['review_count']} reviews. Clients mention Ali's attention to detail, tidy work sites, quick quotes and fair pricing.") + \
        reviews_section(p, cls="", items=REVIEWS, head_text="Reviews From Local Clients") + gin + \
        final_quote(p, title="Become Our Next Happy Client")
    write(p.path, head(p, "Reviews | ALZ Carpentry Melbourne",
                       "Read Google reviews from ALZ Carpentry clients across Melbourne: extensions, renovations, carports, decks and more.",
                       "reviews/") + header(p, "reviews") + body + footer(p))


def page_faqs():
    p = Page("faqs/index.html", 1)
    keys = [k for _, items in FAQ_GROUPS for k, _, _ in items]
    groups = "".join(f'<div class="faq-group"><h3>{E(g)}</h3>{faq_details([k for k, _, _ in items])}</div>' for g, items in FAQ_GROUPS)
    body = simple_hero(p, "FAQs", "Frequently asked questions", "Questions? We're Here to Help",
                       "Answers to the questions we hear most about decks, extensions, renovations, flooring, permits, insurance and quotes. Can't see yours? Call Ali.") + f"""
<section><div class="wrap content-grid">
  <div>{groups}</div>
  <aside class="sidebar">{quote_form(p, title="Ask Us Anything", heading_tag="h3")}</aside>
</div></section>
{cta_band(p)}"""
    write(p.path, head(p, "FAQs | ALZ Carpentry Melbourne",
                       "Answers to common questions about decks, extensions, renovations, timber flooring, permits, insurance, warranties and quotes from ALZ Carpentry.",
                       "faqs/", [faq_ld(keys)]) + header(p, "faqs") + body + footer(p))


def page_areas():
    p = Page("service-areas/index.html", 1)
    prim = "".join(f'<span class="primary{" home" if a == "Greensborough" else ""}">{a}</span>' for a in AREAS_PRIMARY)
    sec = "".join(f"<span>{a}</span>" for a in AREAS_SECONDARY)
    also = "".join(f"<span>{a}</span>" for a in AREAS_ALSO)
    body = simple_hero(p, "Service Areas", "Where we work", "Carpenters Servicing Melbourne's North &amp; North-East",
                       f"ALZ Carpentry is based in {S['suburb']}. Most of our projects are within a short drive of home, which means faster quotes, quicker call-backs and a crew that's on site on time.") + f"""
<section><div class="wrap split" style="align-items:start">
  <div>
    <div class="eyebrow">Our core area</div><h2>North &amp; North-East</h2>
    <p>Our home patch. We're out in these suburbs every week building decks, extensions and renovations.</p>
    <div class="areas" style="margin-bottom:36px">{prim}</div>
    <div class="eyebrow">Also servicing</div><h2 style="font-size:2rem">Wider North &amp; East</h2>
    <div class="areas" style="margin-bottom:36px">{sec}</div>
    <h3>Plus</h3><div class="areas">{also}</div>
    <p style="margin-top:24px">Outside these areas? Projects further afield are considered case by case, so give Ali a call.</p>
  </div>
  <div><iframe class="map-embed" style="min-height:560px" title="ALZ Carpentry service area map" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
     src="https://www.google.com/maps?q=Greensborough+VIC+3088&z=11&output=embed"></iframe></div>
</div></section>
<section class="on-white"><div class="wrap"><div class="section-head reveal"><div class="eyebrow">Popular in your area</div><h2>Services Across the North-East</h2></div>
<div class="service-list" style="margin-top:0">{''.join(f'<a href="{p.u("services/" + s["slug"] + "/")}"><span><b>{E(s.get("nav", s["name"]))}</b><span>{E(s["short"])}</span></span><i>→</i></a>' for s in SERVICES)}</div></div></section>
{cta_band(p)}"""
    write(p.path, head(p, "Service Areas | Carpenters Greensborough, Eltham, Doncaster | ALZ Carpentry",
                       "ALZ Carpentry services Greensborough, Eltham, Diamond Creek, Watsonia, Bundoora, Montmorency, Rosanna, Macleod, Reservoir, Preston, Doncaster, Templestowe and Lower Plenty.",
                       "service-areas/") + header(p, "areas") + body + footer(p))


def page_contact():
    p = Page("contact/index.html", 1)
    hours = "<br>".join(f"{d}: {h}" for d, h in S["hours"])
    body = simple_hero(p, "Contact", "Free quotes", "Contact ALZ Carpentry",
                       "Planning a small renovation or a major project? Call Ali, send an email or fill in the form and we'll be in touch within one business day.") + f"""
<section><div class="wrap split" style="align-items:start">
  <div>
    <div class="eyebrow">Get in touch</div><h2>Talk to Ali</h2>
    <div class="contact-cards">
      <a href="tel:{S['phone_tel']}">{ICON['phone']}<span><b>Phone</b>{S['phone']}</span></a>
      <a href="mailto:{S['email']}">{ICON['mail']}<span><b>Email</b>{S['email']}</span></a>
      <div>{ICON['pin']}<span><b>Address</b>{S['street']}, {S['suburb']} {S['state']} {S['postcode']}</span></div>
      <div>{ICON['clock']}<span><b>Hours</b>{hours}</span></div>
    </div>
    <div class="socials" style="margin-top:20px">
      <a href="{S['facebook']}" target="_blank" rel="noopener" aria-label="Facebook" style="border-color:var(--line)">{ICON['fb']}</a>
      <a href="{S['instagram']}" target="_blank" rel="noopener" aria-label="Instagram" style="border-color:var(--line)">{ICON['ig']}</a>
    </div>
    <p style="margin-top:20px;color:var(--muted);font-size:.92rem">ABN {S['abn']} · Licensed &amp; fully insured</p>
  </div>
  {quote_form(p, title="Request a Free Quote", heading_tag="h2")}
</div></section>
<section class="on-white" style="padding:0"><iframe class="map-embed" style="border-radius:0;min-height:420px;display:block" title="Map of 14 St Helena Rd, Greensborough" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
   src="https://www.google.com/maps?q=14+St+Helena+Rd,+Greensborough+VIC+3088&z=14&output=embed"></iframe></section>
"""
    write(p.path, head(p, "Contact ALZ Carpentry | Free Quotes | Greensborough VIC",
                       "Call Ali on 0403 302 608 or request a free quote online. ALZ Carpentry, 14 St Helena Rd, Greensborough VIC 3088.",
                       "contact/") + header(p, "contact") + body + footer(p))


def page_thanks():
    p = Page("thank-you/index.html", 1)
    body = simple_hero(p, "Thank you", "Message received", "Thanks, We've Got Your Request",
                       "Ali will be in touch within one business day to talk about your project. If it's urgent, give him a call now.")
    write(p.path, head(p, "Thank You | ALZ Carpentry", "Thanks for your enquiry.", "thank-you/").replace(
        '<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"') + header(p) + body + footer(p))


def page_404():
    p = Page("404.html", 0)
    body = simple_hero(p, "Not found", "404", "Page Not Found",
                       "That page has moved or doesn't exist. Try our services, or just give Ali a call.")
    out = head(p, "Page Not Found | ALZ Carpentry", "Page not found.", "404.html") + header(p) + body + footer(p)
    # 404 is served from any path, so use root-absolute asset URLs
    out = out.replace('href="./', 'href="/').replace('src="./', 'src="/').replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
    for prefix in ("services/", "gallery/", "about/", "reviews/", "faqs/", "service-areas/", "contact/"):
        out = out.replace(f'href="{prefix}', f'href="/{prefix}')
    write("404.html", out)


def sitemap():
    urls = [""] + ["services/"] + [f"services/{s['slug']}/" for s in SERVICES] + \
        ["gallery/", "about/", "reviews/", "faqs/", "service-areas/", "contact/"]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{S['domain']}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {S['domain']}/sitemap.xml\n")


if __name__ == "__main__":
    page_home()
    page_services()
    for s in SERVICES:
        page_service(s)
    page_gallery()
    page_about()
    page_reviews()
    page_faqs()
    page_areas()
    page_contact()
    page_thanks()
    page_404()
    sitemap()
    print("Built", 9 + len(SERVICES), "pages into", ROOT)
