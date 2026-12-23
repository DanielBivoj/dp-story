import re
def karta(k,h,t,pole,tl,n=''):
    return f'<div class="sio" data-sio="{k}"><form class="f" data-form="{k}"><h2>{h}</h2><p>{t}</p>'+''.join(f'<input id="{k}-{a}{n}" name="{a}" type="{y}" placeholder="{p}" aria-label="{p}" required autocomplete="{c}">' for a,y,p,c in pole)+f'<button class="btn">{tl}</button><p role="status"></p></form></div>'
M=('email','email','Your email address','email'); J=('first_name','text','First name','given-name')
L=lambda n='':karta('letter','One letter from me every month','A new essay or story, and what I am thinking about while I write it.',[M],'Send me the letter',n)
G=karta('guidance','Ask about individual guidance','I will send you two questions by e-mail. I read the answers myself and write back.',[J,M],'Join the waiting list')
C=karta('course','Would you join a course in English?','I will prepare one only if enough people want it. If it happens, I will write to you.',[M],'Let me know')
CSS='''.sio{max-width:460px;width:100%;margin-inline:auto}.sio .f{background:#F8EFE3;color:#3F372D;border:1px solid #EBDCC8;border-radius:16px;padding:clamp(26px,4vw,40px);text-align:center;font-family:'EB Garamond',Georgia,serif}
.sio .f h2{font:500 clamp(26px,2.4vw,33px)/1.2 'Playfair Display',Georgia,serif;color:#3F372D;margin:0 0 14px}.sio .f p{margin:0 0 20px;font-size:19px;line-height:1.45;color:#3F372D;max-width:none}
.sio .f input{display:block;width:100%;min-height:52px;margin:0 0 10px;padding:12px 14px;border:1px solid #D9CFC0;border-radius:0;background:#fff;color:#22252A;font:400 18px/1.3 'EB Garamond',serif}
.sio .f .btn{display:block;width:100%;min-height:54px;margin:0;border:0;border-radius:0;background:#8F6A36;color:#fff;font:400 19px/1.2 'EB Garamond',serif;letter-spacing:0;text-transform:none;cursor:pointer}.sio .f .btn:hover{background:#6F5027;color:#fff}
.sio .f [role=status]{font:400 15px/1.45 'Source Sans 3',sans-serif;margin:12px 0 0}.sio .f [role=status]:empty{display:none}.sio.live iframe{max-width:100%}'''
if __name__=='__main__':
    p='/home/claude/library/index.html'; s=open(p).read()
    a=s.index('<style>\n.dopis{'); b=s.index('</main>')
    s=s[:a]+'<style>\n.dopis{background:var(--dark);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.dopis .tx{padding:clamp(48px,7vw,110px) var(--g);align-self:center}\n'+CSS+'''
.dva{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(36px,5vw,70px);padding-block:clamp(64px,9vw,130px)}.dva .pod{text-align:center;margin-top:16px;font-size:18px}.dva .pod a{text-underline-offset:4px}
@media(max-width:820px){.dopis,.dva{grid-template-columns:minmax(0,1fr)}.dopis .ob{height:60vw;order:-1}}
</style>
<section class="dopis" id="letter"><div class="tx">'''+L()+'''</div><div class="ob"><img src="assets/window.webp" alt="Daniel Paulus in a dark room, light falling from a window" loading="lazy"></div></section>
<section class="dva w"><div id="guidance">'''+G+'''<p class="pod"><a href="https://www.danielpaulus.net/work">How I work with people</a></p></div><div id="courses">'''+C+'''</div></section>
'''+s[b:]
    open(p,'w').write(s)
    q='/home/claude/library/_build/green_knight.py'; g=open(q).read()
    g=re.sub(r"<!-- FORM:letter -->.*?<!-- /FORM -->",lambda m:L('-gk'),g,flags=re.S)
    g=g.replace(".dozvuk a{{color:#D3A166}}",".dozvuk a{{color:#D3A166}}\n"+CSS.replace('{','{{').replace('}','}}').replace('.sio .f p{{','.in .sio .f p:not(.x):not(.y):not(.z):not(.u){{'))
    open(q,'w').write(g)
