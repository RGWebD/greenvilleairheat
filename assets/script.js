(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const root=document.documentElement;
/* boot intro */
const boot=$('.boot');
if(boot){if(RM||sessionStorage.getItem('gah_boot')){boot.remove()}else{sessionStorage.setItem('gah_boot','1');boot.hidden=false;const b=$('[data-bt]',boot);let n=58;const iv=setInterval(()=>{n+=1;b.textContent=n;if(n>=72)clearInterval(iv)},70);
 const end=()=>{if(!boot.isConnected)return;clearInterval(iv);boot.classList.add('out');setTimeout(()=>boot.remove(),460);removeEventListener('keydown',end)};
 boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2200)}}
/* meter + header state + mbar */
const mbar=$('.mbar');let ticking=false;
const onS=()=>{const h=root.scrollHeight-innerHeight;const p=h>0?scrollY/h:0;root.style.setProperty('--sp',p.toFixed(4));document.body.classList.toggle('scrolled',scrollY>40);
 const mt=$('.meter .mt');if(mt)mt.textContent=Math.round(68+p*8)+'°';if(mbar)mbar.classList.toggle('show',scrollY>420);ticking=false;loopUpd()};
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onS)}},{passive:true});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.classList.contains('gauge'))odoGo(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('[data-r]').forEach(el=>RM?(el.classList.add('in'),el.classList.contains('gauge')&&odoGo(el)):io.observe(el));
function odoGo(scope){$$('.odo',scope).forEach(o=>$$('.oc',o).forEach((c,i)=>{const d=+c.dataset.d;const s=c.firstElementChild;s.style.transitionDelay=(i*120)+'ms';s.style.transform=`translateY(-${d}em)`}))}
/* mobile menu + dropdown */
const bg=$('.burger'),mn=$('#mnav');if(bg&&mn){bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;document.body.style.overflow=o?'':'hidden';bg.setAttribute('aria-label',o?'Open menu':'Close menu')})}
$$('.acc').forEach(a=>a.addEventListener('click',()=>{const o=a.getAttribute('aria-expanded')==='true';a.setAttribute('aria-expanded',!o);$('#'+a.getAttribute('aria-controls')).hidden=o;a.lastElementChild.textContent=o?'+':'–'}));
const dd=$('.dd'),ddb=$('.dd-btn');if(dd&&ddb){ddb.addEventListener('click',e=>{e.stopPropagation();const o=dd.classList.toggle('open');ddb.setAttribute('aria-expanded',o)});document.addEventListener('click',e=>{if(!dd.contains(e.target)){dd.classList.remove('open');ddb.setAttribute('aria-expanded','false')}});addEventListener('keydown',e=>{if(e.key==='Escape'){dd.classList.remove('open');ddb.setAttribute('aria-expanded','false')}})}
/* demo pill */
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
/* live status (America/Chicago) */
const H=[[7,19],[7,19],[7,19],[7,19],[7,19],[9,15],[9,15]],DN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
function ct(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/Chicago',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>f.find(p=>p.type===t).value;const wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(g('weekday'));return{d:wd,m:(+g('hour')%24)*60+(+g('minute'))}}
const fmt=h=>(h%12||12)+(h<12?' AM':' PM');
function status(){const {d,m}=ct();const [o,c]=H[d];let txt,open=false;
 if(m>=o*60&&m<c*60){open=true;txt=`Open now · until ${fmt(c)}`}else if(m<o*60){txt=`Closed · opens ${fmt(o)} today`}else{const n=(d+1)%7;txt=`Closed · opens ${DN[n]==DN[(d+1)%7]?'tomorrow':DN[n]} ${fmt(H[n][0])}`}
 $$('[data-status]').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);$('.st',s).textContent=txt});
 $$('.hrs li').forEach(li=>li.classList.toggle('today',+li.dataset.d===d))}
status();setInterval(status,60000);
/* vent carousel */
$$('.vent').forEach(v=>{setTimeout(()=>v.classList.add('open'),RM?0:350);if(!v.hasAttribute('data-car'))return;
 const ims=$$('.vwin img',v),cap=$('.dt-c',v),num=$('.vn',v);let i=0,t=null,hov=false;
 const show=n=>{n=(n+ims.length)%ims.length;if(n===i)return;const nx=ims[n];nx.loading='eager';
  const swap=()=>{ims[i].classList.remove('on');nx.classList.add('on');i=n;cap.textContent=nx.dataset.cap;if(num)num.textContent=String(i+1).padStart(2,'0')+' / '+String(ims.length).padStart(2,'0')};
  if(RM){swap();return}v.classList.add('shut');setTimeout(()=>{swap();v.classList.remove('shut')},360)};
 $('.vp',v).addEventListener('click',()=>{show(i-1);rs()});$('.vx',v).addEventListener('click',()=>{show(i+1);rs()});
 const rs=()=>{clearInterval(t);if(!RM)t=setInterval(()=>{if(!hov&&!document.hidden)show(i+1)},5600)};
 v.addEventListener('mouseenter',()=>hov=true);v.addEventListener('mouseleave',()=>hov=false);v.addEventListener('focusin',()=>hov=true);v.addEventListener('focusout',()=>hov=false);
 setTimeout(()=>ims.forEach(m=>m.loading='eager'),1400);rs()});
