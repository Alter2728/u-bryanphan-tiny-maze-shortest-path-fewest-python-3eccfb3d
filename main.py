import glob;p=glob.glob('/input/*')[0];a=open(p).read().split()[1:];q=open('/output/'+p[7:-2]+'out','w')
while a:
 R,C=map(int,a[:2]);s='#'.join(a[2:R+2])+'#'*-~C;a=a[R+2:];e=s.find('E');v=f={s.find('S')};d=0
 while f and e not in f:d+=1;f={n for x in f for n in(x-1,x+1,x+~C,x-~C)if s[n:n+1]>'#'}-v;v|=f
 q.write(f'{d if e in f else-1}\n')