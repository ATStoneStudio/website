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
    let expanded = false;

    const btn = document.createElement('button');
    btn.className = 'viewall';
    grid.after(btn);
    btn.addEventListener('click', () => { expanded = true; apply(current()); });

    function current() {
      const on = document.querySelector('.chip.on');
      return on ? on.dataset.cat : 'all';
    }

    function apply(cat) {
      const match = slabs.filter(s => cat === 'all' || s.dataset.cat === cat);
      let shown = 0;
      slabs.forEach(s => {
        const isMatch = match.includes(s);
        const isReq = s.classList.contains('req-card');
        // the request band never counts against the limit and always trails
        const visible = isMatch && (expanded || isReq || shown < LIMIT);
        if (visible && isMatch && !isReq) shown++;
        s.classList.toggle('hide', !visible);
        if (visible) { s.classList.remove('pop'); void s.offsetWidth; s.classList.add('pop'); }
      });
      const total = match.filter(s => !s.classList.contains('req-card')).length;
      const hidden = expanded ? 0 : Math.max(0, total - LIMIT);
      btn.style.display = hidden > 0 ? '' : 'none';
      btn.textContent = `View all ${total} materials`;
    }

    chips.forEach(ch => ch.addEventListener('click', () => {
      chips.forEach(c => c.classList.remove('on'));
      ch.classList.add('on');
      expanded = false;               // each family starts curated again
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
