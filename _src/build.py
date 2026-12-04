# -*- coding: utf-8 -*-
"""Static site generator for ALZ Carpentry.
Usage:  python3 _src/build.py      (writes HTML pages into the repository root)
No dependencies beyond the Python 3 standard library.
Copy lives in _src/content.py, icons in _src/icons.py, styles in assets/css/style.css."""
import html
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import (SITE, SERVICES, REVIEWS, TESTIMONIAL, FAQ_GROUPS, HOME_FAQS, HOME_FAQ_ITEMS, AREAS_PRIMARY,
                     AREAS_SECONDARY, AREAS_ALSO, GALLERY, GALLERY_CATS, POSITIONING, PROMISES,
                     AUDIENCES, CREDENTIALS, HOME_CARDS, BA_HORIZONTAL, BA_VERTICAL, SERVICE_GROUPS, TOP_REVIEWS)
from icons import ICON
from blog import POSTS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
E = html.escape
S = SITE
TOP = [r for n in TOP_REVIEWS for r in REVIEWS if r[0] == n]
FAQ = {k: (q, a) for _, items in FAQ_GROUPS for k, q, a in items}
FAQ.update({k: (q, a) for k, q, a in HOME_FAQ_ITEMS})
SVC = {s["slug"]: s for s in SERVICES}
CHILD_OF = {c: g["slug"] for g in SERVICE_GROUPS for c in g["children"]}


def _group_page(g):
    body = []
    for c in g["children"]:
        ch = SVC[c]
        blocks = [("img", ch["img"]), ("p", ch["intro"])]
        for h, bl in ch["body"]:
            blocks.append(("h3", h))
            blocks.extend(bl)
        body.append((ch["name"], blocks, c))
    return dict(g, body=body, group=True)


GROUPS = [_group_page(g) for g in SERVICE_GROUPS]
for _g in GROUPS:
    SVC[_g["slug"]] = _g
# Service pages that exist, in menu order
NAV_SLUGS = ["home-extensions", "house-renovations", "decks-pergolas", "bathroom-laundry-renovations",
             "carpentry-framing", "timber-flooring", "exterior-carpentry", "interior-improvements"]
PAGES = [SVC[s] for s in NAV_SLUGS]
MAIN = [s for s in PAGES if s.get("main")]
OTHER = [s for s in PAGES if not s.get("main")]


class Page:
    def __init__(self, path, depth):
        self.path, self.depth = path, depth

    def u(self, target):
        if target and "https://" in target:   # remote image (e.g. Unsplash), use as-is
            return target[target.index("https://"):]
        return ("../" * self.depth) + target if target else ("./" if self.depth == 0 else "../" * self.depth)


def nm(s):
    return s.get("nav", s["name"])


def svc_url(p, s):
    slug = s["slug"] if isinstance(s, dict) else s
    if slug in CHILD_OF:
        return p.u("services/" + CHILD_OF[slug] + "/") + "#" + slug
    if "#" in slug:
        base, anchor = slug.split("#", 1)
        return p.u("services/" + base + "/") + "#" + anchor
    return p.u("services/" + slug + "/")


# ---------------------------------------------------------------- layout
def head(p, title, desc, canonical, extra_ld=None, og_img="assets/img/services/decks-pergolas.jpg"):
    ld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "name": S["name"], "slogan": "Building Better Homes", "url": S["domain"] + "/", "telephone": S["phone_tel"],
        "email": S["email"], "image": S["domain"] + "/assets/img/logo-dark.png", "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["suburb"],
                    "addressRegion": S["state"], "postalCode": S["postcode"], "addressCountry": "AU"},
        "areaServed": AREAS_PRIMARY + AREAS_SECONDARY,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "17:00"}],
        "sameAs": [S["instagram"], S["facebook"], S["google"]],
    }
    lds = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False) for b in [ld] + (extra_ld or []))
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
<meta property="og:image" content="{og_img[og_img.index('https://'):] if 'https://' in og_img else S['domain'] + '/' + og_img}">
<meta name="theme-color" content="#141715">
<link rel="icon" href="{p.u('assets/img/favicon.jpg')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p.u('assets/css/style.css')}">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(p, active=""):
    links = "".join(f'<a href="{svc_url(p, s)}">{E(nm(s))}</a>' for s in PAGES)

    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{p.u(href)}"{cur}>{label}</a>'

    svc_cur = ' aria-current="page"' if active == "services" else ""
    return f"""<header class="site-header"><div class="wrap hdr">
  <a class="brand" href="{p.u('')}" aria-label="ALZ Carpentry home"><img src="{p.u('assets/img/logo.png')}" alt="ALZ Carpentry" width="160" height="60"></a>
  <nav class="nav" aria-label="Main">
    {nav('', 'Home', 'home')}
    {nav('about-us/', 'About', 'about')}
    <div class="dd"><a class="dd-top" href="{p.u('services/')}" aria-haspopup="true"{svc_cur}>Services <span class="dd-chev" role="button" tabindex="0" aria-label="Show services" aria-expanded="false">{ICON['chev']}</span></a>
      <div class="dd-panel dd-list">
        <div class="dd-links">{links}</div>
      </div>
    </div>
    {nav('projects/', 'Projects', 'projects')}
    {nav('service-areas/', 'Areas', 'areas')}
    {nav('faqs/', 'FAQs', 'faqs')}
    {nav('blog/', 'Blog', 'blog')}
    {nav('contact/', 'Contact', 'contact')}
    <a class="nav-quote" href="{p.u('contact/')}">Get a Quote</a>
  </nav>
  <div class="hdr-cta">
    <a class="hdr-phone" href="tel:{S['phone_tel']}">{ICON['phone']}<span>{S['phone']}</span></a>
    <a class="btn btn-primary" href="{p.u('contact/')}"{' aria-current="page"' if active == "contact" else ""}>Get a Quote {ICON['arrow']}</a>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false"><span class="mt-bars" aria-hidden="true"><i></i><i></i><i></i></span></button>
  </div>
</div></header>
<main id="main">
"""


def insta_section(p):
    # Placeholder feed: recent project photos linking to Instagram. On the live site, replace .ig-row with the Instagram feed plugin embed.
    shots = [33, 36, 31, 24, 37, 29, 17, 39]
    tiles = "".join(f'<a class="ig-tile" href="{S['instagram']}" target="_blank" rel="noopener" aria-label="View on Instagram"><img src="{p.u(f"assets/img/gallery/project-{n:02d}.jpg")}" alt="" loading="lazy"><span>{ICON['ig']}</span></a>' for n in shots)
    return f"""<section class="ig-sec" aria-label="Instagram"><div class="wrap">
  {sec_head("", "Instagram", "Follow our latest projects", "Builds, before-and-afters and behind-the-scenes from the team, straight from @alz_carpentry.", center=True)}
  <!-- Instagram feed plugin: replace .ig-row below with the plugin embed on the live site -->
  <div class="ig-row reveal">{tiles}</div>
  <div class="sec-cta reveal"><a class="btn btn-primary" href="{S['instagram']}" target="_blank" rel="noopener">Follow us on Instagram {ICON['arrow']}</a></div>
</div></section>"""


