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

/* ---------- drawing helpers ---------- */
function pine(x,y,s,c){return `<g transform="translate(${x} ${y}) scale(${s})" fill="${c}"><path d="M-3 0 C-2 -40 4 -70 -6 -110 L2 -110 C10 -72 6 -40 4 0Z"/><ellipse cx="-20" cy="-118" rx="58" ry="16"/><ellipse cx="18" cy="-128" rx="50" ry="14"/><ellipse cx="-2" cy="-140" rx="40" ry="12"/></g>`}
function vanSide(fill,glass){return `<path d="M0 64 Q1 44 20 37 L66 15 Q80 5 102 5 L262 5 Q276 5 278 20 L282 74 L0 74Z" fill="${fill}"/><path d="M78 19 Q88 12 104 12 L146 12 L146 40 L46 40Z M156 12 L208 12 L208 40 L156 40Z M218 12 L262 12 Q270 12 271 22 L272 40 L218 40Z" fill="${glass}"/><path d="M0 52 L282 52" stroke="#fff" stroke-opacity=".12" stroke-width="2"/><circle cx="62" cy="76" r="19" fill="#05070d"/><circle cx="62" cy="76" r="8" fill="#5b6378"/><circle cx="226" cy="76" r="19" fill="#05070d"/><circle cx="226" cy="76" r="8" fill="#5b6378"/>`}
const GLASS='<linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b4a2"/><stop offset="1" stop-color="#3a3f6e"/></linearGradient>';
const BEAM='<linearGradient id="beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff6dc" stop-opacity=".75"/><stop offset="1" stop-color="#fff6dc" stop-opacity="0"/></linearGradient>';
const sky=(id,a,b,c)=>`<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset=".7" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></linearGradient>`;
const boat=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-14 0 L14 0 L10 6 L-10 6Z" fill="#fff"/><path d="M0 -2 L0 -30 L12 -2Z" fill="#fff"/><path d="M-2 -2 L-2 -24 L-11 -2Z" fill="#f2efe8"/></g>`;
const yacht=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-30 0 L34 0 L26 10 L-24 10Z" fill="#fff"/><rect x="-14" y="-8" width="30" height="8" rx="2" fill="#eef2f6"/><rect x="-8" y="-6" width="18" height="3" fill="#2b3d55"/></g>`;
const house=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/><path d="M${x-3} ${y} L${x+w/2} ${y-h*.35} L${x+w+3} ${y}Z" fill="#b8704f"/><rect x="${x+w*.35}" y="${y+h*.45}" width="${w*.3}" height="${h*.55}" fill="#5a4636"/>`;
const pines=pts=>pts.map(([x,y])=>`<ellipse cx="${x}" cy="${y-10}" rx="26" ry="9" fill="#2f5a3a"/><ellipse cx="${x+6}" cy="${y-18}" rx="18" ry="7" fill="#3a6c46"/>`).join('');

/* ---------- postcard scenes (400 x 300) ---------- */
const scenes={
 formentor:i=>`<defs>${sky('s'+i,'#2b3d77','#f0a99d','#ffd4a8')}</defs><rect width="400" height="300" fill="url(#s${i})"/><circle cx="300" cy="170" r="20" fill="#fff1d6"/><rect y="180" width="400" height="120" fill="#24406f"/><path d="M0 180 L0 90 L60 70 L120 110 L170 100 L230 150 L260 180Z" fill="#3b3f6e"/><path d="M180 180 L230 130 L280 120 L330 96 L360 92 L400 110 L400 300 L300 300Z" fill="#141c3a"/><path d="M230 130 L280 120 L330 96 L360 92" stroke="#f4b2a5" stroke-width="2" fill="none" opacity=".7"/><rect x="338" y="70" width="10" height="24" fill="#f4ecff"/><rect x="336" y="64" width="14" height="8" fill="#fff6d8"/><path d="M343 68 L230 52 L230 84Z" fill="#fff6d8" opacity=".25"/>${[0,1,2,3,4].map(k=>`<rect x="${120+k*12}" y="${200+k*9}" width="${60-k*8}" height="2" fill="#ffd9b0" opacity=".6"/>`).join('')}`,
 pollenca:i=>`<defs>${sky('s'+i,'#8fc4e8','#d9eef7','#f5f1e6')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M0 170 L50 110 L95 140 L150 80 L210 135 L260 105 L320 150 L400 120 L400 180 L0 180Z" fill="#7b8fb0"/><path d="M0 180 L60 150 L130 170 L200 150 L280 172 L400 160 L400 190 L0 190Z" fill="#5d7398"/><rect y="186" width="400" height="114" fill="#2f8fb8"/><rect y="186" width="400" height="20" fill="#5bb6d6"/>${boat(90,232,1.4)}${boat(200,214,1)}${boat(300,250,1.7)}<path d="M0 270 L170 262 L170 268 L0 278Z" fill="#c8b48e"/>`,
 alcudia:i=>`<defs>${sky('s'+i,'#4ea3d8','#bfe2f2','#f6eedd')}</defs><rect width="400" height="300" fill="url(#s${i})"/><circle cx="80" cy="70" r="26" fill="#fff6dc"/><path d="M0 150 ${Array.from({length:20},()=>'h10 v-10 h10 v10').join(' ')} L400 300 L0 300Z" fill="#d9b88a"/><path d="M0 150 L400 150" stroke="#b8925f" stroke-width="3"/><path d="M160 300 L160 205 Q200 165 240 205 L240 300Z" fill="#6b4a2c"/>${[0,1,2,3,4,5,6,7].map(k=>`<path d="M${30+k*48} ${210+(k%2)*8} h22" stroke="#b8925f" stroke-width="3"/>`).join('')}<path d="M330 300 C334 240 340 200 336 160 L342 160 C348 200 344 240 340 300Z" fill="#7a5a3a"/><path d="M339 160 C300 150 280 165 270 180 C300 162 320 162 339 164 C330 140 315 130 296 128 C320 132 336 146 341 160 C350 140 372 132 392 136 C372 140 352 150 344 162 C366 158 384 168 396 184 C380 170 360 164 341 166Z" fill="#2f6b4a"/>`,
 soller:i=>`<defs>${sky('s'+i,'#7fb6dc','#cfe6ef','#eef1e6')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M0 170 L70 70 L120 120 L190 40 L260 120 L320 80 L400 150 L400 200 L0 200Z" fill="#6f7f95"/><path d="M190 40 L215 68 L200 64 L190 76 L180 62 L168 66Z" fill="#fff" opacity=".8"/><rect y="190" width="400" height="110" fill="#5b8a52"/>${Array.from({length:14},(_,k)=>{const x=20+(k%7)*56+(k>6?28:0),y=205+(k>6?32:0);return `<circle cx="${x}" cy="${y}" r="16" fill="#2f6a3a"/><circle cx="${x-5}" cy="${y-3}" r="3" fill="#f7931e"/><circle cx="${x+6}" cy="${y+4}" r="3" fill="#f7931e"/>`}).join('')}<g transform="translate(110 236)"><rect width="190" height="44" rx="6" fill="#8b4a22"/><rect y="30" width="190" height="6" fill="#f2c14e"/>${[0,1,2,3,4].map(k=>`<rect x="${12+k*36}" y="8" width="24" height="16" rx="2" fill="#f6e7c4"/>`).join('')}<circle cx="40" cy="48" r="6" fill="#222"/><circle cx="150" cy="48" r="6" fill="#222"/></g><rect y="290" width="400" height="10" fill="#7a6a58"/>`,
 palma:i=>`<defs>${sky('s'+i,'#f2a48f','#ffd3a6','#ffe9c7')}</defs><rect width="400" height="300" fill="url(#s${i})"/><circle cx="90" cy="150" r="24" fill="#fff4dc"/><g fill="#a0705a"><rect x="150" y="110" width="170" height="80"/>${[0,1,2,3,4,5].map(k=>`<rect x="${146+k*33}" y="${86+(k%2)*10}" width="10" height="40"/><path d="M${146+k*33} ${86+(k%2)*10} l5 -14 l5 14Z"/>`).join('')}<path d="M220 110 L250 70 L280 110Z"/></g><circle cx="250" cy="130" r="12" fill="#ffe0b8"/><rect y="190" width="400" height="110" fill="#2b5d8a"/>${boat(70,236,1.2)}${boat(330,222,.9)}<path d="M0 190 L400 190" stroke="#e9c49a" stroke-width="3"/>`,
 calador:i=>`<defs>${sky('s'+i,'#62b3e4','#c9ebf6','#eaf6f4')}</defs><rect width="400" height="300" fill="url(#s${i})"/><rect y="160" width="400" height="140" fill="#1e8fb0"/><path d="M110 300 C140 220 260 220 290 300Z" fill="#34c3c0"/><path d="M140 300 C170 250 230 250 260 300Z" fill="#9fe6dc"/><path d="M160 300 C180 270 220 270 240 300Z" fill="#f1e2bf"/><path d="M0 150 C60 140 110 170 150 300 L0 300Z" fill="#c9a874"/><path d="M400 140 C340 140 290 180 250 300 L400 300Z" fill="#c9a874"/>${pines([[30,150],[80,160],[330,146],[370,140],[290,170]])}${boat(200,190,1)}`,
 picafort:i=>`<defs>${sky('s'+i,'#5fb0e0','#cbe9f5','#f3efe2')}</defs><rect width="400" height="300" fill="url(#s${i})"/><circle cx="320" cy="64" r="22" fill="#fff6dc"/><path d="M0 150 L60 120 L120 140 L180 110 L240 138 L300 120 L400 140 L400 160 L0 160Z" fill="#9aaac0"/><rect y="158" width="400" height="70" fill="#2a8fbd"/><path d="M0 214 C100 206 300 210 400 204 L400 228 L0 228Z" fill="#7fd0de"/><path d="M0 222 C120 214 280 218 400 212 L400 300 L0 300Z" fill="#f0e0bd"/>${[60,150,240,330].map(x=>`<g transform="translate(${x} 250)"><path d="M0 -26 L0 10" stroke="#8b6a4a" stroke-width="2"/><path d="M-22 -22 Q0 -40 22 -22Z" fill="#fff"/><path d="M-22 -22 Q0 -40 22 -22" stroke="#34c3c0" stroke-width="3" fill="none"/></g>`).join('')}${pines([[20,236],[386,230]])}`,
 valld:i=>`<defs>${sky('s'+i,'#8fbfe0','#dceef4','#f4efe4')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M0 160 L80 60 L140 110 L220 40 L300 110 L360 70 L400 100 L400 300 L0 300Z" fill="#7d8c78"/><path d="M0 220 C80 170 160 160 250 175 C320 186 360 170 400 160 L400 300 L0 300Z" fill="#a3955f"/>${house(60,200,46,40,'#d8c4a0')}${house(116,190,40,44,'#cdb690')}${house(230,196,50,42,'#d8c4a0')}${house(290,206,40,36,'#cdb690')}<rect x="172" y="130" width="34" height="110" fill="#d2bd95"/><path d="M166 132 L189 70 L212 132Z" fill="#3f8f7a"/><rect x="182" y="150" width="14" height="22" fill="#5a4636"/>${pines([[30,250],[350,244],[380,262]])}`,
 andratx:i=>`<defs>${sky('s'+i,'#f0a99d','#ffd3a8','#fff0d6')}</defs><rect width="400" height="300" fill="url(#s${i})"/><circle cx="210" cy="150" r="26" fill="#fff4dc"/><path d="M0 170 L70 90 L130 130 L190 70 L260 140 L330 100 L400 150 L400 180 L0 180Z" fill="#8a7a9e"/>${house(40,150,26,22,'#f4ead8')}${house(76,140,24,22,'#efe2cc')}${house(300,148,26,22,'#f4ead8')}${house(336,156,24,20,'#efe2cc')}<rect y="176" width="400" height="124" fill="#2e5f8f"/>${[0,1,2,3].map(k=>`<rect x="${150+k*14}" y="${190+k*12}" width="${80-k*14}" height="2" fill="#ffd9b0" opacity=".6"/>`).join('')}${yacht(80,236,1.4)}${yacht(300,222,1)}${yacht(220,264,1.7)}<path d="M0 290 L400 290" stroke="#c8b48e" stroke-width="6"/>`,
 ratjada:i=>`<defs>${sky('s'+i,'#4f9fd6','#c8e6f3','#eef3ea')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M0 200 L0 150 C60 120 110 90 170 92 C220 94 250 130 300 150 L340 200Z" fill="#8a8a6a"/><path d="M110 98 ${Array.from({length:6},()=>'h8 v-8 h8 v8').join(' ')} L206 140 L110 140Z" fill="#c9b48c"/><rect x="140" y="60" width="22" height="40" fill="#c9b48c"/><path d="M138 60 h26 v-6 h-26z" fill="#b39a6e"/><rect y="196" width="400" height="104" fill="#1f8db8"/><path d="M220 300 C250 240 330 230 400 236 L400 300Z" fill="#f1e2bf"/>${pines([[30,150],[70,138],[300,160]])}${boat(110,240,1.2)}`,
 cristo:i=>`<defs>${sky('s'+i,'#6fb5e0','#d3ecf5','#f2efe4')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M0 120 L120 110 C150 160 170 220 180 300 L0 300Z" fill="#c4a372"/><path d="M400 110 L270 118 C250 170 235 230 230 300 L400 300Z" fill="#b8955f"/><path d="M120 110 C150 160 170 220 180 300 L230 300 C235 230 250 170 270 118Z" fill="#1f8db8"/><path d="M150 150 C165 200 175 250 182 300 L228 300 C232 250 240 200 252 150Z" fill="#34c3c0" opacity=".55"/>${house(20,90,30,26,'#f4ead8')}${house(60,84,28,30,'#efe2cc')}${house(300,92,30,26,'#f4ead8')}${house(344,88,26,30,'#efe2cc')}${boat(196,200,1)}${boat(210,262,1.3)}<ellipse cx="80" cy="200" rx="40" ry="26" fill="#2b2016" opacity=".55"/>`,
 santjordi:i=>`<defs>${sky('s'+i,'#69b8e6','#d6f0f7','#f6f4ec')}</defs><rect width="400" height="300" fill="url(#s${i})"/><path d="M240 150 C270 136 320 134 360 146 L380 152 L230 152Z" fill="#9fb0c4"/><rect y="150" width="400" height="70" fill="#1f9cc4"/><path d="M0 196 C120 186 280 190 400 182 L400 230 L0 230Z" fill="#5fd2d6"/><path d="M0 210 C120 200 280 204 400 196 L400 236 L0 236Z" fill="#a8ebe2"/><path d="M0 226 C140 214 280 220 400 210 L400 300 L0 300Z" fill="#f7efdc"/><path d="M0 262 C60 250 110 258 160 252 L160 300 L0 300Z" fill="#e8dcbd"/><g stroke="#9a8d5f" stroke-width="2">${Array.from({length:9},(_,k)=>`<path d="M${20+k*16} 262 l-4 -14 M${20+k*16} 262 l4 -12"/>`).join('')}</g>`
};

