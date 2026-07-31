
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
