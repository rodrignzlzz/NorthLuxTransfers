/* North Luxury Transfers: shared page script.
   Prices, destinations and phone come from js/data.js, written by build.py. */
{
const N=window.NLT,WA=N.wa,D=N.dests,V=N.vehicles;
const B=document.body,$=id=>document.getElementById(id);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let seed=20261204;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const O={pmi:{n:'Aeropuerto PMI',x:374,y:466},port:{n:'Puerto de Palma',x:286,y:458}};
const eur=n=>n.toLocaleString('es-ES')+' €';
const st={from:'pmi',to:B.dataset.dest||'pollenca',pax:2};

/* ---------- hero video ---------- */
if($('hv')&&!reduce){const v=$('hv');v.autoplay=true;v.play().catch(()=>{})}

/* ---------- nav: solid on scroll, mobile menu ---------- */
if($('nav')){
 const nav=$('nav'),bg=$('burger');
 const onS=()=>nav.classList.toggle('s',scrollY>40);
 addEventListener('scroll',onS,{passive:true});onS();
 const set=o=>{nav.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Cerrar menú':'Abrir menú')};
 bg.addEventListener('click',()=>set(!nav.classList.contains('open')));
 $('menu').addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
}

/* ---------- reveal on scroll and counters ---------- */
{
 const rv=[...document.querySelectorAll('.rv')],cn=[...document.querySelectorAll('[data-count]')];
 if(reduce||!('IntersectionObserver' in window)){rv.forEach(x=>x.classList.add('in'))}
 else{
  const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;const t=en.target;io.unobserve(t);
   if(t.dataset.count){const n=+t.dataset.count,t0=performance.now();const f=now=>{const k=Math.min(1,(now-t0)/900);t.textContent=Math.round(n*(1-(1-k)**3));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
   else{const sib=[...t.parentElement.children].filter(c=>c.classList.contains('rv'));t.style.transitionDelay=Math.min(sib.indexOf(t),5)*70+'ms';t.classList.add('in')}}),{threshold:.15});
  rv.forEach(x=>io.observe(x));cn.forEach(x=>io.observe(x));
 }
}

/* ---------- map ---------- */
const svg=$('map');let drawMap=()=>{};
if(svg){
 const coast='M42 433 C90 380 140 330 178 311 L255 278 C275 262 285 250 297 244 C312 220 320 200 331 189 C370 166 400 145 425 133 C500 100 580 70 646 55 L680 42 C720 30 750 14 773 8 C772 18 768 26 760 30 C740 42 722 52 705 62 L680 85 C695 92 708 98 720 100 C735 96 750 90 765 89 C758 102 750 112 740 120 C728 128 716 134 705 140 C708 160 710 175 715 190 L722 222 C760 210 795 202 830 200 C860 202 890 205 918 211 C945 240 975 262 994 289 C985 315 972 338 960 360 C930 400 900 440 875 477 C866 505 858 532 850 560 C834 595 818 630 799 666 C772 696 748 720 720 740 C690 760 664 775 637 788 C610 772 585 756 560 740 C510 715 460 697 416 677 C405 625 395 572 382 522 C365 503 348 485 330 470 L297 444 C280 452 265 460 250 470 C235 487 218 505 204 522 L187 566 C168 550 148 535 130 520 C112 505 94 490 76 477 Z';
 let mtn='';for(let i=0;i<26;i++){const t=i/25,bx=150+t*450+(rnd()-.5)*20,by=470-t*305+(rnd()-.5)*24,h=24+rnd()*34+Math.sin(t*Math.PI)*22,w=h*1.25;mtn+=`<path d="M${bx-w/2} ${by} L${bx} ${by-h} L${bx+w/2} ${by}Z" fill="#3d3d44"/><path d="M${bx} ${by-h} L${bx+w/2} ${by} L${bx+w*.1} ${by}Z" fill="#000" opacity=".28"/>`}
 let waves='';for(let i=0;i<40;i++){const x=rnd()*1010,y=rnd()*800;waves+=`<path d="M${x} ${y} q8 -6 16 0 t16 0" stroke="#fff" stroke-opacity=".07" stroke-width="2" fill="none"/>`}
 svg.innerHTML=`<defs><clipPath id="isl"><path d="${coast}"/></clipPath><linearGradient id="msea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d1d21"/><stop offset="1" stop-color="#0b0b0c"/></linearGradient></defs>${waves}<path d="${coast}" fill="#000" opacity=".5" transform="translate(10 14)"/><path d="${coast}" fill="#2b2b30" stroke="#c9973f" stroke-width="2.5" stroke-linejoin="round"/><g clip-path="url(#isl)">${mtn}</g><g id="routes"></g><g id="towns"></g><g id="origin"></g><g id="mvan"><circle r="17" fill="#0b0b0c" stroke="#c9973f" stroke-width="4"/><path d="M-8 3 v-6 h10 l5 4 v2 z" fill="#fff"/></g>`;
 const curve=(a,b)=>{const mx=(a.x+b.x)/2,my=(a.y+b.y)/2,dx=b.x-a.x,dy=b.y-a.y,k=.18;return `M${a.x} ${a.y} Q${mx-dy*k} ${my+dx*k} ${b.x} ${b.y}`};
 let anim=0;
 drawMap=()=>{
  const o=O[st.from],dest=D.find(d=>d.id===st.to);
  $('routes').innerHTML=D.map(d=>d.id===st.to?'':`<path d="${curve(o,d)}" stroke="#fff" stroke-opacity=".2" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>`).join('')+`<path id="rt" d="${curve(o,dest)}" stroke="#c9973f" stroke-width="7" stroke-linecap="round" fill="none"/>`;
  $('towns').innerHTML=D.map(d=>{const on=d.id===st.to;return `<g class="town" data-id="${d.id}" role="button" tabindex="0" aria-label="${d.n}"><circle cx="${d.x}" cy="${d.y}" r="${on?11:7}" fill="${on?'#c9973f':'#0b0b0c'}" stroke="${on?'#fff':'#c9973f'}" stroke-width="3"/><text class="${on?'':'dim'}" x="${d.x+d.lx}" y="${d.y+d.ly}" text-anchor="${d.a}">${d.n}</text></g>`}).join('');
  const pt=st.from==='pmi'?{lx:16,ly:30,a:'start'}:{lx:0,ly:36,a:'middle'};
  $('origin').innerHTML=`<rect x="${o.x-11}" y="${o.y-11}" width="22" height="22" rx="5" fill="#c9973f" stroke="#fff" stroke-width="3"/><text class="lab-o" x="${o.x+pt.lx}" y="${o.y+pt.ly}" text-anchor="${pt.a}">${o.n}</text>`;
  const p=$('rt'),L=p.getTotalLength(),van=$('mvan');
  cancelAnimationFrame(anim);
  if(reduce){const e=p.getPointAtLength(L);van.setAttribute('transform',`translate(${e.x} ${e.y})`);return}
  p.style.strokeDasharray=L;p.style.strokeDashoffset=L;
  const t0=performance.now(),dur=Math.min(2200,700+L*2.2);
  const step=t=>{let k=Math.min(1,(t-t0)/dur);k=k<.5?2*k*k:1-(-2*k+2)**2/2;p.style.strokeDashoffset=L*(1-k);const e=p.getPointAtLength(L*k);van.setAttribute('transform',`translate(${e.x} ${e.y})`);if(k<1)anim=requestAnimationFrame(step)};
  anim=requestAnimationFrame(step);
 };
 const fit=()=>{const r=svg.getBoundingClientRect();if(!r.width)return;const sc=Math.min(r.width/1010,r.height/800);svg.style.setProperty('--fs',(14/sc).toFixed(1)+'px');svg.classList.toggle('wide',sc>.5)};
 const roMap=new ResizeObserver(fit);roMap.observe(svg);fit();
 $('towns').addEventListener('click',e=>{const g=e.target.closest('.town');if(g)pick(g.dataset.id)});
 $('towns').addEventListener('keydown',e=>{const g=e.target.closest('.town');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();pick(g.dataset.id)}});
}

