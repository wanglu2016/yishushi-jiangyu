'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ROOMS=[['index','疆域'],['xiangkan','相看'],['kanfa','看法'],['shese','设色'],['yufu','御府'],['zuoci','座次'],['chifu','尺幅'],['dutu','读图']];
const REPO='https://github.com/wanglu2016/yishushi-jiangyu';
const REG=['北美','中南美','英伦','法兰西','低地','德奥','伊比利亚','意大利','东欧北欧','欧洲未分','希腊罗马','埃及','撒哈拉以南','古代西亚','伊斯兰','南亚','东南亚','中国','朝鲜半岛','日本','大洋洲','无籍'];
const REGK=['NA','LA','UK','FR','NL','DE','IB','IT','EE','EU','GR','EG','AF','WA','IS','SA','SE','CN','KR','JP','OC',''];
const fmt=n=>Math.round(n).toLocaleString('en-US');
const nian=y=>y<0?'前'+(-y):''+y;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
(function(){const p=document.body.dataset.p,H=document.createElement('header');H.className='top';
 H.innerHTML='<a class="brand" href="index.html">艺术史疆域图</a><nav class="rooms">'+ROOMS.map(([k,n])=>`<a href="${k}.html"${k===p?' class="on" aria-current="page"':''}>${n}</a>`).join('')+`</nav><a class="src" href="${REPO}">源码与数据</a>`;
 document.body.prepend(H);const o=$('nav.rooms a.on',H);if(o&&o.offsetLeft>200)o.parentNode.scrollLeft=o.offsetLeft-120})();
/* 展签的分页 */
function tabs(box,list,on){const b=document.createElement('div');b.className='tabs';b.setAttribute('role','tablist');const p=document.createElement('div');p.className='pane';box.append(b,p);let cur;
 list.forEach(([k,n])=>{const t=document.createElement('button');t.textContent=n;t.dataset.k=k;t.setAttribute('role','tab');t.onclick=()=>go(k);b.append(t)});
 function go(k,keep){cur=k;$$('button',b).forEach(t=>{t.classList.toggle('on',t.dataset.k===k);t.setAttribute('aria-selected',t.dataset.k===k)});if(!keep)p.scrollTop=0;on(k,p)}
 return{go,pane:p,get cur(){return cur}}}
/* 记住看到的样子 */
const Hash={get(){const o={};decodeURIComponent(location.hash.slice(1)).split('&').forEach(s=>{const i=s.indexOf('=');if(i>0)o[s.slice(0,i)]=s.slice(i+1)});return o},
 set(o){const s=Object.entries(o).filter(([,v])=>v!==''&&v!=null&&v!==false).map(([k,v])=>k+'='+v).join('&');try{history.replaceState(null,'',s?'#'+encodeURI(s):location.pathname+location.search)}catch(e){}}};
