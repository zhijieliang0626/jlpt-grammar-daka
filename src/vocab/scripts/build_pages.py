# Render verb/adv/suru pages from template.html into the combined site folder
import sys
t=open(sys.argv[1]).read();out=sys.argv[2]
NAME={'verb':'动词','adv':'副词','suru':'する名词'}
for c,n in NAME.items():
    s=t.replace('__CAT__',c).replace('__NAME__',n)
    for k in NAME: s=s.replace(f'__CUR_{k}__',' aria-current="page"' if k==c else '')
    open(f'{out}/{c}.html','w').write(s)
