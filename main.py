import os,sys
from math import gcd,isqrt
s=bytearray(1000);P=[]
for i in range(2,1000):
 if not s[i]:
  P.append(i);s[i*i:1000:i]=b'\1'*len(range(i*i,1000,i))
def prime(n):
 d=n-1;t=(d&-d).bit_length()-1;d>>=t
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(t-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 c=1
 while True:
  y=2;r=1;q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def sigma(n):
 f={}
 for p in P:
  if p*p>n:break
  while n%p==0:n//=p;f[p]=f.get(p,0)+1
 stack=[n] if n>1 else[]
 while stack:
  m=stack.pop();r=isqrt(m)
  if r*r==m:stack+=r,r
  elif prime(m):f[m]=f.get(m,0)+1
  else:
   d=rho(m);stack+=d,m//d
 a=1
 for p,e in f.items():a*=(p**(e+1)-1)//(p-1)
 return a
try:
 f=os.listdir('/input')[0];data=open('/input/'+f,'rb').read().split();out='/output/'+f[:-2]+'out'
except Exception:
 data=sys.stdin.buffer.read().split();out=None
v=list(map(int,data));cache={};ans=[]
for n in v[1:1+v[0]]:
 a=cache.get(n)
 if a is None:a=cache[n]=sigma(n)
 ans.append(str(a))
t='\n'.join(ans)+'\n'
if out:open(out,'w').write(t)
else:sys.stdout.write(t)
