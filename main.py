import os,bisect
f=os.listdir('/input')[0]
w=open('/output/'+f[:-2]+'out','w')
for s in[*open('/input/'+f)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=bisect.bisect_left(t,x)):i+1]=x,
 print(len(t),file=w)