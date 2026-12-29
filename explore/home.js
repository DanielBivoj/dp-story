/* Galerie na úvodní stránce www.danielpaulus.net. Data bere z works.js: NEWS jsou tři nejnovější, This week se střídá každý týden samo. Aktuální kolekce je v NOW. */
(function(){
var U='https://explore.danielpaulus.net/';
var NOW={u:'collections/christmas-and-the-new-year/',t:'Christmas and the New Year',s:'On light at the darkest time of the year.',img:'knight-wide.webp',alt:'The Green Knight on his green horse in the hall of Camelot, holding holly and an axe',ids:['green-knight','christmas']};
var e=function(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')};
var by=function(id){return WORKS.filter(function(w){return w.id===id})[0]};
var href=function(w){return w.url?(/^http/.test(w.url)?w.url:U+w.url):U};
var meta=function(w){return e((w.label||FORMS[w.form][1])+', '+w.min+' min')};
var im=function(w,big){var n=U+'assets/'+w.img;return '<img src="'+n+(big?'-big':'')+'.webp"'+(big?' data-n="'+n+'.webp"':' loading="lazy"')+' alt="'+e(w.alt)+'" style="object-position:'+(w.pos||'50% 50%')+'">'};
var parts={
 nove:function(){return NEWS.map(function(n){return by(n[0])}).filter(function(w){return w&&w.img}).slice(0,3).map(function(w,i){return '<a class="wk'+(i?'':' a')+'" href="'+href(w)+'">'+im(w,!i)+'<span><small>'+meta(w)+'</small><b>'+e(w.t)+'</b><i>'+e(w.s)+'</i></span></a>'}).join('')},
 tyden:function(){var x=NEWS.map(function(n){return n[0]}).concat(NOW.ids),p=WORKS.filter(function(w){return w.url&&w.img&&x.indexOf(w.id)<0}),t=Math.floor((Date.now()/864e5+3)/7);return [0,1,2,3].map(function(n){var w=p[(t*4+n)%p.length];return '<li><a href="'+href(w)+'"><div>'+im(w)+'</div><small>'+meta(w)+'</small><b>'+e(w.t)+'</b></a></li>'}).join('')},
 ted:function(){return '<a class="o" href="'+U+NOW.u+'"><img src="'+U+'assets/'+NOW.img+'" loading="lazy" alt="'+e(NOW.alt)+'"></a><div><p class="m">Current collection</p><h2><a href="'+U+NOW.u+'">'+e(NOW.t)+'</a></h2><p>'+e(NOW.s)+'</p><ul>'+NOW.ids.map(by).filter(Boolean).map(function(w){return '<li><a href="'+href(w)+'">'+e(w.t)+'<small>'+meta(w)+'</small></a></li>'}).join('')+'</ul></div>'}
};
if(typeof document==='undefined'){module.exports=parts;return}
var fix=function(r){r.querySelectorAll('img[data-n]').forEach(function(i){var f=function(){if(i.dataset.n){i.src=i.dataset.n;i.removeAttribute('data-n')}};i.addEventListener('error',f);if(i.complete&&!i.naturalWidth)f()})};
var go=function(){for(var k in parts){var b=document.getElementById('dpg-'+k);if(!b)continue;try{var h=parts[k]();if(h&&b.innerHTML!==h){b.innerHTML=h}fix(b)}catch(x){}}};
var s=document.createElement('script');s.src=U+'works.js';s.onload=go;document.head.appendChild(s);
})();