/* ---------- home hero scene ---------- */
if($('scene')){
 let stars='';for(let i=0;i<90;i++)stars+=`<circle cx="${(rnd()*1600).toFixed(0)}" cy="${(rnd()*330).toFixed(0)}" r="${(rnd()*1.6+.4).toFixed(1)}" fill="#fff" opacity="${(rnd()*.6+.2).toFixed(2)}"/>`;
 let glints='';for(let i=0;i<34;i++){const y=610+i*8,w=60+rnd()*140*(1-i/40);glints+=`<rect x="${(1180-w/2+(rnd()-.5)*40).toFixed(0)}" y="${y}" width="${w.toFixed(0)}" height="2.4" rx="1.2" fill="#ffd9b0" opacity="${(.6-i*.014).toFixed(2)}"/>`}
 $('scene').innerHTML=`<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a36"/><stop offset=".42" stop-color="#2b3d77"/><stop offset=".62" stop-color="#9c7aa6"/><stop offset=".74" stop-color="#f0a99d"/><stop offset=".8" stop-color="#ffd4a8"/></linearGradient>
<radialGradient id="sun" cx="1180" cy="600" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff1d6" stop-opacity=".95"/><stop offset=".12" stop-color="#ffc996" stop-opacity=".7"/><stop offset="1" stop-color="#ff9f8a" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f78a8"/><stop offset=".35" stop-color="#2c4775"/><stop offset="1" stop-color="#0d2140"/></linearGradient>${BEAM}${GLASS}</defs>
<rect width="1600" height="900" fill="url(#sky)"/>${stars}<rect width="1600" height="900" fill="url(#sun)"/><circle cx="1180" cy="604" r="34" fill="#fff4dc"/>
<rect y="604" width="1600" height="296" fill="url(#sea)"/>${glints}
<path d="M940 606 C990 590 1010 560 1060 548 C1110 538 1140 520 1190 526 C1250 532 1300 560 1360 572 C1420 584 1500 590 1600 586 L1600 606Z" fill="#7a6f9e" opacity=".85"/>
<g transform="translate(1062 506)"><rect x="-5" y="0" width="10" height="44" fill="#f4ecff"/><rect x="-8" y="-8" width="16" height="10" rx="2" fill="#fff6d8"/><path d="M0 -3 L-260 -40 L-260 34Z" fill="#fff6d8" opacity=".16"/></g>
<path d="M0 606 L0 380 C80 370 140 330 220 300 C300 270 340 300 400 330 C460 360 520 330 600 360 C680 390 760 440 860 480 C920 505 960 560 1000 606Z" fill="#33406d"/>
<path d="M0 380 C80 370 140 330 220 300 C300 270 340 300 400 330" fill="none" stroke="#f4b2a5" stroke-opacity=".55" stroke-width="3"/>
<path d="M0 606 L0 470 C120 450 220 420 330 440 C440 460 520 500 640 520 C740 536 800 570 860 606Z" fill="#1f2b52"/>
<path d="M0 780 C260 730 520 740 760 712 C980 688 1220 690 1600 650 L1600 900 L0 900Z" fill="#121a36"/>
<path d="M1600 700 C1340 734 1140 760 940 772 C760 784 560 830 420 900" fill="none" stroke="#252d50" stroke-width="58"/>
<path d="M1600 700 C1340 734 1140 760 940 772 C760 784 560 830 420 900" fill="none" stroke="#e9dcc0" stroke-opacity=".55" stroke-width="3" stroke-dasharray="26 22"/>
<g id="van"><g transform="translate(700 712) rotate(-5)"><path d="M4 50 L-420 6 L-420 120 L4 64Z" fill="url(#beam)"/>${vanSide('#04060c','url(#glass)')}<ellipse cx="6" cy="54" rx="6" ry="4" fill="#fff8e0"/><rect x="274" y="44" width="8" height="8" fill="#ff3d4d"/></g></g>
${pine(150,830,1.3,'#070d22')}${pine(300,860,1,'#070d22')}${pine(1470,790,1.15,'#070d22')}${pine(1340,840,.8,'#070d22')}`;
}else{
 /* other pages still need the shared gradients */
 const g=document.createElementNS('http://www.w3.org/2000/svg','svg');g.setAttribute('width','0');g.setAttribute('height','0');g.style.position='absolute';g.innerHTML=`<defs>${GLASS}${BEAM}</defs>`;B.prepend(g);
}

