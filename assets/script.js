(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const H=window.DK_HOURS||{}; const EMAIL=window.DK_EMAIL||'';
/* split words */
$$('.split').forEach(el=>{let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t));return}const w=document.createElement('span');w.className='w';const s=document.createElement('span');s.style.setProperty('--i',i++);s.textContent=t;w.appendChild(s);f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(el)});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-r],.split,.stack,.rulers,.cta,.hchart,[data-odo]').forEach(el=>io.observe(el));
/* intro */
const intro=$('.intro');
function startHero(){$$('.hero,.phero').forEach(h=>h.classList.add('go'));$$('.hero .split,.phero .split').forEach(s=>s.classList.add('in'))}
if(intro){let seen=false;try{seen=sessionStorage.getItem('dk-intro')}catch(e){}
 if(seen||RM){intro.remove();startHero()}else{
  const end=()=>{if(!intro.isConnected)return;intro.classList.add('lift');setTimeout(()=>intro.classList.add('done'),650);setTimeout(()=>{intro.remove();},1500);startHero();try{sessionStorage.setItem('dk-intro',1)}catch(e){}};
  setTimeout(end,2900);intro.addEventListener('click',end);addEventListener('keydown',e=>{if(e.key==='Escape')end()},{once:true});}
}else startHero();
/* scroll: progress, header, mbar, parallax */
const prog=$('.prog'),hdr=$('.hdr'),mbar=$('.mbar'),outl=$$('.outline');
let tick=false;function onS(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;prog&&prog.style.setProperty('--sp',h>0?y/h:0);hdr&&hdr.classList.toggle('solid',y>30);mbar&&mbar.classList.toggle('show',y>innerHeight*.55);
 if(!RM)outl.forEach(o=>{const r=o.parentElement.getBoundingClientRect();o.style.setProperty('--p',((innerHeight-r.top)/(innerHeight+r.height)).toFixed(3))});
 sale();binder();tl();tick=false}
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onS)}},{passive:true});
/* burger */
const bg=$('.burger'),mn=$('.mnav');
if(bg){bg.addEventListener('click',()=>{const o=mn.classList.toggle('open');document.body.classList.toggle('menu',o);bg.setAttribute('aria-expanded',o);if(o)mn.querySelector('a').focus()});
 mn.addEventListener('click',e=>{if(e.target.closest('a')){mn.classList.remove('open');document.body.classList.remove('menu');bg.setAttribute('aria-expanded','false')}});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){mn.classList.remove('open');document.body.classList.remove('menu');bg.setAttribute('aria-expanded','false');bg.focus()}})}
/* odometers */
$$('[data-odo]').forEach(o=>{const v=o.dataset.odo;o.innerHTML='';[...v].forEach((ch,k)=>{if(/\d/.test(ch)){const c=document.createElement('span');c.className='col';c.setAttribute('aria-hidden','true');const s=document.createElement('span');s.style.setProperty('--k',k);s.innerHTML=[...'0123456789'].map(d=>'<span>'+d+'</span>').join('');c.appendChild(s);o.appendChild(c);c._d=+ch}else{const f=document.createElement('span');f.className='fix';f.setAttribute('aria-hidden','true');f.textContent=ch;o.appendChild(f)}});
 const sr=document.createElement('span');sr.className='sr';sr.textContent=v;o.appendChild(sr);
 const run=()=>$$('.col',o).forEach(c=>c.firstChild.style.transform='translateY(-'+c._d+'em)');
 if(RM)run();else{const ob=new IntersectionObserver(es=>{if(es[0].isIntersecting){run();ob.disconnect()}});ob.observe(o)}});
/* tilt + magnetic */
if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!RM){
 $$('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--ry',(x*8)+'deg');c.style.setProperty('--rx',(-y*8)+'deg')});c.addEventListener('pointerleave',()=>{c.style.setProperty('--ry','0deg');c.style.setProperty('--rx','0deg')})});
 $$('[data-mag]').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}
