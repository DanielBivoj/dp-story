"""Stránky esejí z _build/eseje/*.md. Hlavička, patička, základní styly a formulář se berou z index.html."""
import re,os,html,json
R='/home/claude/library/'; idx=open(R+'index.html',encoding='utf8').read(); W=open(R+'works.js',encoding='utf8').read()
E={ # soubor: (id v katalogu, datum)
'christmas-and-the-birth-of-light':('christmas','2026-12-19'),'having-no-opinion-is-not-a-sign-of':('no-opinion','2026-10-06'),'crisis-persona-and-the-second-half':('crisis','2026-09-14'),
'the-unlived-life':('unlived','2026-05-14'),'where-jung-was-wrong-about-yoga':('jung-yoga','2026-04-28'),'the-direction-we-forgot':('direction','2026-06-18'),
'the-foundation-you-try-to-skip':('foundation','2026-07-10'),'abracadabra-when-words-stop-serving':('abracadabra','2026-08-09'),'diversity-is-not-a-value-in-itself':('diversity','2026-09-06')}
DALE={'christmas':['green-knight','direction'],'no-opinion':['green-knight','diversity'],'crisis':['unlived','direction'],'unlived':['crisis','foundation'],'jung-yoga':['one-inner-world','foundation'],'direction':['crisis','christmas'],'foundation':['jung-yoga','unlived'],'abracadabra':['no-opinion','diversity'],'diversity':['abracadabra','no-opinion']}
ALT={'nativity':'Mary bending over the child in the manger, surrounded by angels, a night Nativity','square':'Daniel Paulus seen from behind, facing an old church wall','profile':'Daniel Paulus in profile, half in shadow','water':'Daniel Paulus from behind, looking out over grey water','hands':'Daniel Paulus with both hands raised before his face','lake':'Mist over a lake and forest at dawn','steps':'Old stone steps leading up into fog','circle':'A white ring of vibrating lines on black','prague':'Prague Castle and Charles Bridge at dusk'}
def dilo(i):
    l=next(x for x in W.split('\n') if x.startswith("{id:'%s'"%i)); g=lambda k:(re.search(r"\b%s:'((?:[^'\\]|\\.)*)'"%k,l) or [0,''])[1]
    return dict(id=i,t=g('t'),s=g('s'),img=g('img'),pos=g('pos') or '50% 50%',url=g('url'),video=g('video'),vmin=(re.search(r'vmin:(\d+)',l) or [0,0])[1],min=re.search(r'\bmin:(\d+)',l)[1],form=g('form'))
def ven(u): return u if u.startswith('http') else '../../'+u
def radky(t):
    t=html.escape(t,quote=False); t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t); t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
    t=re.sub(r'(https?://[^\s<]+)',r'<a href="\1">\1</a>',t); return t.replace('\n','<br>')
