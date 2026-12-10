import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
n=next
o=open('/output/'+f[:-2]+'out','w')
for _ in range(n(a)):
 d=[]
 for _ in range(n(a)):
  j=bisect_left(d,x:=n(a));d[j:j+1]=x,
 print(len(d),file=o)
