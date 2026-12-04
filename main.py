import json as j,os
import urllib.request as U2
U=os.environ["MAKEFUN_ENV_URL"]
M=100000;N=25000
S=[-1]*128;J=[-1]*128
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(a,b) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  if 0<=f+a<8 and 0<=r+b<8:S[i*4+d]=(r+b)*4+(f+a)//2
  if 0<=f+2*a<8 and 0<=r+2*b<8:J[i*4+d]=(r+2*b)*4+(f+2*a)//2
R=(4026531840,15)
V=[];G=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;m=[0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(r==0 and(8 if f in(2,6)else 4 if f==4 else 0))
 V.append(100+m);G.append(169+3*(min(f,7-f)+min(r,7-r)))
V=tuple(V);G=tuple(G);T={};n=0;L=0
X=Exception
def u(a,b,c,d,e,f,g,h,i,j):
 y=0
 for q in d:
  l=J[b*4+q]
  if l<0 or(e>>l)&1:continue
  m=S[b*4+q]
  if not(f>>m)&1:continue
  y=1;w=g|(1<<m)
  if not c and(R[a]>>l)&1:h.append(((i+(l,),w,1)if i is not None else(j,l,w,1)))
  else:u(a,l,c,d,e^(1<<m),f^(1<<m),w,h,None if i is None else i+(l,),j)
 if not y and g:h.append(((i,g,0)if i is not None else(j,b,g,0)))
def g(b,w,k,a,p,q=0):
 d=b if a==0 else w;t=w if a==0 else b;o=b|w;c=[];h=[];m=d
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;e=(k>>s)&1;z=(0,1,2,3)if e else((0,1)if a==0 else(2,3));u(a,s,e,z,o^x,t,0,c,(s,)if p else None,s)
  if not q:
   for y in z:
    v=S[s*4+y]
    if v>=0 and not(o>>v)&1:h.append((((s,v),0,bool((R[a]>>v)&1 and not e))if p else(s,v,0,bool((R[a]>>v)&1 and not e))))
 return c or([] if q else h)
def v(c,k):
 d=0
 while c:
  q=c&-c;c^=q;d+=175 if(k>>(q.bit_length()-1))&1 else 100
 return d
def A(b,w,k,a,m):
 f,t,c,e=m
 if a==0:b^=(1<<f)|(1<<t);w&=~c
 else:w^=(1<<f)|(1<<t);b&=~c
 d=(k>>f)&1;k&=~(1<<f)&~c
 if d or e:k|=1<<t
 return b,w,k
def E(b,w,k):
 s=0;m=b
 while m:
  q=m&-m;t=q.bit_length()-1;m^=q;s+=G[t] if(k>>t)&1 else V[t]
 m=w
 while m:
  q=m&-m;t=q.bit_length()-1;m^=q;s-=G[31-t] if(k>>t)&1 else V[31-t]
 d=100*(b.bit_count()-w.bit_count())+75*((b&k).bit_count()-(w&k).bit_count())
 return s+d*(24-(b|w).bit_count())//96
def s(b,w,k,a,Y,Z,p,q):
 global n;n+=1
 if n>L:raise X
 if q>=40:return 0
 t=E(b,w,k)if a==0 else-E(b,w,k)
 m=g(b,w,k,a,None,1)
 if not m:return(Z if t>=Z else t if t>Y else Y)if g(b,w,k,a,None)else-M+p
 if t>=Z:return Z
 if t>Y:Y=t
 m.sort(key=lambda z:-v(z[2],k))
 for z in m:
  d,e,f=A(b,w,k,a,z);h=-s(d,e,f,1-a,-Z,-Y,p+1,0)
  if h>=Z:return Z
  if h>Y:Y=h
 return Y
def f(b,w,k,a,d,Y,Z,p,q):
 global n;n+=1
 if n>L:raise X
 if q>=40:return 0
 if d<=0:return s(b,w,k,a,Y,Z,p,q)
 y=b|(w<<32)|(k<<64)|(a<<96);t=T.get(y)
 if t and t[0]>=d:
  _,o,z,e=t
  if o==1:return z
  if o==2 and z>Y:Y=z
  elif o==3 and z<Z:Z=z
  if Y>=Z:return z
 m=g(b,w,k,a,None)
 if not m:return-M+p
 e=t[3] if t else None
 m.sort(key=lambda z:-(z==e)*100000-(v(z[2],k)if z[2] else 0))
 h=-M;r=m[0];c=Y
 for z in m:
  d2,e2,f2=A(b,w,k,a,z);o=-f(d2,e2,f2,1-a,d-1,-Z,-c,p+1,0 if z[2] else q+1)
  if o>h:h=o;r=z
  if o>c:c=o
  if c>=Z:break
 T[y]=(d,3 if h<=Y else 2 if h>=Z else 1,h,r)
 return h
def P(o):
 y=o.split();b=w=k=0
 for i,ch in enumerate(y[0]):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if y[1]=='b' else 1,int(y[2])
def H(i):
 r,f=i//4,(i%4)*2+(i//4)%2;return chr(97+f)+str(r+1)
def D(b,w,k,a,q):
 global n,L
 m=g(b,w,k,a,1)
 if len(m)==1:return m[0]
 h=m[0]
 for d in(7,5,3,1):
  n=0;L=N
  try:
   z=-M;c=-M
   for p,t,e in m:
    o=(p[0],p[-1],t,e);d2,e2,f2=A(b,w,k,a,o);x=-f(d2,e2,f2,1-a,d-1,-M,-c,1,0 if t else q+1)
    if x>z:z=x;h=(p,t,e)
    if x>c:c=x
   return h
  except X:pass
 return h
def O(p,o):
 r=U2.Request(U+p,data=j.dumps(o).encode())
 try:
  with U2.urlopen(r) as x:return j.load(x)
 except Exception:return{"_e":0}
while 1:
 G_=O("/game",{})
 if G_.get("status")=="done"or"_e"in G_:break
 while G_.get("status")=="your_move":
  b,w,k,a,q=P(G_["position"]);m=D(b,w,k,a,q);t="".join(H(s)for s in m[0]);H_=O("/move",{"game":G_["game"],"move":t})
  if"_e"in H_:print("ILLEGAL",t,H_);H_=O("/move",{"game":G_["game"],"move":G_["legal_moves"][0]})
  G_=H_

print(G_.get("wins"),G_.get("draws"),G_.get("losses"))
