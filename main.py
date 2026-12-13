import glob;p,=glob.glob('/input/*');_,*a=open(p).read().split();q=open('/output/'+p[7:-2]+'out','w')
while a:
 R,C=map(int,a[:2]);s='#'.join(a[2:R+2])+'#'*-~C;a=a[R+2:];f=s.find;e=f('E');v=f={f('S')};d=0
 while f and e not in f:d+=1;f={n for x in f for n in(x-1,x+1,x+~C,x-~C)if s[n]>'#'}-v;v|=f
 print(d if e in f else-1,file=q)