/* ---------- scenes: destination hero and postcards ---------- */
document.querySelectorAll('svg[data-scene]').forEach((s,i)=>{const k=s.dataset.scene;if(scenes[k])s.innerHTML=scenes[k](i)});

/* ---------- hero video ---------- */
if($('hv')){
 const v=$('hv'),hero=v.closest('.hero');
 const on=()=>{hero.classList.add('vid');if(!reduce)v.play().catch(()=>{})};
 v.addEventListener('loadeddata',on);if(v.readyState>=2)on();
 if(!reduce)v.autoplay=true;
}

/* ---------- cabin ---------- */
if($('cab')){
 const seat=(x,s)=>`<g transform="translate(${x} 250) scale(${s})"><path d="M-70 220 L-80 40 Q-80 -10 -40 -16 L40 -16 Q80 -10 80 40 L70 220Z" fill="#b98a5e"/><path d="M-70 220 L-80 40 Q-80 -10 -40 -16 L-20 -16 Q-50 -6 -50 40 L-44 220Z" fill="#9c7048"/>${[0,1,2,3].map(k=>`<path d="M-56 ${30+k*44} Q0 ${40+k*44} 56 ${30+k*44}" stroke="#7d5636" stroke-width="2" fill="none"/>`).join('')}<path d="M-46 -16 L-40 -70 Q0 -84 40 -70 L46 -16Z" fill="#c69a6c"/></g>`;
 $('cab').innerHTML=`<defs><linearGradient id="cw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4d8a"/><stop offset=".55" stop-color="#f0a99d"/><stop offset=".7" stop-color="#ffd4a8"/></linearGradient><linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c5a8a"/><stop offset="1" stop-color="#0f2547"/></linearGradient></defs><rect width="700" height="500" fill="#0b1426"/><path d="M0 0 H700 V70 Q350 30 0 70Z" fill="#141f38"/><path d="M0 66 Q350 26 700 66" stroke="#34c3c0" stroke-width="3" fill="none" opacity=".9"/><rect x="70" y="100" width="560" height="200" rx="40" fill="url(#cw)"/><rect x="70" y="220" width="560" height="80" fill="url(#cs)"/><path d="M70 222 C200 200 260 214 340 206 C420 198 520 210 630 196 L630 222Z" fill="#2c2f5c"/><circle cx="470" cy="214" r="16" fill="#fff4dc"/><rect x="70" y="100" width="560" height="200" rx="40" fill="none" stroke="#1d2a47" stroke-width="16"/><path d="M350 100 V300" stroke="#1d2a47" stroke-width="12"/>${seat(210,1)}${seat(490,1)}<rect x="320" y="370" width="60" height="130" fill="#141f38"/><rect x="326" y="350" width="48" height="24" rx="4" fill="#1d2a47"/><rect x="333" y="318" width="12" height="34" rx="4" fill="#cde9f5" opacity=".9"/><rect x="355" y="318" width="12" height="34" rx="4" fill="#cde9f5" opacity=".9"/><path d="M0 470 H700" stroke="#34c3c0" stroke-width="2" opacity=".5"/>`;
}

