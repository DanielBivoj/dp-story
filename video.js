/* Přehrávač YouTube na stránce. Načte se až po kliknutí, do té doby YouTube nic nesleduje.
   Mimo danielpaulus.net (náhled v Claude cizí přehrávače blokuje) odkaz otevře YouTube. */
document.addEventListener('click',e=>{const a=e.target.closest('a.yt');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;
 const h=location.hostname;if(!(h==='danielpaulus.net'||h.endsWith('.danielpaulus.net')||h==='localhost'))return;
 e.preventDefault();const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.yt+'?autoplay=1&rel=0&hl=en';
 f.title=a.dataset.nazev;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';f.className='yt';a.replaceWith(f);f.focus();
 (window.dataLayer=window.dataLayer||[]).push({event:'explore_video',work:a.dataset.yt})});
