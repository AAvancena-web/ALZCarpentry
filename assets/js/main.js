// ALZ Carpentry — small progressive enhancements (no dependencies)
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hoverable = window.matchMedia('(hover: hover) and (min-width: 961px)').matches;

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle'), nav = document.querySelector('.nav');
  if (toggle && nav) toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Services dropdown
  document.querySelectorAll('.dd').forEach(function (dd) {
    var btn = dd.querySelector('button');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = hoverable ? true : !dd.classList.contains('open');
      dd.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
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
    if (reduce) { setStep(n - 1); hsteps.forEach(function (s) { s.classList.remove('active'); }); }
    else {
      var k = -1, timer = null, hovering = false;
      function tick() {
        if (hovering || document.hidden) return;
        k = k >= n - 1 ? 0 : k + 1;
        if (k === 0) { setStep(-1); setTimeout(function () { setStep(0); }, 450); } else setStep(k);
      }
      hsteps.forEach(function (s, i) {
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

  // Reviews carousel arrows
  document.querySelectorAll('.gr-carousel').forEach(function (c) {
    var track = c.querySelector('.gr-track'), prev = c.querySelector('.gr-prev'), next = c.querySelector('.gr-next');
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

  // Section progress nav: dots on the right, one per section, highlights as you scroll
  if (window.matchMedia('(min-width: 1100px)').matches) {
    var secs = Array.prototype.filter.call(document.querySelectorAll('main > section'), function (s) {
      return s.querySelector('.idx') || s.classList.contains('hero') || s.classList.contains('page-hero');
    });
    if (secs.length > 3) {
      var toc = document.createElement('nav');
      toc.className = 'toc'; toc.setAttribute('aria-label', 'On this page');
      var links = secs.map(function (s, i) {
        if (!s.id) s.id = 'sec-' + i;
        var lab = s.querySelector('.idx'); var h = s.querySelector('h1, h2');
        var text = (s.classList.contains('hero') || s.classList.contains('page-hero')) ? 'Top' : (lab ? lab.textContent.trim() : (h ? h.textContent.trim() : 'Section'));
        var a = document.createElement('a');
        text = text.replace(/\b\w/g, function (c) { return c.toUpperCase(); }).replace('Faqs', 'FAQs').replace('Alz', 'ALZ');
        a.href = '#' + s.id; a.innerHTML = '<span class="toc-label">' + text + '</span><i></i>';
        a.addEventListener('click', function (e) { e.preventDefault(); s.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }); });
        toc.appendChild(a); return a;
      });
      document.body.appendChild(toc);
      var activeIdx = -1;
      function updateToc() {
        var mid = window.innerHeight * 0.45, idx = 0;
        secs.forEach(function (s, i) { if (s.getBoundingClientRect().top <= mid) idx = i; });
        if (idx !== activeIdx) {
          activeIdx = idx;
          links.forEach(function (a, i) { a.classList.toggle('active', i === idx); a.classList.toggle('past', i < idx); });
        }
        var sec = secs[idx], dark = sec && (sec.classList.contains('hero') || sec.classList.contains('how') || sec.classList.contains('final') || sec.classList.contains('page-hero') || sec.classList.contains('sec-showcase') || sec.classList.contains('cta-band'));
        toc.classList.toggle('on-dark', !!dark);
        toc.classList.toggle('show', window.scrollY > 300);
      }
      var idleT = null;
      window.addEventListener('scroll', function () {
        requestAnimationFrame(updateToc);
        toc.classList.add('expanded');
        clearTimeout(idleT); idleT = setTimeout(function () { if (!toc.matches(':hover')) toc.classList.remove('expanded'); }, 1800);
      }, { passive: true });
      toc.addEventListener('mouseenter', function () { toc.classList.add('expanded'); });
      toc.addEventListener('mouseleave', function () { clearTimeout(idleT); idleT = setTimeout(function () { toc.classList.remove('expanded'); }, 600); });
      updateToc();
    }
  }

  var yEl = document.getElementById('year'); if (yEl) yEl.textContent = new Date().getFullYear();
})();