/* ---------- vehicle drawings ---------- */
{
 const bodies={
  sedan:`<path d="M30 140 L30 118 Q34 104 60 100 L118 94 L160 64 Q172 56 196 56 L282 56 Q300 56 316 66 L356 94 L404 102 Q426 108 428 124 L430 140 Z" fill="#0b0e16"/><path d="M168 70 L196 64 L238 64 L238 94 L136 94 Z M250 64 L284 64 Q296 64 306 72 L332 94 L250 94 Z" fill="url(#fg)"/>`,
  van:`<path d="M24 142 L24 104 Q26 90 44 84 L92 60 Q104 40 130 38 L400 38 Q426 38 430 62 L436 142 Z" fill="#0b0e16"/><path d="M104 54 Q112 46 132 46 L176 46 L176 88 L66 88 Z M190 46 L270 46 L270 88 L190 88 Z M284 46 L362 46 L362 88 L284 88 Z M376 46 L410 46 Q420 46 422 58 L424 88 L376 88 Z" fill="url(#fg)"/>`,
  bus:`<path d="M18 142 L18 100 Q20 86 36 80 L70 54 Q78 22 110 20 L420 20 Q440 20 442 44 L446 142 Z" fill="#0b0e16"/><path d="M82 46 Q90 30 112 30 L146 30 L146 84 L50 84 Z M160 30 L222 30 L222 84 L160 84 Z M236 30 L298 30 L298 84 L236 84 Z M312 30 L374 30 L374 84 L312 84 Z M388 30 L424 30 Q432 30 432 42 L434 84 L388 84 Z" fill="url(#fg)"/>`
 };
 const wheels={sedan:[110,352],van:[104,360],bus:[96,328,384]};
 document.querySelectorAll('svg[data-car]').forEach(s=>{const k=s.dataset.car;s.setAttribute('viewBox','0 0 460 180');s.innerHTML=`<defs><linearGradient id="fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f8aa8"/><stop offset="1" stop-color="#1b2338"/></linearGradient></defs><ellipse cx="230" cy="168" rx="220" ry="7" fill="#000" opacity=".16"/>${bodies[k]}<path d="M30 122 H430" stroke="#fff" stroke-opacity=".14" stroke-width="2"/>${wheels[k].map(x=>`<circle cx="${x}" cy="146" r="22" fill="#05070d"/><circle cx="${x}" cy="146" r="11" fill="#9aa3b5"/><circle cx="${x}" cy="146" r="4" fill="#05070d"/>`).join('')}`});
}

