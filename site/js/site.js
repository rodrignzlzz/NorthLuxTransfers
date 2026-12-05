/* North Luxury Transfers: shared page script.
   Prices, destinations, map outline and contact data come from js/data.js; the texts in the page's
   language come from js/lang-xx.js. Both are written by build.py. */
{
const N=window.NLT,LG=window.NLT_L,T=LG.t,WA=N.wa,D=N.dests,V=N.vehicles;
/* nombres en el idioma de la página y textos con huecos {…} */
D.forEach(d=>{d.n=LG.n[d.id]||d.n});V.forEach((v,i)=>{v.n=LG.v[i]||v.n});
const fill=(s,o)=>s.replace(/\{(\w+)\}/g,(m,k)=>o[k]);
const B=document.body,$=id=>document.getElementById(id),has=id=>!!$(id);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const O={pmi:{n:T.o_pmi,s:T.o_pmi_s,x:N.o.pmi[0],y:N.o.pmi[1],lx:16,ly:26,a:'start'},
         port:{n:T.o_port,s:T.o_port_s,x:N.o.port[0],y:N.o.port[1],lx:0,ly:32,a:'middle'}};
const nf=new Intl.NumberFormat(LG.locale,{style:'currency',currency:'EUR',maximumFractionDigits:0});
const eur=n=>nf.format(n);
const st={from:'pmi',to:B.dataset.dest||'pollenca',pax:2};

/* ---------- hero video ---------- */
if($('hv')){
 const v=$('hv'),b=$('vt');
 const lab=()=>{b.textContent=v.paused?T.play:T.pause};
 v.addEventListener('play',lab);v.addEventListener('pause',lab);
 let user=false;
 b.addEventListener('click',()=>{v.paused?v.play().catch(()=>{}):v.pause();user=v.paused});
 b.hidden=false;lab();
 if(!reduce){
  v.autoplay=true;v.play().catch(()=>{});
  /* fuera de pantalla el vídeo se pausa solo, salvo que la persona lo haya parado */
  if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(en=>{if(user)return;en.isIntersecting?v.play().catch(()=>{}):v.pause()}),{threshold:.05}).observe(v);
 }
}

/* ---------- header: white once the page scrolls, mobile menu ---------- */
if($('nav')){
 const nav=$('nav'),bg=$('burger');
 const onS=()=>nav.classList.toggle('s',scrollY>24);
 addEventListener('scroll',onS,{passive:true});onS();
 const set=o=>{nav.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.textContent=o?T.close:T.menu};
 bg.addEventListener('click',()=>set(!nav.classList.contains('open')));
 $('menu').addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
}

/* ---------- map ---------- */
const svg=$('map');let drawMap=()=>{};
if(svg){
 svg.innerHTML=`<path d="${N.island}" fill="#fff" stroke="#d6d6d1" stroke-width="1.5" stroke-linejoin="round"/><text class="geo" text-anchor="middle" transform="translate(452 258) rotate(-33.5)">SERRA DE TRAMUNTANA</text><g id="routes"></g><g id="towns"></g><g id="origin"></g><g id="mdot"><circle r="9" fill="#000" stroke="#fff" stroke-width="3"/></g>`;
 const curve=(a,b)=>{const mx=(a.x+b.x)/2,my=(a.y+b.y)/2,dx=b.x-a.x,dy=b.y-a.y,k=.14;return `M${a.x} ${a.y} Q${mx-dy*k} ${my+dx*k} ${b.x} ${b.y}`};
 let anim=0;
 drawMap=()=>{
  const o=O[st.from],dest=D.find(d=>d.id===st.to);
  $('routes').innerHTML=`<path id="rt" d="${curve(o,dest)}" stroke="#000" stroke-width="3" stroke-linecap="round" fill="none"/>`;
  $('towns').innerHTML=D.map(d=>{const on=d.id===st.to;return `<g class="town${on?' on':''}" data-id="${d.id}" role="button" tabindex="0" aria-label="${d.n}"${on?' aria-current="true"':''}><circle class="ring" cx="${d.x}" cy="${d.y}" r="${on?16:22}" fill="#000" fill-opacity="${on?.1:0}"/><circle cx="${d.x}" cy="${d.y}" r="${on?7:5}" fill="${on?'#000':'#fff'}" stroke="${on?'#000':'#8d8d88'}" stroke-width="2"/><text class="${on?'':'dim'}" x="${d.x+d.lx}" y="${d.y+d.ly}" text-anchor="${d.a}">${d.n}</text></g>`}).join('');
  $('origin').innerHTML=`<rect x="${o.x-8}" y="${o.y-8}" width="16" height="16" rx="4" fill="#000" stroke="#fff" stroke-width="2"/><text class="lab-o" x="${o.x+o.lx}" y="${o.y+o.ly}" text-anchor="${o.a}">${o.s}</text>`;
  if(has('trip'))$('trip').innerHTML=`<b>${o.s} → ${dest.n}</b>`+(st.from==='pmi'?`<span>${dest.m} min</span><span>${dest.km} km</span>`:'');
  const p=$('rt'),L=p.getTotalLength(),dot=$('mdot');
  cancelAnimationFrame(anim);
  if(reduce){const e=p.getPointAtLength(L);dot.setAttribute('transform',`translate(${e.x} ${e.y})`);return}
  p.style.strokeDasharray=L;p.style.strokeDashoffset=L;
  const t0=performance.now(),dur=Math.min(1400,500+L*1.6);
  const step=t=>{let k=Math.min(1,(t-t0)/dur);k=1-(1-k)**3;p.style.strokeDashoffset=L*(1-k);const e=p.getPointAtLength(L*k);dot.setAttribute('transform',`translate(${e.x} ${e.y})`);if(k<1)anim=requestAnimationFrame(step)};
  anim=requestAnimationFrame(step);
 };
 const fit=()=>{const r=svg.getBoundingClientRect();if(!r.width)return;const sc=r.width/1010;svg.style.setProperty('--fs',(13/sc).toFixed(1)+'px');svg.classList.toggle('wide',sc>.42)};
 new ResizeObserver(fit).observe(svg);fit();
 $('towns').addEventListener('click',e=>{const g=e.target.closest('.town');if(g)pick(g.dataset.id)});
 $('towns').addEventListener('keydown',e=>{const g=e.target.closest('.town');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();pick(g.dataset.id)}});
}

