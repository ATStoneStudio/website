document.addEventListener('DOMContentLoaded', () => {

  /* nav */
  const nav = document.getElementById('nav');
  addEventListener('scroll', () => { nav && nav.classList.toggle('solid', scrollY > 70); }, { passive: true });

  /* reveal on scroll */
  const io = new IntersectionObserver(es => es.forEach(x => {
    if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
  }), { threshold: .1 });
  document.querySelectorAll('.rev').forEach(el => io.observe(el));

  /* collection: chips filter + show 8 with View All */
  const grid  = document.getElementById('grid');
  if (grid) {
    const LIMIT = 8;
    const chips = document.querySelectorAll('.chip');
    const slabs = [...grid.querySelectorAll('.slab')];

    const more = document.getElementById('moretile');
    const products = slabs.filter(s => !s.classList.contains('req-card') && !s.classList.contains('more-card'));
    const req = grid.querySelector('.req-card');

    function apply(cat) {
      const match = products.filter(s => cat === 'all' || s.dataset.cat === cat);
      let shown = 0;
      products.forEach(s => {
        const visible = match.includes(s) && shown < LIMIT;
        if (visible) shown++;
        s.classList.toggle('hide', !visible);
        if (visible) { s.classList.remove('pop'); void s.offsetWidth; s.classList.add('pop'); }
      });
      if (more) {
        const over = match.length > LIMIT;
        more.classList.toggle('hide', !over);
        if (over) {
          more.href = cat === 'all' ? '/collection/' : `/collection/family/${cat}/`;
          more.querySelector('#moretile-label').textContent = `View all ${match.length}`;
        }
      }
      if (req) req.classList.toggle('hide', !(cat === 'all' || cat === 'req'));
    }

    chips.forEach(ch => ch.addEventListener('click', () => {
      chips.forEach(c => c.classList.remove('on'));
      ch.classList.add('on');
      apply(ch.dataset.cat);
    }));

    apply('all');

    /* image fade-in */
    grid.querySelectorAll('img').forEach(img => {
      if (img.complete) img.classList.add('ok');
      else img.addEventListener('load', () => img.classList.add('ok'), { once: true });
    });
  }

  /* count-up stats */
  const cio = new IntersectionObserver(es => es.forEach(x => {
    if (!x.isIntersecting) return;
    const el = x.target, target = +el.dataset.count, t0 = performance.now();
    const tick = t => {
      const p = Math.min((t - t0) / 900, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    cio.unobserve(el);
  }), { threshold: .6 });
  document.querySelectorAll('[data-count]').forEach(el => cio.observe(el));
});

/* v3.6: product image carousel — arrows, dots, keyboard; swipe is native scroll-snap */
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.carousel').forEach(car => {
    const track = car.querySelector('.car-track');
    const dots  = [...car.querySelectorAll('.car-dot')];
    const n     = track.children.length;
    if (n < 2) return;
    const idx = () => Math.round(track.scrollLeft / track.clientWidth);
    const go  = i => track.scrollTo({ left: (((i % n) + n) % n) * track.clientWidth, behavior: 'smooth' });
    car.querySelector('.car-prev').addEventListener('click', () => go(idx() - 1));
    car.querySelector('.car-next').addEventListener('click', () => go(idx() + 1));
    dots.forEach(d => d.addEventListener('click', () => go(+d.dataset.i)));
    car.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft')  { e.preventDefault(); go(idx() - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(idx() + 1); }
    });
    let t;
    track.addEventListener('scroll', () => {
      clearTimeout(t);
      t = setTimeout(() => dots.forEach((d, i) => d.classList.toggle('on', i === idx())), 60);
    }, { passive: true });
  });
});

/* v3.7: grid hover swap — lifestyle preview, loaded on demand, hover devices only */
document.addEventListener('DOMContentLoaded', () => {
  if (!matchMedia('(hover: hover)').matches) return;
  document.querySelectorAll('.slab[data-hover]').forEach(a => {
    a.addEventListener('mouseenter', () => {
      if (a.dataset.hoverDone) return;
      a.dataset.hoverDone = '1';
      const fig = a.querySelector('figure');
      if (!fig) return;
      const img = new Image();
      img.className = 'hovershot';
      img.alt = '';
      img.onload = () => {
        fig.appendChild(img);
        requestAnimationFrame(() => requestAnimationFrame(() => img.classList.add('on')));
      };
      img.src = a.dataset.hover;
    });
  });
});

/* v3.5: mobile menu */
document.addEventListener('DOMContentLoaded', () => {
  const burger = document.getElementById('burger');
  const mnav = document.getElementById('mnav');
  if (!burger || !mnav) return;
  const set = open => {
    burger.setAttribute('aria-expanded', open);
    mnav.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => set(burger.getAttribute('aria-expanded') !== 'true'));
  mnav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => set(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
});