/* ---------- CTA scene ---------- */
if($('cta'))$('cta').innerHTML=`<defs><linearGradient id="cs2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a36"/><stop offset=".7" stop-color="#2b3d77"/><stop offset="1" stop-color="#9c7aa6"/></linearGradient></defs><rect width="1600" height="400" fill="url(#cs2)"/><path d="M0 400 L0 300 C200 280 360 230 520 250 C700 272 820 320 1000 300 C1200 278 1400 250 1600 270 L1600 400Z" fill="#141c3a" opacity=".9"/><path d="M0 400 L0 350 C300 330 700 360 1000 340 C1300 322 1450 330 1600 320 L1600 400Z" fill="#0a1124"/>`;

/* ---------- gallery ---------- */
if($('gal')){
 const sk=(a,b)=>`<linearGradient id="gk${a.slice(1)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
 const van=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${vanSide('#05070d','url(#glass)')}<ellipse cx="6" cy="54" rx="6" ry="4" fill="#fff8e0"/></g>`;
 const G=[
  {f:'media/galeria-1.jpg',t:'Por la Serra de Tramuntana',d:'Carreteras de montaña con un chófer que conoce cada curva.',s:`<defs>${sk('#7fb6dc','#e8f1ef')}</defs><rect width="800" height="500" fill="url(#gk7fb6dc)"/><path d="M0 300 L120 140 L210 230 L330 90 L460 240 L560 150 L680 260 L800 180 L800 500 L0 500Z" fill="#8a97ad"/><path d="M330 90 L362 128 L340 122 L330 138 L318 120 L300 126Z" fill="#fff" opacity=".85"/><path d="M0 380 L160 270 L300 340 L460 270 L620 360 L800 300 L800 500 L0 500Z" fill="#5f7a5a"/><path d="M820 330 C640 360 600 400 470 410 C330 420 300 470 120 520" stroke="#3a3f4a" stroke-width="40" fill="none"/><path d="M820 330 C640 360 600 400 470 410 C330 420 300 470 120 520" stroke="#f3eee2" stroke-width="2.5" stroke-dasharray="18 16" fill="none"/>${van(330,340,.95)}`},
  {f:'media/galeria-2.jpg',t:'Interior de piel',d:'Asientos enfrentados, climatización por zonas y agua fría a bordo.',s:`<rect width="800" height="500" fill="#17110d"/><rect x="60" y="50" width="680" height="170" rx="30" fill="#2b3d77"/><rect x="60" y="150" width="680" height="70" fill="#1d4f7a"/><circle cx="560" cy="150" r="22" fill="#ffd9b0"/><rect x="60" y="50" width="680" height="170" rx="30" fill="none" stroke="#241a14" stroke-width="14"/><path d="M60 236 H740" stroke="#34c3c0" stroke-width="3"/>${[120,300,500,680].map((x,k)=>`<g transform="translate(${x} ${k<2?300:330}) scale(${k<2?.8:1})"><rect x="-70" y="-60" width="140" height="80" rx="22" fill="#c69a6c"/><rect x="-80" y="10" width="160" height="150" rx="24" fill="#b98a5e"/><path d="M-60 60 H60 M-60 100 H60" stroke="#8a6040" stroke-width="2"/></g>`).join('')}<rect x="360" y="380" width="80" height="120" fill="#241a14"/>`},
  {f:'media/galeria-3.jpg',t:'Llegada al hotel',d:'Te dejamos en la puerta y te ayudamos con el equipaje.',s:`<defs>${sk('#9cc9e6','#f6efe2')}</defs><rect width="800" height="500" fill="url(#gk9cc9e6)"/><rect x="80" y="110" width="640" height="300" fill="#f4efe6"/><path d="M60 110 L400 40 L740 110Z" fill="#c9785a"/>${[0,1,2].map(k=>`<path d="M${170+k*170} 410 L${170+k*170} 290 Q${210+k*170} 240 ${250+k*170} 290 L${250+k*170} 410Z" fill="#5a4636"/><rect x="${178+k*170}" y="150" width="64" height="80" fill="#3f6b4a"/>`).join('')}<g fill="#d62a6b">${Array.from({length:22},(_,k)=>`<circle cx="${90+(k%11)*14}" cy="${120+Math.floor(k/11)*16+(k%3)*6}" r="9" opacity=".9"/>`).join('')}</g><rect y="410" width="800" height="90" fill="#d8cdb8"/>${van(250,360,1.05)}`},
  {f:'media/galeria-4.jpg',t:'Espacio para todo el equipaje',d:'Maletas grandes, carritos de bebé, palos de golf y bicicletas.',s:`<defs>${sk('#62b3e4','#eaf6f4')}</defs><rect width="800" height="500" fill="url(#gk62b3e4)"/><rect y="250" width="800" height="250" fill="#1e8fb0"/><path d="M200 500 C260 330 540 330 600 500Z" fill="#34c3c0"/><path d="M260 500 C320 400 480 400 540 500Z" fill="#f1e2bf"/><path d="M0 230 C120 220 200 280 260 500 L0 500Z" fill="#c9a874"/><path d="M800 220 C680 220 600 290 540 500 L800 500Z" fill="#c9a874"/>${van(250,330,1)}<g transform="translate(560 420)"><rect width="46" height="60" rx="6" fill="#0e2a47"/><rect x="56" y="10" width="40" height="50" rx="6" fill="#b98a5e"/><path d="M14 0 v-10 h18 v10" stroke="#0e2a47" stroke-width="4" fill="none"/></g>`},
  {f:'media/galeria-5.jpg',t:'Recogida en el aeropuerto de Palma',d:'A cualquier hora, también en vuelos nocturnos.',s:`<defs>${sk('#0a1a36','#2b3d77')}</defs><rect width="800" height="500" fill="url(#gk0a1a36)"/>${Array.from({length:40},(_,k)=>`<circle cx="${(k*97)%800}" cy="${(k*53)%160}" r="1.4" fill="#fff" opacity=".6"/>`).join('')}<path d="M40 200 Q400 150 760 200 L760 380 L40 380Z" fill="#1c2747"/>${Array.from({length:12},(_,k)=>`<rect x="${70+k*56}" y="215" width="44" height="150" fill="#ffd9a0" opacity="${.35+((k*7)%5)/10}"/>`).join('')}<rect y="380" width="800" height="120" fill="#121a2e"/><path d="M0 440 H800" stroke="#e9dcc0" stroke-opacity=".4" stroke-width="3" stroke-dasharray="26 20"/><path d="M270 400 L-60 360 L-60 470 L270 414Z" fill="url(#beam)"/>${van(270,350,1.05)}`}
 ];
 const gal=$('gal');
 gal.innerHTML=G.map(g=>`<figure class="gi"><div class="ph"><svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${g.s}</svg><img src="${g.f}" alt="${g.t}. ${g.d}" loading="lazy" decoding="async"></div><figcaption><b>${g.t}.</b>${g.d}</figcaption></figure>`).join('');
 gal.querySelectorAll('img').forEach(im=>{const ok=()=>{if(im.naturalWidth)im.classList.add('on')};im.addEventListener('load',ok);if(im.complete)ok()});
 const items=[...gal.children];
 const cur=()=>{const x=gal.scrollLeft;let b=0,bd=1e9;items.forEach((it,i)=>{const d=Math.abs(it.offsetLeft-gal.offsetLeft-x);if(d<bd){bd=d;b=i}});return b};
 const go=d=>{const i=Math.max(0,Math.min(items.length-1,cur()+d));gal.scrollTo({left:items[i].offsetLeft-gal.offsetLeft,behavior:reduce?'auto':'smooth'})};
 $('gprev').addEventListener('click',()=>go(-1));$('gnext').addEventListener('click',()=>go(1));
 gal.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(1)}if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}});
}