/* ---------- quote + WhatsApp request ---------- */
const has=id=>!!$(id);
const MAXP=Math.max(...V.map(v=>v.pax));
const vehIdx=n=>{const i=V.findIndex(v=>v.pax>=n);return i<0?V.length-1:i};
function quote(){
 const d=D.find(x=>x.id===st.to),vi=vehIdx(st.pax),base=d.p[V[vi].pi];
 const hr=parseInt(((has('time')&&$('time').value)||'12').split(':')[0],10),night=hr>=22||hr<6;
 const one=base+(night?N.night:0),ret=has('ret')&&$('ret').checked,total=ret?Math.round(one*2*(1-N.returnDiscount)):one;
 if(has('price')){
  $('price').textContent=eur(total);
  $('tsub').textContent=ret?'Precio total, ida y vuelta':'Precio total, ida';
  $('veh').innerHTML=`<b>${V[vi].n}</b>${d.m} min · hasta ${V[vi].pax} pers.`;
  $('extra').textContent=(night?`Incluye suplemento nocturno de ${N.night} €. `:'')+'Equipaje, peajes y 60 min de espera incluidos.';
 }
 if(has('mfrom'))$('mfrom').innerHTML=`${d.n}: <b>${eur(base)}</b> en ${V[vi].n} · ${d.m} min desde el aeropuerto · <a href="${d.slug}">ver trayecto</a>`;
 return {d,vi,total,ret};
}
function msg(){
 const q=quote(),date=$('date').value,fl=$('flight').value.trim().toUpperCase(),nm=$('name').value.trim(),nt=$('notes').value.trim();
 const [y,m,dd]=(date||'--').split('-');
 return ['Hola, quiero solicitar un traslado con North Luxury Transfers:','',`Recogida: ${O[st.from].n}`,`Destino: ${q.d.n}`,`Fecha: ${dd}/${m}/${y}`,`Hora de llegada: ${$('time').value}`,`Pasajeros: ${st.pax} (${V[q.vi].n})`,fl?`Vuelo: ${fl}`:'',nm?`Nombre para el cartel: ${nm}`:'',q.ret?'Con vuelta al aeropuerto':'',nt?`Comentarios: ${nt}`:'',`Precio indicado en la web: ${eur(q.total)}`].filter((l,i)=>l||i===1).join('\n');
}
const refreshSend=()=>{if(has('send'))$('send').href=`https://wa.me/${WA}?text=${encodeURIComponent(msg())}`};
function update(redraw){
 if(has('pax'))$('pax').textContent=st.pax;
 if(has('to'))$('to').value=st.to;
 if(has('mto'))$('mto').value=st.to;
 if(has('mpax'))$('mpax').value=String(st.pax);
 quote();if(redraw)drawMap();refreshSend();
}
function pick(id){st.to=id;update(true)}
const goBook=()=>$('reserva').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});

