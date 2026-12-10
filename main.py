o=open
from os import*
from bisect import*
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
f=listdir()[0]
m=map(int,o(f).read().split())
chdir(getenv('MAKEFUN_OUTPUT_DIR','/output'))
g=o(f[:-2]+'out','w')
for _ in[0]*next(m):
 a=[]
 for _ in[0]*next(m):v=next(m);j=bisect_left(a,v);a[j:j+1]=v,
 print(len(a),file=g)