zakl=re.search(r'<style>\n:root.*?</style>',idx,re.S)[0]; top=''
hl=re.search(r'<header class="top">.*?</header>',idx,re.S)[0].replace('src="assets/','src="../../assets/').replace('<a href="#" aria-current="page">','<a href="../../index.html" aria-current="true">')
sio='\n'.join(l for l in idx.split('\n') if l.startswith('.sio')); fcss=''; pata=re.search(r'<footer class="pata">.*?</footer>',idx,re.S)[0].replace('src="assets/','src="../../assets/')
form=re.search(r'<div class="sio" data-sio="letter">.*?</form></div>',idx,re.S)[0]
MES='January February March April May June July August September October November December'.split()
CSS='''<style>
.es{padding-block:40px 60px}.es h1{margin:0 0 14px}.es .st{font-size:20px;line-height:33px;max-width:760px}
.es .me{margin:10px 0 28px;color:var(--coal);font-size:15px}.es .me a{color:var(--gold);text-underline-offset:4px;margin-left:14px}
.es>.ob{height:clamp(230px,46vw,500px);overflow:hidden}
.tx{max-width:760px;margin:44px 0 0}.tx p{margin:0 0 1.05em}.tx h2{margin:44px 0 16px}
.tx .uv{font-size:1.08em;color:var(--coal)}.tx .ini{width:3.35em;height:auto;float:left;margin:.3em .38em .05em 0}.tx .prvni{min-height:3.7em}.tx hr{border:0;border-top:1px solid #BFB9AE;width:120px;margin:2.2em 0}
.tx blockquote{margin:1.6em 0;padding:0;font:italic 400 24px/1.45 'Playfair Display',serif;color:var(--zl)}
.vi{margin:50px 0 0}.vi h2{margin-bottom:20px}
.yt{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;overflow:hidden;background:#1C1A17;color:#fff;text-decoration:none}.yt img{position:absolute;inset:0;transition:transform 1.2s cubic-bezier(.2,.6,.3,1)}.yt:hover img{transform:scale(1.02)}.yt::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,16,14,.05) 40%,rgba(18,16,14,.72))}
.yt i{position:absolute;z-index:1;left:50%;top:50%;width:84px;height:84px;margin:-42px;border-radius:50%;background:#F2EFEA;transition:background .2s}.yt:hover i{background:#D3A166}.yt i::after{content:"";position:absolute;left:33px;top:25px;border:solid transparent;border-width:17px 0 17px 27px;border-left-color:#22252A}
.yt span{position:absolute;z-index:1;left:22px;bottom:18px;font:400 16px/1.4 'Source Sans 3',sans-serif}
.zdr{max-width:760px;margin:50px 0 0;padding-top:26px;border-top:1px solid #BFB9AE;font-size:16px;line-height:26px;color:var(--coal);overflow-wrap:anywhere}.zdr h2{font-size:24px;margin-bottom:14px}.zdr p{margin-bottom:.7em}
.zdr+.ved,.vi+.ved,.tx+.ved{max-width:760px;margin:40px 0 0}.ved a{color:var(--gold);text-underline-offset:4px}
.list{background:var(--dark);padding:clamp(44px,6vw,84px) var(--g)}
.dal{padding-block:56px}.dal h2{margin-bottom:26px}.dal .dv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.dal a.k{background:var(--paper2);text-decoration:none;display:block}.dal .k .ob{height:clamp(200px,24vw,260px);overflow:hidden}.dal .k div+div{padding:20px 24px 26px}.dal .k small{font:400 15px/1.4 'Source Sans 3',sans-serif;color:var(--coal)}.dal .k b{display:block;font:400 22px/1.24 'Playfair Display',serif;margin:4px 0 8px}.dal .k:hover b{color:var(--gold)}.zp{margin-top:26px}.zp a{color:var(--gold);text-underline-offset:4px}
@media(max-width:640px){.dal .dv{grid-template-columns:minmax(0,1fr)}.es .me a{display:block;margin:6px 0 0}}
</style>'''
for f,(i,d) in E.items():
    w=dilo(i); t=open(R+'_build/eseje/'+f+'.md',encoding='utf8').read(); telo,_,zdr=t.partition('=== SOURCES'); casti=[p.strip() for p in re.split(r'\n\s*\n',telo) if p.strip()]; o=[]; prvni=True
    for n,p in enumerate(casti):
        if p.startswith('## '): o.append(f'<h2>{radky(p[3:])}</h2>')
        elif p=='---': o.append('<hr>')
        elif p.startswith('>'): o.append('<blockquote>'+radky(re.sub(r'^> ?','',p,flags=re.M))+'</blockquote>')
        elif n==0 and p.startswith('*') and p.endswith('*'): o.append(f'<p class="uv">{radky(p)}</p>')
        elif prvni and p[0] in 'AIJFO' : prvni=False; o.append(f'<p class="prvni"><img class="ini" src="../../assets/{p[0]}.svg" alt="{p[0]}" width="240" height="244">{radky(p[1:].lstrip() if p[1]!=" " else p[2:])}</p>')
        else: o.append(f'<p>{radky(p)}</p>')
    z='' if not zdr.strip() else '<section class="zdr"><h2>Sources and references</h2>'+''.join(f'<p>{radky(p.strip())}</p>' for p in re.split(r'\n\s*\n',zdr) if p.strip())+'</section>'
    y,mo,da=d.split('-'); dat=f'{int(da)} {MES[int(mo)-1]} {y}'; url=f'https://explore.danielpaulus.net/essays/{f}/'
    video=f'<a href="#video">Watch it as a video, {w["vmin"]} min</a>' if w['video'] else ''
    vid=f'<section class="vi" id="video"><h2>Prefer to watch?</h2><a class="yt" data-yt="{w["video"]}" data-nazev="{html.escape(w["t"])}" href="https://www.youtube.com/watch?v={w["video"]}"><img src="../../assets/{w["img"]}.webp" alt="" style="object-position:{w["pos"]}" loading="lazy"><i></i><span>{html.escape(w["t"])}, {w["vmin"]} min</span></a></section>' if w['video'] else ''
    kar=''.join(f'<a class="k" href="{ven(x["url"])}"><div class="ob"><img src="../../assets/{x["img"]}.webp" alt="" loading="lazy" style="object-position:{x["pos"]}"></div><div><small>{x["form"].capitalize()}, {x["min"]} min</small><b>{x["t"]}</b>{x["s"]}</div></a>' for x in map(dilo,DALE[i]))
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":w['t'],"description":w['s'],"datePublished":d,"inLanguage":"en-GB","author":{"@type":"Person","name":"Daniel Paulus","url":"https://www.danielpaulus.net/about"},"mainEntityOfPage":url},ensure_ascii=False)
    a=html.escape
    page=f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<title>{a(w['t'])} | Daniel Paulus</title>