def footer(p, quote="Get your free, fixed quote", lead=None):
    chev = '<svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'
    svc = "".join(f'<li><a href="{svc_url(p, s)}">{chev}{E(nm(s))}</a></li>' for s in PAGES)
    hours = "Mon–Fri 7am–5pm<br>Sat 9am–5pm<br>Sun by appointment"
    return f"""</main>
{insta_section(p) if quote else ""}
<footer class="site-footer">
{final_quote(p, "", quote, form_id="quote-footer", tag="div", lead=lead) if quote else ""}
<div class="map-full site-map">
  <iframe title="Map of ALZ Carpentry, 14 St Helena Rd, Greensborough" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://www.google.com/maps?q=14+St+Helena+Rd,+Greensborough+VIC+3088&z=14&output=embed"></iframe>
  <div class="wrap map-card-wrap"><a class="ft-map-label" href="https://www.google.com/maps/search/?api=1&query=14+St+Helena+Rd,+Greensborough+VIC+3088" target="_blank" rel="noopener">{ICON['pin']}<span><b>ALZ Carpentry</b>{S['street']}, {S['suburb']} {S['state']} {S['postcode']}</span><em>Get directions →</em></a></div>
</div>
  <div class="wrap ft-top">
    <div class="ft-brand">
      <img src="{p.u('assets/img/logo.png')}" alt="ALZ Carpentry" width="150" height="56" loading="lazy">
      <p class="ft-tag">Building better homes.</p>
      <p class="ft-desc">{E(POSITIONING)}.</p>
      <ul class="ft-badges"><li>{ICON['shield']} Licensed &amp; fully insured</li><li>{ICON['award']} Workmanship warranty</li></ul>
      <div class="socials">
        <a href="{S['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ICON['fb']}</a>
        <a href="{S['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ICON['ig']}</a>
        <a href="{S['google']}" target="_blank" rel="noopener" aria-label="Google reviews">{ICON['g']}</a>
      </div>
    </div>
    <div><h4>Services</h4><ul class="ft-links">{svc}<li><a href="{p.u('services/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>All services</a></li></ul></div>
    <div><h4>Company</h4><ul class="ft-links">
      <li><a href="{p.u('about-us/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>About Us</a></li><li><a href="{p.u('projects/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>Our Projects</a></li>
      <li><a href="{p.u('reviews/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>Reviews</a></li><li><a href="{p.u('faqs/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>FAQs</a></li><li><a href="{p.u('blog/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>Blog</a></li>
      <li><a href="{p.u('service-areas/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>Service Areas</a></li><li><a href="{p.u('contact/')}"><svg class="ft-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>Contact Us</a></li></ul></div>
    <div><h4>Contact</h4><ul class="ft-contact">
      <li><a href="tel:{S['phone_tel']}"><span class="fc-ico">{ICON['phone']}</span><span>{S['phone']}</span></a></li>
      <li><a href="mailto:{S['email']}"><span class="fc-ico">{ICON['mail']}</span><span>{S['email']}</span></a></li>
      <li><a href="https://www.google.com/maps/search/?api=1&query=14+St+Helena+Rd,+Greensborough+VIC+3088" target="_blank" rel="noopener"><span class="fc-ico">{ICON['pin']}</span><span>{S['street']}, {S['suburb']} {S['state']} {S['postcode']}</span></a></li>
      <li><div><span class="fc-ico">{ICON['clock']}</span><span>{hours}</span></div></li>
    </ul></div>
  </div>
  <div class="wrap ft-bottom">
    <span>© <span id="year">2026</span> ALZ Carpentry · ABN {S['abn']}</span>
    <span>Licensed · Fully insured · Workmanship warranty</span>
  </div>
</footer>
<a class="call-float" href="tel:{S['phone_tel']}">{ICON['phone']} Call now</a>
<script src="{p.u('assets/js/main.js')}" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- components
def quote_form(p, title="Request a free quote", default="", form_id="quote", tag="h2"):
    names = [s["name"] for s in PAGES[:6]] + [SVC[c]["name"] for g in SERVICE_GROUPS for c in g["children"]]
    opts = "".join(f'<option value="{E(n)}">{E(n)}</option>' for n in names)
    return f"""<div class="quote-card" id="{form_id}">
  <{tag} class="qc-title">{title}</{tag}>
  <p class="qc-sub">Ali replies within one business day. Free, with no obligation.</p>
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
        <select id="{form_id}-service" name="service" data-default="{E(default)}" required><option value="">Select a service</option>{opts}<option value="Other">Something else</option></select></div>
      <div class="field full"><label for="{form_id}-msg">Tell us about your project</label><textarea id="{form_id}-msg" name="message" placeholder="Rough size, timing, anything we should know"></textarea></div>
    </div>
    <button class="btn btn-primary btn-block" type="submit">Request my free quote {ICON['arrow']}</button>
  </form>
</div>"""


def sec_head(num, label, title, lead="", center=False, extra=""):
    c = " center" if center else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""<div class="sec-head{c} reveal"><div><span class="idx mono">{label}</span><h2>{title}</h2>{lead_html}</div>{extra}</div>"""


TB_ICONS = {
    "years": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/><path d="m9 15 2 2 4-4"/></svg>',
    "reviews": ICON["g"],
    "licensed": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 5v6c0 5.5 3.4 9.4 8 11 4.6-1.6 8-5.5 8-11V5z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
    "insured": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 0 1 18 0z"/><path d="M12 12v6a2 2 0 0 0 4 0"/><path d="M12 3v0"/></svg>',
    "warranty": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="m9 14.5-1.5 7.5L12 19.5l4.5 2.5L15 14.5"/><path d="m9.5 9 1.8 1.8L14.8 7.3"/></svg>',
}


def trust_bar(next_cls=""):
    star = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/></svg>'
    items = [
        (TB_ICONS["years"], f'{S["years"]} Years', "Local experience"),
        (star, "Excellent", '<span class="stars">★★★★★</span> on Google'),
        (TB_ICONS["licensed"], "Licensed", "Qualified carpenters"),
        (TB_ICONS["insured"], "Fully Insured", "Covered on every job"),
        (TB_ICONS["warranty"], "Warranty", "On all workmanship"),
    ]
    cells = "".join(f'<li class="tt reveal"><span class="tt-ico">{ic}</span><span class="tt-txt"><b>{a}</b><small>{b}</small></span></li>' for ic, a, b in items)
    # duplicate set (hidden on desktop) lets the strip loop seamlessly as a ticker on phones
    dups = "".join(f'<li class="tt tt-dup" aria-hidden="true"><span class="tt-ico">{ic}</span><span class="tt-txt"><b>{a}</b><small>{b}</small></span></li>' for ic, a, b in items)
    return f'<section class="trustbar trust-tiles {next_cls}"><div class="wrap"><div class="tt-viewport"><ul class="tt-row">{cells}{dups}</ul></div></div></section>'


GCOLORS = ["#1a73e8", "#e8710a", "#188038", "#d93025", "#9334e6", "#12b5cb", "#c5221f", "#b06000", "#5f6368"]
GWORD = '<span class="gword" aria-label="Google"><b style="color:#4285f4">G</b><b style="color:#ea4335">o</b><b style="color:#fbbc05">o</b><b style="color:#4285f4">g</b><b style="color:#34a853">l</b><b style="color:#ea4335">e</b></span>'


def review_cards(items):
    out = []
    for i, (name, text) in enumerate(items):
        out.append(f"""<article class="gr reveal">
  <header><span class="gr-av" style="background:{GCOLORS[i % len(GCOLORS)]}" aria-hidden="true">{E(name[0].upper())}</span>
    <span class="gr-who"><b>{E(name)}</b><small>Google review</small></span>{ICON['g']}</header>
  <div class="gr-stars" aria-label="Rated 5 out of 5"><span>★★★★★</span><i title="Verified Google review">✓</i></div>
  <p class="gr-text">{E(text)}</p>
  <button class="gr-more" type="button" hidden>Read more</button>
</article>""")
    return "".join(out)


def reviews_section(p, num="", items=None, cls="sec sec-white", title="What our clients say"):
    items = items or REVIEWS[:4]
    summary = f"""<a class="gr-pill" href="{p.u('reviews/')}">{ICON['g']}<b>Excellent</b><span class="gr-sum-stars">★★★★★</span><small>{S['review_count']} Google reviews</small></a>"""
    return f"""<section class="{cls} reviews-sec" id="reviews"><div class="wrap">
  {sec_head(num, "Google reviews", title, "", extra=summary)}
  <!-- Trustindex Google reviews widget: paste the embed <script> from your Trustindex dashboard here for the live feed. -->
  <div class="ti-widget-slot"></div>
  <div class="gr-carousel gr-expanded">
    <div class="gr-grid gr-track" tabindex="0" aria-label="Customer reviews">{review_cards(items + [r for r in REVIEWS if r not in items])}</div>
  </div>
  <div class="sec-foot gr-foot"><button class="gr-load" type="button">Load more reviews</button></div>
</div></section>"""


def gallery_items(p, nums, label=True):
    out = []
    for n in nums:
        cat, alt = GALLERY[n]
        src = p.u(f"assets/img/gallery/project-{n:02d}.jpg")
        tag = ""  # no category label over the photos
        out.append(f'<a href="{src}" data-cat="{cat}"><img src="{src}" alt="{E(alt)}" loading="lazy" width="500" height="500">{tag}</a>')
    return "".join(out)


def faq_details(keys):
    return "".join(f"<details><summary>{E(FAQ[k][0])}</summary><p>{E(FAQ[k][1])}</p></details>" for k in keys)


def faq_ld(keys):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": FAQ[k][0], "acceptedAnswer": {"@type": "Answer", "text": FAQ[k][1]}} for k in keys]}


def process_steps():
    steps = [("phone", "Consultation", f"Call Ali on {S['phone']} or send a request. We'll talk through what you have in mind."),
             ("pin", "Site visit", "We come out, measure up and give you honest advice on what will work best."),
             ("file", "Fixed quote", "A clear written scope, price and timeline, with no surprises once we start."),
             ("hammer", "Construction", "One team builds it, keeps you updated, cleans up daily and walks you through the finished job.")]
    return "".join(f'''<li class="how-step" data-i="{i}"><div class="how-ico">{ICON[ic]}<span class="how-badge">{i + 1}</span></div>
  <div class="how-card"><span class="mono">Step {i + 1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div></li>''' for i, (ic, a, b) in enumerate(steps))


