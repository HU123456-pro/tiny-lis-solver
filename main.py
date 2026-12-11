import os,bisect
p='/input/';f,=os.listdir(p);w=open('/output/'+f[:-2]+'out','w').write
for s in[*open(p+f)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=bisect.bisect_left(t,x)):i+1]=[x]
 w(f'{len(t)}\n')