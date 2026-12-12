from bisect import*
from glob import*
f,=glob('/i*/*')
h=open('/out%sout'%f[3:-2],'w')
a=map(int,open(f).read().split()).__next__
exec("d=[]\nfor _ in[0]*a():j=bisect(d,(x:=a())-1);d[j:j+1]=x,\nprint(len(d),file=h)\n"*a())