def how_section(p):
    return f"""<section class="sec how"><div class="wrap">
  {sec_head("", "How it works", "Four simple steps to a better home", "From your first call to the final clean-up, here's exactly what happens.")}
  <div class="how-track reveal">
    <div class="how-line" aria-hidden="true"><span></span></div>
    <ol class="how-steps">{process_steps()}</ol>
  </div>
  {sec_cta("#quote", "Start with a free quote", cls="btn-brand")}
</div></section>"""


def why_items():
    lic = CREDENTIALS.get("licence_no")
    items = [
        (f"{S['years']} years' experience", f"Ali has spent {S['years']} years as a carpenter, working on homes across Melbourne's north and north-east. He visits every site himself."),
        ("Workmanship you can see", "Square cuts, clean joins and finishes you'll notice every day. Quality materials, done properly the first time."),
        ("Clear communication", "One point of contact from first visit to handover. Fixed written quotes, honest timelines and calls that get returned."),
        ("Licensed, insured & guaranteed", ("Licence " + E(lic) + ". " if lic else "Licensed carpenters, ") + "fully insured on every job, and every project is backed by our workmanship warranty."),
    ]
    return "".join(f'<div class="why reveal"><span class="mono">0{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(items))


def cta_band(p, title="Ready to start your project?", text="Tell us what you're planning. Ali will come out, take a look and give you a clear, fixed quote."):
    return f"""<section class="cta-band"><div class="wrap cta-inner reveal">
  <div><h2>{E(title)}</h2><p>{E(text)}</p></div>
  <div class="btn-row"><a class="btn btn-primary" href="{p.u('contact/')}">Get a free quote {ICON['arrow']}</a><a class="btn btn-ghost-light" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a></div>
</div></section>"""


def contact_rows():
    rows = [
        ("phone", "Call Ali", f'<a href="tel:{S["phone_tel"]}">{S["phone"]}</a>'),
        ("mail", "Email", f'<a href="mailto:{S["email"]}">{S["email"]}</a>'),
        ("pin", "Address", f'{S["street"]}, {S["suburb"]} {S["state"]} {S["postcode"]}'),
        ("clock", "Hours", "Mon–Fri 7am–5pm<br>Sat 9am–5pm<br>Sun by appointment"),
    ]
    return '<ul class="cinfo">' + "".join(f'<li><span class="ci-ico">{ICON[i]}</span><span class="ci-txt"><small>{l}</small><span>{v}</span></span></li>' for i, l, v in rows) + "</ul>"


def final_quote(p, num="10", title="Get your free, fixed quote", default="", form_id="quote", tag="section", lead=None):
    pts = ["Free on-site visit and measure", "Clear written quote with a fixed price", "Reply within one business day"]
    lis = "".join(f"<li>{ICON['check']} {E(x)}</li>" for x in pts)
    return f"""<{tag} class="final ft-quote" id="get-quote"><div class="wrap"><div class="final-card reveal">
  <div class="final-copy" style="--fq-img:url('{p.u('assets/img/home/section.jpg')}')">
    <span class="idx mono">Free quote</span>
    <h2>{E(title)}</h2>
    <p class="lead">{E(lead) if lead else "Tell us what you're planning. Ali will come out, take a look and give you a clear price, with no pressure and no obligation."}</p>
    <ul class="ticks">{lis}</ul>
    {contact_rows()}
    <a class="fq-rating" href="{p.u('reviews/')}">{ICON['g']}<span><span class="stars">★★★★★</span><b>Excellent on Google</b><small>{S['review_count']} reviews from local homeowners</small></span></a>
  </div>
  <div class="final-form"><div class="fq-lines" aria-hidden="true"><i></i><i></i><i></i><i></i></div>{quote_form(p, default=default, form_id=form_id, tag="h3")}</div>
</div></div></{tag}>"""


def small_cards(p, items):
    return "".join(f"""<a class="svc-card svc-sm reveal" href="{svc_url(p, s)}">
  <div class="svc-img"><img src="{p.u('assets/img/' + s['img'])}" alt="{E(s['name'])}" loading="lazy"></div>
  <div class="svc-body"><h3>{E(nm(s))}</h3><p>{E(s['short'])}</p><span class="link-arrow">Explore {ICON['arrow']}</span></div></a>""" for s in items)


SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to", "with", "vs"}


def _tc_word(w, first):
    if not w or not w[0].isalpha() or any(c.isupper() for c in w):
        return w
    if not first and w.lower() in SMALL:
        return w
    return "-".join(part[:1].upper() + part[1:] for part in w.split("-"))


def headings_title_case(html_doc):
    def fix(m):
        state = {"first": True}

        def node(n):
            out = []
            for tok in re.split(r"(\s+)", n.group(2)):
                if tok.strip():
                    out.append(_tc_word(tok, state["first"])); state["first"] = False
                else:
                    out.append(tok)
            return n.group(1) + "".join(out)
        return m.group(1) + re.sub(r"(>|^)([^<]+)", node, m.group(2)) + m.group(3)
    return re.sub(r"(<h[123][^>]*>)(.*?)(</h[123]>)", fix, html_doc, flags=re.S)


def sec_cta(href, label, ext=False, cls="btn-primary"):
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return f'<div class="sec-cta reveal"><a class="btn {cls}" href="{href}"{tgt}>{label} {ICON["arrow"]}</a></div>'


def area_btn(a, home=False, light=False):
    cls = "area-btn" + (" home active" if home else "")
    return f'<button type="button" class="{cls}" data-area="{E(a)}" aria-pressed="{"true" if home else "false"}">{E(a)}</button>'


def area_map(tall=False):
    return f"""<div class="map area-map{' tall' if tall else ''} reveal">
    <iframe title="Map of ALZ Carpentry service area" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
     src="https://www.google.com/maps?q=Greensborough+VIC+3088&z=12&output=embed"></iframe>
    <div class="map-label" aria-live="polite"><span class="ml-dot"></span><span class="ml-text"><b>Greensborough</b> · ALZ Carpentry home base</span></div>
  </div>"""


def write(path, content):
    if path.endswith(".html"):
        content = headings_title_case(content)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)



def why_section(p, title="Why choose ALZ Carpentry?", img="home/section.jpg", cls="sec home-why", photo_right=True, items=None,
                lead="Hiring a tradie shouldn't feel like a gamble. With ALZ you deal with Ali, an experienced local carpenter who treats your home like his own."):
    items = items or [
        (f"{S['years']} years' experience", f"Ali has built and renovated homes across Melbourne's north and north-east for {S['years']} years, and visits every site himself."),
        ("Workmanship you can see", "Square cuts, clean joins and finishes you'll notice every day, done properly the first time."),
        ("Clear communication", "One point of contact, fixed written quotes, honest timelines and calls that get returned."),
        ("Licensed, insured &amp; guaranteed", "Fully insured on every job and backed by our workmanship warranty."),
    ]
    why_html = "".join(f'<div class="ab-why-item"><span class="aud-num mono">{i + 1:02d}</span><div><h3>{a}</h3><p>{b}</p></div></div>' for i, (a, b) in enumerate(items))
    return f"""<section class="{cls} why-split"><div class="wrap split ab-split{' ab-split-rev' if photo_right else ''}">
  {framed_photo(p.u('assets/img/' + img), "ALZ Carpentry project", ICON['award'], "Workmanship<br>warranty on every job", cls="ab-photo-right" if photo_right else "")}
  <div class="reveal">
    <span class="idx mono">Why ALZ</span><h2>{title}</h2>
    {f'<p class="lead">{lead}</p>' if lead else ''}
    <div class="ab-why-list">{why_html}</div>
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="#quote">Get a free quote {ICON['arrow']}</a><a class="ab-call" href="tel:{S['phone_tel']}">{ICON['phone']} Or call Ali on <b>{S['phone']}</b></a></div>
  </div>
</div></section>"""


def areas_section(p, title="Local to Melbourne's north &amp; north-east", lead=None):
    areas = "".join(area_btn(a, a == "Greensborough") for a in AREAS_PRIMARY)
    allsec = AREAS_SECONDARY + AREAS_ALSO
    sec_areas = "".join(area_btn(a) for a in allsec)
    extra = len(allsec) - 8
    return f"""<section class="sec home-areas"><div class="wrap areas-grid">
  <div class="reveal">
    <span class="idx mono">Service areas</span>
    <h2>{title}</h2>
    <p class="lead">{lead or f"Based in {S['suburb']}, so quotes are quick and we're on site on time."}</p>
    <div class="area-card">
      <div class="area-card-head"><span class="mono">Core areas</span><span class="area-tap">{ICON['pin']} Tap a suburb to view it on the map</span></div>
      <div class="area-chips">{areas}</div>
      <div class="area-card-head sub"><span class="mono">Also servicing</span></div>
      <div class="area-chips light chips-collapsed" id="also-areas">{sec_areas}</div>
      <button class="area-more" type="button" aria-expanded="false" aria-controls="also-areas" data-more="View {extra} more" data-less="Show less">View {extra} more <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
    </div>
    <div class="area-cta">
      <a class="btn btn-primary" href="{p.u('service-areas/')}">All service areas {ICON['arrow']}</a>
      <a class="area-call" href="tel:{S['phone_tel']}">Suburb not listed? <b>Call Ali {S['phone']}</b></a>
    </div>
  </div>
  {area_map()}
</div></section>"""


