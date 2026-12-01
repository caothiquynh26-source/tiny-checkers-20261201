import json,os,random,sys,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
ST=[-1]*128;MD=[-1]*1024
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d in range(4):
  a=r+1 if d<2 else r-1;b=f-1 if d%2==0 else f+1
  if 0<=a<8 and 0<=b<8:
   ST[i*4+d]=a*4+(b>>1);c=a+1 if d<2 else a-1;e=b-1 if d%2==0 else b+1
   if 0<=c<8 and 0<=e<8:MD[i*32+c*4+(e>>1)]=((r+c)>>1)*4+(((f+e)>>1)>>1)
DR=[range(4),(2,3),0,(0,1),range(4)]
RB=[4,2,4,7,11,16,23,0];FB=[0,1,2,3,3,2,1,0]
P=[RB[i>>2]+FB[(i&3)*2+((i>>2)&1)] for i in range(32)]
K=[FB[i>>2]+FB[(i&3)*2+((i>>2)&1)] for i in range(32)]
G=random.Random(1);Z=[G.getrandbits(64) for _ in range(170)]
PI=[3,2,0,0,1];TT={};HH=[0]*1024
N=0;LIM=30000;H=0;Q=0
class A(Exception):pass
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   j=31-i if p<0 else i
   t+=(100+P[j] if abs(p)==1 else 300+K[j])*(p//abs(p))
 return t
def jp(b,i,p,s,pa,out):
 a=0
 for d in DR[p+2]:
  m=ST[i*4+d];y=ST[m*4+d] if m>=0 else -1
  if y<0 or b[y] or b[m]*s>=0:continue
  a=1;v=b[m];b[m]=0;b[i]=0;b[y]=p
  if p==1 and y>27 or p==-1 and y<4:out.append(pa+(y,))
  else:jp(b,y,p,s,pa+(y,),out)
  b[m]=v;b[i]=p;b[y]=0
 if not a and len(pa)>1:out.append(pa)
def gen(b,s,q=0):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   jp(b,i,p,s,(i,),c)
   if not q:
    for d in DR[p+2]:
     y=ST[i*4+d]
     if y>=0 and not b[y]:m.append((i,y))
 return c or m
def do(b,mv):
 global H,Q
 a=mv[0];z=mv[-1];p=b[a];b[a]=0;H^=Z[PI[p+2]*32+a]^Z[128];cp=[]
 for k in range(len(mv)-1):
  md=MD[mv[k]*32+mv[k+1]]
  if md>=0:v=b[md];cp.append((md,v));b[md]=0;H^=Z[PI[v+2]*32+md]
 q=p*2 if p==1 and z>27 or p==-1 and z<4 else p;b[z]=q;H^=Z[PI[q+2]*32+z]
 o=Q;Q=0 if cp else Q+1;H^=Z[129+o]^Z[129+Q]
 return (a,p,z,cp,o)
def un(b,u):
 global H,Q
 a,p,z,cp,o=u;q=b[z];H^=Z[PI[q+2]*32+z];b[z]=0;H^=Z[PI[p+2]*32+a];b[a]=p
 for m,v in cp:b[m]=v;H^=Z[PI[v+2]*32+m]
 H^=Z[128]^Z[129+Q]^Z[129+o];Q=o
def cv(b,m):
 v=0
 for k in range(len(m)-1):
  md=MD[m[k]*32+m[k+1]]
  if md>=0:v+=300 if abs(b[md])==2 else 100
 return v
def sc(b,m,em):
 v=cv(b,m)
 return 100000 if m==em else 1000+v if v else HH[m[0]*32+m[-1]]
def qs(b,s,a,be,pl):
 global N
 N+=1
 if N>LIM:raise A
 if Q>=40:return 0
 st=s*ev(b)
 if st>=be:return be
 if st>a:a=st
 cp=gen(b,s,1)
 if not cp:return a
 cp.sort(key=lambda m:cv(b,m),reverse=True)
 for m in cp:
  u=do(b,m);v=-qs(b,-s,-be,-a,pl+1);un(b,u)
  if v>a:a=v
  if a>=be:return a
 return a
def ab(b,s,d,a,be,pl):
 global N
 N+=1
 if N>LIM:raise A
 if Q>=40:return 0
 e=TT.get(H);a0=a
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a):return e[1]
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return -99999+pl
 em=e[3] if e else None
 ms.sort(key=lambda m:sc(b,m,em),reverse=True)
 bv=-10**9;bm=ms[0]
 for m in ms:
  u=do(b,m);v=-ab(b,-s,d-1,-be,-a,pl+1);un(b,u)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=be:
   if len(m)==2 and MD[m[0]*32+m[1]]<0:HH[m[0]*32+m[-1]]+=d*d
   break
 if abs(bv)<90000:TT[H]=(d,bv,1 if bv>=be else 2 if bv<=a0 else 0,bm)
 return bv
def search(b,s):
 global N
 ms=gen(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 N=0;best=ms[0]
 if len(TT)>2e5:TT.clear()
 for d in range(1,13):
  try:
   bv=-10**9;bm=best
   for m in sorted(ms,key=lambda m:sc(b,m,best),reverse=True):
    u=do(b,m);v=-ab(b,-s,d-1,-10**9,10**9,1);un(b,u)
    if v>bv:bv=v;bm=m
   best=bm
  except A:break
 return best
def post(p,bo):
 q=R.Request(U+p,data=json.dumps(bo).encode())
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(e)
def choose(pos,legal):
 global H,Q
 f=pos.split();b=[0]*32;s=1 if f[1]=='b' else -1;H=0;Q=int(f[2])
 for i,ch in enumerate(f[0]):
  p=[0,1,2,-1,-2][".bBwW".index(ch)];b[i]=p
  if p:H^=Z[PI[p+2]*32+i]
 if s==1:H^=Z[128]
 H^=Z[129+Q]
 m=search(b,s)
 r="".join(F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1) for x in m) if m else legal[0]
 return r if r in legal else legal[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
