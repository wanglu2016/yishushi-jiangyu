'use strict';
(()=>{
const X=XK,N=X.n.map((a,i)=>({i,n:a[0],y:a[1],a:a[2],r:a[3],k:a[4],x:a[5],Y:a[6],s:a[7],en:a[8],dn:a[9],up:a[10],p:a[11],pa:[],ch:[]}));
X.e.forEach(([a,b,s])=>{N[a].pa.push([b,s]);N[b].ch.push([a,s])});const ix={};N.forEach(o=>ix[o.n]=o.i);
const KN={画:'绘画',塑:'雕塑',版:'版画',影:'照片',书:'书与写本',织:'织物',瓷:'陶瓷',璃:'玻璃窗',装:'装置'};
const RN={CN:'中国',KR:'朝鲜半岛',JP:'日本',SA:'南亚',SE:'东南亚',OC:'大洋洲',WA:'西亚',IS:'伊斯兰',EG:'埃及',AF:'非洲',GR:'希腊罗马',EE:'东欧北欧',IT:'意大利',IB:'伊比利亚',FR:'法兰西',NL:'低地',DE:'德奥',UK:'英伦',NA:'北美',LA:'中南美'};
let sel=-1,th=-1,only=0,set=null,hov=-1;
const stage=$('#stage');stage.innerHTML=`<div class="title"><div class="big">谁看过谁</div><div class="sub">${N.length}件名作，${X.e.length}条目光。亮金是有据可查地看过这一件，暗线是看过同一路的东西</div></div><div class="ctl tr"><div class="seg"><button id="on">只看有据可查的</button></div><div class="seg"><button data-z="1.6" aria-label="放大">＋</button><button data-z=".62" aria-label="缩小">－</button><button data-z="0">全图</button></div></div><canvas id="cv" data-fill="1"></canvas><div class="tip" id="tip" hidden></div>`;
const cv=$('#cv'),g=cv.getContext('2d'),tip=$('#tip');
const pz=new Pan(cv,{min:.05,max:3,draw,click(a,b){const i=near(a,b);i<0?(F&&(clear(),T.go('jian'))):pick(i)},hover(a,b){const i=a<0?-1:near(a,b);cv.style.cursor=i<0?'grab':'pointer';if(i===hov)return;hov=i;pz.go()},bound(p){const w=cv.W,h=cv.H,W=X.W*p.k,H=X.H*p.k;p.x=W<w?Math.max(0,Math.min(w-W,p.x)):Math.max(w-W-120,Math.min(120,p.x));p.y=H<h?Math.max(40,Math.min(h-H,p.y)):Math.max(h-H-60,Math.min(110,p.y))}});
let k0=.2;function home(f){const w=cv.W,h=cv.H,m=w<620?[8,104,130]:[26,92,52];k0=Math.min((w-m[0]*2)/X.W,(h-m[1]-m[2])/X.H);const kx=(w-m[0]*2)/X.W;const k=w<620?Math.max(k0,kx):k0;pz.min=k*.75;const x=(w-X.W*k)/2,y=m[1]+Math.max(0,(h-m[1]-m[2]-X.H*k)/2);f?pz.fly((w/2-x)/k,(h/2-y)/k,k):(pz.k=k,pz.x=x,pz.y=y,pz.go());k0=k}
function near(a,b){let q=-1,d=1e9;for(const o of N){if(F&&!F.has(o.i))continue;const e=Math.hypot(o._x-a,o._y-b);if(e<d){d=e;q=o.i}}return d<(F?Math.max(26,FS*.8):Math.max(16,22*pz.k*1.6))?q:-1}
/* 聚焦：来路在左，去处在右；一条线就从头摆到尾 */
let F=null,Fo=null,ft=0,FS=40,fa=0;
function focus(m){Fo=F;F=m;if(!m){ft=0;pz.go();return}const t0=performance.now(),rm=matchMedia('(prefers-reduced-motion:reduce)').matches;for(const o of N){o.fx=o._x||0;o.fy=o._y||0}cancelAnimationFrame(fa);const f=t=>{ft=rm?1:Math.min(1,(t-t0)/620);pz.go();if(ft<1)fa=requestAnimationFrame(f)};fa=requestAnimationFrame(f)}
function treeOf(i){const w=cv.W,h=cv.H,v=w<620,R=walk(i),m=new Map(),col={},DM=v?1:3;for(const[a,d]of R.up)if(d&&d<=DM)(col[-d]=col[-d]||[]).push(a);for(const[a,d]of R.dn)if(d&&d<=DM&&!R.up.has(a))(col[d]=col[d]||[]).push(a);
 const ks=Object.keys(col).map(Number),L=Math.max(0,...ks.map(k=>-k)),Q=Math.max(0,...ks),cap=v?4:8;for(const k of ks){if(col[k].length>cap)col[k]=col[k].sort((a,b)=>N[b].dn+N[b].ch.length*3-N[a].dn-N[a].ch.length*3).slice(0,cap)}
 const top=v?104:118,bot=v?168:52,x0=v?20:92,W=w-2*x0,H=h-top-bot;const n=L+Q,pos=k=>n?(k+L)/n:.5;let mx=1;m.set(i,v?[w/2,top+H*pos(0)]:[x0+W*pos(0),top+H*.5]);
 const place=k=>{const l=col[k];if(!l)return;const bar=a=>{const e=k<0?N[a].ch:N[a].pa,q=e.filter(z=>m.has(z[0])).map(z=>v?m.get(z[0])[0]:m.get(z[0])[1]);return q.length?q.reduce((a,b)=>a+b)/q.length:0};l.sort((a,b)=>bar(a)-bar(b)||N[a].y-N[b].y);mx=Math.max(mx,l.length);const span=v?W:H,st=Math.min(v?120:150,span/l.length),z=(v?w/2:top+H/2)-st*(l.length-1)/2;l.forEach((a,j)=>m.set(a,v?[z+j*st,top+H*pos(k)]:[x0+W*pos(k),z+j*st]))};for(let d=1;d<=DM;d++){place(-d);place(d)}
 FS=Math.min(v?46:84,(v?W/mx*.5:H/mx*.52),v?H/(n+1)*.4:W/(n+1)*.5);return m}
function lineOf(l){const w=cv.W,h=cv.H,v=w<620,n=l.length,top=v?104:124,bot=v?160:56,x0=v?46:90,W=w-2*x0,H=h-top-bot;let c=v?3:Math.ceil(Math.sqrt(n*W/H*.95));c=Math.min(c,n);const rws=Math.ceil(n/c),m=new Map();l.forEach((i,j)=>{const a=Math.floor(j/c),b=j%c,cc=a===rws-1?n-a*c:c;m.set(i,[c>1?x0+W*b/(c-1):w/2,top+H*(a+.42)/rws])});FS=Math.min(96,W/c*.62,H/rws*.46);return m}
/* 上溯下探，记住隔了几层 */
function walk(i){const up=new Map([[i,0]]),dn=new Map([[i,0]]),go=(m,f)=>{const q=[i];while(q.length){const a=q.shift();for(const[b,s]of N[a][f]){if(only&&s)continue;if(!m.has(b)){m.set(b,m.get(a)+1);q.push(b)}}}};go(up,'pa');go(dn,'ch');return{up,dn}}
function icon(c,k,x,y,s,col,fill){c.strokeStyle=col;c.fillStyle=fill;c.lineWidth=Math.max(1,s*.09);c.beginPath();const w=s;if(k==='塑'){c.moveTo(x-w*.42,y+w*.55);c.lineTo(x+w*.42,y+w*.55);c.moveTo(x-w*.24,y+w*.55);c.lineTo(x-w*.16,y-w*.05);c.arc(x,y-w*.32,w*.27,Math.PI*.8,Math.PI*2.2);c.lineTo(x+w*.24,y+w*.55)}
 else if(k==='书'){c.moveTo(x,y-w*.36);c.lineTo(x-w*.6,y-w*.45);c.lineTo(x-w*.6,y+w*.35);c.lineTo(x,y+w*.45);c.lineTo(x+w*.6,y+w*.35);c.lineTo(x+w*.6,y-w*.45);c.closePath();c.moveTo(x,y-w*.36);c.lineTo(x,y+w*.45)}
 else if(k==='瓷'){c.moveTo(x-w*.18,y-w*.55);c.lineTo(x+w*.18,y-w*.55);c.quadraticCurveTo(x+w*.12,y-w*.3,x+w*.42,y-w*.05);c.quadraticCurveTo(x+w*.4,y+w*.4,x+w*.2,y+w*.55);c.lineTo(x-w*.2,y+w*.55);c.quadraticCurveTo(x-w*.4,y+w*.4,x-w*.42,y-w*.05);c.quadraticCurveTo(x-w*.12,y-w*.3,x-w*.18,y-w*.55)}
 else if(k==='影'){c.rect(x-w*.5,y-w*.5,w,w);c.moveTo(x+w*.26,y);c.arc(x,y,w*.26,0,7)}
 else if(k==='织'){c.rect(x-w*.55,y-w*.4,w*1.1,w*.7);for(let i=-2;i<=2;i++){c.moveTo(x+i*w*.22,y+w*.3);c.lineTo(x+i*w*.22,y+w*.55)}}
 else if(k==='版'){c.rect(x-w*.42,y-w*.55,w*.84,w*1.1);c.rect(x-w*.26,y-w*.39,w*.52,w*.78)}
 else if(k==='装'||k==='璃'){c.moveTo(x,y-w*.55);c.lineTo(x+w*.55,y);c.lineTo(x,y+w*.55);c.lineTo(x-w*.55,y);c.closePath()}
 else c.rect(x-w*.6,y-w*.44,w*1.2,w*.88);c.fill();c.stroke()}
const GOLD='#f3c969',CRM='#f4e6cf',WALL='#6b1c1c';
function draw(){const D=cv.D,w=cv.W,h=cv.H,{k,x:px,y:py}=pz;g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,w,h);const sx=v=>px+v*k,sy=v=>py+v*k,E=F?1-Math.pow(1-ft,3):0;for(const o of N){const a=sx(o.x),b=sy(o.Y),t=F&&F.get(o.i);if(t){o._x=o.fx+(t[0]-o.fx)*E;o._y=o.fy+(t[1]-o.fy)*E}else{o._x=a;o._y=b}}
 /* 地方 */
 g.textBaseline='middle';g.textAlign='left';g.globalAlpha=1-E;X.L.forEach(([n,c,b],i)=>{const t=sy(c-b/2);g.fillStyle=i%2?'rgba(0,0,0,.09)':'rgba(255,255,255,.028)';g.fillRect(0,t,w,b*k)});
 const R=sel>=0?walk(sel):null,S=th>=0?new Set(X.t[th][1]):null,on=i=>F?F.has(i):true;
 /* 目光 */
 const seg=(a,b,s,al,lw,col)=>{const A=N[a],B=N[b],x1=A._x,y1=A._y,x2=B._x,y2=B._y;if(Math.max(x1,x2)<-50||Math.min(x1,x2)>w+50)return;const vt=F&&w<620&&R,m=vt?0:(x1-x2)*.45,q=vt?(y1-y2)*.45:0;g.globalAlpha=al;g.strokeStyle=col;g.lineWidth=lw;g.setLineDash(s?[3,4]:[]);g.beginPath();g.moveTo(x1,y1);if(F&&!vt&&Math.abs(x1-x2)<40){const z=46+Math.abs(y1-y2)*.16;g.bezierCurveTo(x1+z,y1,x2+z,y2,x2,y2)}else g.bezierCurveTo(x1-m,y1-q,x2+m,y2+q,x2,y2);g.stroke()};
 for(const[a,b,s]of X.e){if(only&&s)continue;if(!R&&!S)seg(a,b,s,s?.26:.62,s?1:1.4,s?CRM:GOLD);else{const act=R?(R.up.has(a)&&R.up.has(b))||(R.dn.has(a)&&R.dn.has(b)):S.has(a)&&S.has(b);if(!act&&E<1)seg(a,b,s,.07*(1-E),1,CRM)}}
 if(R||S)for(const[a,b,s]of X.e){if(only&&s)continue;const u=R&&R.up.has(a)&&R.up.has(b),d=R&&R.dn.has(a)&&R.dn.has(b);if(F&&F.has(a)&&F.has(b)&&(R?u||d:1)){const z=R?Math.min(u?R.up.get(b):9,d?R.dn.get(a):9):1;seg(a,b,s,Math.max(.4,1-(z-1)*.14),z===1?2.6:1.6,u?GOLD:R?'#a9d3e6':GOLD)}}
 if(S){const l=X.t[th][1];for(let i=1;i<l.length;i++){const has=X.e.some(e=>e[0]===l[i]&&e[1]===l[i-1]);if(!has)seg(l[i],l[i-1],1,.45,1.2,CRM)}}
 g.globalAlpha=1;g.setLineDash([]);
 /* 作品 */
 const imp=o=>o.ch.length*2+o.pa.length+(o.p?1:0)+Math.min(4,o.dn/12)+(o.y>=1200&&o.y<1950?1:0),ord=[...N].sort((a,b)=>(b.i===sel)-(a.i===sel)||on(b.i)-on(a.i)||imp(b)-imp(a)),bx=[],lo=k<.34;
 for(const o of N){const x=o._x,y=o._y;if(x<-60||x>w+60||y<-60||y>h+60)continue;const a=on(o.i),big=o.i===sel||o.i===hov,s0=Math.max(5,Math.min(30,20*Math.pow(k,.62)*1.3)),s=F&&a?s0+((o.i===sel?FS*1.12:FS)*.5-s0)*E:s0*(big?1.35:1);g.globalAlpha=a?1:.22*(1-E);if(g.globalAlpha<.01)continue;const im=(k>.42||F)&&a?thumb(o):null;if(im){const r=im.width/im.height,q=s*(F?2:2.1),iw=r>1?q:q*r,ih=r>1?q/r:q;g.drawImage(im,x-iw/2,y-ih/2,iw,ih);g.strokeStyle=big?GOLD:CRM;g.lineWidth=1.2;g.strokeRect(x-iw/2,y-ih/2,iw,ih)}else icon(g,o.k,x,y,s,big?GOLD:CRM,o.i===sel?GOLD:WALL);if(!lo)bx.push([x-s*.6-2,y-s*.6-2,x+s*.6+2,y+s*.6+2]);o._s=s}
 g.textAlign='center';for(const o of ord){let x=o._x;const y=o._y;if(x<-60||x>w+60||y<-40||y>h+40)continue;const a=on(o.i),big=o.i===sel||o.i===hov;if(F&&!a)continue;const f=big?16:Math.max(12.5,Math.min(15.5,13+k*2)),nm=o.n.replace(/（.*/,'');g.font=`${big?700:400} ${f}px Heiti,sans-serif`;const tw=g.measureText(nm).width/2+3;if(x>0&&x<w)x=Math.max(tw+3,Math.min(w-tw-3,x));const im=F?o._s*.98:o.p&&o.p.length===1&&k>.42?o._s*1.05:o._s*.62;let ty=y+im+f*.75,b=[x-tw,ty-f*.62,x+tw,ty+f*.62];const hit=b=>bx.some(q=>q[0]<b[2]&&q[2]>b[0]&&q[1]<b[3]&&q[3]>b[1]);if(!big&&!F&&hit(b)){ty=y-im-f*.6;b=[x-tw,ty-f*.62,x+tw,ty+f*.62];if(hit(b)&&!(R&&(R.up.get(o.i)===1||R.dn.get(o.i)===1)||S&&S.has(o.i)))continue}bx.push(b);if(big||R||S||lo){g.globalAlpha=lo&&!big?.72:.85;g.fillStyle=WALL;g.fillRect(b[0],b[1],b[2]-b[0],b[3]-b[1]+(F?14:0))}g.globalAlpha=1;g.fillStyle=big?GOLD:'#fbf3e6';g.fillText(nm,x,ty);if(k>.5||big||F){g.font='12px Heiti,sans-serif';g.fillStyle='rgba(251,243,230,.72)';const yy=ty+f*1.05;if(F||!hit([x-20,yy-6,x+20,yy+6]))g.fillText(nian(o.y),x,yy)}}
 g.globalAlpha=1;if(F){stage.classList.add('foc');return}stage.classList.remove('foc');
 stage.classList.toggle('in',k>k0*1.06);
 /* 边上的地名、脚下的年代 */
 g.textAlign='left';g.font='13px Heiti,sans-serif';if(w>=620||k>k0*1.3)X.L.forEach(([n,c,b])=>{if(b*k<17)return;const y=Math.max(sy(c-b/2)+11,Math.min(sy(c+b/2)-11,Math.max(108,Math.min(h-50,sy(c)))));if(y<100||y>h-36)return;const t=g.measureText(n).width;g.fillStyle='rgba(74,18,18,.86)';g.fillRect(0,y-11,t+18,22);g.fillStyle='rgba(251,243,230,.86)';g.fillText(n,9,y+1)});
 const mob=w<620?84:0;g.fillStyle='#4a1212';g.fillRect(0,h-30-mob,w,30+mob);g.textAlign='center';const T2=[-30000,-3000,-1000,-500,1,500,1000,1200,1300,1400,1500,1600,1700,1800,1850,1900,1950,2000],u=[];for(const t of T2){const q=inv(t);if(q==null)continue;const x=sx(q);if(x<24||x>w-24||u.some(z=>Math.abs(z-x)<56))continue;u.push(x);g.fillStyle='rgba(251,243,230,.8)';g.fillText(t===1?'公元元年':nian(t),x,h-15-mob)}}
const byx=[...N].sort((a,b)=>a.y-b.y);function inv(y){let i=byx.findIndex(o=>o.y>=y);if(i<0)return null;const a=byx.slice(Math.max(0,i-4),i+5);return a.reduce((s,o)=>s+o.x,0)/a.length}
function thumb(o){if(!o.p)return null;if(o.p.length===1)return local(o.p[0]);if(o.p[2])return Pic.get(picURL(o.p[0],o.p[1],o.p[2],400));return null}Pic.cb=()=>pz.go();
const loc={};function local(n){let e=loc[n];if(!e){e=loc[n]=new Image();e.onload=()=>pz.go();e.src=`assets/tu/${n}.jpg`}return e.complete&&e.naturalWidth?e:null}
function clear(){sel=-1;th=-1;focus(null);head();save();pz.go()}
function head(){const b=$('.title .big',stage),u=$('.title .sub',stage);b.textContent=sel>=0?N[sel].n.replace(/（.*/,''):th>=0?X.t[th][0]:'谁看过谁';u.textContent=sel>=0?(cv.W<620?'上面是它看过的，下面是看过它的':'左边是它看过的，右边是看过它的'):th>=0?X.t[th][2]:HS}
const HS=$('.title .sub').textContent;
function pick(i){sel=i;th=-1;hov=-1;save();focus(treeOf(i));head();T.go('jian');if(innerWidth<=820)$('#label').scrollIntoView({behavior:'smooth',block:'nearest'})}
const T=tabs($('#label'),[['jian','这一件'],['xian','几条线'],['duo','被看得最多'],['shuo','说明']],render);
const li=(l,f)=>l.map(([i,s])=>`<button class="row" data-i="${i}"><span>${N[i].n}</span><span class="n">${f?f(N[i]):nian(N[i].y)}</span></button>`).join('');
function bind(p){$$('[data-i]',p).forEach(b=>b.onclick=()=>pick(+b.dataset.i));$$('[data-t]',p).forEach(b=>b.onclick=()=>{th=+b.dataset.t;sel=-1;save();focus(lineOf(X.t[th][1]));head();T.go('xian')})}
function find(p){const f=$('.find',p),h=$('.hits',p);if(!f)return;f.oninput=()=>{const q=f.value.trim().toLowerCase();h.innerHTML=q?li(N.filter(o=>(o.n+o.a+o.en).toLowerCase().includes(q)).slice(0,9).map(o=>[o.i])):'';bind(h)}}
function render(k,p){const F='<input class="find" placeholder="找作品或作者，如 奥林匹亚、董源" aria-label="找作品"><div class="hits"></div>';
 if(k==='jian'){if(sel<0)p.innerHTML=F+`<h2>看画的人，后来都画画了</h2><p>画家先是看画的人。毕加索在朋友家里反复看格列柯，凡·高把广重的雨描下来放大，董其昌给自己选了一位死了六百多年的老师。</p><p>一条线连着两件作品，右边的那一件，看过左边的那一件。点一件，<b style="color:#8a6410">金线</b>通向它看过的，<b style="color:#2b6480">蓝线</b>通向看过它的。</p><h3>从哪里看起</h3>${li(['奥林匹亚','亚维农的少女','青弁图','犍陀罗佛像','雨中大桥（仿广重）','格尔尼卡','宫娥','黑方块'].map(n=>[ix[n]]),o=>o.a||nian(o.y))}`;
  else{const o=N[sel],d=o.pa.filter(e=>!e[1]),s=o.pa.filter(e=>e[1]),c=o.ch;const nm=o.n.replace(/（.*/,'');let lk='';if(o.p&&o.p.length>1)lk=`<a href="${GUAN[o.p[0]][1](o.p[1])}" target="_blank" rel="noopener">${GUAN[o.p[0]][0]}</a>　`;
   p.innerHTML=F+`<div id="pc"></div><h2>${nm}</h2><p class="meta">${o.a?o.a+'，':''}约${nian(o.y)}年<br>${RN[o.r]}，${KN[o.k]}</p><p>${o.s}</p>${d.length?'<h3>看过这一件</h3>'+li(d):''}${s.length?'<h3>看过这一路的东西</h3>'+li(s):''}${c.length?`<h3>后来看它的</h3>`+li(c):''}${o.dn>c.length?`<p class="meta" style="margin-top:12px">一层层传下去，连着后来的${o.dn}件。</p>`:''}<p class="meta" style="margin-top:14px">看图：${lk}<a href="https://commons.wikimedia.org/w/index.php?search=${encodeURIComponent(o.en||o.n)}" target="_blank" rel="noopener">维基共享资源</a></p>`;
   if(o.p){const put=s=>{const i=new Image();i.className='pic';i.referrerPolicy='no-referrer';i.alt=o.n;i.onload=()=>{const c=$('#pc',p);if(c&&sel===o.i)c.replaceChildren(i)};i.src=s};if(o.p.length===1)put(`assets/tu/${o.p[0]}.jpg`);else if(o.p[2])put(picURL(o.p[0],o.p[1],o.p[2],800));else if(o.p[0]==='met')fetch('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+o.p[1]).then(r=>r.json()).then(j=>j.primaryImageSmall&&put(j.primaryImageSmall)).catch(()=>{})}}
  find(p)}
 if(k==='xian')p.innerHTML=(th>=0?`<h2>${X.t[th][0]}</h2><p>${X.t[th][2]}</p>${li(X.t[th][1].map(i=>[i]))}<h3>别的线</h3>`:'<h2>几条线</h2><p>挑一条，从头走到尾。</p>')+X.t.map((t,i)=>i===th?'':`<button class="row" data-t="${i}"><span>${t[0]}</span><span class="n">${nian(N[t[1][0]].y)}至${nian(N[t[1][t[1].length-1]].y)}</span></button>`).join('');
 if(k==='duo'){const a=[...N].sort((a,b)=>b.ch.length-a.ch.length||b.dn-a.dn).slice(0,16);p.innerHTML='<h2>被看得最多</h2><p>直接连着多少件后来的作品。只在这张图里算，换一批作品，名次就不同。</p>'+li(a.map(o=>[o.i]),o=>o.ch.length+'件')}
 if(k==='shuo')p.innerHTML=`<h2>这张图怎么来的</h2><p>${N.length}件作品由AI（Claude）挑选、写说明、连线，没有逐条请专家核对。会有错，也一定有偏心：欧洲和中国的认识得多，别处的少。</p><p><b>亮金的线</b>，是画家自己说过、画里明明白白抄过、或学界公认看过的。<b>虚线</b>只说明后来的人接触过这一路东西，未必见过这一件；古代的线几乎都是虚的。</p><p>没有连线，不等于没有看过。</p><p>横着大致是年代，画得多的时候拉得宽；竖着按地方分开。同一格里的高低没有意思。</p><p>仍在版权期内的作品不放图，只给出馆藏页面的链接。</p><p class="meta">数据表：<a href="data/mingzuo.csv">mingzuo.csv</a>。底本在 data/zuopin/，一行一件，欢迎改。</p>`;
 bind(p)}
$('#on').onclick=e=>{only=only?0:1;e.target.classList.toggle('on',!!only);if(sel>=0)focus(treeOf(sel));pz.go()};
$$('[data-z]').forEach(b=>b.onclick=()=>{const z=+b.dataset.z;z?pz.zoom(z):(clear(),home(1),T.go(T.cur))});
addEventListener('keydown',e=>{if(e.key==='Escape'&&e.target.tagName!=='INPUT'){clear();home(1);T.go('jian')}});
function save(){Hash.set({w:sel>=0?N[sel].n:'',x:th>=0?X.t[th][0]:''})}
const q=Hash.get();let first=1;fit(cv,()=>{if(first){first=0;home();if(q.w&&ix[q.w]!=null)(draw(),pick(ix[q.w]));else if(q.x){th=X.t.findIndex(t=>t[0]===q.x);if(th>=0){draw();focus(lineOf(X.t[th][1]));head();T.go('xian')}}}else{if(sel>=0)focus(treeOf(sel));else if(th>=0)focus(lineOf(X.t[th][1]));else home()}});if(sel<0&&th<0)T.go('jian');document.fonts&&document.fonts.ready.then(()=>pz.go());
})();
