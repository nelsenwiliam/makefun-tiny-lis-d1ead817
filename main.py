from bisect import*
from glob import*
a=map(int,open(f:=glob("/input/*")[0]).read().split())
r=""
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):t[(j:=bisect_left(t,x)):j+1]=[x:=next(a)]
 r+=f"{len(t)}\n"
open(f.replace("in","out"),"w").write(r)