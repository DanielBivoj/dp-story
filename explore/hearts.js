/* Srdíčka: uložení v prohlížeči a společný počet u díla. Na server jde jen id díla a +1 nebo -1. */
const Hearts=(()=>{let kept=[],sent=[],P={}; const get=k=>{try{return JSON.parse(localStorage.getItem(k)||'[]')}catch(e){return[]}}, put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
kept=get('dp-explore-kept'); sent=get('dp-explore-sent');
const n=i=>P[i]>0?P[i]:'', live=/(^|\.)danielpaulus\.net$|^localhost$/.test(location.hostname);
const draw=()=>document.querySelectorAll('[data-h]').forEach(b=>{const i=b.dataset.h,s=b.querySelector('.n');b.setAttribute('aria-pressed',kept.includes(i));if(s)s.textContent=n(i);
 b.setAttribute('aria-label',(b.dataset.l||'Save for later')+(n(i)?', '+n(i)+(n(i)===1?' heart':' hearts')+' so far':''))});
const send=(i,d)=>live&&fetch('/api/hearts',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id:i,d}),keepalive:true}).then(r=>r.json()).then(r=>{if(!r.ok)return;sent=sent.filter(x=>x!==i);if(d>0)sent.push(i);put('dp-explore-sent',sent);P[i]=r.n;draw()}).catch(()=>{});
const toggle=i=>{const on=!kept.includes(i);kept=on?[...kept,i]:kept.filter(x=>x!==i);put('dp-explore-kept',kept);if(on||sent.includes(i)){P[i]=Math.max(0,(P[i]||0)+(on?1:-1));send(i,on?1:-1)}draw();(window.dataLayer=window.dataLayer||[]).push({event:on?'explore_keep':'explore_unkeep',work:i});return on};
if(live)fetch('/api/hearts').then(r=>r.ok?r.json():{}).then(r=>{P=r;draw();kept.forEach(i=>{if(!sent.includes(i))send(i,1)})}).catch(()=>{});
return{toggle,draw,n}})();
document.addEventListener('click',e=>{const b=e.target.closest('main .es [data-h]');if(b)Hearts.toggle(b.dataset.h)});Hearts.draw();
