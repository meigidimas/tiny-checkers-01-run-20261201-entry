import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh";M=100000
I=lambda r,f:r*4+(f-r%2)//2
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;d=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   p,q=r+2*a,f+2*b;d.append((I(x,y),I(p,q)if 0<=p<8 and 0<=q<8 else-1,a))
 N.append(d)
def W(i):
 r,f=i//4,(i%4)*2+(i//4)%2;return F[f]+str(r+1)
def B(p):
 b=[0]*32
 for i,c in enumerate(p):b[i]=[0,0,1,2,-1,-2]["..bBwW".find(c)]
 return b
def J(b,i,h,t,o,s):
 p=b[i];v=0
 for a,l,d in N[i]:
  if p*s==1 and d!=s:continue
  if l>=0 and b[a]*s<0 and b[l]==0:
   c=b[a];b[a]=0;b[i]=0;b[l]=p;r=l//4
   if p*s==1 and r==7*(s>0):b[l]=p*2;o.append((h+(l,),t+(a,)))
   else:J(b,l,h+(l,),t+(a,),o,s)
   b[l]=0;b[a]=c;b[i]=p;v=1
 if not v and len(h)>1:o.append((h,t))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,(i,),(),c,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for a,l,d in N[i]:
    if p*s==1 and d!=s:continue
    if b[a]==0:m.append(((i,a),()))
 return m
def E(b,s,n=0):
 t=0;a=0;k=0
 for i,p in enumerate(b):
  if p:
   k+=1;r,f=i//4,(i%4)*2+(i//4)%2;q=r if p>0 else 7-r;w=1 if p>0 else-1
   a+=w*(100 if abs(p)==1 else 175)
   if abs(p)==1:
    v=100+5*q+(6 if q==0 else 0)+(2 if 2<=f<=5 else 0)+(10 if q==5 else 20 if q==6 else 0)+(4 if q in(3,4)and 2<=f<=5 else 0)
    g=sum(1 for x,y,z in N[i] if z==w and b[x]==0);v+=4 if g==2 else-8 if g==0 else 0
   else:v=175+6-abs(2*f-7)-abs(2*r-7)
   t+=w*v
 a*=s;t=t*s+6
 if a>0:t+=a*(24-k)//32
 if t>150:t-=n
 elif t<-150:t+=n
 return t
T={};H={};D=[0];C=[0]
class A(Exception):pass
def P(b,m):
 h,t=m;p=b[h[0]]
 for x in t:b[x]=0
 b[h[0]]=0;r=h[-1]//4
 if abs(p)==1 and r==7*(p>0):p*=2
 b[h[-1]]=p
def S(b,s,d,a,e,n,y):
 D[0]+=1
 if D[0]>C[0]:raise A
 if n>=40 or y>=400:return 0
 k=(tuple(b),s,d);o=T.get(k);w=a
 if o:
  c,f,_=o
  if f==0:return c
  if f==1 and c>a:a=c
  elif f==2 and c<e:e=c
  if a>=e:return c
 m=G(b,s)
 if not m:return-M+y
 if d<=0:return Q(b,s,a,e,n,y,m)
 z=o and o[2]
 m.sort(key=lambda x:(0,0)if x==z else(1,-len(x[1]))if x[1] else(3,-H.get((s,x[0][0],x[0][-1]),0)))
 q=-M;g=None
 for x in m:
  v=b[:];P(v,x)
  c=-S(v,-s,d-1,-e,-a,0 if x[1] else n+1,y+1)
  if c>q:q=c;g=x
  if q>a:a=q
  if a>=e:
   if not x[1]:
    h=(s,x[0][0],x[0][-1]);H[h]=H.get(h,0)+d*d
   break
 T[k]=(q,1 if q>=e else 2 if q<=w else 0,g)
 if len(T)>3e5:T.clear()
 return q
def Q(b,s,a,e,n,y,m):
 D[0]+=1
 if D[0]>C[0]:raise A
 if not m:return-M+y
 t=E(b,s,n)
 if t>=e:return e
 if t>a:a=t
 c=[x for x in m if x[1]]
 if not c:return a
 c.sort(key=lambda x:-abs(b[x[1][0]]))
 for x in c:
  v=b[:];P(v,x)
  z=-Q(v,-s,-e,-a,0,y+1,G(v,-s))
  if z>a:a=z
  if a>=e:return e
 return a
def V(b,s,n,y,L):
 if len(L)==1:return L[0]
 def R(v):return tuple(I(int(v[i+1])-1,ord(v[i])-97)for i in range(0,len(v),2))
 m=[]
 for v in L:
  h=R(v);t=[]
  for k in range(len(h)-1):
   r,f=h[k]//4,(h[k]%4)*2+(h[k]//4)%2;j,q=h[k+1]//4,(h[k+1]%4)*2+(h[k+1]//4)%2
   if abs(j-r)==2:t.append(I((r+j)//2,(f+q)//2))
  m.append((h,tuple(t)))
 C[0]=4200+550*(b.count(0)-8)
 z=m[0]
 D[0]=0
 pb=ps=0
 for d in(2,4,6,8,10,12):
  try:
   o=None;w=-M;a=-M
   for x in m:
    v=b[:];P(v,x)
    c=-S(v,-s,d-1,-M,-a,0 if x[1] else n+1,y+1)
    if c>w:w=c;o=x
    if c>a:a=c
   z=o;m.remove(z);m.insert(0,z)
   if d==2 and w<=-600:C[0]//=2
   if d>=8 and o==pb and abs(w-ps)<40:break
   pb=o;ps=w
  except A:break
 return''.join(W(i)for i in z[0])
def O(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception:return{'status':'error'}
if __name__=='__main__':
 while 1:
  g=O('/game',{})
  if g.get('status')!='your_move':break
  while g.get('status')=='your_move':
   z=g['position'].split();b=B(z[0]);s=1 if z[1]=='b' else-1;v=V(b,s,int(z[2]),g['plies'],g['legal_moves']);n=g['game'];L=g['legal_moves']
   g=O('/move',{'game':n,'move':v})
   if g.get('status')=='error':print('refused:',v,g,file=sys.stderr);g=O('/move',{'game':n,'move':L[0]})
 print(g.get('wins'),g.get('draws'),g.get('losses'))
