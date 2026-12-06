const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Language: Dutch source, English from i18n/en.json (window.EN). Runs before any text gets split into spans.
const LANG = (() => { try { return localStorage.lang === 'en' ? 'en' : 'nl'; } catch (e) { return 'nl'; } })();
const norm = (s) => s.replace(/\u00ad/g, '').replace(/\s+/g, ' ').trim();
const T = (s) => (LANG === 'en' && window.EN && EN[norm(s)]) || s;
if (LANG === 'en' && window.EN) {
  document.documentElement.lang = 'en';
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement.closest('script,style,svg,.notranslate') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const nodes = [];
  while (w.nextNode()) nodes.push(w.currentNode);
  nodes.forEach((n) => {
    const k = norm(n.textContent);
    if (k && EN[k]) n.textContent = n.textContent.match(/^\s*/)[0] + EN[k] + n.textContent.match(/\s*$/)[0];
  });
  $$('[alt],[aria-label],[title]').forEach((el) => ['alt', 'aria-label', 'title'].forEach((a) => {
    const v = el.getAttribute(a);
    if (v && EN[norm(v)]) el.setAttribute(a, EN[norm(v)]);
  }));
  document.title = T(document.title);
  const md = document.querySelector('meta[name=description]');
  if (md) md.content = T(md.content);
}
document.documentElement.classList.remove('tr-wait');
// Language globe: click spins the globe and opens the country menu
$$('[data-lang]').forEach((w) => {
  const btn = w.querySelector('.lang');
  const open = (v) => { w.classList.toggle('open', v); btn.setAttribute('aria-expanded', v); };
  w.querySelectorAll('[data-set]').forEach((o) => {
    o.setAttribute('aria-checked', o.dataset.set === LANG);
    o.addEventListener('click', () => {
      if (o.dataset.set === LANG) return open(false);
      try { localStorage.lang = o.dataset.set; } catch (e) {}
      location.reload();
    });
  });
  btn.addEventListener('click', (e) => { e.stopPropagation(); open(!w.classList.contains('open')); });
  document.addEventListener('click', (e) => { if (!w.contains(e.target)) open(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') open(false); });
});

// Mobile menu
const burger = document.querySelector('.burger');
burger.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  burger.setAttribute('aria-expanded', open);
});

// Nav turns dark while a [data-dark] block sits under it
const nav = document.querySelector('.nav');
const under = new Set();
const navIO = new IntersectionObserver((es) => {
  es.forEach((e) => (e.isIntersecting ? under.add(e.target) : under.delete(e.target)));
  nav.classList.toggle('on-dark', under.size > 0);
}, { rootMargin: '-40px 0px -' + (innerHeight - 42) + 'px 0px' });
$$('[data-dark]').forEach((el) => navIO.observe(el));

// Solid bar once the page has scrolled past the top (sentinel, no scroll listener)
const sentinel = document.createElement('div');
sentinel.style.cssText = 'position:absolute;top:0;height:40px;width:1px';
document.body.prepend(sentinel);
new IntersectionObserver(([e]) => nav.classList.toggle('stuck', !e.isIntersecting)).observe(sentinel);

// Hide the bar while scrolling down, bring it back on any scroll up
let lastY = scrollY, ticking = false;
addEventListener('scroll', () => {
  if (ticking) return;
  ticking = true;
  requestAnimationFrame(() => {
    const y = scrollY, d = y - lastY;
    if (Math.abs(d) > 6) {
      nav.classList.toggle('hide', d > 0 && y > 140 && !document.body.classList.contains('menu-open'));
      lastY = y;
    }
    ticking = false;
  });
}, { passive: true });

// Contact quick check: tick what you recognise, ring + verdict update
$$('[data-quiz]').forEach((q) => {
  const opts = $$('.opt', q), ring = q.querySelector('.val'), score = q.querySelector('[data-score]'), verdict = q.querySelector('[data-verdict]');
  const msg = ['Tik aan wat je herkent.',
    'Eén signaal. Vaak het topje van de ijsberg.',
    'Twee signalen. Daar ligt waarschijnlijk omzet op tafel.',
    'Drie signalen. Tijd om het scherp in beeld te brengen.',
    'Vier signalen. Een kennismaking is de moeite waard.',
    'Alle vijf. Laten we het onderzoeken.'];
  opts.forEach((o) => o.addEventListener('click', () => {
    o.setAttribute('aria-pressed', o.getAttribute('aria-pressed') !== 'true');
    const n = opts.filter((x) => x.getAttribute('aria-pressed') === 'true').length;
    score.textContent = n;
    ring.style.strokeDashoffset = 100 - n * 20;
    verdict.textContent = T(msg[n]);
  }));
});

// Headline word-by-word blur-in
$$('[data-split]').forEach((h) => {
  let i = 0;
  const walk = (node) => [...node.childNodes].forEach((n) => {
    if (n.nodeType === 3) {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach((w) => {
        if (!w.trim()) return frag.append(w);
        const s = document.createElement('span');
        s.className = 'wd'; s.textContent = w; s.style.animationDelay = (0.15 + i++ * 0.08) + 's';
        frag.append(s);
      });
      n.replaceWith(frag);
    } else walk(n);
  });
  if (!reduce) walk(h);
});

// Statement: words fill in once visible
$$('[data-words]').forEach((p) => {
  const b = p.querySelector('b');
  [...p.childNodes].filter((n) => n.nodeType === 3).forEach((n) => {
    const frag = document.createDocumentFragment();
    n.textContent.split(/(\s+)/).forEach((w) => {
      if (!w.trim()) return frag.append(w);
      const s = document.createElement('span'); s.className = 'w'; s.textContent = w; frag.append(s);
    });
    n.replaceWith(frag);
  });
  p.classList.add('rv');
  p.dataset.b = b ? 1 : 0;
});

// Reveal on scroll (+ count-up, statement fill)
const io = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  const el = e.target;
  el.classList.add('in');
  io.unobserve(el);
  $$('.w', el).forEach((w, i) => setTimeout(() => w.classList.add('on'), reduce ? 0 : 40 * i));
}), { rootMargin: '0px 0px -10% 0px' });
$$('.rv').forEach((el, i) => { el.style.transitionDelay = (i % 3) * 80 + 'ms'; io.observe(el); });