/* ---------- map ---------- */
const svg=$('map');let drawMap=()=>{};
if(svg){
 const coast='M42 433 C90 380 140 330 178 311 L255 278 C275 262 285 250 297 244 C312 220 320 200 331 189 C370 166 400 145 425 133 C500 100 580 70 646 55 L680 42 C720 30 750 14 773 8 C772 18 768 26 760 30 C740 42 722 52 705 62 L680 85 C695 92 708 98 720 100 C735 96 750 90 765 89 C758 102 750 112 740 120 C728 128 716 134 705 140 C708 160 710 175 715 190 L722 222 C760 210 795 202 830 200 C860 202 890 205 918 211 C945 240 975 262 994 289 C985 315 972 338 960 360 C930 400 900 440 875 477 C866 505 858 532 850 560 C834 595 818 630 799 666 C772 696 748 720 720 740 C690 760 664 775 637 788 C610 772 585 756 560 740 C510 715 460 697 416 677 C405 625 395 572 382 522 C365 503 348 485 330 470 L297 444 C280 452 265 460 250 470 C235 487 218 505 204 522 L187 566 C168 550 148 535 130 520 C112 505 94 490 76 477 Z';
 let mtn='';for(let i=0;i<26;i++){const t=i/25,bx=150+t*450+(rnd()-.5)*20,by=470-t*305+(rnd()-.5)*24,h=24+rnd()*34+Math.sin(t*Math.PI)*22,w=h*1.25;mtn+=`<path d="M${bx-w/2} ${by} L${bx} ${by-h} L${bx+w/2} ${by}Z" fill="#cdb48a"/><path d="M${bx} ${by-h} L${bx+w/2} ${by} L${bx+w*.1} ${by}Z" fill="#000" opacity=".14"/>`}
 let waves='';for(let i=0;i<40;i++){const x=rnd()*1010,y=rnd()*800;waves+=`<path d="M${x} ${y} q8 -6 16 0 t16 0" stroke="#fff" stroke-opacity=".25" stroke-width="2" fill="none"/>`}
 svg.innerHTML=`<defs><clipPath id="isl"><path d="${coast}"/></clipPath><linearGradient id="msea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e6f9e"/><stop offset="1" stop-color="#0e2a47"/></linearGradient></defs><rect width="1010" height="800" rx="24" fill="url(#msea)"/>${waves}<path d="${coast}" fill="#071a33" opacity=".35" transform="translate(10 14)"/><path d="${coast}" fill="#efe3c8" stroke="#fbf6ec" stroke-width="5" stroke-linejoin="round"/><g clip-path="url(#isl)">${mtn}</g><g id="routes"></g><g id="towns"></g><g id="origin"></g><g id="mvan"><circle r="17" fill="#0e2a47" stroke="#34c3c0" stroke-width="4"/><path d="M-8 3 v-6 h10 l5 4 v2 z" fill="#fff"/></g>`;
 const curve=(a,b)=>{const mx=(a.x+b.x)/2,my=(a.y+b.y)/2,dx=b.x-a.x,dy=b.y-a.y,k=.18;return `M${a.x} ${a.y} Q${mx-dy*k} ${my+dx*k} ${b.x} ${b.y}`};
 let anim=0;
 drawMap=()=>{
  const o=O[st.from],dest=D.find(d=>d.id===st.to);
  $('routes').innerHTML=D.map(d=>d.id===st.to?'':`<path d="${curve(o,d)}" stroke="#0e2a47" stroke-opacity=".3" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>`).join('')+`<path id="rt" d="${curve(o,dest)}" stroke="#0b8a8a" stroke-width="7" stroke-linecap="round" fill="none"/>`;
  $('towns').innerHTML=D.map(d=>{const on=d.id===st.to;return `<g class="town" data-id="${d.id}" role="button" tabindex="0" aria-label="${d.n}"><circle cx="${d.x}" cy="${d.y}" r="${on?11:7}" fill="${on?'#34c3c0':'#0e2a47'}" stroke="#fff" stroke-width="3"/><text class="${on?'':'dim'}" x="${d.x+d.lx}" y="${d.y+d.ly}" text-anchor="${d.a}">${d.n}</text></g>`}).join('');
  const pt=st.from==='pmi'?{lx:16,ly:30,a:'start'}:{lx:0,ly:36,a:'middle'};
  $('origin').innerHTML=`<rect x="${o.x-11}" y="${o.y-11}" width="22" height="22" rx="5" fill="#0e2a47" stroke="#fff" stroke-width="3"/><text class="lab-o" x="${o.x+pt.lx}" y="${o.y+pt.ly}" text-anchor="${pt.a}">${o.n}</text>`;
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
const vehIdx=n=>n<=3?0:n<=7?1:2;
function quote(){
 const d=D.find(x=>x.id===st.to),vi=vehIdx(st.pax),base=d.p[vi];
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
const goBook=()=>$('reserva').scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'});

if(has('reserva')){
 const opts=D.map(d=>`<option value="${d.id}">${d.n}</option>`).join('');
 $('to').innerHTML=opts;if(has('mto'))$('mto').innerHTML=opts;
 if(has('mpax'))$('mpax').innerHTML=Array.from({length:16},(_,i)=>`<option value="${i+1}">${i+1} ${i?'personas':'persona'}</option>`).join('');
 const ymd=x=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`;
 const tm=new Date();tm.setDate(tm.getDate()+1);
 ['date','mdate'].filter(has).forEach(id=>{$(id).value=ymd(tm);$(id).min=ymd(new Date())});
 $('to').addEventListener('change',e=>pick(e.target.value));
 $('from').addEventListener('change',e=>{st.from=e.target.value;update(true)});
 $('pm').addEventListener('click',()=>{st.pax=Math.max(1,st.pax-1);update()});
 $('pp').addEventListener('click',()=>{st.pax=Math.min(16,st.pax+1);update()});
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
