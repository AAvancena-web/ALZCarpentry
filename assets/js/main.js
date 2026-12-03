// ALZ Carpentry — small progressive enhancements (no dependencies)
(function () {
  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Services dropdown (click + keyboard; hover on desktop)
  document.querySelectorAll('.dd').forEach(function (dd) {
    var btn = dd.querySelector('button');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var hoverable = window.matchMedia('(hover: hover) and (min-width: 961px)').matches;
      var open = hoverable ? dd.classList.add('open') || true : dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    if (window.matchMedia('(hover: hover) and (min-width: 961px)').matches) {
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

  // Pre-select service in quote forms when the page declares one
  document.querySelectorAll('select[data-default]').forEach(function (s) {
    var v = s.getAttribute('data-default');
    if (v) s.value = v;
  });

  // Send form redirects back to wherever the site is hosted (custom domain or GitHub Pages)
  document.querySelectorAll('input[name="_next"][data-rel]').forEach(function (i) {
    i.value = new URL(i.getAttribute('data-rel'), location.href).href;
  });

  // Gallery filters
  var filters = document.querySelector('.filters');
  if (filters) {
    filters.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      filters.querySelectorAll('button').forEach(function (x) { x.classList.toggle('active', x === b); });
      var cat = b.getAttribute('data-filter');
      document.querySelectorAll('.gallery a').forEach(function (a) {
        a.classList.toggle('hide', cat !== 'all' && a.getAttribute('data-cat') !== cat);
      });
    });
  }

  // Lightbox
  var links = Array.prototype.slice.call(document.querySelectorAll('.gallery a'));
  if (links.length) {
    var lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<button class="lb-close" aria-label="Close">×</button><button class="lb-prev" aria-label="Previous">‹</button><img alt=""><button class="lb-next" aria-label="Next">›</button><div class="lb-cap"></div>';
    document.body.appendChild(lb);
    var img = lb.querySelector('img'), cap = lb.querySelector('.lb-cap'), idx = 0;
    function visible() { return links.filter(function (a) { return !a.classList.contains('hide'); }); }
    function show(i) {
      var v = visible(); if (!v.length) return;
      idx = (i + v.length) % v.length;
      img.src = v[idx].getAttribute('href');
      img.alt = v[idx].querySelector('img').alt;
      cap.textContent = img.alt;
    }
    links.forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        lb.classList.add('open');
        show(visible().indexOf(a));
      });
    });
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

  // Stagger delays for grouped children
  document.querySelectorAll('.stagger').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) { c.style.transitionDelay = Math.min(i * 70, 700) + 'ms'; });
  });
  document.querySelectorAll('.feature-grid, .reviews, .values, .stats-grid, .process-grid').forEach(function (g) {
    var k = 0;
    Array.prototype.forEach.call(g.children, function (c) { if (c.classList.contains('reveal')) { c.style.transitionDelay = (k++ * 110) + 'ms'; } });
  });

  // Count-up numbers
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function countUp(el) {
    if (reduce || el.dataset.done) return;
    el.dataset.done = '1';
    var end = parseInt(el.getAttribute('data-count'), 10), t0 = null, dur = 1600;
    function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min((ts - t0) / dur, 1), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(end * e);
      if (k < 1) requestAnimationFrame(step);
    }
    el.textContent = '0';
    requestAnimationFrame(step);
  }

  // Reveal on scroll
  var targets = document.querySelectorAll('.reveal, .stagger, .process-grid, [data-count]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        if (en.target.hasAttribute('data-count')) countUp(en.target);
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('in'); });
  }

  // Header shrink, scroll progress, back-to-top
  var header = document.querySelector('.site-header');
  var top = document.createElement('button');
  top.className = 'to-top'; top.type = 'button'; top.setAttribute('aria-label', 'Back to top'); top.innerHTML = '↑';
  top.onclick = function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); };
  document.body.appendChild(top);
  var ticking = false;
  function onScroll() {
    var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight;
    if (header) {
      header.classList.toggle('scrolled', y > 40);
      header.style.setProperty('--p', h > 0 ? (y / h).toFixed(4) : 0);
    }
    top.classList.toggle('show', y > 900);
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  onScroll();

  // Subtle 3D tilt on cards (desktop pointers only)
  if (!reduce && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.feature-card, .g-summary').forEach(function (card) {
      card.addEventListener('mousemove', function (e) {
        var r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        card.style.transform = 'translateY(-8px) perspective(900px) rotateY(' + (x * 5) + 'deg) rotateX(' + (-y * 5) + 'deg)';
      });
      card.addEventListener('mouseleave', function () { card.style.transform = ''; });
    });
  }

  // Banner slideshow: images, headline word and service tabs move together
  var hero = document.querySelector('.hero');
  var slides = hero ? hero.querySelectorAll('.hero-slides img') : [];
  if (slides.length > 1) {
    var words = hero.querySelectorAll('.rotator span'), tabs = hero.querySelectorAll('.htab');
    var cur = 0, DUR = 6000, timer = null, motionOk = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    hero.style.setProperty('--slide', DUR + 'ms');
    function go(n) {
      if (n === cur) return;
      var prev = cur; cur = (n + slides.length) % slides.length;
      slides[prev].classList.remove('active'); slides[cur].classList.add('active');
      if (slides[cur].loading === 'lazy') slides[cur].loading = 'eager';
      words[prev].classList.remove('active'); words[prev].classList.add('out');
      setTimeout(function () { words[prev].classList.remove('out'); }, 800);
      words[cur].classList.add('active');
      tabs.forEach(function (t, i) {
        t.classList.toggle('active', i === cur);
        var bar = t.querySelector('.bar span'); if (bar) { bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = ''; }
      });
    }
    function start() { stop(); if (motionOk) timer = setInterval(function () { go(cur + 1); }, DUR); }
    function stop() { if (timer) clearInterval(timer); timer = null; }
    // warm the other slides after first paint
    window.addEventListener('load', function () { slides.forEach(function (s) { s.loading = 'eager'; }); });
    tabs.forEach(function (t, i) {
      t.addEventListener('mouseenter', function () { go(i); stop(); hero.classList.add('paused'); });
      t.addEventListener('focus', function () { go(i); stop(); });
    });
    var tabWrap = hero.querySelector('.hero-tabs');
    if (tabWrap) tabWrap.addEventListener('mouseleave', function () { hero.classList.remove('paused'); start(); });
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
    start();
  }

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
