import os
f=os.listdir('/input')[0]
a=iter(open('/input/'+f).read().split()[1:])
o=''
for r in a:
 w=int(next(a))+1;g='#'*w+'#'.join(map(next,[a]*int(r)))+'#'*w;e=g.find('E');q=v={g.find('S')};n=0
 while q and e not in q:q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=q;n+=1
 o+=f"{n if e in q else-1}\n"
open('/output/'+f[:-2]+'out','w').write(o)
