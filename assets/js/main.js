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

  // Reveal on scroll
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