def faq_section(p, keys, cls="sec home-faq"):
    return f"""<section class="{cls}"><div class="wrap faq-grid">
  <div class="reveal"><span class="idx mono">FAQs</span><h2>Common questions</h2>
    <p class="lead">Straight answers to what homeowners ask us most.</p>
    <div class="side-card side-call faq-call"><span class="mono">Still have questions?</span><b>Talk to Ali</b><p>Can't find the answer you need? Give Ali a call for straight advice and a free on-site quote.</p>
      <a class="btn btn-primary btn-block" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a></div></div>
  <div class="faq-right reveal"><div class="faq-list">{faq_details(keys)}</div>
    <a class="btn btn-primary faq-btn" href="{p.u('faqs/')}">View all FAQs {ICON['arrow']}</a></div>
</div></section>"""


def home_service_cards(p):
    return "".join(f"""<a class="svc-card reveal" href="{p.u('services/' + slug + '/')}">
  <div class="svc-img"><img src="{p.u('assets/img/' + img)}" alt="{E(title)} by ALZ Carpentry" loading="lazy"></div>
  <div class="svc-body"><span class="mono">{i + 1:02d}</span><h3>{E(title)}</h3><p>{E(tag)}</p><span class="link-arrow">Explore {ICON['arrow']}</span></div></a>""" for i, (title, tag, slug, img) in enumerate(HOME_CARDS))


def side_services(p, cur=None):
    links = "".join(f'<li><a href="{svc_url(p, x)}"{' aria-current="page"' if x is cur else ""}>{E(nm(x))}{ICON['arrow']}</a></li>' for x in PAGES)
    return f"""<div class="side-card side-svcs"><h3>Our services</h3><ul>{links}</ul></div>
<div class="side-card side-call"><span class="mono">Talk to Ali</span><b>Not sure where to start?</b><p>Call for honest advice and a free on-site quote.</p>
<a class="btn btn-primary btn-block" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a></div>"""


# Full-width banners need large, sharp photos (1400px+). Smaller images are swapped for a sharp one.
HERO_HI = {"https://images.unsplash.com/photo-1506636366880-b083d2cb2f34?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1511822148790-e7b58ba14c72?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1788399629860-042a6c4a0ff6?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1572534382964-664044795b84?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1575517112311-c371a9d614a8?w=1600&q=80&auto=format&fit=crop", "home/hero.jpg", "home/kitchen.jpg", "home/section.jpg", "services/building-restructuring.jpg", "services/timber-restoration.jpg"}
HERO_MAP = {"https://images.unsplash.com/photo-1676802037786-3697d60497ae?w=1600&q=80&auto=format&fit=crop": "home/hero.jpg", "gallery/project-36.jpg": "services/building-restructuring.jpg", "services/house-renovations.jpg": "home/kitchen.jpg",
            "services/bathroom-laundry.jpg": "home/section.jpg", "services/decks-pergolas.jpg": "services/timber-restoration.jpg",
            "gallery/project-39.jpg": "home/hero.jpg", "services/timber-flooring.jpg": "home/section.jpg",
            "services/weatherboards-fascia.jpg": "services/timber-restoration.jpg"}


def hero_bg(img):
    return img if img in HERO_HI else HERO_MAP.get(img, "home/section.jpg")


def form_hero(p, crumbs, h1, lead, img, extra="", default="", form_title="Get a free quote", btns=None, rating=True):
    if btns is None:
        btns = f"""<div class="btn-row">
        <a class="btn btn-primary btn-lg" href="tel:{S['phone_tel']}">{ICON['phone']} Call {S['phone']}</a>
        <a class="btn btn-secondary btn-lg" href="{p.u('projects/')}">Our projects {ICON['arrow']}</a>
      </div>"""
    img = hero_bg(img)
    return f"""<section class="hero hero-home hero-inner hero-photo">
  <div class="hero-bgimg" aria-hidden="true"><img src="{p.u('assets/img/' + img)}" alt="" fetchpriority="high"></div>
  <div class="speed" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      {crumbs}
      <h1>{h1}</h1>
      <p class="hero-sub">{lead}</p>
      {extra}
      {btns}
      {f'<a class="fq-rating hero-g" href="{p.u("reviews/")}">{ICON["g"]}<span><span class="stars">★★★★★</span><b>Excellent on Google</b><small>{S["review_count"]} reviews from local homeowners</small></span></a>' if rating else ''}
    </div>
    <div class="hero-form">{quote_form(p, title=form_title, default=default, tag="h2")}</div>
  </div>
</section>"""


def intro_strip(p):
    """Trust strip + Google reviews carousel, straight after every banner."""
    return trust_bar("to-white") + "\n" + reviews_section(p, "", TOP)


