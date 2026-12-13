import glob;f=glob.glob('/input/*')[0];t=open(f).read().split();i=1;o=''
while t[i:]:
 r,c=map(int,t[i:i+2]);c+=1;g='#'*c+'#'.join(t[i+2:i+2+r])+'#'*c;i+=r+2;d={g.index('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-c,p+c:
   if n not in d and g[n]!='#':d[n]=d[p]+1;q+=n,
 o+=f"{d.get(g.index('E'),-1)}\n"
open('/output/'+f[7:-2]+'out','w').write(o)