/* 画布，按屏幕像素密度 */
function fit(cv,cb){const f=()=>{const p=cv.parentElement.getBoundingClientRect(),st=cv.dataset.fill?p:cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2.5),w=Math.max(1,Math.round(st.width)),h=Math.max(1,Math.round(st.height));if(cv.dataset.fill){cv.style.width=w+'px';cv.style.height=h+'px'}cv.width=w*d;cv.height=h*d;cv.D=d;cv.W=w;cv.H=h;cb(w,h,d)};new ResizeObserver(f).observe(cv.dataset.fill?cv.parentElement:cv);f()}
/* 拖、滚轮、双指 */
class Pan{constructor(cv,o){Object.assign(this,{cv,k:1,x:0,y:0,min:.1,max:100,click(){},hover(){},draw(){},bound:null},o);const P=new Map();let mv=0,d0=0,q=0;
 const at=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
 cv.addEventListener('wheel',e=>{e.preventDefault();const[a,b]=at(e);this.zoom(Math.exp(-Math.max(-60,Math.min(60,e.deltaY*(e.deltaMode?16:1)))*.0042),a,b)},{passive:false});
 cv.addEventListener('pointerdown',e=>{try{cv.setPointerCapture(e.pointerId)}catch(_){}P.set(e.pointerId,at(e));mv=0;if(P.size===2){const[a,b]=[...P.values()];d0=Math.hypot(a[0]-b[0],a[1]-b[1])}});
 cv.addEventListener('pointermove',e=>{const p=at(e);if(!P.has(e.pointerId)){if(e.pointerType!=='touch')this.hover(p[0],p[1],e);return}const o=P.get(e.pointerId);
  if(P.size===1){const dx=p[0]-o[0],dy=p[1]-o[1];mv+=Math.abs(dx)+Math.abs(dy);if(mv>4){this.x+=dx;this.y+=dy;this.go();this.hover(-1,-1,e)}}
  P.set(e.pointerId,p);if(P.size===2){const[a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d0)this.zoom(d/d0,(a[0]+b[0])/2,(a[1]+b[1])/2);d0=d;mv=99}});
 const up=e=>{if(P.has(e.pointerId)&&mv<=4&&P.size===1&&e.type==='pointerup'){const p=at(e);this.click(p[0],p[1],e)}P.delete(e.pointerId);d0=0};
 cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',e=>this.hover(-1,-1,e))}
 zoom(f,a,b){if(a==null){a=this.cv.W/2;b=this.cv.H/2}const k=Math.max(this.min,Math.min(this.max,this.k*f));f=k/this.k;this.x=a-(a-this.x)*f;this.y=b-(b-this.y)*f;this.k=k;this.go()}
 go(){if(this.bound)this.bound(this);if(!this.q){this.q=1;requestAnimationFrame(()=>{this.q=0;this.draw()})}}
 fly(x,y,k,ms=900){const s=[this.x,this.y,this.k],t0=performance.now(),W=this.cv.W,H=this.cv.H,c0=[(W/2-s[0])/s[2],(H/2-s[1])/s[2]];cancelAnimationFrame(this.f);if(matchMedia('(prefers-reduced-motion:reduce)').matches)ms=1;
  const step=t=>{let u=Math.min(1,(t-t0)/ms);u=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;const kk=s[2]*Math.pow(k/s[2],u),m=k===s[2]?u:(1/s[2]-1/kk)/(1/s[2]-1/k),cx=c0[0]+(x-c0[0])*m,cy=c0[1]+(y-c0[1])*m;this.k=kk;this.x=W/2-cx*kk;this.y=H/2-cy*kk;this.go();if(u<1)this.f=requestAnimationFrame(step)};this.f=requestAnimationFrame(step)}}
/* 解压 zlib：不依赖浏览器的新接口，双击打开也能用 */
function b64(s){const b=atob(s),a=new Uint8Array(b.length);for(let i=0;i<a.length;i++)a[i]=b.charCodeAt(i);return a}
const inflate=(()=>{const LB=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],LE=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0],DB=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577],DE=[0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13],OR=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
 const mk=l=>{const n=l.length,c=new Uint16Array(16),nx=new Uint16Array(16);let mx=0;for(const x of l){c[x]++;if(x>mx)mx=x}c[0]=0;let q=0;for(let i=1;i<16;i++){q=(q+c[i-1])<<1;nx[i]=q}const T=new Uint32Array(1<<mx);for(let i=0;i<n;i++){const L=l[i];if(!L)continue;let v=nx[L]++,r=0;for(let j=0;j<L;j++){r=r<<1|v&1;v>>=1}for(let j=r;j<T.length;j+=1<<L)T[j]=i<<4|L}return[T,mx]};
 let FL,FD;return a=>{let p=2,bb=0,bn=0,o=new Uint8Array(a.length*5),n=0;const need=k=>{while(bn<k){bb|=a[p++]<<bn;bn+=8}},bits=k=>{if(!k)return 0;need(k);const v=bb&(1<<k)-1;bb>>>=k;bn-=k;return v},sym=([T,m])=>{while(bn<m&&p<a.length+4){bb|=(a[p++]||0)<<bn;bn+=8}const e=T[bb&(1<<m)-1],L=e&15;bb>>>=L;bn-=L;return e>>4},room=k=>{if(n+k>o.length){const z=new Uint8Array(Math.max(o.length*2,n+k));z.set(o);o=z}};
  if(!FL){const l=new Uint8Array(288);l.fill(8,0,144);l.fill(9,144,256);l.fill(7,256,280);l.fill(8,280,288);FL=mk(l);FD=mk(new Uint8Array(30).fill(5))}
  for(let last=0;!last;){last=bits(1);const t=bits(2);if(t===0){while(bn>=8){p--;bn-=8}bb=0;bn=0;const L=a[p]|a[p+1]<<8;p+=4;room(L);o.set(a.subarray(p,p+L),n);n+=L;p+=L;continue}
   let l=FL,d=FD;if(t===2){const hl=bits(5)+257,hd=bits(5)+1,hc=bits(4)+4,cl=new Uint8Array(19);for(let i=0;i<hc;i++)cl[OR[i]]=bits(3);const ct=mk(cl),L=new Uint8Array(hl+hd);for(let i=0;i<hl+hd;){const s=sym(ct);if(s<16)L[i++]=s;else{let v=0,r;if(s===16){v=L[i-1];r=3+bits(2)}else r=s===17?3+bits(3):11+bits(7);while(r--)L[i++]=v}}l=mk(L.subarray(0,hl));d=mk(L.subarray(hl))}
   for(;;){const s=sym(l);if(s<256){room(1);o[n++]=s}else if(s===256)break;else{const i=s-257,L=LB[i]+bits(LE[i]),j=sym(d),D=DB[j]+bits(DE[j]);room(L);for(let q=0;q<L;q++,n++)o[n]=o[n-D]}}}
  return o.subarray(0,n)}})();