/* ---------- price + booking by WhatsApp or email ---------- */
const MAXP=Math.max(...V.map(v=>v.pax));
const vehIdx=n=>{const i=V.findIndex(v=>v.pax>=n);return i<0?V.length-1:i};
function quote(){
 const d=D.find(x=>x.id===st.to),vi=vehIdx(st.pax),base=d.p[V[vi].pi];
 const hr=parseInt(($('time').value||'12').split(':')[0],10),night=hr>=22||hr<6;
 const one=base+(night?N.night:0),ret=$('ret').checked,total=ret?Math.round(one*2*(1-N.returnDiscount)):one;
 $('price').textContent=eur(total);
 $('tsub').textContent=ret?T.total_ret:T.total_one;
 $('veh').innerHTML=`<b>${V[vi].n}</b>${fill(T.upto,{n:V[vi].pax})}`;
 $('extra').textContent=(night?fill(T.night,{n:eur(N.night)})+' ':'')+T.incl;
 return {d,total,ret};
}
function msg(){
 const q=quote(),date=$('date').value,[y,m,dd]=(date||'--').split('-');
 const when=date?new Date(+y,m-1,+dd).toLocaleDateString(LG.locale,{day:'2-digit',month:'2-digit',year:'numeric'}):T.tbc;
 return [T.hello,'',`${T.m_from}: ${O[st.from].n}`,`${T.m_to}: ${q.d.n}`,`${T.m_date}: ${when}`,`${T.m_time}: ${$('time').value||T.tbc}`,`${T.m_pax}: ${st.pax}`,q.ret?T.m_ret:T.m_one,`${T.m_price}: ${eur(q.total)}`].join('\n');
}
const refreshSend=()=>{
 const t=msg(),d=D.find(x=>x.id===st.to);
 $('send').href=`https://wa.me/${WA}?text=${encodeURIComponent(t)}`;
 $('mail').href=`mailto:${N.email}?subject=${encodeURIComponent(fill(T.subject,{a:O[st.from].n,b:d.n}))}&body=${encodeURIComponent(t)}`;
};
function update(redraw){
 $('pax').textContent=st.pax;$('to').value=st.to;
 if(redraw)drawMap();
 refreshSend();
}
function pick(id){st.to=id;update(true)}
const goBook=()=>$('reserva').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});

if(has('reserva')){
 $('to').innerHTML=D.map(d=>`<option value="${d.id}">${d.n}</option>`).join('');
 const ymd=x=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`;
 const tm=new Date();tm.setDate(tm.getDate()+1);
 $('date').value=ymd(tm);$('date').min=ymd(new Date());
 $('to').addEventListener('change',e=>pick(e.target.value));
 $('from').addEventListener('change',e=>{st.from=e.target.value;update(true)});
 $('pm').addEventListener('click',()=>{st.pax=Math.max(1,st.pax-1);update()});
 $('pp').addEventListener('click',()=>{st.pax=Math.min(MAXP,st.pax+1);update()});
 ['time','ret','date'].forEach(id=>$(id).addEventListener('input',()=>update()));
 $('reserva').addEventListener('submit',e=>e.preventDefault());
 document.querySelectorAll('[data-pick]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();st.pax=+b.dataset.pax||st.pax;update();goBook()}));
 update(true);
}
}
