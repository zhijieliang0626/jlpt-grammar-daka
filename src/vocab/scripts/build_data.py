# Build vocab data.json from kotoba-local words.json (egg rolls JLPT decks, CC BY-NC 4.0)
import json,re,sys,math
src,outdir=sys.argv[1],sys.argv[2]
d=[w for w in json.load(open(src)) if w['book']!='N5']
def parts(w): return [re.sub(r'[①-⑳⓪]','',p) for p in w['pos'].split('・')]
def cat(w):
    p=parts(w);isv=any(re.search(r'動[123]$',x) or x in('動1','補動') for x in p)
    if '副' in p: return 'adv'
    if isv and '名' in p: return 'suru'
    if isv: return 'verb'
LVO={'N4':0,'N3':1,'N2':2,'N1':3}
seen=set();items=[]
for c in ['verb','adv','suru']:
    ws=sorted([w for w in d if cat(w)==c],key=lambda w:(LVO[w['book']],w['order']))
    for w in ws:
        k=(w['word'],w['reading'])
        if k in seen: continue
        seen.add(k)
        ex=[e for e in w['examples'] if e['label']=='例'] or w['examples']
        ex=ex[:3]
        # 造句 prompt: longest example
        q=max(ex,key=lambda e:len(e['ja'])) if ex else None
        items.append([c,w['book'],w['word'],w['reading'],w['accent'],w['pos'],w['meaning'],w['extra'],
            [[e['furigana'] or e['ja'],e['zh']] for e in ex], ex.index(q) if q else -1])
days=[]
NAME={'verb':'动词','adv':'副词','suru':'する名词'}
for c in ['verb','adv','suru']:
    L=[i for i,x in enumerate(items) if x[0]==c];n=len(L);nd=math.ceil(n/100)
    for k in range(nd):
        its=L[n*k//nd:n*(k+1)//nd]
        lvs=sorted({items[i][1] for i in its},key=lambda v:LVO[v])
        days.append({'c':c,'sub':f"{NAME[c]} {k+1}/{nd}",'lv':'·'.join(lvs),'items':its})
print(len(items),len(days),[len(x['items']) for x in days],file=sys.stderr)
# one file per category, with local indices
for c in ['verb','adv','suru']:
    L=[i for i,x in enumerate(items) if x[0]==c];m={g:k for k,g in enumerate(L)}
    cd=[{**d,'items':[m[i] for i in d['items']]} for d in days if d['c']==c]
    json.dump({'items':[items[i] for i in L],'days':cd},open(f'{outdir}/data-{c}.json','w'),ensure_ascii=False,separators=(',',':'))