# ---------------------------------------------------------------- home
def page_home():
    p = Page("index.html", 0)
    slides = "".join(f'<img class="{"active" if i == 0 else ""}" src="{p.u("assets/img/" + s["img"])}" alt="{E(nm(s))} by ALZ Carpentry" {"fetchpriority=high" if i == 0 else "loading=lazy"} data-cap="{E(nm(s))}">' for i, s in enumerate(MAIN))
    services = "".join(f"""<a class="svc-card reveal" href="{svc_url(p, s)}">
  <div class="svc-img"><img src="{p.u('assets/img/' + s['img'])}" alt="{E(s['name'])}" loading="lazy"></div>
  <div class="svc-body"><span class="mono">0{i + 1}</span><h3>{E(nm(s))}</h3><p>{E(s['short'])}</p><span class="link-arrow">Explore {ICON['arrow']}</span></div></a>""" for i, s in enumerate(MAIN))
    home_cards = home_service_cards(p)
    featured = [3, 24, 2, 17, 6, 11, 29, 15, 33]
    order = []
    for n in featured + BA_HORIZONTAL + BA_VERTICAL + sorted(GALLERY):
        if n not in order:
            order.append(n)
    work = gallery_items(p, order, label=True)
    # keep each photo once, in order
    tabs = '<button class="active" data-filter="all">All</button>' + "".join(f'<button data-filter="{k}">{E(v)}</button>' for k, v in GALLERY_CATS.items())
    body = f"""
<section class="hero hero-home hero-photo">
  <div class="hero-bgimg" aria-hidden="true"><img src="{p.u('assets/img/home/hero.jpg')}" alt="" fetchpriority="high"></div>
  <div class="speed" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <div class="hero-badges">
        <span class="hb hb-years"><b>{S['years']}</b><span>Years of Experience</span></span>
        <span class="hb">{ICON['award']}<span>Quality Workmanship <i>|</i> Quality Service</span></span>
      </div>
      <h1><em>Carpentry</em>, Extensions &amp; Renovations Across Melbourne</h1>
      <p class="hero-sub">From a new deck out the back to a full home extension, Alz Carpentry builds it properly the first time. We're a local, licensed and insured team based in Greensborough, working across Melbourne's northern and eastern suburbs.</p>
      <ul class="ticks hero-ticks">{"".join(f"<li>{ICON['check']} {x}</li>" for x in ["Licensed and fully insured", "Workmanship warranty on every job", "Free, no-obligation quotes"])}</ul>
      <div class="btn-row">
        <a class="btn btn-primary btn-lg" href="#quote">Get a free quote {ICON['arrow']}</a>
        <a class="btn btn-secondary btn-lg" href="tel:{S['phone_tel']}">{ICON['phone']} Call {S['phone']}</a>
      </div>
      <a class="fq-rating hero-g" href="{p.u('reviews/')}">{ICON['g']}<span><span class="stars">★★★★★</span><b>Excellent on Google</b><small>{S['review_count']} reviews from local homeowners</small></span></a>
    </div>
    <div class="hero-form">{quote_form(p, title="Get a free quote", tag="h2")}</div>
  </div>
</section>

{trust_bar('to-white')}

{reviews_section(p, "", TOP)}

<section class="sec home-intro"><div class="wrap split ab-split ab-split-rev">
  {framed(p.u('assets/img/services/house-renovations.jpg'), "Renovated living area by Alz Carpentry", 0, right=True)}
  <div class="reveal">
    <span class="idx mono">About Alz Carpentry</span><h2>Building better homes in Melbourne's north and east</h2>
    <p class="lead">Most of our work comes from referrals, and we'd like to keep it that way. That means turning up when we say we will, keeping the site tidy and finishing every job to a standard we're proud to put our name on.</p>
    <p>Whether you need more room for a growing family, a bathroom that finally works, or somewhere to entertain outside, we handle the job from first measure to final clean-up. One team, one point of contact, no runaround.</p>
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="#quote">Get a free quote {ICON['arrow']}</a><a class="ab-call" href="tel:{S['phone_tel']}">{ICON['phone']} Or call <b>{S['phone']}</b></a></div>
  </div>
</div></section>

<section class="sec sec-white home-services"><div class="wrap">
  {sec_head("01", "Services", "Our services", "", extra="")}
  <div class="svc-grid12">{home_cards}</div>
  {sec_cta(p.u("services/"), "View all services")}
</div></section>

<section class="sec sec-white home-work"><div class="wrap">
  {sec_head("02", "Our work", "Real projects, real homes", "Completed jobs and before-and-afters from homes across Melbourne's north and north-east.")}
  <div class="filters center reveal" role="toolbar" aria-label="Filter projects" data-grid="home-grid" data-limit="9">{tabs}</div>
  <div class="showcase" id="home-grid">{work}</div>
  {sec_cta(p.u("projects/"), "View all projects")}
</div></section>

{why_section(p, "Why Melbourne homeowners choose Alz Carpentry", lead="", items=[
    ("One team for the whole job", "Carpentry, framing, plastering, flooring and finishing, with no juggling of separate trades."),
    ("Straight answers", "Clear quotes, realistic timelines and regular updates while we work."),
    ("Built to last", "Quality materials and proper techniques, backed by a workmanship warranty."),
    ("Respect for your home", "We protect your property and clean up at the end of every day.")])}

<section class="sec sec-grey home-doors"><div class="wrap split ab-split ab-split-rev">
  {framed("https://images.unsplash.com/photo-1506636366880-b083d2cb2f34?w=1600&q=80&auto=format&fit=crop", "Timber front doors", 2, right=True)}
  <div class="reveal">
    <span class="idx mono">Doors &amp; windows</span><h2>Doors &amp; windows replacement</h2>
    <p class="lead">Draughty windows or a front door that sticks? We supply and install energy-efficient doors and windows that improve insulation, security and street appeal.</p>
    <p>We also work on heritage homes, matching replacements to the character of the property.</p>
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="{p.u('services/exterior-carpentry/')}#doors-windows">Doors &amp; windows {ICON['arrow']}</a><a class="ab-call" href="#quote">Get a free quote →</a></div>
  </div>
</div></section>

{how_section(p)}

{areas_section(p, "Areas we service", "Based in Greensborough, we work across Melbourne's north and east, including Eltham, Diamond Creek, Bundoora, Reservoir, Preston, Northcote, Thornbury, Doncaster, Templestowe, Ringwood, Box Hill and surrounding suburbs.")}

<section class="sec sec-grey home-blog"><div class="wrap">
  {sec_head("", "Blog", "Ideas &amp; advice", "Practical tips to help you plan your next project.")}
  <div class="blog-grid">{blog_cards(p, POSTS[:3])}</div>
  {sec_cta(p.u('blog/'), "View all articles")}
</div></section>

{faq_section(p, HOME_FAQS)}

"""
    write("index.html", head(p, "Carpentry, Extensions & Renovations Melbourne | Alz Carpentry",
                             "Greensborough-based carpenters building decks, extensions and renovations across Melbourne's north and east. Licensed, insured, free quotes. Call 0403 302 608.",
                             "", [faq_ld(HOME_FAQS)]) + header(p) + body + footer(p, "Ready to start your project?", lead="Tell us what you're planning and we'll come out, take a look and give you a clear, free quote. Call 0403 302 608 or send us a message."))


# ---------------------------------------------------------------- service pages
def block_html(kind, data):
    if kind == "p":
        return f"<p>{E(data)}</p>"
    if kind == "h3":
        return f"<h3>{E(data)}</h3>"
    if kind == "img":
        return f'<figure class="prose-img"><img src="{{IMG}}{data}" alt="" loading="lazy"></figure>'
    if kind == "ul":
        return '<ul class="ticks">' + "".join(f"<li>{ICON['check']} {E(x)}</li>" for x in data) + "</ul>"
    if kind == "defs":
        return '<dl class="defs">' + "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in data) + "</dl>"
    if kind == "steps":
        return '<ol class="numbered">' + "".join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in data) + "</ol>"
    raise ValueError(kind)


def page_service(s):
    p = Page(f"services/{s['slug']}/index.html", 2)
    pts = "".join(f"<li>{ICON['check']} {E(x)}</li>" for x in s["points"])
    jump = ""
    if s.get("group"):
        jump = '<div class="jump">' + "".join(f'<a href="#{c}">{E(SVC[c]["name"])}</a>' for c in s["children"]) + "</div>"
    prose = service_bands(p, s)
    others = "".join(f'<a href="{svc_url(p, x)}">{E(nm(x))}</a>' for x in PAGES if x is not s)
    gal = ""
    recent = recent_work(s)
    if recent:
        gal = f"""<section class="sec sec-showcase"><div class="wrap">
  {sec_head("", "Recent work", E(nm(s)) + " projects", "")}
  <div class="showcase sc3">{gallery_items(p, recent, label=False)}</div>
  {sec_cta(p.u("projects/"), "View all projects")}</div></section>"""
    crumbs = f'<nav class="crumbs mono" aria-label="Breadcrumb"><a href="{p.u("")}">Home</a> / <a href="{p.u("services/")}">Services</a> / <span>{E(nm(s))}</span></nav>'
    service_ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": s["name"],
                  "provider": {"@type": "HomeAndConstructionBusiness", "name": S["name"], "telephone": S["phone_tel"]},
                  "areaServed": AREAS_PRIMARY, "description": s["intro"]}
    body = f"""
{form_hero(p, crumbs, E(s['h1']), E(s['intro']), s['img'], extra=f'<ul class="ticks">{pts}</ul>{jump}', default="" if s.get("group") else s['name'], form_title="Free " + E(nm(s)).lower() + " quote")}
{intro_strip(p)}
{prose}
{gal}
{why_section(p, "Why choose ALZ for " + E(nm(s)).lower() + "?")}
{how_section(p)}
{faq_section(p, s['faqs'])}
"""
    write(p.path, head(p, s["meta_title"], s["meta_desc"], f"services/{s['slug']}/", [service_ld, faq_ld(s["faqs"])], og_img="assets/img/" + s["img"])
          + header(p, "services") + body + footer(p, s['cta']))


LAUNDRY_IMG = "https://images.unsplash.com/photo-1682888818612-1c18ebecf3ec?w=1600&q=80&auto=format&fit=crop"
BATHROOM_IMG = "https://images.unsplash.com/photo-1661107259637-4e1c55462428?w=1600&q=80&auto=format&fit=crop"
# One photo per body section on service pages (grouped pages use the photo inside each section).
BAND_IMGS = {
    "home-extensions": ["https://images.unsplash.com/photo-1630597603185-7f5af3bf04c6?w=1600&q=80&auto=format&fit=crop", "blog/blog-home-extension.jpg", "services/building-restructuring.jpg", "https://images.unsplash.com/photo-1771366260867-7e07094579d7?w=1600&q=80&auto=format&fit=crop"],
    "house-renovations": ["services/house-renovations.jpg", "https://images.unsplash.com/photo-1663131073253-0e19e0eb5c55?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1505798577917-a65157d3320a?w=1600&q=80&auto=format&fit=crop", "services/timber-flooring.jpg"],
    "decks-pergolas": ["services/decks-pergolas.jpg", "https://images.unsplash.com/photo-1573869908170-64b53a60d8da?w=1600&q=80&auto=format&fit=crop", "services/pergolas.jpg", "https://images.unsplash.com/photo-1613544723371-23b514a78c85?w=1600&q=80&auto=format&fit=crop"],
    "bathroom-laundry-renovations": ["services/bathroom-laundry.jpg", LAUNDRY_IMG, BATHROOM_IMG, "blog/blog-small-bathroom.jpg"],
    "carpentry-framing": ["services/building-restructuring.jpg", "https://images.unsplash.com/photo-1587582423116-ec07293f0395?w=1600&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1659930087003-2d64e33181f7?w=1600&q=80&auto=format&fit=crop"],
    "timber-flooring": ["services/timber-flooring.jpg", "https://images.unsplash.com/photo-1761053133165-0f3acdaf1770?w=1600&q=80&auto=format&fit=crop", "blog/blog-timber-flooring.jpg", "services/house-renovations.jpg"],
}
# "Recent work" photos per service, chosen so they don't repeat the section photos above them.
RECENT_OVERRIDE = {"decks-pergolas": [17, 6, 13, 16, 12, 15]}


