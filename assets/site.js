// Posters (generated cover art), image zoom and reveal-on-scroll. Shared by every page.
(function(){
  const C={deep:'#2a1470',acc:'#5b35e8',lilac:'#c8bbff',soft:'#f1edff',white:'#fff'};
  const THEMES=[[C.deep,C.acc,C.lilac,C.white],[C.acc,C.deep,C.lilac,C.white],[C.lilac,C.acc,C.white,C.deep],[C.soft,C.lilac,C.acc,C.deep]];
  const rect=(x,y,w,h,r,f,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${extra}/>`;
  const dot=(x,y,r,f)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`;
  const ART=[
    (a,b)=>[0,1,2,3].map(i=>`<circle cx="200" cy="190" r="${170-i*42}" fill="${i%2?b:a}"/>`).join(''),
    (a,b)=>`<g transform="rotate(-14 200 200)">${rect(60,70,150,270,30,a)}${rect(190,30,150,270,30,b)}${dot(265,250,28,a)}</g>`,
    (a,b)=>{let s='';for(let i=0;i<5;i++)for(let j=0;j<5;j++)s+=dot(52+i*74,52+j*70,(i*j+i)%4?14:30,(i+j)%3?a:b);return s},
    (a,b)=>`<path d="M40 340V190a160 160 0 0 1 320 0v150h-90V190a70 70 0 0 0-140 0v150z" fill="${a}"/>${dot(200,200,42,b)}`,
    (a,b)=>[0,1,2,3,4].map(i=>rect(40+(i%2)*70,44+i*62,250,46,23,i===2?b:a)).join(''),
    (a,b)=>`<path d="M0 0H400L0 360Z" fill="${a}"/>${dot(255,220,105,b)}`
  ];
  window.poster=function(n,word,label){
    const [bg,a,b,ink]=THEMES[n%4];
    const size=Math.min(92,Math.floor(560/Math.max(word.length,5)));
    return `<svg viewBox="0 0 400 500" role="img" aria-label="${label||word}">${rect(0,0,400,500,0,bg)}${ART[n%6](a,b)}<text x="30" y="462" font-size="${size}" fill="${ink}">${word}</text></svg>`;
  };
  document.querySelectorAll('[data-poster]').forEach(e=>e.innerHTML=window.poster(+e.dataset.poster,e.dataset.word));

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