$$('[data-count]').forEach((el) => {
  const end = +el.dataset.count;
  if (reduce) return;
  const t0 = performance.now() + 600;
  const tick = (t) => {
    const p = Math.min(1, Math.max(0, (t - t0) / 1600));
    el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
    if (p < 1) requestAnimationFrame(tick);
  };
  el.textContent = '0';
  requestAnimationFrame(tick);
});

// Live feed cards: items light up one by one, then loop
$$('[data-feed]').forEach((f) => {
  const items = $$('li', f);
  if (reduce) return items.forEach((li) => li.classList.add('on'));
  let n = 0;
  const step = () => {
    if (n === items.length) { items.forEach((li) => li.classList.remove('on')); n = 0; return setTimeout(step, 700); }
    items[n++].classList.add('on');
    setTimeout(step, n === items.length ? 2600 : 900);
  };
  setTimeout(step, 800);
});

// Tabs with progress fill (auto-advance on animationend), pause, prev/next
$$('.tabwrap').forEach((w) => {
  const tabs = $$('.tab', w), slides = $$('.slide', w), cur = w.querySelector('[data-cur]');
  let i = 0;
  const go = (n) => {
    i = (n + tabs.length) % tabs.length;
    tabs.forEach((t, k) => { t.classList.toggle('on', k === i); t.setAttribute('aria-selected', k === i); });
    slides.forEach((s, k) => s.classList.toggle('on', k === i));
    cur.textContent = String(i + 1).padStart(2, '0');
  };
  tabs.forEach((t, k) => {
    t.addEventListener('click', () => go(k));
    t.addEventListener('animationend', () => go(i + 1));
  });
  w.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
  w.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
  const pb = w.querySelector('[data-pause]');
  pb.addEventListener('click', () => {
    const p = w.classList.toggle('paused');
    pb.innerHTML = `<i class="ph ph-${p ? 'play' : 'pause'}" aria-hidden="true"></i>`;
    pb.setAttribute('aria-label', T(p ? 'Afspelen' : 'Pauzeren'));
  });
  // swipe between slides on touch screens
  let x0 = null;
  const sl = w.querySelector('.slides');
  sl.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  sl.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - x0;
    if (x0 !== null && Math.abs(dx) > 45) go(i + (dx < 0 ? 1 : -1));
    x0 = null;
  });
  if (reduce) w.classList.add('paused');
});

