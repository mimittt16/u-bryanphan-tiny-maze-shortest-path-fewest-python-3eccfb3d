from glob import*
p=glob('/input/*')[0]
t=open(p).read().split()[::-1];N=t.pop;N()
f=open('/output/'+p[7:-2]+'out','w')
while t:
 R,C=int(N()),int(N());g='#'.join(map(N,R*[-1]));F=g.find;z=F('E');q={F('S')};v=q;d=0
 while q and z not in q:q={y for x in q for y in(x+1,x-1,x+C+1,x-C-1)if 0<=y<len(g)and g[y]>'#'}-v;v|=q;d+=1
 print(d*(z in q)or-1,file=f)
