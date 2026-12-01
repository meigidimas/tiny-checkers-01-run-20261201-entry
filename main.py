import os,json,http.client as H
from urllib.parse import urlparse
u=os.environ.get('MAKEFUN_ENV_URL','http://localhost:8080')
v=urlparse(u)
def post(p,o):
 c=H.HTTPConnection(v.hostname,v.port or 80,timeout=9)
 c.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
 r=c.getresponse();d=json.loads(r.read());c.close();return d
NB=[]
for n in range(32):
 r=n//4;f=2*(n%4)+(r&1);x=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=j=-1;r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8:
   a=r2*4+(f2-(r2&1))//2;r3=r+2*dr;f3=f+2*df
   if 0<=r3<8 and 0<=f3<8:j=r3*4+(f3-(r3&1))//2
  x.append((a,j))
 NB.append(x)
NM=['abcdefgh'[2*(n%4)+(n//4&1)]+str(n//4+1) for n in range(32)]
PM=[0]*32;PK=[0]*32
for n in range(32):
 r=n//4;f=2*(n%4)+(r&1)
 PM[n]=(0,2,4,8,14,20,28,0)[r]+(2 if 2<f<6 else 0)
 PK[n]=3 if 2<=f<=5 and 2<=r<=5 else 0
TT={};HI={};ND=0;NC=20000
class X(Exception):pass
def ev(b):
 s=0;c=0
 for n,p in enumerate(b):
  if p=='b':s+=100+PM[n];c+=1
  elif p=='B':s+=150+PK[n];c+=1
  elif p=='w':s-=100+PM[31-n];c+=1
  elif p=='W':s-=150+PK[31-n];c+=1
 if c<=10:s+=s//8
 return s
def caps(b,s,ph,go,out):
 n=ph[-1];p=b[n];ds=range(4) if p.isupper() else range(2) if s=='b' else range(2,4);f=0
 for d in ds:
  a,j=NB[n][d]
  if j>=0 and b[j]=='.' and b[a] in ('wW' if s=='b' else 'bB'):
   f=1;z=b[a];b[n]='.';b[a]='.';b[j]=p
   if p.islower() and j//4==(7 if s=='b' else 0):out.append((ph+(j,),go+(a,)))
   else:caps(b,s,ph+(j,),go+(a,),out)
   b[n]=p;b[a]=z;b[j]='.'
 if not f and go:out.append((ph,go))
def gen(b,s):
 o=[]
 for n,p in enumerate(b):
  if p.lower()==s:caps(b,s,(n,),(),o)
 if o:return o
 for n,p in enumerate(b):
  if p.lower()!=s:continue
  ds=range(4) if p.isupper() else range(2) if s=='b' else range(2,4)
  for d in ds:
   a,_=NB[n][d]
   if a>=0 and b[a]=='.':o.append(((n,a),()))
 return o
def mk(b,m,s):
 ph,go=m;p=b[ph[0]];b[ph[0]]='.';vs=[]
 for q in go:vs.append(b[q]);b[q]='.'
 e=ph[-1];b[e]=p.upper() if (s=='b' and e//4==7) or (s=='w' and e//4==0) else p
 return(p,go,vs,e)
def un(b,m,s,z):
 p,go,vs,e=z;ph,_=m;b[ph[0]]=p
 for q,w in zip(go,vs):b[q]=w
 b[e]='.'
def q(b,s,a,be,pl):
 global ND
 ND+=1
 if ND>NC:raise X
 ms=gen(b,s)
 if not ms:return -99999+pl
 cs=[m for m in ms if m[1]]
 if not cs:return ev(b) if s=='b' else -ev(b)
 cs.sort(key=lambda m:-len(m[1]))
 bv=-10**9
 for m in cs:
  z=mk(b,m,s)
  try:w=-q(b,'w' if s=='b' else 'b',-be,-a,pl+1)
  finally:un(b,m,s,z)
  if w>bv:bv=w
  if w>a:a=w
  if a>=be:return be
 return bv
def srch(b,s,d,a,be,pl):
 global ND
 ND+=1
 if ND>NC:raise X
 if d<=0:return q(b,s,a,be,pl)
 k=''.join(b)+s;t=TT.get(k);mm=None
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=be:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
  mm=t[3]
 ms=gen(b,s)
 if not ms:return -99999+pl
 ms.sort(key=lambda m:(m!=mm,-len(m[1]),-HI.get(m[0],0)))
 bs=-10**9;bm=ms[0];a0=a
 for m in ms:
  z=mk(b,m,s)
  try:w=-srch(b,'w' if s=='b' else 'b',d-1,-be,-a,pl+1)
  finally:un(b,m,s,z)
  if w>bs:bs=w;bm=m
  if w>a:a=w
  if a>=be:
   HI[m[0]]=HI.get(m[0],0)+d*d
   break
 TT[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def sroot(b,s,d):
 ms=gen(b,s);a=-10**9;bm=ms[0];bv=-10**9
 for m in ms:
  z=mk(b,m,s)
  try:w=-srch(b,'w' if s=='b' else 'b',d-1,-10**9,-a,1)
  finally:un(b,m,s,z)
  if w>bv:bv=w;bm=m
  if w>a:a=w
 return bm
def root(b,s):
 global ND
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in(2,4,6,8,10,12):
  ND=0
  try:bm=sroot(b,s,d)
  except X:break
 return bm
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   z=g['position'].split();b=list(z[0]);s=z[1]
   m=root(b,s);t=''.join(NM[q] for q in m[0])
   lm=g.get('legal_moves') or []
   if lm and t not in lm:t=lm[0]
   g=post('/move',{'game':g['game'],'move':t})
if __name__=='__main__':main()
