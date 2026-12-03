# Tiny Checkers - indrazif 2026 MIT
import json,os,urllib.request as U
R=range
Q=[1<<9*(s>>3)+5*(s>>2&1)+(s&3)for s in R(32)]
V=sum(Q);C0=sum(Q[28:]);C1=sum(Q[:4])
N={'abcdefgh'[2*(s&3)+(s>>2&1)]+str((s>>2)+1):Q[s]for s in R(32)}
A=[0,1,3,5,8,12,17,0];BK=[0,8,2,6]
def sv(s,k):
 r=s>>2;f=2*(s&3)+(r&1)
 if k:return 134+3*(min(f,7-f)+min(r,7-r))
 return 100+A[r]+3*(1<r<6 and 1<f<6)-(f in(0,7))+(r<1)*BK[s&3]
def mk(g):
 p={Q[s].bit_length()-1:g(s)for s in R(32)}
 return[[sum(p.get(9*c+b,0)for b in R(9)if v>>b&1)for v in R(512)]for c in R(4)]
T=[mk(lambda s,k=k:sv(s if k<2 else 31-s,k&1))for k in R(4)]
def L(t,x):return t[0][x&511]+t[1][x>>9&511]+t[2][x>>18&511]+t[3][x>>27]
def ev(P,O,K,s):
 B,W=(O,P)if s else(P,O);b=B&~K;w=W&~K;E=V&~(B|W)
 d=L(T[0],b)+L(T[1],B&K)-L(T[2],w)-L(T[3],W&K)+2*(((b<<4|b<<5)&E).bit_count()-((w>>4|w>>5)&E).bit_count())
 d+=d*(24-(B|W).bit_count())//96
 return-d if s else d
def J(a,b,u,d,k,r,O,E,K,t,o):
 n=1
 for m,l,c in((b<<4,b<<8,C0),(b<<5,b<<10,C0),(b>>4,b>>8,C1),(b>>5,b>>10,C1)):
  if(u if c==C0 else d)and m&O and l&E:
   n=0;w=t|m
   if not k and l&c:o.append((r|l,O&~w,K&~w|l,w))
   else:J(a,l,u,d,k,r,O&~m,E|m,K,w,o)
 if n and t:o.append((r|b,O&~t,K&~t&~a|b if k else K&~t,t))
def G(P,O,K,E,u,d,c):
 o=[]
 if c:
  while c:b=c&-c;c^=b;J(b,b,b&u,b&d,b&K,P^b,O,E|b,K,0,o)
  return o
 for t in 4,5:
  for z,c in((u<<t&E,C0),(d>>t&E,C1)):
   while z:
    b=z&-z;z^=b;f=b<<t if c==C1 else b>>t
    o.append((P^f^b,O,K^f^b if f&K else K|b&c,0))
 return o
M=10**5;NB=10**4;I=M*9;X={};H={};KL=[[0,0]for _ in R(256)];n=0;HD=0
def S(P,O,K,s,q,D,a,B,p):
 global n
 n+=1
 if q>39:return 0
 E=V&~(P|O);u,d=(P&K,P)if s else(P,P&K);c=u&((E>>4&O)>>4|(E>>5&O)>>5)|d&((E<<4&O)<<4|(E<<5&O)<<5)
 if D<1:
  if not c:
   if not(u<<4|u<<5|d>>4|d>>5)&E:return p-M
   v=ev(P,O,K,s);return v-v*(q-8)//48 if q>8 else v
  D=0
 c=G(P,O,K,E,u,d,c)
 if not c:return p-M
 if n>HD:1/0
 k=(P,O,K,s,q*(q>8));e=X.get(k);h=0;l=KL[p]
 if e:
  if e[0]>=D and(e[1]==0 or e[1]==1 and e[2]>=B or e[1]==2 and e[2]<=a):return e[2]
  h=e[3]
 if len(c)>1:c.sort(key=lambda x:x==h and 4<<40 or x[3]and(1<<38)+x[3].bit_count()or(x in l)<<36 or H.get(x[0]^P|s<<36,0),reverse=1)
 a0=a;b=-I;bk=0;f=1
 for x in c:
  P2,O2,K2,t=x;y=(O2,P2,K2,1-s,0 if t else q+1,D-1)
  if f:v=-S(*y,-B,-a,p+1)
  else:
   v=-S(*y,-a-1,-a,p+1)
   if a<v<B:v=-S(*y,-B,-a,p+1)
  f=0
  if v>b:
   b=v;bk=x
   if v>a:
    a=v
    if v>=B:
     if not t:
      if l[0]!=bk:l[1]=l[0];l[0]=bk
      w=P2^P|s<<36;H[w]=H.get(w,0)+D*D
     break
 X[k]=(D,2*(b<=a0)or+(b>=B),b,bk)
 return b
def C(P,O,K,s,q,o,bud):
 global n,HD
 if len(o)<2:return o[0][0]
 n=0;HD=bud*2;bt=o[0][0];D=1
 if len(X)>4e5:X.clear();H.clear()
 try:
  while D<60:
   a=-I;sc={}
   for i,(t,x)in enumerate(o):
    P2,O2,K2,tk=x;y=(O2,P2,K2,1-s,0 if tk else q+1,D-1)
    v=-S(*y,-a-1,-a,1)if i else-S(*y,-I,-a,1)
    if i and v>a:v=-S(*y,-I,-a,1)
    sc[t]=v
    if v>a:a=v;bt=t
   o.sort(key=lambda r:-sc[r[0]])
   if abs(a)>M-200 or n>bud:break
   D+=1
 except:pass
 return bt
def CO(P,O,K,s,t):
 z=[N[t[i:i+2]]for i in R(0,len(t),2)];f=z[0];l=z[-1];k=0
 for x,y in zip(z,z[1:]):
  i,j=x.bit_length(),y.bit_length()
  if abs(i-j)>6:k|=1<<(i+j-2)//2
 return(P^f|l,O&~k,K&~k&~f|l if f&K else K&~k|l&(C1 if s else C0),k)
def PA(x):
 a,sd,q=x.split();B=W=K=0
 for i,ch in enumerate(a):b=Q[i];B|=b*(ch in'bB');W|=b*(ch in'wW');K|=b*(ch in'BW')
 s=sd>'b';return(W,B,K,s,int(q))if s else(B,W,K,s,int(q))
def main():
 u=os.environ['MAKEFUN_ENV_URL']
 def po(p,b):return json.load(U.urlopen(U.Request(u+p,json.dumps(b).encode(),{'content-type':'application/json'})))
 while 1:
  r=po('/game',{})
  if r['status']=='done':break
  X.clear();H.clear()
  while r['status']=='your_move':
   P,O,K,s,q=PA(r['position']);m=r['legal_moves']
   o=[(t,CO(P,O,K,s,t))for t in m]
   b=2e3 if r.get('clock_left_ms',1e9)<9e4 else NB
   v=C(P,O,K,s,q,o,b)
   r=po('/move',{'game':r['game'],'move':v if v in m else m[0]})
main()
