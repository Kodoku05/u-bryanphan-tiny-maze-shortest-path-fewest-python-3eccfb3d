import os,glob
f=glob.glob(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
d=open(f).read().split();o=[];i=1
for _ in range(int(d[0])):
 r,c=map(int,d[i:i+2]);g=''.join(d[i+2:i+2+r]);i+=2+r
 s,e=g.index('S'),g.index('E');q={s};v={s};a=-1;t=0
 while q:
  if e in q:a=t;break
  q={n for p in q for n in(p-1,p+1,p-c,p+c)if 0<=n<len(g)and g[n]!='#'and n not in v and(abs(n-p)==c or n//c==p//c)}
  v|=q;t+=1
 o.append(str(a))
p=os.path.join(os.getenv('MAKEFUN_OUTPUT_DIR','/output'),os.path.basename(f)[:-3]+'.out')
open(p,'w').write('\n'.join(o))