const unz=s=>inflate(b64(s));
/* 图像：向博物馆取，取不到就算了 */
const Pic={m:new Map(),q:[],on:0,cb(){},get(u){let e=this.m.get(u);if(!e){e={s:0,u};this.m.set(u,e);this.q.push(e);this.run()}else if(e.s===0){const i=this.q.indexOf(e);if(i>=0&&i<this.q.length-30){this.q.splice(i,1);this.q.push(e)}}return e.s===2?e.i:null},
 run(){while(this.on<8&&this.q.length){const e=this.q.pop();this.on++;e.s=1;const i=new Image();i.referrerPolicy='no-referrer';const t=setTimeout(()=>{i.src='';done(3)},20000);let z=0;const done=s=>{if(z)return;z=1;clearTimeout(t);this.on--;e.s=s;if(s===2){e.i=i;this.cb()}this.run()};i.onload=()=>done(2);i.onerror=()=>done(3);i.src=e.u}if(this.q.length>400)this.q.splice(0,this.q.length-400).forEach(e=>this.m.delete(e.u))}};
const GUAN={met:['大都会艺术博物馆',i=>'https://www.metmuseum.org/art/collection/search/'+i],moma:['现代艺术博物馆',i=>'https://www.moma.org/collection/works/'+i],nga:['美国国家美术馆',i=>`https://www.nga.gov/artworks/${i}`],cma:['克利夫兰艺术博物馆',i=>'https://www.clevelandart.org/art/'+i],mia:['明尼阿波利斯艺术博物馆',i=>'https://collections.artsmia.org/art/'+i]};
const GK=['met','moma','nga','cma','mia'];
function picURL(g,id,key,w=400){if(!key)return'';if(g==='nga')return`https://api.nga.gov/iiif/${key}/full/!${w},${w}/0/default.jpg`;if(g==='cma')return key===1?`https://openaccess-cdn.clevelandart.org/${id}/${id}_web.jpg`:key;if(g==='mia')return`https://1.api.artsmia.org/${w<=400?400:800}/${id}.jpg`;return''}
