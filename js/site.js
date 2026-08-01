
document.addEventListener('DOMContentLoaded',()=>{
  const nav=document.getElementById('nav');
  addEventListener('scroll',()=>{nav&&nav.classList.toggle('solid',scrollY>70);},{passive:true});

  const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}}),{threshold:.1});
  document.querySelectorAll('.rev').forEach(el=>io.observe(el));

  const rail=document.getElementById('rail');
  if(rail){
    document.querySelectorAll('[data-nudge]').forEach(b=>b.addEventListener('click',()=>{
      const w=rail.querySelector('.slab').offsetWidth+2;
      rail.scrollBy({left:+b.dataset.nudge*w*1.5,behavior:'smooth'});
    }));
    const prog=document.getElementById('prog');
    rail.addEventListener('scroll',()=>{
      const max=rail.scrollWidth-rail.clientWidth;
      const vis=Math.max(12,(rail.clientWidth/rail.scrollWidth)*100);
      prog.style.width=vis+'%';
      prog.style.left=(max?rail.scrollLeft/max:0)*(100-vis)+'%';
    },{passive:true});
    let down=false,sx=0,sl=0,moved=false;
    rail.addEventListener('pointerdown',e=>{down=true;moved=false;sx=e.pageX;sl=rail.scrollLeft;rail.classList.add('drag');});
    addEventListener('pointerup',()=>{down=false;rail.classList.remove('drag');});
    rail.addEventListener('pointermove',e=>{if(down){if(Math.abs(e.pageX-sx)>6)moved=true;rail.scrollLeft=sl-(e.pageX-sx);}});
    rail.addEventListener('click',e=>{if(moved){e.preventDefault();}},true);
  }
});

/* ============ v2: category filter + stat counters ============ */
document.addEventListener('DOMContentLoaded',()=>{
  // chips filter
  const chips=document.querySelectorAll('.chip');
  const slabs=document.querySelectorAll('#grid .slab');
  chips.forEach(ch=>ch.addEventListener('click',()=>{
    chips.forEach(c=>c.classList.remove('on'));
    ch.classList.add('on');
    const cat=ch.dataset.cat;
    slabs.forEach(s=>{
      const show = cat==='all' || s.dataset.cat===cat;
      s.classList.toggle('hide',!show);
      if(show){s.classList.remove('pop');void s.offsetWidth;s.classList.add('pop');}
    });
  }));
  // count-up stats
  const counters=document.querySelectorAll('[data-count]');
  const cio=new IntersectionObserver(es=>es.forEach(x=>{
    if(!x.isIntersecting)return;
    const el=x.target, target=+el.dataset.count, dur=900, t0=performance.now();
    const tick=t=>{const p=Math.min((t-t0)/dur,1);
      el.textContent=Math.round(target*(1-Math.pow(1-p,3)));
      if(p<1)requestAnimationFrame(tick);};
    requestAnimationFrame(tick);
    cio.unobserve(el);
  }),{threshold:.6});
  counters.forEach(el=>cio.observe(el));
});

/* v3.1: image fade-in once decoded (guards against lazy-load pop) */
document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('#grid img').forEach(img=>{
    if(img.complete) img.classList.add('ok');
    else img.addEventListener('load',()=>img.classList.add('ok'),{once:true});
  });
});
