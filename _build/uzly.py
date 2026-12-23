import re,sys
L=open('/home/claude/paulus-cz/zeleny-rytir/index.html',encoding='utf-8').read().split('\n')
m='\n'.join(L[560:1012])   # <main> .. </main>
P=re.split(r'(<!--.*?-->|<[^>]+>)',m,flags=re.S)
idx=[i for i,p in enumerate(P) if not p.startswith('<') and re.search(r'[A-Za-zÀ-ž]',p)]
if __name__=='__main__':
    for n,i in enumerate(idx): print(n,P[i].strip()[:26],end=' | ')
    print(); print(len(idx))
