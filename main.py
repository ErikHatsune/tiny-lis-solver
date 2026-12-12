import bisect,glob
f=glob.glob('/input/*')[0]
g=open('/output'+f[6:-2]+'out','w')
for l in[*open(f)][2::2]:
 a=[]
 for v in map(int,l.split()):j=bisect.bisect(a,v);a[j:j+1]=v+1,
 print(len(a),file=g)