def recent_work(s):
    if s["slug"] in RECENT_OVERRIDE:
        return RECENT_OVERRIDE[s["slug"]]
    used = {f"gallery/project-{n:02d}.jpg" for n in GALLERY} & set(BAND_IMGS.get(s["slug"], []))
    nums = [n for n in s["gallery"] if f"gallery/project-{n:02d}.jpg" not in used]
    return nums[:6] if len(nums) >= 3 else []


def service_bands(p, s):
    """Each body section as a full-width band with a photo, alternating sides and backgrounds,
    ending with a call to action, in the same style as the services and about pages."""
    imgs = list(BAND_IMGS.get(s["slug"], []))
    cta = f"""<div class="btn-row ab-cta"><a class="btn btn-primary" href="#quote">Get a free quote {ICON['arrow']}</a><a class="ab-call" href="tel:{S['phone_tel']}">{ICON['phone']} Or call Ali on <b>{S['phone']}</b></a></div>"""
    out = ""
    for i, sec in enumerate(s["body"]):
        h2, blocks = sec[0], list(sec[1])
        sid = f' id="{sec[2]}"' if len(sec) > 2 else ""
        photo = blocks.pop(0)[1] if blocks and blocks[0][0] == "img" else (imgs[i] if i < len(imgs) else None)
        blocks = [b for b in blocks if b[0] != "img"]
        if photo is None:
            raise SystemExit(f"No photo for {s['slug']} section {i + 1}: add one to BAND_IMGS")
        inner = "".join(block_html(k, d) for k, d in blocks).replace("{IMG}", p.u("assets/img/"))
        src = photo if photo.startswith("http") else p.u("assets/img/" + photo)
        alt = " svx-alt" if i % 2 else ""
        long = " svc-band-long" if len(blocks) > 3 else ""
        out += f"""<section class="svx svc-band{alt}{long}"{sid}><div class="wrap svx-grid svc-band-grid{' rev' if i % 2 else ''}">
  {framed(src, E(h2) + " by ALZ Carpentry", i, right=bool(i % 2), cls="svc-band-img")}
  <div class="svx-body prose svc-band-body reveal"><h2>{E(h2)}</h2>{inner}{cta}</div>
</div></section>"""
    return out


# ---------------------------------------------------------------- other pages
def page_hero(p, crumb, title, lead, buttons=True, img="services/house-renovations.jpg", form=True, reviews=True, extra="", btns=None, rating=True):
    crumbs = f'<nav class="crumbs mono" aria-label="Breadcrumb"><a href="{p.u('')}">Home</a> / <span>{crumb}</span></nav>'
    if form:
        return form_hero(p, crumbs, title, lead, img, extra=extra, btns=btns, rating=rating) + ("\n" + intro_strip(p) if reviews else "")
    btn_html = f"""<div class="btn-row"><a class="btn btn-primary btn-lg" href="{p.u('contact/')}#quote">Get a free quote {ICON['arrow']}</a><a class="btn btn-outline btn-lg" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a></div>""" if buttons else ""
    return f"""<section class="page-hero hero-photo">
<div class="hero-bgimg" aria-hidden="true"><img src="{p.u('assets/img/' + hero_bg(img))}" alt="" fetchpriority="high"></div>
<div class="wrap">
{crumbs}
<h1>{title}</h1><p class="hero-sub">{lead}</p>{btn_html}
</div></section>"""


def page_services():
    p = Page("services/index.html", 1)

    def cards(items, start=0):
        return "".join(f"""<a class="svc-card reveal" href="{svc_url(p, s)}"><div class="svc-img"><img src="{p.u('assets/img/' + s['img'])}" alt="" loading="lazy"></div>
<div class="svc-body"><span class="mono">{start + i + 1:02d}</span><h3>{E(nm(s))}</h3><p>{E(s['short'])}</p><span class="link-arrow">Explore {ICON['arrow']}</span></div></a>""" for i, s in enumerate(items))
    rows = ""
    for i, x in enumerate(PAGES):
        ticks = "".join(f"<li>{ICON['check']} {E(t)}</li>" for t in x["points"])
        subs = ""
        if x.get("children"):
            subs = '<div class="svx-subs">' + "".join(f'<a href="{svc_url(p, x)}#{c}">{E(SVC[c]["name"])}</a>' for c in x["children"]) + "</div>"
        rows += f"""<section class="svx{' svx-alt' if i % 2 else ''}" id="{x['slug']}"><div class="wrap svx-grid{' rev' if i % 2 else ''}">
  {framed(x['img'] if x['img'].startswith('http') else p.u('assets/img/' + x['img']), E(nm(x)) + " by ALZ Carpentry", i, right=bool(i % 2), href=svc_url(p, x), cls="svx-frame")}
  <div class="svx-body reveal">
    <h2>{E(nm(x))}</h2>
    <p class="svx-tag">{E(x['tagline'])}</p>
    <p class="lead">{E(x['intro'])}</p>
    <ul class="ticks">{ticks}</ul>{subs}
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="{svc_url(p, x)}"><span class="lbl-long">Explore {E(nm(x)).lower()}</span><span class="lbl-short">Explore service</span> {ICON['arrow']}</a><a class="ab-call" href="#quote">Get a free quote →</a></div>
  </div>
</div></section>"""
    body = page_hero(p, "Our Services", "Our services", "One team for the whole job. From framing and fix-out to full extensions and renovations, we handle it all so you're not juggling trades.", img="home/hero.jpg") + f"""
{rows}
{how_section(p)}
{why_section(p, photo_right=len(PAGES) % 2 == 1)}
"""
    write(p.path, head(p, "Our Services | Carpentry, Extensions & Renovations Melbourne | ALZ Carpentry",
                       "Home extensions, house renovations, decks and pergolas, bathrooms, carpentry and framing, timber flooring, exterior carpentry and interior improvements across Melbourne's north and north-east.",
                       "services/") + header(p, "services") + body + footer(p))


def page_gallery():
    p = Page("projects/index.html", 1)
    btns = '<button class="active" data-filter="all">All</button>' + "".join(f'<button data-filter="{k}">{E(v)}</button>' for k, v in GALLERY_CATS.items())
    body = page_hero(p, "Our Projects", "Our projects", "Real jobs by Ali and the team: decks and pergolas, extensions, carports, weatherboards and renovations, including before-and-afters. Tap any photo to enlarge.", img="services/decks-pergolas.jpg",
                     btns=f"""<div class="btn-row">
        <a class="btn btn-primary btn-lg" href="tel:{S['phone_tel']}">{ICON['phone']} Call {S['phone']}</a>
        <a class="btn btn-secondary btn-lg" href="{p.u('services/')}">Our services {ICON['arrow']}</a>
      </div>""") + f"""
<section class="sec sec-first proj-sec"><div class="wrap">
  <div class="proj-tabs-wrap"><span class="proj-tabs-label mono">Filter by project type</span>
  <div class="filters proj-tabs" role="toolbar" aria-label="Filter projects">{btns}</div></div>
  <h2 class="g-group">Before &amp; after: side by side</h2>
  <div class="gallery">{gallery_items(p, BA_HORIZONTAL)}</div>
  <h2 class="g-group">Before &amp; after: top and bottom</h2>
  <div class="gallery">{gallery_items(p, BA_VERTICAL)}</div>
  <h2 class="g-group">Completed projects</h2>
  <div class="gallery">{gallery_items(p, [n for n in sorted(GALLERY) if n not in BA_HORIZONTAL + BA_VERTICAL])}</div>
</div></section>
"""
    write(p.path, head(p, "Projects | ALZ Carpentry Melbourne",
                       "Photos of decks, pergolas, extensions, carports, weatherboards and renovations completed by ALZ Carpentry across Melbourne's north and north-east.",
                       "projects/") + header(p, "projects") + body + footer(p, "Like what you see?"))


def badge(i):
    """Rotating trust badges for framed photos, so neighbouring photos don't repeat the same line."""
    return [(ICON['award'], "Workmanship<br>warranty on every job"), ("100%", "Licensed &amp;<br>fully insured"),
            (S['years'], "Years of<br>experience"), (S['review_count'], "Five-star<br>Google reviews")][i % 4]


def framed(src, alt, i, right=False, href=None, cls="", loading='loading="lazy"'):
    big, small = badge(i)
    img = f'<img src="{src}" alt="{alt}" {loading}>'
    if href:
        img = f'<a class="ab-photo-link" href="{href}">{img}</a>'
    return f'<figure class="ab-photo reveal {cls}{" ab-photo-right" if right else ""}">{img}<figcaption><b>{big}</b><span>{small}</span></figcaption></figure>'