/* comfort dial */
const MC={cool:['#3ec5ff','68','COOL',-66,22],heat:['#ff6a2b','74','HEAT',-22,42],care:['#3ddc84','72','AUTO',22,62],power:['#ffd23f','72','POWER',66,82]};const ORD=['cool','heat','care','power'];
$$('[data-dial]').forEach(w=>{const tabs=$$('[role=tab]',w),dial=$('.dial',w);
 const set=(m,focus)=>{const c=MC[m];w.style.setProperty('--mc',c[0]);w.style.setProperty('--ang',c[3]+'deg');w.style.setProperty('--arc',c[4]);
  $('[data-dset]',w).textContent=c[1];$('[data-dl]',w).textContent='MODE '+c[2];
  tabs.forEach(t=>{const on=t.dataset.m===m;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;if(on&&focus)t.focus()});
  $$('[role=tabpanel]',w).forEach(p=>p.hidden=p.id!=='dp-'+m);const sec=w.closest('section');if(sec)sec.style.setProperty('--mc',c[0]);w.dataset.cur=m;document.dispatchEvent(new CustomEvent('gahmode',{detail:c[0]}))};
 tabs.forEach(t=>{t.addEventListener('click',()=>set(t.dataset.m));t.addEventListener('keydown',e=>{const k=ORD.indexOf(w.dataset.cur||'cool');let n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(k+1)%4;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(k+3)%4;if(e.key==='Home')n=0;if(e.key==='End')n=3;if(n!==null){e.preventDefault();set(ORD[n],true)}})});
 let drag=false;const ang=e=>{const r=dial.getBoundingClientRect();return Math.atan2(e.clientX-(r.left+r.width/2),-(e.clientY-(r.top+r.height/2)))*180/Math.PI};
 const pick=a=>{let best='cool',bd=1e9;ORD.forEach(m=>{const d=Math.abs(MC[m][3]-a);if(d<bd){bd=d;best=m}});if(best!==w.dataset.cur)set(best)};
 dial.addEventListener('pointerdown',e=>{drag=true;dial.setPointerCapture(e.pointerId);pick(ang(e))});dial.addEventListener('pointermove',e=>{if(drag)pick(ang(e))});dial.addEventListener('pointerup',()=>drag=false);
 set('cool');let auto=!RM,idx=0;const ai=setInterval(()=>{if(!auto||document.hidden)return;const r=w.getBoundingClientRect();if(r.top>innerHeight||r.bottom<0)return;idx=(idx+1)%4;set(ORD[idx])},4200);
 const stop=()=>{auto=false;clearInterval(ai)};w.addEventListener('pointerdown',stop);w.addEventListener('keydown',stop);tabs.forEach(t=>t.addEventListener('click',stop))});
/* refrigerant loop */
const loops=$$('[data-loop]');function loopUpd(){loops.forEach(l=>{const r=l.getBoundingClientRect();let q=(innerHeight*.85-r.top)/(r.height+innerHeight*.35);q=Math.max(0,Math.min(1,q));if(RM)q=1;
 const cur=parseFloat(l.style.getPropertyValue('--q')||0);if(q>cur)l.style.setProperty('--q',q.toFixed(3));$$('.ls',l).forEach((s,k)=>{if(q>=k*.25+.06)s.classList.add('on')})})}
loopUpd();
/* airflow canvas */
const cvs=$$('canvas[data-air]');cvs.forEach(cv=>{const ctx=cv.getContext('2d');let W,Hh,P=[],run=false,col=getComputedStyle(cv.parentElement).getPropertyValue('--mc').trim()||'#3ec5ff';
 const size=()=>{const d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;Hh=cv.clientHeight;cv.width=W*d;cv.height=Hh*d;ctx.setTransform(d,0,0,d,0,0);const n=Math.min(140,Math.round(W*Hh/9000));P=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*Hh,v:.6+Math.random()*1.6,a:Math.random()*6.28,l:20+Math.random()*60,o:.08+Math.random()*.28}))};
 const draw=()=>{ctx.clearRect(0,0,W,Hh);ctx.lineCap='round';P.forEach(p=>{ctx.strokeStyle=col;ctx.globalAlpha=p.o;ctx.lineWidth=1.4;ctx.beginPath();for(let k=0;k<=8;k++){const x=p.x-k*p.l/8,y=p.y+Math.sin((x+p.a*40)/60)*10;k?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()});ctx.globalAlpha=1};
 const step=()=>{if(!run)return;P.forEach(p=>{p.x+=p.v;if(p.x-p.l>W){p.x=-10;p.y=Math.random()*Hh}});draw();requestAnimationFrame(step)};
 size();addEventListener('resize',size);draw();
 document.addEventListener('gahmode',e=>{if(cv.closest('section')&&cv.closest('section').querySelector('[data-dial]'))col=e.detail});
 if(!RM)new IntersectionObserver(es=>es.forEach(e=>{run=e.isIntersecting;if(run)step()})).observe(cv)});
