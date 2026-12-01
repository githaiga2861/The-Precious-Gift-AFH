/* Precious Gift Adult Family Home — public website interactions */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var heartMini = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.3C.9 8.2 3 4.5 6.6 4.5c2.1 0 3.9 1.2 5.4 3.2 1.5-2 3.3-3.2 5.4-3.2 3.6 0 5.7 3.7 4.2 7.2C19.5 16.4 12 21 12 21z"/></svg>';
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Split headings into words that rise in one after another */
  $$('[data-split]').forEach(function (el) {
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span'); w.className = 'w';
            var s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
            w.appendChild(s); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') { walk(n); }
      });
    })(el);
    el.classList.add('split');
  });

  /* Stagger groups */
  $$('[data-stagger]').forEach(function (p) {
    var step = parseFloat(p.getAttribute('data-stagger')) || 0.12;
    $$(':scope > [data-reveal]', p).forEach(function (c, k) {
      if (!c.style.getPropertyValue('--d')) c.style.setProperty('--d', (k * step).toFixed(2) + 's');
    });
  });

  /* Reveal on scroll (once) */
  var targets = $$('[data-reveal],[data-split],[data-draw],.step');
  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach(function (t) { t.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.14, rootMargin: '0px 0px -7% 0px' });
    targets.forEach(function (t) { io.observe(t); });
  }

  /* Count-up numbers */
  var counters = $$('[data-count]');
  if (counters.length && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target, end = parseFloat(el.getAttribute('data-count')), suf = el.getAttribute('data-suffix') || '', t0 = null;
        co.unobserve(el);
        if (reduce) { el.textContent = end + suf; return; }
        function tick(ts) {
          if (t0 === null) t0 = ts;
          var p = Math.min((ts - t0) / 1600, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
          el.textContent = v + suf;
          if (p < 1) requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { co.observe(c); });
  }

  /* Header state, progress bar, back-to-top ring, timeline line */
  var header = document.querySelector('.site-header');
  var totop = document.querySelector('.totop');
  var bar = document.querySelector('.progress');
  var tl = document.querySelector('.timeline');
  var tlLine = tl && tl.querySelector('.tl-line i');
  var ticking = false;
  function onScroll() {
    var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight, p = h > 0 ? y / h : 0;
    if (header) header.classList.toggle('scrolled', y > 30);
    if (bar) bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    if (totop) { totop.classList.toggle('show', y > 700); totop.style.setProperty('--sp', p.toFixed(3)); }
    if (tlLine) {
      var r = tl.getBoundingClientRect(), vh = window.innerHeight;
      var q = Math.min(Math.max((vh * 0.6 - r.top) / r.height, 0), 1);
      tlLine.style.setProperty('--p', q.toFixed(3));
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  if (totop) totop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* Dropdowns: click/tap support */
  $$('.has-drop > button').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var li = b.parentElement, open = !li.classList.contains('open');
      $$('.has-drop.open').forEach(function (o) { o.classList.remove('open'); o.firstElementChild.setAttribute('aria-expanded', 'false'); });
      li.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function () { $$('.has-drop.open').forEach(function (o) { o.classList.remove('open'); }); });

  /* Mobile drawer */
  var body = document.body;
  function setMenu(open) {
    body.classList.toggle('menu-open', open);
    var b = document.querySelector('.burger'); if (b) b.setAttribute('aria-expanded', open);
    document.documentElement.style.overflow = open ? 'hidden' : '';
  }
  $$('[data-menu-open]').forEach(function (b) { b.addEventListener('click', function () { setMenu(!body.classList.contains('menu-open')); }); });
  $$('[data-menu-close]').forEach(function (b) { b.addEventListener('click', function () { setMenu(false); }); });
  $$('.panel nav a').forEach(function (a, k) { a.style.transitionDelay = (0.1 + k * 0.045) + 's'; });

  /* Image fallback: soft blush gradient instead of a broken image */
  $$('img:not(.lb-img)').forEach(function (img) {
    img.addEventListener('error', function () {
      img.style.visibility = 'hidden';
      if (img.parentElement) img.parentElement.style.background = 'linear-gradient(135deg,#fbeaeb,#f7dcde)';
    }, { once: true });
  });

  /* Gallery lightbox with previous / next */
  var lb = document.querySelector('.lightbox');
  var items = $$('.g-item'), idx = 0, lbY = 0;
  function show(i) {
    idx = (i + items.length) % items.length;
    var im = items[idx].querySelector('img');
    lb.querySelector('.lb-img').src = im.currentSrc || im.src;
    lb.querySelector('.lb-img').alt = im.alt;
    lb.querySelector('figcaption').textContent = items[idx].getAttribute('data-caption') || im.alt;
  }
  function openLb(i) {
    show(i); lbY = window.scrollY;
    document.documentElement.classList.add('lb-lock'); lb.classList.add('open');
  }
  function closeLb() {
    if (!lb || !lb.classList.contains('open')) return;
    lb.classList.remove('open'); document.documentElement.classList.remove('lb-lock');
  }
  if (lb && items.length) {
    items.forEach(function (g, i) {
      g.addEventListener('click', function () { openLb(i); });
      g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openLb(i); } });
    });
    lb.querySelector('.prev').addEventListener('click', function (e) { e.stopPropagation(); show(idx - 1); });
    lb.querySelector('.next').addEventListener('click', function (e) { e.stopPropagation(); show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.closest('.lb-close')) closeLb(); });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { setMenu(false); closeLb(); }
    if (lb && lb.classList.contains('open')) { if (e.key === 'ArrowRight') show(idx + 1); if (e.key === 'ArrowLeft') show(idx - 1); }
  });

  /* ── Supabase: visitors can only ADD a tour request and READ public settings ── */
  var SB_URL = 'https://gahpknuytncgtvmzvipj.supabase.co';
  var SB_KEY = 'sb_publishable_TruCt22sBT6Uk7wsJKQRCg_zGtwi5CC';
  var OWNER_EMAIL = 'preciousgiftadultfamilyhome@gmail.com';
  function sb(path, opts) {
    opts = opts || {};
    opts.headers = Object.assign({ apikey: SB_KEY, Authorization: 'Bearer ' + SB_KEY, 'Content-Type': 'application/json' }, opts.headers || {});
    return fetch(SB_URL + '/rest/v1/' + path, opts);
  }
  var escH = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  /* Tour request form: saved to the back office + email alert; email app as last resort */
  var form = document.querySelector('#tour-form');
  if (form) {
    var started = Date.now();
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { var f = form.elements[n]; return f ? String(f.value || '').trim() : ''; };
      var name = v('name'), phone = v('phone'), email = v('email');
      var ok = form.querySelector('.form-ok'), btn = form.querySelector('button[type=submit]');
      if (!name || (!phone && !email)) { ok.textContent = 'Please enter your name and a phone number or email so we can reach you.'; ok.style.display = 'block'; return; }
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { ok.textContent = 'Please check your email address.'; ok.style.display = 'block'; return; }
      if (v('_honey') || Date.now() - started < 2500) { form.reset(); ok.textContent = 'Thank you! We\'ll be in touch soon.'; ok.style.display = 'block'; return; }
      var row = { name: name.slice(0, 120), phone: phone.slice(0, 40) || null, email: email.slice(0, 160) || null,
        inquiring_for: v('who').slice(0, 80) || null, interest: v('interest').slice(0, 80) || null,
        preferred_time: v('when').slice(0, 120) || null, message: v('message').slice(0, 4000) || null, page: location.pathname.slice(0, 120) };
      var mailData = { name: name, phone: phone, email: email, inquiring_for: v('who'), care_interest: v('interest'),
        preferred_tour_time: v('when'), message: v('message'),
        _subject: 'New tour request from ' + name + ' (website)', _template: 'table', _captcha: 'false' };
      var sendMail = function () {
        return fetch('https://formsubmit.co/ajax/' + OWNER_EMAIL, {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(mailData)
        }).then(function (r) { return r.json(); }).then(function (j) { if (!j || String(j.success) !== 'true') throw new Error('mail'); return true; });
      };
      btn.disabled = true; btn.style.opacity = '.7';
      var saved = sb('website_inquiries', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(row) })
        .then(function (r) { return r.ok; }).catch(function () { return false; });
      var mailed = sendMail().catch(function () { return false; });
      Promise.all([saved, mailed]).then(function (res) {
        if (!res[0] && !res[1]) throw new Error('not sent');
        form.reset();
        ok.innerHTML = '<b>Thank you, ' + escH(name.split(' ')[0]) + '!</b> Your request has reached our team. We\'ll call or email you soon to arrange your visit. For anything urgent, call (253) 217-8789.';
        ok.style.display = 'block';
      }).catch(function () {
        var lines = ['Name: ' + name, 'Phone: ' + phone, 'Email: ' + email, 'Inquiring for: ' + (v('who') || '-'),
          'Care interest: ' + (v('interest') || '-'), 'Preferred tour time: ' + (v('when') || '-'), '', v('message')];
        window.location.href = 'mailto:' + OWNER_EMAIL + '?subject=' + encodeURIComponent('Tour request from ' + name) + '&body=' + encodeURIComponent(lines.join('\n'));
        ok.textContent = 'Your email app has opened with your message ready. Press send there, or call us at (253) 217-8789.';
        ok.style.display = 'block';
      }).then(function () { btn.disabled = false; btn.style.opacity = ''; });
    });
  }

  /* Announcement bar + availability badge, managed from the back office */
  sb('website_settings?select=key,value').then(function (r) { return r.ok ? r.json() : []; }).then(function (rows) {
    var S = {}; (rows || []).forEach(function (x) { S[x.key] = x.value || ''; });
    if (S.announcement_enabled === 'true' && S.announcement_text) {
      var bar = document.createElement('div'); bar.className = 'announce'; bar.setAttribute('role', 'note');
      bar.innerHTML = '<div class="wrap"><span>' + heartMini + escH(S.announcement_text) + '</span><a href="' + (document.querySelector('a[href="contact"]') ? 'contact' : 'contact.html') + '">Contact us</a></div>';
      document.body.insertBefore(bar, document.body.firstChild);
    }
    var labels = { accepting: 'Now accepting new residents', limited: 'Limited availability, call us', waitlist: 'Currently full, join our waitlist' };
    var lab = labels[S.availability_status];
    $$('[data-avail]').forEach(function (el) {
      if (!lab) return;
      el.querySelector('span').textContent = lab;
      el.classList.add('is-' + S.availability_status); el.hidden = false;
    });
  }).catch(function () {});

  /* Hero slideshow */
  $$('[data-slides]').forEach(function (box) {
    var sl = $$('.slide', box), dt = $$('.dots i', box), k = 0;
    if (sl.length < 2 || reduce) return;
    setInterval(function () {
      sl[k].classList.remove('on'); if (dt[k]) dt[k].classList.remove('on');
      k = (k + 1) % sl.length;
      sl[k].classList.add('on'); if (dt[k]) dt[k].classList.add('on');
    }, 5000);
  });

  /* Keep the hero name on one line */
  function fitName() {
    $$('.hero-name').forEach(function (el) {
      el.style.fontSize = '';
      var size = parseFloat(getComputedStyle(el).fontSize), guard = 0;
      while (el.scrollWidth > el.clientWidth + 1 && guard++ < 40) { size -= 1; el.style.fontSize = size + 'px'; }
    });
  }
  fitName(); window.addEventListener('resize', fitName);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitName);

  $$('[data-year]').forEach(function (y) { y.textContent = new Date().getFullYear(); });
})();