def framed_photo(src, alt, big, small, cls=""):
    return f'<figure class="ab-photo reveal {cls}"><img src="{src}" alt="{alt}" loading="lazy"><figcaption><b>{big}</b><span>{small}</span></figcaption></figure>'


def page_about():
    p = Page("about-us/index.html", 1)
    vals = [("Craftsmanship", "Accurate measurements, square cuts and clean finishes, because the details are what you notice every day."),
            ("Reliability", "We show up on time, return calls and stick to the plan."),
            ("Honesty", "Upfront pricing and straight advice, even if that means telling you what you don't need."),
            ("Respect", "Your home is treated like our own.")]
    vicons = ["hammer", "clock", "shield", "award"]
    vals_html = "".join(f'<div class="val-item"><span class="val-ico">{ICON[vicons[i]]}</span><div><h3>{a}</h3><p>{b}</p></div></div>' for i, (a, b) in enumerate(vals))
    aud_imgs = ["services/house-renovations.jpg", "https://images.unsplash.com/photo-1572534382964-664044795b84?w=1600&q=80&auto=format&fit=crop", "services/decks-pergolas.jpg", "services/weatherboards-fascia.jpg", "services/building-restructuring.jpg"]
    aud_svc = [SVC[next(k for k in ks if k in SVC)] for _, _, ks in AUDIENCES]
    aud = "".join(f'''<a class="aud-panel" href="{svc_url(p, aud_svc[i])}"><img src="{p.u('assets/img/' + aud_imgs[i])}" alt="" loading="lazy">
<span class="aud-panel-in"><span class="aud-panel-num mono">{i + 1:02d}</span><h3>{E(w)}</h3><span class="aud-panel-desc">{E(t)}</span>
<span class="aud-panel-go">Explore {E(nm(aud_svc[i]))} {ICON['arrow']}</span></span></a>''' for i, (w, t, ks) in enumerate(AUDIENCES))
    stats = [(f"{S['years']}+", "Years as a carpenter"), (S["review_count"], "Five-star Google reviews"), ("100%", "Licensed &amp; insured"), ("1", "Point of contact: Ali")]
    stats_html = "".join(f'<div class="ab-stat"><b>{a}</b><span>{b}</span></div>' for a, b in stats)
    body = page_hero(p, "About Us", "About Alz Carpentry", "Alz Carpentry is a Greensborough-based carpentry and renovation business led by Ali. We started with decks and general carpentry and have grown into a full renovation team. Today we deliver extensions, bathrooms, flooring and complete home makeovers across Melbourne.", img="services/building-restructuring.jpg") + f"""
<section class="sec ab-story"><div class="wrap split">
  {framed_photo(p.u('assets/img/home/kitchen.jpg'), "Kitchen renovation with timber joinery", S['years'], "Years of<br>experience")}
  <div class="reveal">
    <span class="idx mono">How we work</span><h2>How we work</h2>
    <p class="lead">Every project starts with a proper conversation. We visit your home, listen to what you want, and give you a clear quote and timeline before any work begins.</p>
    <p>Once we start, you deal with the same people from day one to handover. We keep you updated, keep the site safe and tidy, and don't consider the job done until you're happy with it.</p>
    <div class="ab-stats">{stats_html}</div>
    <p class="sig">Ali <small class="mono">Owner, ALZ Carpentry</small></p>
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="#quote">Get a free quote {ICON['arrow']}</a><a class="ab-call" href="tel:{S['phone_tel']}">{ICON['phone']} Or call Ali on <b>{S['phone']}</b></a></div>
  </div>
</div></section>
{how_section(p)}
<section class="sec values-sec"><div class="wrap split ab-split ab-split-rev">
  {framed_photo(p.u('assets/img/home/hero.jpg'), "Timber framing by ALZ Carpentry", "100%", "Licensed &amp;<br>fully insured", cls="ab-photo-right")}
  <div class="reveal">
    <span class="idx mono">Values</span><h2>What we stand for</h2>
    <p class="lead">Four simple rules we hold ourselves to on every job.</p>
    <div class="val-list">{vals_html}</div>
    <div class="btn-row ab-cta"><a class="btn btn-primary" href="{p.u('projects/')}">See our work {ICON['arrow']}</a></div>
  </div>
</div></section>
<section class="sec sec-white ab-local"><div class="wrap ab-local-in reveal">
  <span class="idx mono">Licensed, insured &amp; local</span>
  <h2>Licensed, insured and local</h2>
  <p class="lead">Our carpenters are licensed and experienced, and we're fully insured on every job. As a local business, our reputation lives in the suburbs we work in, so we build like our neighbours are watching.</p>
  <div class="btn-row ab-cta"><a class="btn btn-primary" href="#quote">Talk to us about your project {ICON['arrow']}</a><a class="ab-call" href="tel:{S['phone_tel']}">{ICON['phone']} <b>{S['phone']}</b></a></div>
</div></section>
<section class="sec aud-sec"><div class="wrap">
  {sec_head("", "Who we help", "A renovation partner for every stage of home life", "Whatever stage your home is at, we have the right team and the right trade for it.", center=True)}
</div>
  <div class="aud-panels reveal">{aud}</div>
  <div class="wrap">{sec_cta(p.u("services/"), "Explore our services")}</div>
</section>
{why_section(p, cls="sec ab-why2", photo_right=False)}"""
    write(p.path, head(p, "About Alz Carpentry | Local Melbourne Carpenters",
                       "Meet Alz Carpentry, a licensed and insured carpentry and renovation team based in Greensborough, servicing Melbourne's north and east.",
                       "about-us/") + header(p, "about") + body + footer(p, "Talk to Ali about your project"))


def page_reviews():
    p = Page("reviews/index.html", 1)
    body = page_hero(p, "Reviews", "What our clients say", f"{S['review_count']} Google reviews from local clients. Clients mention Ali's attention to detail, tidy work sites, quick quotes and fair pricing.", reviews=False) + "\n" + trust_bar("to-white") + f"""
<section class="sec sec-first reviews-all" data-initial="8"><div class="wrap"><div class="gr-grid">{review_cards(REVIEWS)}</div>
<div class="sec-foot gr-foot"><button class="gr-load" type="button">Load more reviews</button></div></div></section>
<section class="sec sec-beige"><div class="wrap split">
  <div class="reveal"><span class="idx mono">Client story</span><h2>Weatherboards &amp; windows replaced</h2>
  <blockquote class="pull">“{E(TESTIMONIAL[1])}”</blockquote><p><b>{TESTIMONIAL[0]}</b></p></div>
  {framed("https://images.unsplash.com/photo-1787094673073-2f2c9a413469?w=1600&q=80&auto=format&fit=crop", "Period weatherboard home", 1, right=True)}
</div></section>
"""
    write(p.path, head(p, "Reviews | ALZ Carpentry Melbourne",
                       "Read Google reviews from ALZ Carpentry clients across Melbourne: extensions, renovations, carports, decks and more.",
                       "reviews/") + header(p, "reviews") + body + footer(p, "Become our next happy client"))


def page_faqs():
    p = Page("faqs/index.html", 1)
    keys = [k for _, items in FAQ_GROUPS for k, _, _ in items]
    def gid(g):
        return "faq-" + re.sub(r"[^a-z0-9]+", "-", g.lower()).strip("-")
    chips = "".join(f'<a href="#{gid(g)}">{E(g)} <span>{len(items)}</span></a>' for g, items in FAQ_GROUPS)
    groups = "".join(f"""<div class="faq-group faq-block reveal" id="{gid(g)}">
  <div class="faq-block-head"><span class="faq-block-num mono">{i + 1:02d}</span><h2>{E(g)}</h2><span class="faq-block-count">{len(items)} questions</span></div>
  <div class="faq-list">{faq_details([k for k, _, _ in items])}</div></div>""" for i, (g, items) in enumerate(FAQ_GROUPS))
    body = page_hero(p, "FAQs", "Frequently asked questions", "Straight answers about decks, extensions, renovations, flooring, permits, insurance and quotes. Can't see yours? Call Ali.") + f"""
<section class="sec sec-white faq-sec"><div class="wrap faq-one">
  <div class="faq-jump reveal"><span class="mono">Jump to a topic</span><nav aria-label="FAQ topics">{chips}</nav></div>
  {groups}
  <div class="faq-more reveal"><div><b>Can't see your question?</b><p>Ali is happy to talk it through. Call for straight advice and a free on-site quote.</p></div>
  <a class="btn btn-primary" href="tel:{S['phone_tel']}">{ICON['phone']} {S['phone']}</a></div>
</div></section>"""
    write(p.path, head(p, "FAQs | ALZ Carpentry Melbourne",
                       "Answers to common questions about decks, extensions, renovations, timber flooring, permits, insurance, warranties and quotes from ALZ Carpentry.",
                       "faqs/", [faq_ld(keys)]) + header(p) + body + footer(p))


