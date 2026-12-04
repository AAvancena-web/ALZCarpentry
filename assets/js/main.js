// ALZ Carpentry — small progressive enhancements (no dependencies)
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hoverable = window.matchMedia('(hover: hover) and (min-width: 961px)').matches;

  // Mobile banners: size the photo to the text area so it isn't blown up behind the quote form
  function sizeHeroImg() {
    document.querySelectorAll('.hero.hero-photo').forEach(function (h) {
      var copy = h.querySelector('.hero-copy');
      if (!copy) return;
      if (window.innerWidth <= 760) {
        var hr = h.getBoundingClientRect(), cr = copy.getBoundingClientRect();
        h.style.setProperty('--hero-img-h', Math.round(cr.bottom - hr.top + 90) + 'px');
      } else h.style.removeProperty('--hero-img-h');
    });
  }
  sizeHeroImg(); window.addEventListener('resize', sizeHeroImg); window.addEventListener('load', sizeHeroImg);

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle'), nav = document.querySelector('.nav');
  if (toggle && nav) toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.classList.toggle('menu-open', open);
  });

  // Services dropdown
  document.querySelectorAll('.dd').forEach(function (dd) {
    var btn = dd.querySelector('.dd-chev');
    function toggle(e) {
      e.preventDefault(); e.stopPropagation();
      var open = !dd.classList.contains('open');
      dd.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    btn.addEventListener('click', toggle);
    btn.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') toggle(e); });
    if (hoverable) {
      dd.addEventListener('mouseenter', function () { dd.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); });
      dd.addEventListener('mouseleave', function () { dd.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); });
    }
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.dd.open').forEach(function (dd) { if (!dd.contains(e.target)) dd.classList.remove('open'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.dd.open').forEach(function (dd) { dd.classList.remove('open'); });
  });

  // Forms: preselect service, send redirect back to wherever the site is hosted
  document.querySelectorAll('select[data-default]').forEach(function (s) { var v = s.getAttribute('data-default'); if (v) s.value = v; });
  document.querySelectorAll('input[name="_next"][data-rel]').forEach(function (i) { i.value = new URL(i.getAttribute('data-rel'), location.href).href; });

  // Hero: slow crossfade between the main-service photos
  var slides = document.querySelectorAll('.hero-slides img'), cap = document.querySelector('.hm-cap');
  if (slides.length > 1 && !reduce) {
    var cur = 0;
    window.addEventListener('load', function () { slides.forEach(function (s) { s.loading = 'eager'; }); });
    setInterval(function () {
      if (document.hidden) return;
      slides[cur].classList.remove('active');
      cur = (cur + 1) % slides.length;
      slides[cur].classList.add('active');
      if (cap) cap.textContent = slides[cur].getAttribute('data-cap');
    }, 6000);
  }

  // Review cards: show "Read more" only when the text is clamped
  document.querySelectorAll('.gr').forEach(function (card) {
    var txt = card.querySelector('.gr-text'), btn = card.querySelector('.gr-more');
    if (txt && btn && txt.scrollHeight > txt.clientHeight + 2) {
      btn.hidden = false;
      btn.addEventListener('click', function () { var o = card.classList.toggle('open'); btn.textContent = o ? 'Show less' : 'Read more'; });
    }
  });

  // How it works: light the steps up 1 -> 4, then keep cycling gently
  var track = document.querySelector('.how-track');
  if (track) {
    var hsteps = track.querySelectorAll('.how-step'), n = hsteps.length, line = track.querySelector('.how-line');
    function sizeLine() {
      if (!line) return;
      if (window.innerWidth <= 960) {
        var icos = track.querySelectorAll('.how-ico'), tr = track.getBoundingClientRect();
        var a = icos[0].getBoundingClientRect(), z = icos[icos.length - 1].getBoundingClientRect();
        line.style.top = (a.top + a.height / 2 - tr.top) + 'px';
        line.style.height = (z.top - a.top) + 'px'; line.style.bottom = 'auto';
      } else { line.style.top = ''; line.style.height = ''; line.style.bottom = ''; }
    }
    sizeLine(); window.addEventListener('resize', sizeLine); window.addEventListener('load', sizeLine);
    function setStep(k) {
      hsteps.forEach(function (s, i) { s.classList.toggle('done', i <= k); s.classList.toggle('active', i === k); });
      if (line) line.style.setProperty('--prog', n > 1 ? Math.max(0, k) / (n - 1) : 1);
    }
    if (reduce || window.innerWidth <= 760) { setStep(n - 1); hsteps.forEach(function (s) { s.classList.remove('active'); }); }
    else {
      var k = -1, timer = null, hovering = false;
      function tick() {
        if (hovering || document.hidden) return;
        k = k >= n - 1 ? 0 : k + 1;
        if (k === 0) { setStep(-1); setTimeout(function () { setStep(0); }, 450); } else setStep(k);
      }
      if (window.innerWidth > 760) hsteps.forEach(function (s, i) {
        s.addEventListener('mouseenter', function () { hovering = true; k = i; setStep(i); });
        s.addEventListener('mouseleave', function () { hovering = false; });
      });
      var started = false;
      var hio = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting && !started) { started = true; tick(); timer = setInterval(tick, 1600); } });
      }, { threshold: 0.35 });
      hio.observe(track);
    }
  }

  // Service areas: clicking a suburb re-centres the map on it
  var amap = document.querySelector('.area-map');
  if (amap) {
    var frame = amap.querySelector('iframe'), label = amap.querySelector('.ml-text');
    var btns = document.querySelectorAll('.area-btn');
    frame.addEventListener('load', function () { amap.classList.remove('loading'); });
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var area = b.getAttribute('data-area');
        btns.forEach(function (x) { var on = x === b; x.classList.toggle('active', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        amap.classList.add('loading');
        frame.src = 'https://www.google.com/maps?q=' + encodeURIComponent(area + ' VIC, Australia') + '&z=' + (area === 'Greensborough' ? 12 : 13) + '&output=embed';
        label.innerHTML = '<b>' + area + '</b> · ' + (area === 'Greensborough' ? 'ALZ Carpentry home base' : 'We service this area');
        if (window.innerWidth <= 960) amap.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      });
    });
  }

  // Reviews: show a few, "Read more reviews" reveals 4 more each time (desktop switches the carousel to a grid)
  document.querySelectorAll('.reviews-sec, .reviews-all').forEach(function (sec) {
    var cards = Array.prototype.slice.call(sec.querySelectorAll('.gr')), btn = sec.querySelector('.gr-load'), car = sec.querySelector('.gr-carousel');
    if (!btn) return;
    var shown = parseInt(sec.getAttribute('data-initial') || '4', 10);
    function apply() {
      cards.forEach(function (c, i) { c.classList.toggle('gr-off', i >= shown); });
      btn.hidden = shown >= cards.length;
      if (btn.parentNode) btn.parentNode.hidden = btn.hidden;
    }
    btn.addEventListener('click', function () {
      if (car) car.classList.add('gr-expanded');
      var first = cards[shown]; shown += 4; apply();
      if (first) { first.classList.add('in', 'visible', 'is-in'); }
      cards.forEach(function (c) { c.classList.add('in', 'visible', 'is-in'); });
    });
    apply();
  });

  // Reviews carousel arrows
  document.querySelectorAll('.gr-carousel').forEach(function (c) {
    var track = c.querySelector('.gr-track'), prev = c.querySelector('.gr-prev'), next = c.querySelector('.gr-next');
    if (!prev || !next) return;
    function step() { var card = track.querySelector('.gr'); return card ? card.getBoundingClientRect().width + 20 : track.clientWidth; }
    function update() {
      prev.disabled = track.scrollLeft < 4;
      next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
    }
    prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
    track.addEventListener('scroll', function () { requestAnimationFrame(update); }, { passive: true });
    track.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') next.click(); if (e.key === 'ArrowLeft') prev.click(); });
    window.addEventListener('resize', update); update();
  });

  // Gallery filters (Projects page groups, and the home page grid with a photo limit)
  document.querySelectorAll('.filters').forEach(function (filters) {
    var gridId = filters.getAttribute('data-grid'), limit = parseInt(filters.getAttribute('data-limit') || '0', 10);
    var items = gridId ? document.querySelectorAll('#' + gridId + ' a') : document.querySelectorAll('.gallery a');
    function apply(cat) {
      var shown = 0;
      items.forEach(function (a) {
        var match = cat === 'all' || a.getAttribute('data-cat') === cat;
        var show = match && (!limit || shown < limit);
        if (show) shown++;
        a.classList.toggle('hide', !show);
      });
      if (!gridId) document.querySelectorAll('.g-group').forEach(function (h) {
        var g = h.nextElementSibling, any = g && g.querySelector('a:not(.hide)');
        h.classList.toggle('hide', !any); if (g) g.style.display = any ? '' : 'none';
      });
    }
    apply('all');
    filters.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      filters.querySelectorAll('button').forEach(function (x) { x.classList.toggle('active', x === b); });
      apply(b.getAttribute('data-filter'));
    });
  });

  // Lightbox for gallery + project mosaic
  var links = Array.prototype.slice.call(document.querySelectorAll('.gallery a, .mosaic a, .showcase a'));
  if (links.length) {
    var lb = document.createElement('div');
    lb.className = 'lightbox'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<button class="lb-close" aria-label="Close">×</button><button class="lb-prev" aria-label="Previous">‹</button><img alt=""><button class="lb-next" aria-label="Next">›</button><div class="lb-cap"></div>';
    document.body.appendChild(lb);
    var img = lb.querySelector('img'), lcap = lb.querySelector('.lb-cap'), idx = 0;
    function visible() { return links.filter(function (a) { return !a.classList.contains('hide'); }); }
    function show(i) { var v = visible(); idx = (i + v.length) % v.length; img.src = v[idx].getAttribute('href'); img.alt = v[idx].querySelector('img').alt; lcap.textContent = img.alt; }
    links.forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); lb.classList.add('open'); show(visible().indexOf(a)); }); });
    lb.querySelector('.lb-close').onclick = function () { lb.classList.remove('open'); };
    lb.querySelector('.lb-prev').onclick = function () { show(idx - 1); };
    lb.querySelector('.lb-next').onclick = function () { show(idx + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.classList.remove('open'); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') lb.classList.remove('open');
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  // Quiet reveal on scroll, lightly staggered within a group
  document.querySelectorAll('.svc-grid, .svc-grid-sm, .svc-grid12, .showcase, .why-list, .gr-grid, .steps-row, .aud-grid').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) { c.style.transitionDelay = Math.min(i * 90, 450) + 'ms'; });
  });
  var targets = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('in'); });
  }

  // Header border on scroll + back to top
  var header = document.querySelector('.site-header');
  var top = document.createElement('button');
  top.className = 'to-top'; top.type = 'button'; top.setAttribute('aria-label', 'Back to top');
  top.innerHTML = '<svg class="tt-ring" viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="23"/><circle class="tt-prog" cx="26" cy="26" r="23"/></svg><span class="tt-arrow">↑</span>';
  top.onclick = function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); };
  document.body.appendChild(top);
  var ticking = false, lastY = window.scrollY;
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 20);
    top.classList.toggle('show', y > 600);
    var hh = document.documentElement.scrollHeight - window.innerHeight;
    top.style.setProperty('--sp', hh > 0 ? Math.min(1, y / hh) : 0);
    if (y > lastY + 2) top.classList.add('down'); else if (y < lastY - 2) top.classList.remove('down');
    lastY = y;
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  onScroll();

  var yEl = document.getElementById('year'); if (yEl) yEl.textContent = new Date().getFullYear();
})();

/* "Also servicing" view more toggle */
document.querySelectorAll('.area-more').forEach(function (b) {
  var list = document.getElementById(b.getAttribute('aria-controls'));
  b.addEventListener('click', function () {
    var open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open);
    list.classList.toggle('chips-collapsed', !open);
    b.firstChild.nodeValue = (open ? b.dataset.less : b.dataset.more) + ' ';
  });
});
