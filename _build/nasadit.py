"""Ostrá verze do repozitáře dp-story, složka explore/ (Cloudflare Pages, výstupní složka explore)."""
import os,re,shutil,glob
S='/home/claude/library/'; C='/home/claude/dp-story/explore/'; D='https://explore.danielpaulus.net/'
shutil.rmtree(C,ignore_errors=True); os.makedirs(C)
# Díla, která jsou zatím jen v náhledu: id -> složka. Po schválení řádek smazat a spustit znovu.
SKRYTE={'water-to-wine':'water-to-wine'}
for x in ['assets','green-knight','essays','water-to-wine']:
  if x not in SKRYTE.values(): shutil.copytree(S+x,C+x)
for x in ['index.html','works.js','forms.js','video.js','hearts.js']: shutil.copy(S+x,C+x)
GA="""<script async src="https://www.googletagmanager.com/gtag/js?id=G-J0RJJCLHWP"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-J0RJJCLHWP');
/* vlastní události výstavy posílá stránka přes dataLayer.push({event:...}); tady se předají do GA4 */
(function(){var p=dataLayer.push;dataLayer.push=function(){var o=arguments[0];if(o&&typeof o.event==='string'&&/^explore_/.test(o.event)){var d={};for(var k in o)if(k!=='event')d[k]=o[k];d.content_type='explore';d.content_id=String(o.work||(o.story?o.story+':'+o.akce:'')||'').slice(0,100);gtag('event',o.event,d);return dataLayer.length}return p.apply(dataLayer,arguments)}})();</script>
"""
urls=[]
for f in glob.glob(C+'**/*.html',recursive=True):
    s=open(f,encoding='utf8').read(); cesta=os.path.relpath(f,C).replace('index.html','')
    s=s.replace('<!-- PREVIEW: change to "index, follow" when it goes public -->\n','').replace('content="noindex, nofollow"','content="index, follow"')
    s=re.sub(r'(href=")(?:\.\./)+index\.html',r'\1/',s); s=re.sub(r'(href="[^"]*)/index\.html',r'\1/',s); s=s.replace('href="../essays/','href="/essays/')
    s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
    u=D+cesta; urls.append(u)
    if 'rel="canonical"' not in s: s=s.replace('<link rel="icon"',f'<link rel="canonical" href="{u}">\n<link rel="icon"',1)
    if 'og:title' not in s:
        t=re.search('<title>(.*?)</title>',s)[1]; d=re.search('name="description" content="(.*?)"',s)[1]; img='assets/knight.webp'
        s=s.replace('<link rel="icon"',f'<meta property="og:type" content="website"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{u}"><meta property="og:image" content="{D}{img}">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="icon"',1)
    s=s.replace('</head>',GA+'</head>',1)
    assert 'noindex' not in s and 'index.html' not in s,(f,re.findall(r'.{60}index\.html.{20}',s)[:3]); open(f,'w',encoding='utf8').write(s)
w=open(C+'works.js',encoding='utf8').read().replace('/index.html',"/")
if 'water-to-wine' in SKRYTE:
    w=re.sub(r"\{id:'water-to-wine'.*\n",'',w).replace("[['water-to-wine',5],['christmas',4],['good',3]]","[['christmas',7],['good',5]]"); assert 'water-to-wine' not in w; os.path.exists(C+'assets/dawn.webp') and os.remove(C+'assets/dawn.webp')
open(C+'works.js','w',encoding='utf8').write(w)
open(C+'_headers','w').write('/assets/*\n  Cache-Control: public, max-age=604800\n/green-knight/assets/*\n  Cache-Control: public, max-age=604800\n/water-to-wine/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
open(C+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {D}sitemap.xml\n')
open(C+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>2026-12-23</lastmod></url>\n' for u in sorted(urls))+'</urlset>\n')
open(C+'404.html','w',encoding='utf8').write('<!DOCTYPE html><html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width"><title>Page not found | Daniel Paulus</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/fonts.css"></head><body style="margin:0;background:#F2EFEA;color:#22252A;font:20px/1.5 \'EB Garamond\',serif;padding:12vh 6vw"><h1 style="font:400 48px \'Playfair Display\',serif">This page is not here</h1><p>It may have moved. <a href="/" style="color:#9A6B33">Go to Explore</a></p></body></html>')
shutil.copytree(S+'functions','/home/claude/dp-story/functions',dirs_exist_ok=True)
open('/home/claude/dp-story/_redirects','w').write('/explore/* https://explore.danielpaulus.net/:splat 301\n/explore https://explore.danielpaulus.net/ 301\n')
# skripty s otiskem obsahu, aby si prohlížeč nedržel starou verzi
import hashlib
for x in ['works.js','forms.js','video.js','hearts.js','assets/web.css']:
    h=hashlib.md5(open(C+x,'rb').read()).hexdigest()[:8]
    for f in glob.glob(C+'**/*.html',recursive=True):
        s=open(f,encoding='utf8').read(); n=re.sub(r'((?:src|href)="(?:\.\./)*'+re.escape(x)+r')"',r'\1?'+h+'"',s)
        if n!=s: open(f,'w',encoding='utf8').write(n)
print(sorted(urls))
