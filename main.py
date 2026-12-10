o=open
n=next
from os import*
from bisect import*
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
f=listdir()[0]
m=map(int,o(f).read().split())
g=o(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*n(m):
 a=[]
 for _ in[0]*n(m):v=n(m);j=bisect_left(a,v);a[j:j+1]=v,
 print(len(a),file=g)