if(has('reserva')){
 const opts=D.map(d=>`<option value="${d.id}">${d.n}</option>`).join('');
 $('to').innerHTML=opts;if(has('mto'))$('mto').innerHTML=opts;
 if(has('mpax'))$('mpax').innerHTML=Array.from({length:MAXP},(_,i)=>`<option value="${i+1}">${i+1} ${i?'personas':'persona'}</option>`).join('');
 const ymd=x=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`;
 const tm=new Date();tm.setDate(tm.getDate()+1);
 ['date','mdate'].filter(has).forEach(id=>{$(id).value=ymd(tm);$(id).min=ymd(new Date())});
 $('to').addEventListener('change',e=>pick(e.target.value));
 $('from').addEventListener('change',e=>{st.from=e.target.value;update(true)});
 $('pm').addEventListener('click',()=>{st.pax=Math.max(1,st.pax-1);update()});
 $('pp').addEventListener('click',()=>{st.pax=Math.min(MAXP,st.pax+1);update()});
 ['time','ret'].forEach(id=>$(id).addEventListener('input',()=>update()));
 ['flight','name','notes','date'].forEach(id=>$(id).addEventListener('input',refreshSend));
 $('reserva').addEventListener('submit',e=>e.preventDefault());
 $('copy').addEventListener('click',async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText(msg());b.textContent=`Mensaje copiado. Pégalo en WhatsApp al ${N.phoneLabel}`}catch(_){b.textContent=`No se pudo copiar. Escríbenos al ${N.phoneLabel}`}});
 if(has('mini')){
  $('mto').addEventListener('change',e=>pick(e.target.value));
  $('mpax').addEventListener('change',e=>{st.pax=+e.target.value;update()});
  $('mdate').addEventListener('change',e=>{$('date').value=e.target.value;refreshSend()});
  $('date').addEventListener('change',e=>{$('mdate').value=e.target.value});
  $('mini').addEventListener('submit',e=>{e.preventDefault();goBook()});
 }
 document.querySelectorAll('[data-pick]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();st.pax=+b.dataset.pax||st.pax;update();goBook()}));
 update(true);
}
}
