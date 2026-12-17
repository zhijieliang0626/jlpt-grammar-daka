import json,sys
d='/home/user/site/data/'
items=[]
n4=open(d+'n4.txt').read().strip().split('\n'); n4p=open(d+'n4p.txt').read().strip().split('\n')
for a,b in zip(n4,n4p):
    items.append(['N4']+a.split('|')+b.split('|'))
for lv,f in [('N3','n3a'),('N2','n2a'),('N1','n1a')]:
    for l in open(d+f+'.txt').read().strip().split('\n'):
        items.append([lv]+l.split('|'))
plan={'N4':2,'N3':3,'N2':7,'N1':10}
days=[]
for lv,nd in plan.items():
    L=[i for i,x in enumerate(items) if x[0]==lv]
    n=len(L)
    for k in range(nd):
        days.append({'lv':lv,'sub':f'{lv} 第{k+1}/{nd}天','items':L[n*k//nd:n*(k+1)//nd]})
print(len(items),[len(x['items']) for x in days],file=sys.stderr)
json.dump({'items':items,'days':days},open('/home/user/site/data.json','w'),ensure_ascii=False,separators=(',',':'))
