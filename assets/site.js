// Placeholder cover art, image zoom and reveal-on-scroll. Shared by every page.
(function(){
  // Placeholder drawing of a phone or laptop, used until a project has a cover image
  window.art=(d,k)=>{k%=3;
    const r=(x,y,w,h,o)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="0" fill="currentColor" opacity="${o}"/>`;
    const frame=(x,y,w,h,rx)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="none" stroke="currentColor" stroke-width="3"/>`;
    const body=d==='laptop'
      ?frame(30,8,140,92,0)+r(40,18,120,k?14:22,.2)+r(40,k?40:48,50+k*15,8,.45)+r(40,k?54:62,90,8,.2)+r(40,k?68:76,70,8,.2)+'<path d="M14 104h172l-10 14H24z" fill="currentColor" opacity=".8"/>'
      :frame(72,4,56,122,0)+r(80,16+k*6,40,k===1?44:30,.2)+r(80,k===1?72:58,24+k*6,6,.5)+r(80,k===1?84:70,40,6,.2)+r(80,k===1?96:82,32,6,.2)+`<circle cx="${k===2?112:100}" cy="112" r="6" fill="currentColor" opacity=".8"/>`;
    return `<svg viewBox="0 0 200 130" aria-hidden="true">${body}</svg>`;
  };
  document.querySelectorAll('[data-art]').forEach(e=>e.innerHTML=window.art(e.dataset.art,+e.dataset.n));

  document.querySelectorAll('.chart').forEach(c=>c.querySelectorAll('[data-v]').forEach(b=>b.style.setProperty('--h',(b.dataset.v/c.dataset.max*78)+'%')));
  // Every video plays by itself like a GIF: muted, looping, inline on phones.
  // Add data-sound to a <video> to keep it as a normal player with sound and controls.
  // People who ask for less motion get a still video with controls instead.
  const calm=matchMedia('(prefers-reduced-motion: reduce)');
  window.motion=root=>root.querySelectorAll('video:not([data-sound])').forEach(v=>{
    v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');
    if(calm.matches){v.autoplay=false;v.pause();v.controls=true}
    else{v.autoplay=true;v.controls=false;v.play().catch(()=>{})}
  });
  window.motion(document);

  // Round cursor: inverts what is under it, grows over anything clickable, shrinks on press
  if(matchMedia('(pointer: fine)').matches){
    const dot=document.createElement('div');dot.className='cursor';dot.setAttribute('aria-hidden','true');document.body.append(dot);
    addEventListener('pointermove',e=>{
      if(e.pointerType!=='mouse')return;
      document.documentElement.classList.add('has-cursor');
      dot.style.translate=`${e.clientX}px ${e.clientY}px`;
      dot.classList.toggle('big',!!e.target.closest('a,button,.work,.shot img,summary,video'));
    });
    addEventListener('pointerdown',()=>dot.classList.add('down'));
    addEventListener('pointerup',()=>dot.classList.remove('down'));
    document.documentElement.addEventListener('pointerleave',()=>document.documentElement.classList.remove('has-cursor'));
  }

  // One item at a time, with left and right arrows (without scripts, all of them show)
  document.querySelectorAll('.slider').forEach(s=>{
    const slides=[...s.children];let n=0;
    const nav=document.createElement('div');nav.className='slider-nav';
    nav.innerHTML='<button type="button" aria-label="Previous"><i class="arrow prev" aria-hidden="true"></i></button><span aria-live="polite"></span><button type="button" aria-label="Next"><i class="arrow next" aria-hidden="true"></i></button>';
    const show=k=>{n=(k+slides.length)%slides.length;slides.forEach((e,i)=>e.hidden=i!==n);nav.children[1].textContent=(n+1)+' / '+slides.length};
    nav.children[0].onclick=()=>show(n-1);nav.children[2].onclick=()=>show(n+1);
    s.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(n-1);if(e.key==='ArrowRight')show(n+1)});
    s.after(nav);show(0);
  });

  const zoomable=document.querySelectorAll('.shot img');
  if(zoomable.length){
    const d=document.createElement('dialog');d.className='zoom';d.setAttribute('aria-label','Enlarged image');
    const big=document.createElement('img');d.append(big);document.body.append(d);d.onclick=()=>d.close();
    zoomable.forEach(i=>{i.tabIndex=0;const open=()=>{big.src=i.src;big.alt=i.alt;d.showModal()};i.onclick=open;i.onkeydown=e=>{if(e.key==='Enter')open()}});
  }
  if('IntersectionObserver'in window){
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
    window.reveal=els=>els.forEach(e=>{e.classList.add('reveal');io.observe(e)});
    window.reveal(document.querySelectorAll('section .head,.col>*'));
  }
})();
