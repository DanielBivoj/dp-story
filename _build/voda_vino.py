"""Before the Water Turns to Wine (Příběh 04). Hlavička, patička, styly a formulář se berou z index.html, obrazy z české stránky."""
import re,os,shutil,json,html as H
R='/home/claude/library/'; SRC='/home/claude/paulus-cz/nez-se-voda-promeni-ve-vino/assets/'; OUT=R+'water-to-wine/'
idx=open(R+'index.html',encoding='utf8').read()
zakl=re.search(r'<style>\n:root.*?</style>',idx,re.S)[0]; top=re.search(r'<style>\n\.top\{.*?</style>',idx,re.S)[0]
hl=re.search(r'<header class="top ui">.*?</header>',idx,re.S)[0].replace('src="assets/','src="../assets/').replace('<a href="#" aria-current="page">','<a href="../index.html" aria-current="true">')
sio='\n'.join(l for l in idx.split('\n') if l.startswith('.sio')); fcss=re.search(r'^footer\{.*$',idx,re.M)[0]; pata=re.search(r'<footer class="ui">.*?</footer>',idx,re.S)[0]
form=re.search(r'<div class="sio" data-sio="letter">.*?</form></div>',idx,re.S)[0]
T='Before the Water Turns to Wine'; D='What happened once Christmas was over? A story about time, effort and grace.'; U='https://explore.danielpaulus.net/water-to-wine/'
def obr(cls,f,veta,zdroj,alt): return f'</div><figure class="{cls}"><img src="assets/{f}.webp" alt="{alt}" loading="lazy"><figcaption><b>{veta}</b>{zdroj}</figcaption></figure><div class="tx">'
TELO=f'''<div class="tx">
<p class="p1"><img class="ini" src="../assets/E.svg" alt="E" width="240" height="244">very year at Christmas we remember the birth of Jesus. We all know the shepherds, and the wise men who followed the star. But have you ever wondered what happened next?</p>
<p>When Jesus began his public life, he was about thirty years old. Yet we know very little about those first thirty years. That is the time that interests me. That, and a wedding where the wine ran out.</p>
<h2>When Christmas is over</h2>
<p>Soon after Jesus was born, the whole family had to flee. The wise men went home, and an angel appeared to Joseph in a dream. He told him to take the child and his mother and escape to Egypt, because King Herod wanted to kill the boy. They set out that same night. They came back only after Herod’s death, and settled in Nazareth.</p>
{obr('siroky','rembrandt','You could almost miss the family on their way to Egypt. They sit by a fire in a dark landscape, and above them a little light breaks through the clouds.','Rembrandt, <i>Landscape with the Rest on the Flight into Egypt</i>, 1647. National Gallery of Ireland, Dublin.','A night landscape with a small group of people around a fire by the water')}
<h2>The years we know almost nothing about</h2>
<p>And there the story falls silent for a long time. Only one episode has come down to us from those years. When Jesus was twelve, he went with his parents to Jerusalem for Passover. On the way home they realised that he was not with them. It took them three days to find him. He was in the temple, sitting among the teachers, listening to them and asking them questions, and everyone was amazed at how much he understood.</p>
<p>You would expect something great to begin here. Instead he went home to Nazareth with his parents, and for roughly eighteen more years we hear nothing of him. One short remark in Mark’s Gospel tells us that people knew him as a carpenter.</p>
{obr('vedle','latour','The Gospels do not describe this moment. Joseph is drilling into a beam and the boy holds a candle for him. Nothing else happens in the picture.','Georges de La Tour, <i>Joseph the Carpenter</i>, about 1642. Louvre, Paris.','An old carpenter bent over a beam while a child lights his work with a candle')}
<p>What happened in those years, we do not know. But they remind me of our own lives. When we look back, we mostly remember the big events: finishing school, the birth of our children, the day we finally managed something we had worked towards for years. Yet most of a life is made of quite ordinary days. We go to work, look after the children and learn to live with other people. Sometimes it goes well and sometimes it doesn’t. And it is in those ordinary days that we gain the experience we can draw on later.</p>
<p>There are times when we would like to skip the ordinary years altogether. But at twenty I cannot be a wise old man, because I don’t have the experience. In the same way, I cannot give away money I have not yet earned. Before I can give something up, I first have to build it. I begin by learning to take care of myself and my family, and I look for my own place in the world. Out of that, little by little, grows a responsibility for other people and for things larger than myself.</p>
<p>At other times we wait for no good reason, and tell ourselves that we are not ready yet. When the children are older. When I change jobs. When I have taken one more course. After a while, preparing stops being preparation and becomes a way of putting things off.</p>
<h2>The wedding at Cana</h2>
<p>In the end, Jesus did leave Nazareth. One of the first things John’s Gospel tells us about him is a wedding at Cana, a village in Galilee. Jesus was invited together with his disciples, and his mother was there too.</p>
<p>In the middle of the feast the wine ran out. Mary noticed and told Jesus. He answered that his hour had not yet come. Mary did not argue with him. She turned to the servants and told them to do whatever he said.</p>
<p>Six large stone water jars were standing there, each holding around a hundred litres. Jesus told the servants to fill them, and they filled them to the brim. Imagine how many times they must have gone back for water before all six were full. We don’t know whether they had any idea what it was for.</p>
<p>Then he told them to draw some out and take it to the master of the feast. When the man tasted it, the water had become wine. He did not know where it had come from, but the servants knew. He called the bridegroom over, surprised that he had kept the good wine until last. Everyone else serves the best wine first, and the poorer wine later, once the guests have had plenty to drink.</p>
{obr('vedle','giotto','On the right stand the jars, and the master of the feast is just tasting the wine. Mary sits right beside him.','Giotto, <i>The Marriage at Cana</i>, about 1305. Scrovegni Chapel, Padua.','A fresco of guests at a long table, with large jars and a stout man drinking on the right')}
</div>
<div class="velka"><p>The servants did what they could do. They carried the water and filled the jars to the brim. But it was not they who made it wine.</p></div>
<div class="tx">
<h2>What we can do, and what we can’t</h2>
<p>This reminds me of two things we also work with in yoga. One is what I can reach through my own effort. The other is what my effort can no longer influence. In the tantric tradition I come from, they are called ascent and descent.</p>
<p>Ascent is the path on which I use my own effort to come closer to what is greater than me. Some people call it God, others call it unity or a higher consciousness. That path asks for discipline, a strong will and the ability to carry responsibility for my own decisions. Today we often hear that in spiritual life it is enough to accept everything. I don’t think so. There are things nobody else will do for me.</p>
<p>Ascent has to come first, so that descent can follow. In descent the direction is reversed. What is greater than me comes towards me. It reminds me of what Christianity calls grace. I cannot force it, and I don’t decide when it comes or what it will look like. But I do have to open myself to it. If I stay closed, it has nowhere to enter.</p>
<p>Sometimes we work hard at something, and from a certain point on, trying harder only does harm. You can see it clearly in relationships. I can learn to understand another person, I can be attentive to them, and I can speak with them openly. But I cannot make them love me. And the harder I push, the more likely I am to drive them away.</p>
<p>Filling the jars was the servants’ work. What happened to the water after that was no longer in their hands.</p>
</div>
<section class="zoom" id="zoom" aria-label="Paolo Veronese, The Wedding Feast at Cana, 1563"><div class="okno"><div class="pl" id="pl"><img class="a" src="assets/veronese.webp" alt="A crowded Venetian banquet between tall columns, with Jesus seated at the centre of the table and musicians playing in front of him"><img class="b" src="assets/veronese-d.webp" alt=""></div><div class="cap je"><p>A servant pours the wine out of a stone jar.</p></div><div class="cap"><p>Veronese painted Cana as a Venetian banquet of his own day. Jesus sits at the centre, with musicians playing in front of him.</p><small>Paolo Veronese, The Wedding Feast at Cana, 1563. Louvre, Paris.</small></div></div></section>
<div class="tx">
<h2>The first sign happened at a wedding</h2>
<p>John writes that this was the first of the signs through which Jesus revealed his glory, and that his disciples believed in him. What interests me is where it happened. At a wedding, among people who had come together to eat, drink and enjoy themselves.</p>
<p>When we speak of spiritual life, we often picture someone who prays, meditates or withdraws from the world. Here something sacred happened in the middle of a wedding feast. It reminds me how much it matters whether we can feel joy, notice beauty and be glad of other people’s company. Spiritual life should not tear us away from the world. It should help us to live well in it.</p>
</div>'''
CSS='''<style>
.hero{position:relative;min-height:min(92svh,900px);background:#0d0b09;display:flex;align-items:flex-end;overflow:hidden}.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(10,8,6,.92),rgba(10,8,6,.62) 32%,transparent 64%),linear-gradient(90deg,rgba(10,8,6,.5),transparent 60%)}
.hero .t{position:relative;margin-block:0;z-index:2;width:100%;padding-block:120px clamp(36px,6vh,70px);color:#F6EFE2}.hero h1{font-size:clamp(46px,7.6vw,108px);line-height:1;letter-spacing:-.015em;max-width:9.5em;margin:0 0 20px;text-wrap:balance}
.hero .st{font:italic 400 clamp(21px,2vw,28px)/1.4 'Playfair Display',serif}.hero .me{margin-top:20px;font-size:16px;color:#E4D8C4}.hero .ob-k{margin-top:6px;font-size:15px;color:#C9BBA6;max-width:none}
.tx{max-width:820px;margin:0 auto;padding:0 var(--g);font-size:clamp(20px,1.55vw,22px);line-height:1.62}.tx p{margin:0 0 1.05em;text-wrap:pretty}article{padding-top:clamp(48px,6vw,90px)}
.tx h2{font-size:clamp(31px,3.4vw,46px);line-height:1.14;margin:clamp(48px,6vw,80px) 0 .6em;text-wrap:balance}
.p1{font:400 clamp(24px,2.4vw,31px)/1.42 'Playfair Display',serif;min-height:3.9em}.p1 .ini{width:3.5em;height:auto;float:left;margin:.18em .3em 0 0}
.velka{background:var(--dark);color:#F6EFE2;margin:clamp(48px,6vw,84px) 0;padding:clamp(60px,9vw,130px) 24px;text-align:center;font:400 clamp(30px,4.6vw,60px)/1.2 'Playfair Display',serif}.velka p{max-width:17em;margin:0 auto;text-wrap:balance}
figure{margin:clamp(40px,5.5vw,76px) auto}figcaption{font:400 16px/1.5 'Source Sans 3',sans-serif;color:var(--coal)}figcaption b{display:block;font:400 clamp(20px,1.6vw,23px)/1.42 'Playfair Display',serif;color:var(--ink);margin-bottom:8px}
.siroky{max-width:1240px;padding:0 clamp(0px,3vw,40px)}.siroky img,.vedle img{width:100%;height:auto}.siroky figcaption{max-width:820px;margin:20px auto 0;padding:0 var(--g)}
.vedle{max-width:1180px;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(24px,4vw,60px);align-items:end;padding:0 var(--g)}
.zoom{height:320vh;position:relative;background:#15110d;margin:clamp(48px,6vw,84px) 0}.zoom .okno{position:sticky;top:0;height:100svh;overflow:hidden}
.zoom .pl{position:absolute;left:0;top:0;transform-origin:0 0;width:1340px;height:899px;will-change:transform}.zoom .pl img{position:absolute;max-width:none}.zoom .pl .a{width:100%;height:100%}.zoom .pl .b{left:62.8%;top:63.5%;width:37.2%;height:36.5%}
.zoom .cap{position:absolute;left:0;right:0;bottom:0;padding:90px 22px 34px;background:linear-gradient(0deg,rgba(12,9,7,.92),rgba(12,9,7,.6) 60%,transparent);color:#F6EFE2;text-align:center;transition:opacity .5s;opacity:0}.zoom .cap.je{opacity:1}.zoom .cap p{margin:0 auto;max-width:30em;font:400 clamp(21px,2.2vw,29px)/1.4 'Playfair Display',serif;text-wrap:balance}.zoom .cap small{display:block;margin-top:10px;font:400 16px/1.4 'Source Sans 3',sans-serif;color:#CDBEA8}
.otazky{background:var(--paper2);margin-top:clamp(60px,8vw,110px);padding:clamp(52px,7vw,96px) 0}.otazky .tx h2{margin-top:0}.otazky ol{list-style:none;margin:0;padding:0}.otazky li{font:400 clamp(23px,2.4vw,31px)/1.36 'Playfair Display',serif;padding:22px 0;border-top:1px solid #BFB9AE}.otazky li:last-child{border-bottom:1px solid #BFB9AE}.otazky .o{margin:26px 0 0}.otazky .o a{color:#83572A;text-underline-offset:4px}
.zdr{max-width:820px;margin:0 auto;padding:clamp(44px,5vw,70px) var(--g);font-size:18px;line-height:1.5;color:var(--coal)}.zdr h2{font-size:25px;margin-bottom:16px;color:var(--ink)}.zdr p{margin-bottom:.7em}
.list{background:var(--dark);padding:clamp(44px,6vw,84px) var(--g)}
.dal{padding-block:clamp(48px,6vw,84px)}.dal h2{margin-bottom:26px}.dal .dv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.dal a.k{background:var(--paper2);text-decoration:none;display:block}.dal .k .ob{height:clamp(200px,24vw,330px);overflow:hidden}.dal .k div+div{padding:20px 24px 26px}.dal .k small{font:400 15px/1.4 'Source Sans 3',sans-serif;color:var(--coal)}.dal .k b{display:block;font:400 clamp(24px,2.2vw,32px)/1.2 'Playfair Display',serif;margin:4px 0 8px}.dal .k:hover b{color:var(--gold)}.zp{margin-top:28px;font-size:20px}.zp a{color:var(--gold);text-underline-offset:4px}
@media(max-width:760px){.hero{min-height:88svh}.hero>img{height:68%;object-position:84% 100%}.hero::after{background:linear-gradient(0deg,#0d0b09 32%,rgba(13,11,9,.72) 44%,transparent 62%)}.vedle{grid-template-columns:minmax(0,1fr)}.zoom{height:240vh}.dal .dv{grid-template-columns:minmax(0,1fr)}}
@media(prefers-reduced-motion:reduce){.zoom,.zoom .okno{height:auto;position:static}.zoom .pl{position:relative;width:100%;height:auto;transform:none!important}.zoom .pl .a{position:static;width:100%;height:auto}.zoom .pl .b,.zoom .cap:first-of-type{display:none}.zoom .cap{position:static;opacity:1;padding-top:24px}}
</style>'''
JS='''<script>(function(){if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;var Z=document.getElementById("zoom"),P=document.getElementById("pl"),C=[].slice.call(Z.querySelectorAll(".cap")),W=1340,H=899,t=0;
function k(){var r=Z.getBoundingClientRect(),vw=document.documentElement.clientWidth,vh=innerHeight;if(r.top<vh&&r.bottom>0){var p=Math.min(1,Math.max(0,-r.top/(r.height-vh)));p=Math.min(1,Math.max(0,(p-.18)/.6));p=p*p*(3-2*p);
var s1=Math.max(vw/(W*.372),vh/(H*.365)),s0=vw/vh>W/H?vh/H:Math.max(vw/W,Math.min(vh*.62/H,vw/W*1.9)),s=Math.exp(Math.log(s1)*(1-p)+Math.log(s0)*p),cx=W*(.80*(1-p)+.5*p),cy=H*(.805*(1-p)+.5*p),x=vw/2-cx*s,y=vh/2-cy*s;
if(W*s>=vw)x=Math.min(0,Math.max(vw-W*s,x));if(H*s>=vh)y=Math.min(0,Math.max(vh-H*s,y));else y=(vh-H*s)*.42;
P.style.transform="translate("+x+"px,"+y+"px) scale("+s+")";C[0].classList.toggle("je",p<.12);C[1].classList.toggle("je",p>.93)}t=0}
function q(){if(!t)t=requestAnimationFrame(k)}addEventListener("scroll",q,{passive:true});addEventListener("resize",q);k()})();</script>'''
ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":T,"description":D,"datePublished":"2027-01-01","inLanguage":"en-GB","author":{"@type":"Person","name":"Daniel Paulus","url":"https://www.danielpaulus.net/about"},"mainEntityOfPage":U})
def k(u,i,p,m,t,s): return f'<a class="k" href="{u}"><div class="ob"><img src="../assets/{i}.webp" alt="" loading="lazy" style="object-position:{p}"></div><div><small>{m}</small><b>{t}</b>{s}</div></a>'
html=f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<title>{T} | Daniel Paulus</title>
<meta name="claude:search" content="{T}, a story by Daniel Paulus. {D} A reading page with old master paintings and a slow zoom out of Veronese's Wedding Feast at Cana.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{D}">
<!-- PREVIEW: change to "index, follow" when it goes public -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{U}">
<meta property="og:type" content="article"><meta property="og:title" content="{T}"><meta property="og:description" content="{D}"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F2EFEA">
<link rel="icon" type="image/png" href="../assets/favicon.png">
<link rel="stylesheet" href="../assets/fonts.css">
<script type="application/ld+json">{ld}</script>
{zakl}
</head>
<body>
{top}
{hl}
{CSS}
<main><div class="hero"><img src="assets/runge.webp" srcset="assets/runge-m.webp 860w, assets/runge.webp 1800w" sizes="(max-width:760px) 860px, 100vw" fetchpriority="high" alt="Dawn over a landscape. A child reaches towards the light, with Mary and Joseph beside him"><div class="t w"><h1>{T}</h1><p class="st">On time, effort and grace</p><p class="me ui">Daniel Paulus, for the New Year 2027, 6 min read</p><p class="ob-k ui">Painting: Philipp Otto Runge, Rest on the Flight into Egypt, 1805 to 1806. Hamburger Kunsthalle.</p></div></div>
<article>{TELO}</article>
<section class="otazky"><div class="tx"><h2>Three questions for you</h2><ol><li>What in my life needs time and cannot be hurried?</li><li>Where have I been waiting too long, when I ought to act?</li><li>And where have I already done what I could, and need to accept that the result is not in my hands?</li></ol><p class="o">If one of them stays with you, <a href="mailto:info@danielpaulus.net?subject=Before%20the%20Water%20Turns%20to%20Wine">write to me</a>. I read every message myself.</p></div></section>
<section class="zdr"><h2>Sources</h2><p>Luke 2:15–20, 2:39–52 and 3:23. Matthew 2:1–23. Mark 6:3. John 1:35–2:11. Each Gospel tells a different part, and I have joined them here into one sequence. What people say is retold in my own words, not quoted from a particular translation.</p><p>Luke does not mention the journey to Egypt; in his account the family returns to Nazareth after the rites in the temple. I have left out those rites, the killing of the boys in Bethlehem, the baptism of Jesus and the forty days in the desert.</p><p>In the Western liturgy, the feast of the Epiphany on 6 January traditionally links the coming of the wise men with the baptism of Jesus and the wedding at Cana.</p><p>The paintings are in the public domain. Reproductions: Wikimedia Commons.</p></section>
<style>
{sio}
</style>
<section class="list" id="letter">{form}</section>
<section class="dal w"><h2>Read next</h2><div class="dv">{k('../green-knight/index.html','knight','50% 20%','Story, 12 min','The Green Knight','Gawain makes two promises and can keep only one of them.')}{k('../essays/christmas-and-the-birth-of-light/index.html','nativity','60% 42%','Essay, 10 min','Christmas and the Birth of Light','What an icon of the Nativity can tell us at the darkest time of the year.')}</div><p class="zp"><a href="../index.html">Back to Explore</a></p></section>
</main>
<style>
{fcss}
</style>
{pata}
{JS}
<script src="../forms.js"></script>
</body>
</html>
'''
os.makedirs(OUT+'assets',exist_ok=True)
for f in set(re.findall(r'(?<!\.\./)assets/([\w-]+\.webp)',html)): os.path.exists(SRC+f) and shutil.copy(SRC+f,OUT+'assets/'+f)
from PIL import Image
m=Image.open(SRC+'runge.webp').convert('RGB'); h=int(m.width*630/1200); m.crop((0,m.height-h,m.width,m.height)).resize((1200,630)).save(OUT+'assets/og.jpg',quality=86)
open(OUT+'index.html','w',encoding='utf8').write(html); print(len(re.sub(r'<[^>]+>',' ',TELO).split()),'slov')
