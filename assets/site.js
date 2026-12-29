// Placeholder cover art, image zoom and reveal-on-scroll. Shared by every page.
(function(){
  // Placeholder drawing of a phone or laptop, used until a project has a cover image
  window.art=(d,k)=>{k%=3;
    const r=(x,y,w,h,o)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="currentColor" opacity="${o}"/>`;
    const frame=(x,y,w,h,rx)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="none" stroke="currentColor" stroke-width="3"/>`;
    const body=d==='laptop'
      ?frame(30,8,140,92,6)+r(40,18,120,k?14:22,.2)+r(40,k?40:48,50+k*15,8,.45)+r(40,k?54:62,90,8,.2)+r(40,k?68:76,70,8,.2)+'<path d="M14 104h172l-10 14H24z" fill="currentColor" opacity=".8"/>'
      :frame(72,4,56,122,10)+r(80,16+k*6,40,k===1?44:30,.2)+r(80,k===1?72:58,24+k*6,6,.5)+r(80,k===1?84:70,40,6,.2)+r(80,k===1?96:82,32,6,.2)+`<circle cx="${k===2?112:100}" cy="112" r="6" fill="currentColor" opacity=".8"/>`;
    return `<svg viewBox="0 0 200 130" aria-hidden="true">${body}</svg>`;
  };
  document.querySelectorAll('[data-art]').forEach(e=>e.innerHTML=window.art(e.dataset.art,+e.dataset.n));

  document.querySelectorAll('.chart').forEach(c=>c.querySelectorAll('[data-v]').forEach(b=>b.style.setProperty('--h',(b.dataset.v/c.dataset.max*78)+'%')));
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