/* time in Orange Park */
function nowET(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'));return{wd,m:(+g('hour')%24)*60+(+g('minute'))}}
const fmt=m=>{const h=Math.floor(m/60),mm=m%60;return (h%12||12)+(mm?':'+String(mm).padStart(2,'0'):'')+' '+(h<12?'AM':'PM')};
const DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function status(){const {wd,m}=nowET();const t=H[wd];let open=false,txt;
 if(t&&m>=t[0]&&m<t[1]){open=true;txt='Open now · until '+fmt(t[1])}
 else{let d=wd,add=0;if(t&&m<t[0]){txt='Closed · opens today at '+fmt(t[0])}else{do{d=(d+1)%7;add++}while(!H[d]&&add<8);txt='Closed · opens '+(add===1?'tomorrow':DN[d])+' at '+fmt(H[d][0])}}
 $$('[data-status]').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);s.querySelector('.txt').textContent=txt});
 const hc=$('.hchart');if(hc){const map=[1,2,3,4,5,6,0];$$('.day',hc).forEach((d,i)=>d.classList.toggle('today',map[i]===wd));const nl=$('.now',hc),A=+hc.dataset.a,B=+hc.dataset.b;if(nl){if(m>=A&&m<=B){nl.hidden=false;nl.style.setProperty('--t',((m-A)/(B-A)*100)+'%')}else nl.hidden=true}}}
status();setInterval(status,60000);
/* hotspots */
function fitHs(){$$('.hs').forEach(h=>{h.classList.remove('rev');const l=$('.lbl',h),r=h.getBoundingClientRect(),f=h.closest('.hsf').getBoundingClientRect();if(r.left+44+l.offsetWidth>f.right-6)h.classList.add('rev')})}
$$('.hs button').forEach(b=>b.addEventListener('click',()=>{const h=b.parentElement,on=!h.classList.contains('on');$$('.hs').forEach(x=>x.classList.remove('on'));h.classList.toggle('on',on);b.setAttribute('aria-expanded',on)}));
addEventListener('load',fitHs);addEventListener('resize',fitHs);fitHs();
/* tablists (folder tabs, direction tabs) */
$$('[role=tablist]').forEach(tl=>{const tabs=$$('[role=tab]',tl);const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!on})};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();tabs[j].focus();sel(tabs[j])}})})});
/* POA toggle */
$$('.toggle').forEach(tg=>{const bs=$$('button',tg);bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>{x.setAttribute('aria-pressed',x===b);const p=document.getElementById(x.dataset.show);if(p)p.hidden=x!==b})}))});
/* will checklist */
const ck=$('.chk');if(ck){const bx=$$('input',ck),out=$('output',ck),res=$('.res',ck),mt=$('.meter',ck),mail=$('[data-willmail]',ck);
 const up=()=>{const on=bx.filter(b=>b.checked);out.textContent=on.length+' of '+bx.length;mt.style.setProperty('--m',on.length/bx.length);
  res.querySelector('b').textContent=on.length?'Worth a conversation about a complex will.':'Tick any that sound like your family.';
  res.querySelector('span').textContent=on.length?'Each item you ticked is on the office’s own list of reasons a will can need more than the simple form. Only the attorney can tell you what fits.':'The office prepares both simple and complex wills. This list comes from its own description of when a will gets more involved.';
  const body='Hello, I would like to talk about a will. Situations that may apply to my family:\n'+(on.length?on.map(b=>'- '+b.value).join('\n'):'- (none ticked yet)')+'\n\nBest phone number: \nBest time to call: ';
  mail.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('Will consultation request')+'&body='+encodeURIComponent(body)};
 bx.forEach(b=>b.addEventListener('change',up));up()}
