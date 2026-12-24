/* Formuláře Explore ze systeme.io (trychtýř DP Library forms).
   Na doméně danielpaulus.net se místo náhledové karty načte živý formulář. */
const SIO={
  letter:['26625194','480348522439045ccd3b9caaef6cd3d3b22f3f6e'],
  guidance:['26625196','4803485486151685d3a2f23b9df423293acd045b'],
  course:['26625198','48034860eceb0db1a1cb15eba6441eb4c351db4b']
};
if(/(^|\.)danielpaulus\.net$/.test(location.hostname)) document.querySelectorAll('[data-sio]').forEach(b=>{
  const [id,key]=SIO[b.dataset.sio], s=document.createElement('script');
  s.id='form-script-tag-'+id; s.src='https://www.danielpaulus.net/public/remote/page/'+key+'.js';
  s.onerror=()=>{b.innerHTML='<p>The form did not load. Please write to <a href="mailto:info@danielpaulus.net">info@danielpaulus.net</a>.</p>'};
  b.classList.add('live'); b.replaceChildren(s);
});
document.addEventListener('submit',e=>{const f=e.target; if(!f.dataset.form) return; e.preventDefault();
  f.querySelector('[role=status]').textContent='Preview: the live form works only on danielpaulus.net, so nothing was sent.'});
/* Formuláře se donačítají a posouvají stránku: odkaz na #letter, #guidance nebo #courses se proto dorovná. */
(()=>{const cil=/^#(letter|guidance|courses)$/.test(location.hash)&&document.querySelector(location.hash); if(!cil||!window.ResizeObserver) return;
  const o=new ResizeObserver(()=>cil.scrollIntoView({behavior:'instant',block:'start'})), konec=()=>o.disconnect();
  o.observe(document.body); ['wheel','touchstart','keydown','pointerdown'].forEach(u=>addEventListener(u,konec,{once:true,passive:true})); setTimeout(konec,8000)})();
/* Měření: někdo klikl do živého formuláře. Rám systeme.io zevnitř nevidíme, počet přihlášených je v systeme.io. */
const zacato=new Set(); addEventListener('blur',()=>setTimeout(()=>{const a=document.activeElement, f=a&&a.tagName==='IFRAME'&&a.closest('[data-sio]');
  if(f&&!zacato.has(f.dataset.sio)){zacato.add(f.dataset.sio);(window.dataLayer=window.dataLayer||[]).push({event:'explore_form_start',work:f.dataset.sio})}},0));