<meta name="claude:search" content="{a(w['t'])}, an essay by Daniel Paulus. {a(w['s'])} A quiet reading page on paper-coloured ground with one large picture, a painted initial letter, sources and two suggestions for what to read next.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{a(w['s'])}">
<!-- PREVIEW: change to "index, follow" when it goes public -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{a(w['t'])}"><meta property="og:description" content="{a(w['s'])}"><meta property="og:image" content="https://explore.danielpaulus.net/assets/{w['img']}.webp">
<meta name="theme-color" content="#F2EFEA">
<link rel="icon" type="image/png" href="../../assets/favicon.png">
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/web.css">
<script type="application/ld+json">{ld}</script>
{zakl}
</head>
<body>
{hl}
{CSS}
<main><article class="es w"><h1>{a(w['t'])}</h1><p class="st">{a(w['s'])}</p><p class="me ui">Daniel Paulus, {dat}, {w['min']} min read{video}</p>
<div class="ob"><img src="../../assets/{w['img']}.webp" alt="{a(ALT[w['img']])}" style="object-position:{w['pos']}"></div>
<div class="tx">
{chr(10).join(o)}
</div>
<style>.srd{{margin:36px 0 0;font-size:15px}}.srd .btn{{gap:8px}}.srd svg{{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6}}.srd [aria-pressed=true] svg{{fill:var(--zl);stroke:var(--zl)}}.srd .n:empty{{display:none}}</style>
<p class="srd ui"><button class="btn" type="button" data-h="{w['id']}" data-l="Save for later: {a(w['t'])}" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5S3.5 15.4 3.5 9.2A4.6 4.6 0 0 1 12 6.8a4.6 4.6 0 0 1 8.5 2.4c0 6.2-8.5 11.3-8.5 11.3Z"/></svg>Save for later<span class="n"></span></button></p>
{vid}
{z}
<p class="ved">If you would like to work on this one to one, read about <a href="https://www.danielpaulus.net/work">individual guidance</a>.</p></article>
<style>
{sio}
</style>
<section class="list" id="letter">{form}</section>
<section class="dal w"><h2>Read next</h2><div class="dv">{kar}</div><p class="zp"><a href="../../index.html">Back to Explore</a></p></section>
</main>
{pata}
<script src="../../hearts.js"></script>
<script src="../../forms.js"></script>
<script src="../../video.js"></script>
</body>
</html>
'''
    os.makedirs(R+'essays/'+f,exist_ok=True); open(R+'essays/'+f+'/index.html','w',encoding='utf8').write(page)
print(len(E),'esejí')