// Hero story: 01 scan (tangle + issues) -> 02 regie (clear path, milestones) -> 03 resultaat (bars), loops
document.querySelectorAll('[data-story]').forEach(st => {
  const road = st.querySelector('[data-road]'), runner = st.querySelector('.runner'), stage = st.querySelector('.stage');
  const L = road.getTotalLength();
  // place milestone labels on the path
  st.querySelectorAll('.node').forEach(n => {
    const p = road.getPointAtLength(L * +n.dataset.at);
    n.style.left = (p.x / 460 * 100) + '%'; n.style.top = (p.y / 250 * 100) + '%';
  });
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) { st.dataset.act = 3; runner.setAttribute('cx', 440); runner.setAttribute('cy', 30); return; }
  const ACT = 4600; let act = 0, t0 = 0, visible = true;
  const go = a => { act = a; st.dataset.act = a; t0 = performance.now(); };
  const tick = now => {
    if (visible && act) {
      const k = Math.min(1, (now - t0) / 2400), e = 1 - Math.pow(1 - k, 3);
      const p = road.getPointAtLength(L * (act === 1 ? 0 : act === 2 ? e : 1));
      runner.setAttribute('cx', p.x); runner.setAttribute('cy', p.y);
      if (now - t0 > ACT) {
        if (act < 3) go(act + 1);
        else { st.classList.add('reset'); delete st.dataset.act; act = 0; setTimeout(() => { st.classList.remove('reset'); go(1); }, 500); }
      }
    }
    requestAnimationFrame(tick);
  };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible && !act) go(1); }).observe(stage);
  requestAnimationFrame(tick);
});

// Before/after card: auto-flips Nu <-> Na Clearpath while visible; a click takes over
document.querySelectorAll('[data-swap]').forEach(card => {
  const btns = card.querySelectorAll('[data-to]');
  const set = v => { card.dataset.state = v; btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.to === v)); };
  let timer = 0;
  const stop = () => { clearInterval(timer); timer = 0; };
  btns.forEach(b => b.addEventListener('click', () => { stop(); manual = true; set(b.dataset.to); }));
  let manual = false;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  new IntersectionObserver(([e]) => {
    if (e.isIntersecting && !manual && !timer) timer = setInterval(() => set(card.dataset.state === 'nu' ? 'straks' : 'nu'), 4200);
    else if (!e.isIntersecting) stop();
  }, { threshold: .5 }).observe(card);
});

// Cookie consent: the site itself sets no tracking; only the Calendly embed is gated behind consent
(() => {
  const bar = document.querySelector('[data-cookie]');
  const get = () => { try { return localStorage.consent; } catch (e) { return null; } };
  const loadCal = () => {
    if (!document.querySelector('.calendly-inline-widget') || window.Calendly) return;
    document.querySelectorAll('.cal-gate').forEach((g) => g.remove());
    const sc = document.createElement('script'); sc.src = 'https://assets.calendly.com/assets/external/widget.js'; sc.async = true;
    document.body.appendChild(sc);
  };
  const set = (v) => { try { localStorage.consent = v; } catch (e) {} bar.hidden = true; if (v === 'yes') loadCal(); };
  document.querySelectorAll('[data-consent]').forEach((b) => b.addEventListener('click', () => set(b.dataset.consent)));
  document.querySelectorAll('[data-cookie-open]').forEach((b) => b.addEventListener('click', () => { bar.hidden = false; }));
  const c = get();
  if (c === 'yes') loadCal(); else if (!c) bar.hidden = false;
})();