/* binder (formation steps stay lit) */
function binder(){$$('.binder li:not(.lit)').forEach(li=>{if(li.getBoundingClientRect().top<innerHeight*.72)li.classList.add('lit')})}
/* sale rail */
function sale(){const s=$('.sale');if(!s)return;const r=s.getBoundingClientRect();const p=Math.min(1,Math.max(0,(innerHeight*.75-r.top)/(r.height*.85)));const cur=+(s.dataset.max||0);const v=Math.max(cur,p);s.dataset.max=v;s.querySelector('.rail').style.setProperty('--rp',v);const st=$$('.step',s);st.forEach((x,i)=>{if(v>=(i+.5)/st.length)x.classList.add('lit')})}
/* about timeline */
function tl(){const t=$('.tl');if(!t)return;const r=t.getBoundingClientRect();const p=Math.min(1,Math.max(0,(innerHeight*.7-r.top)/r.height));const cur=+(t.dataset.max||0),v=Math.max(cur,p);t.dataset.max=v;t.style.setProperty('--tp',v);$$('li',t).forEach(li=>{if(li.getBoundingClientRect().top<innerHeight*.7)li.classList.add('lit')})}
if(RM){$$('.binder li,.sale .step,.tl li').forEach(x=>x.classList.add('lit'));const s=$('.sale .rail');s&&s.style.setProperty('--rp',1);const t=$('.tl');t&&t.style.setProperty('--tp',1)}
onS();
/* exchange clock */
const xc=$('.xc');if(xc){const inp=$('input',xc),dI=$('[data-d45]',xc),dC=$('[data-d180]',xc),ctr=$('.ctr b',xc),cs=$('.ctr small',xc),hand=$('.hand',xc),arcI=$('.arcI',xc),arcC=$('.arcC',xc);
 const R=200,C=2*Math.PI*R;arcI.style.setProperty('--len',0);arcC.style.setProperty('--len',0);
 const show=()=>{arcI.style.setProperty('--len',(C*45/180).toFixed(1));arcC.style.setProperty('--len',C.toFixed(1))};
 const ob=new IntersectionObserver(es=>{if(es[0].isIntersecting){show();ob.disconnect()}});RM?show():ob.observe(xc);
 const df=new Intl.DateTimeFormat('en-US',{weekday:'short',month:'short',day:'numeric',year:'numeric',timeZone:'UTC'});
 const calc=()=>{const v=inp.value;if(!v){dI.textContent='Pick a date';dC.textContent='Pick a date';ctr.textContent='180';cs.textContent='DAYS ON THE CLOCK';hand.style.setProperty('--ha','0deg');return}
  const [y,mo,d]=v.split('-').map(Number);const base=Date.UTC(y,mo-1,d);const day=86400000;
  dI.textContent=df.format(new Date(base+45*day));dC.textContent=df.format(new Date(base+180*day));
  const n=nowET();const t=new Date();const today=Date.UTC(+t.toLocaleString('en-US',{timeZone:'America/New_York',year:'numeric'}),+t.toLocaleString('en-US',{timeZone:'America/New_York',month:'numeric'})-1,+t.toLocaleString('en-US',{timeZone:'America/New_York',day:'numeric'}));
  const el=Math.round((today-base)/day);
  if(el<0){ctr.textContent='0';cs.textContent='SALE CLOSES IN '+(-el)+' DAYS';hand.style.setProperty('--ha','0deg')}
  else if(el<=180){ctr.textContent=String(el);cs.textContent=el<=45?'DAY '+el+' · IDENTIFICATION PERIOD':'DAY '+el+' · CLOSING PERIOD';hand.style.setProperty('--ha',(el/180*360)+'deg')}
  else{ctr.textContent='180+';cs.textContent='BOTH PERIODS HAVE PASSED';hand.style.setProperty('--ha','360deg')}};
 inp.addEventListener('input',calc);calc()}
/* lightbox (letters) */
const lb=$('.tlb');if(lb){const im=$('img',lb),cl=$('button',lb);let last=null;
 $$('[data-lb]').forEach(b=>b.addEventListener('click',()=>{last=b;im.src=b.dataset.lb;im.alt=b.dataset.alt||'';lb.hidden=false;cl.focus();document.body.style.overflow='hidden'}));
 const close=()=>{lb.hidden=true;im.removeAttribute('src');document.body.style.overflow='';last&&last.focus()};
 cl.addEventListener('click',close);lb.addEventListener('click',e=>{if(e.target===lb)close()});addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='Tab'){e.preventDefault();cl.focus()}})}
/* request form -> pre-filled email */
const fm=$('form.req');if(fm){fm.addEventListener('submit',e=>{e.preventDefault();const f=new FormData(fm);const body=`Name: ${f.get('name')}\nPhone: ${f.get('phone')}\nBest time to call: ${f.get('time')}\nTopic: ${f.get('topic')}\n\n${f.get('note')||''}`;fm._last=body;if(fm._dry)return;location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('Call-back request: '+f.get('topic'))+'&body='+encodeURIComponent(body)});
 const q=new URLSearchParams(location.search).get('topic');if(q){const s=fm.querySelector('select');[...s.options].forEach(o=>{if(o.value===q)s.value=q})}}
/* demo tab */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('dk-demo'))dm.remove()}catch(e){}const x=$('.demo button');x&&x.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('dk-demo',1)}catch(e){}})}
})();
