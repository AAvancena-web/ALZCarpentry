# ALZ Carpentry — alzcarpentrymelb.com.au

Static website for ALZ Carpentry (Greensborough VIC). Plain HTML/CSS/JS, no build tools needed to host it.

## Structure
- `index.html`, `about/`, `services/`, `gallery/`, `reviews/`, `faqs/`, `service-areas/`, `contact/`, `thank-you/`, `404.html` — generated pages
- `assets/css/style.css`, `assets/js/main.js` — styles and small scripts (menu, gallery filter + lightbox)
- `assets/img/` — logo, homepage, service banner and project gallery images (from the client's Drive folder)
- `_src/content.py` — **all copy and data** (services, FAQs, reviews, suburbs, contact details)
- `_src/build.py` — page templates/generator; run `python3 _src/build.py` after editing `content.py`
- `_src/icons.py` — inline SVG icons

## Before going live
- **Quote forms** post to FormSubmit (`SITE["form_action"]` in `_src/content.py`). The first enquiry triggers a one-off activation email to alzcarpentry187@gmail.com; click it once. Swap for another handler if preferred.
- **Live Google reviews**: paste the Trustindex embed script into the `ti-widget-slot` div (see `reviews_section` in `build.py`) if you want the live feed alongside the built-in review cards.
- Add the licence number to `CREDENTIALS["licence_no"]` in `_src/content.py` once Ali confirms it; it then shows in the "Protected From Start to Finish" block.
- Point `www.alzcarpentrymelb.com.au` at the host (GitHub Pages: Settings → Pages → deploy from `main`, root; add the custom domain).