/* CTA temp countdown */
$$('[data-temp]').forEach(t=>{const to=+t.dataset.temp;if(RM){t.textContent=to;return}let v=88,tm=null;new IntersectionObserver(es=>es.forEach(e=>{clearInterval(tm);if(e.isIntersecting){tm=setInterval(()=>{if(v>to){v--;t.textContent=v}else clearInterval(tm)},110)}})).observe(t)});
/* builder */
$$('[data-builder]').forEach(f=>{const q=new URLSearchParams(location.search).get('need');const map={'air-conditioning':['Air conditioner','Repair'],'heating':['Furnace','Repair'],'repairs-replacements':['Not sure','Repair'],'maintenance-program':['Air conditioner','Advantage Program'],'ac-upgrades':['Air conditioner','Replacement quote'],'hvac':['Not sure','Repair'],'electrical':['Electrical panel','Other electrical'],'panel-upgrades':['Electrical panel','Panel or service upgrade']};
 if(q&&map[q]){$$('input[name=eq]',f).forEach(i=>i.checked=i.value===map[q][0]);$$('input[name=nd]',f).forEach(i=>i.checked=i.value===map[q][1])}
 const upd=()=>{const eq=($('input[name=eq]:checked',f)||{}).value||'';const nd=$$('input[name=nd]:checked',f).map(i=>i.value);const town=f.elements.town.value,nm=f.elements.nm.value.trim(),ph=f.elements.ph.value.trim(),msg=f.elements.msg.value.trim();
  $('[data-bsum]',f).textContent=[eq,nd.join(' + ')||'Choose a need'].join(' · ');$('[data-btown]',f).textContent=town?('Town: '+town):'Town not set';
  const body=`Hi Greenville Air & Heat,\n\nSystem: ${eq}\nNeed: ${nd.join(', ')}\nTown: ${town||'-'}\nName: ${nm||'-'}\nPhone: ${ph||'-'}\n\n${msg}\n`;
  $('[data-bmail]',f).href='mailto:greenvilleair@att.net?subject='+encodeURIComponent('Service request: '+eq+' / '+(nd[0]||''))+'&body='+encodeURIComponent(body);f._body=body};
 f.addEventListener('input',upd);f.addEventListener('change',upd);upd()});
/* r22 */
$$('[data-r22]').forEach(r=>{const tabs=$$('[role=tab]',r);const set=(b,focus)=>{tabs.forEach(t=>{const on=t===b;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1});if(focus)b.focus();const p=+b.dataset.p,left=+(100-p).toFixed(1);
 $('.rfill',r).style.setProperty('--left',left);$('[data-rleft]',r).textContent=left+'%';$('[data-ry]',r).textContent=b.dataset.y;$$('.rbar',r).forEach(x=>x.classList.toggle('cur',x.dataset.y===b.dataset.y))};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>set(t));t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight')n=(k+1)%tabs.length;if(e.key==='ArrowLeft')n=(k+tabs.length-1)%tabs.length;if(n!==null){e.preventDefault();set(tabs[n],true)}})});set(tabs[3])});
/* gap flip */
$$('[data-flip]').forEach(b=>b.addEventListener('click',()=>{const g=b.previousElementSibling;const o=g.classList.toggle('flip');b.setAttribute('aria-pressed',o)}));
/* area map county highlight */
$$('.ccard[href$="county.html"]').forEach(c=>{const k=c.getAttribute('href').split('-')[0];const m=$('.amap');if(!m)return;const on=()=>{m.classList.add('hl');$$('.tp',m).forEach(p=>p.classList.toggle('lit',p.classList.contains('c-'+k)))};const off=()=>m.classList.remove('hl');c.addEventListener('mouseenter',on);c.addEventListener('focus',on);c.addEventListener('mouseleave',off);c.addEventListener('blur',off)});
/* easter egg: type 72 */
let buf='';addEventListener('keydown',e=>{if(/^[0-9]$/.test(e.key)){buf=(buf+e.key).slice(-2);if(buf==='72'){buf='';egg()}}});
function egg(){const b=document.createElement('div');b.className='eggb';b.setAttribute('role','status');b.innerHTML='72°<small>Perfect. Set it and forget it.</small>';document.body.appendChild(b);
 if(!RM)for(let k=0;k<36;k++){const f=document.createElement('span');f.className='flake';f.textContent='❄';f.style.left=Math.random()*100+'vw';f.style.fontSize=(10+Math.random()*18)+'px';f.style.animationDuration=(2+Math.random()*2.5)+'s';document.body.appendChild(f);setTimeout(()=>f.remove(),4800)}
 setTimeout(()=>b.remove(),3000)}
onS();})();