def page_areas():
    p = Page("service-areas/index.html", 1)
    prim = "".join(area_btn(a, a == "Greensborough") for a in AREAS_PRIMARY)
    sec = "".join(area_btn(a) for a in AREAS_SECONDARY)
    also = "".join(area_btn(a) for a in AREAS_ALSO)
    body = page_hero(p, "Service areas", "Melbourne's north &amp; north-east", f"Based in {S['suburb']}. Most of our projects are a short drive from home, which means faster quotes, quicker call-backs and a crew that's on site on time.") + f"""
<section class="sec sec-first"><div class="wrap areas-grid">
  <div class="reveal">
    <span class="idx mono">Core area</span><h2>North &amp; north-east</h2>
    <p class="area-hint mono">Tap a suburb to see it on the map</p><div class="area-chips">{prim}</div>
    <span class="idx mono" style="margin-top:36px">Also servicing</span><div class="area-chips light">{sec}{also}</div>
    <p class="muted">Outside these areas? Projects further afield are considered case by case, so give Ali a call.</p>
  </div>
  {area_map(tall=True)}
</div></section>
"""
    write(p.path, head(p, "Service Areas | Carpenters Greensborough, Eltham, Doncaster | ALZ Carpentry",
                       "ALZ Carpentry services Greensborough, Eltham, Diamond Creek, Watsonia, Bundoora, Montmorency, Rosanna, Macleod, Reservoir, Preston, Doncaster, Templestowe and Lower Plenty.",
                       "service-areas/") + header(p, "areas") + body + footer(p))


def page_contact():
    p = Page("contact/index.html", 1)
    hours = "<br>".join(f"{d}: {h}" for d, h in S["hours"])
    body = page_hero(p, "Contact / Request a Quote", "Let's talk about your project", "Call Ali, send an email or fill in the form. We'll be in touch within one business day.", btns=contact_rows(), reviews=False, rating=False)
    write(p.path, head(p, "Contact ALZ Carpentry | Free Quotes | Greensborough VIC",
                       "Call Ali on 0403 302 608 or request a free quote online. ALZ Carpentry, 14 St Helena Rd, Greensborough VIC 3088.",
                       "contact/") + header(p, "contact") + body + footer(p, None))


def page_thanks():
    p = Page("thank-you/index.html", 1)
    body = page_hero(p, "Thank you", "Thanks, we've got your request", "Ali will be in touch within one business day to talk about your project. If it's urgent, give him a call now.", form=False)
    write(p.path, head(p, "Thank You | ALZ Carpentry", "Thanks for your enquiry.", "thank-you/").replace(
        '<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"') + header(p) + body + footer(p, None))


def page_404():
    p = Page("404.html", 0)
    body = page_hero(p, "Not found", "Page not found", "That page has moved or doesn't exist. Try our services, or just give Ali a call.", form=False)
    out = head(p, "Page Not Found | ALZ Carpentry", "Page not found.", "404.html") + header(p) + body + footer(p, None)
    out = out.replace('href="./', 'href="/').replace('src="./', 'src="/').replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
    for prefix in ("services/", "projects/", "about-us/", "reviews/", "faqs/", "service-areas/", "contact/", "blog/"):
        out = out.replace(f'href="{prefix}', f'href="/{prefix}')
    write("404.html", out)


def redirect(path, target_rel, depth):
    url = ("../" * depth) + target_rel
    html_doc = f"""<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>Moved | ALZ Carpentry</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{S['domain']}/{target_rel}">
<meta http-equiv="refresh" content="0; url={url}"><script>location.replace({json.dumps(url)} + location.hash.replace(/^#$/, ''));</script></head>
<body><p>This page has moved: <a href="{url}">continue</a>.</p></body></html>"""
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html_doc)


def redirects():
    redirect("about/index.html", "about-us/", 1)
    redirect("gallery/index.html", "projects/", 1)
    redirect("services/carpentry/index.html", "services/carpentry-framing/", 2)
    for c, g in CHILD_OF.items():
        redirect(f"services/{c}/index.html", f"services/{g}/#{c}", 2)


def read_mins(post):
    words = sum(len((d if isinstance(d, str) else " ".join(d)).split()) for _, d in post["body"])
    return max(2, round(words / 200))


def blog_cards(p, posts):
    return "".join(f"""<a class="blog-card reveal" href="{p.u('blog/' + b['slug'] + '/')}">
  <div class="blog-img"><img src="{p.u('assets/img/' + b['img'])}" alt="" loading="lazy"><span class="blog-cat">{E(b['category'])}</span></div>
  <div class="blog-body"><span class="mono">{read_mins(b)} min read</span><h3>{E(b['title'])}</h3><p>{E(b['excerpt'])}</p><span class="link-arrow">Read article {ICON['arrow']}</span></div></a>""" for b in posts)


def blog_block(kind, data):
    if kind == "h2":
        return f"<h2>{E(data)}</h2>"
    return block_html(kind, data)


def page_blog():
    p = Page("blog/index.html", 1)
    body = page_hero(p, "Blog", "Ideas, tips &amp; advice", "Practical advice from Ali and the ALZ team on extensions, renovations, flooring, bathrooms and carpentry, to help you plan your next project with confidence.", img=POSTS[0]['img']) + f"""
<section class="sec sec-first"><div class="wrap"><div class="blog-grid">{blog_cards(p, POSTS)}</div></div></section>
"""
    write(p.path, head(p, "Blog | Renovation & Carpentry Advice | ALZ Carpentry Melbourne",
                       "Practical advice on home extensions, renovations, timber flooring, bathrooms and carpentry from ALZ Carpentry, Greensborough.",
                       "blog/") + header(p, "blog") + body + footer(p, "Got a project in mind?"))


def page_post(b):
    p = Page(f"blog/{b['slug']}/index.html", 2)
    svc = SVC[b["service"]]
    prose = "".join(blog_block(k, d) for k, d in b["body"])
    others = [x for x in POSTS if x is not b][:3]
    art_ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": b["title"], "description": b["excerpt"],
              "image": b['img'] if b['img'].startswith('http') else f"{S['domain']}/assets/img/{b['img']}", "author": {"@type": "Organization", "name": S["name"]},
              "publisher": {"@type": "Organization", "name": S["name"]}, "mainEntityOfPage": f"{S['domain']}/blog/{b['slug']}/"}
    crumbs = f'<nav class="crumbs mono" aria-label="Breadcrumb"><a href="{p.u('')}">Home</a> / <a href="{p.u('blog/')}">Blog</a> / <span>{E(b['category'])}</span></nav><span class="post-meta"><span class="blog-cat">{E(b['category'])}</span><span class="mono">{read_mins(b)} min read · By ALZ Carpentry</span></span>'
    body = form_hero(p, crumbs, E(b['title']), E(b['excerpt']), b['img'], default=svc['name'] if not svc.get('group') else '') + "\n" + intro_strip(p) + f"""
<section class="sec sec-first"><div class="wrap content-grid">
  <article class="prose post reveal">
    {framed(p.u('assets/img/' + b['img']), E(b['title']), 0, cls="post-frame", loading='fetchpriority="high"')}
    {prose}
    <div class="post-cta"><div><b>Planning a project?</b><span>Get a free, fixed quote from Ali.</span></div><a class="btn btn-primary" href="{p.u('contact/')}">Get a quote {ICON['arrow']}</a></div>
  </article>
  <aside class="sidebar">
    <a class="side-svc" href="{svc_url(p, svc)}"><img src="{p.u('assets/img/' + svc['img'])}" alt="" loading="lazy"><span><small class="mono">Related service</small><b>{E(nm(svc))}</b></span></a>
    {side_services(p).split('</div>', 1)[1]}
  </aside>
</div></section>
<section class="sec sec-grey"><div class="wrap">
  {sec_head("", "Keep reading", "More from the blog", "")}
  <div class="blog-grid">{blog_cards(p, others)}</div>
  {sec_cta(p.u('blog/'), "View all articles")}
</div></section>"""
    write(p.path, head(p, f"{b['title']} | ALZ Carpentry", b["excerpt"], f"blog/{b['slug']}/", [art_ld], og_img="assets/img/" + b["img"])
          + header(p, "blog") + body + footer(p))


def sitemap():
    urls = ["", "about-us/", "services/"] + [f"services/{s['slug']}/" for s in PAGES] + ["projects/", "service-areas/", "faqs/", "blog/"] + [f"blog/{b['slug']}/" for b in POSTS] + ["reviews/", "contact/"]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{S['domain']}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {S['domain']}/sitemap.xml\n")


if __name__ == "__main__":
    page_home()
    page_services()
    for s in PAGES:
        page_service(s)
    redirects()
    page_blog()
    for b in POSTS:
        page_post(b)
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
