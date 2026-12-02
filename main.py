import json,os,sys,urllib.request as rq,urllib.error as er
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh";I=10**9
N=[[-1]*32 for _ in range(4)]
for i in range(32):
 r,k=i//4,i%4;e=r&1
 if r<7:
  N[0][i]=i+3+e if e or k>0 else -1
  N[1][i]=i+4+e if not e or k<3 else -1
 if r>0:
  N[2][i]=i-5+e if e or k>0 else -1
  N[3][i]=i-4+e if not e or k<3 else -1
D=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
A=[4,2,5,10,17,26,38,0]
C=[-3,0,3,5,5,3,0,-3]
B=[0]*32;S=0;NC=0;TT={};ND=0;BG=28000
class TO(Exception):pass
def dfs(s,p,pa,ca,out):
 foe=(3,4)if p<3 else(1,2);aj=False
 for d in D[p]:
  m=N[d][s]
  if m<0:continue
  q=B[m]
  if q not in foe:continue
  l=N[d][m]
  if l<0 or B[l]:continue
  aj=True;B[s]=0;B[m]=0
  if(p==1 and l>27)or(p==3 and l<4):B[l]=p+1;out.append((pa+[l],ca+[m]))
  else:B[l]=p;dfs(l,p,pa+[l],ca+[m],out)
  B[s]=p;B[m]=q;B[l]=0
 if not aj and len(pa)>1:out.append((pa,ca))
def gen(co=False):
 own=(1,2)if S==0 else(3,4);out=[]
 for s in range(32):
  p=B[s]
  if p in own:dfs(s,p,[s],[],out)
 if out or co:return out
 for s in range(32):
  p=B[s]
  if p in own:
   for d in D[p]:
    t=N[d][s]
    if t>=0 and not B[t]:out.append(([s,t],[]))
 return out
def ap(mv):
 global S,NC
 pa,ca=mv;p=B[pa[0]];tk=[B[c] for c in ca];B[pa[0]]=0
 for c in ca:B[c]=0
 e=pa[-1];B[e]=p+1 if(p==1 and e>27)or(p==3 and e<4)else p
 u=(p,tk,NC);NC=0 if ca else NC+1;S=1-S
 return u
def un(mv,u):
 global S,NC
 pa,ca=mv;p,tk,nc=u;S=1-S;NC=nc;B[pa[-1]]=0;B[pa[0]]=p
 for c,q in zip(ca,tk):B[c]=q
def ev():
 s=0
 for i,p in enumerate(B):
  if not p:continue
  r=i//4;f=2*(i%4)+(r&1);sg=1
  if p>2:r,f,sg=7-r,7-f,-1
  s+=sg*((100+A[r]+C[f])if p&1 else 300+2*(min(r,7-r)+min(f,7-f)))
 return s if S==0 else -s
def order(ms):
 ms.sort(key=lambda mv:sum((100 if B[c]&1 else 300)for c in mv[1]),reverse=True)
def search(dep,a,b):
 global ND
 ND+=1
 if ND>BG:raise TO
 if NC>=40:return 0
 tm=None
 if dep>0:
  key=(bytes(B),S,NC if NC>=16 else 0);ent=TT.get(key)
  if ent:
   tm=ent[3]
   if ent[0]>=dep:
    v,fl=ent[1],ent[2]
    if fl==0:return v
    if fl==1:a=max(a,v)
    else:b=min(b,v)
    if a>=b:return v
  ms=gen()
  if not ms:return -100000-dep
 else:
  ms=gen(True)
  if not ms:return ev()if gen()else-100000
 order(ms)
 if tm:
  for i,mv in enumerate(ms):
   if tuple(mv[0])==tm:ms.insert(0,ms.pop(i));break
 a0=a;best=-I;bm=None
 for i,mv in enumerate(ms):
  u=ap(mv)
  try:
   if i==0:v=-search(dep-1,-b,-a)
   else:
    v=-search(dep-1,-a-1,-a)
    if a<v<b:v=-search(dep-1,-b,-a)
  finally:un(mv,u)
  if v>best:best=v;bm=mv
  if v>a:a=v
  if a>=b:break
 if dep>0:
  if len(TT)>250000:TT.clear()
  TT[key]=(dep,best,1 if best>=b else(2 if best<=a0 else 0),tuple(bm[0])if bm else None)
 return best
def sq(t):return(int(t[1])-1)*4+F.index(t[0])//2
def caps(pa):
 out=[]
 for a,b in zip(pa,pa[1:]):
  if abs(a//4-b//4)==2:
   for d in range(4):
    m=N[d][a]
    if m>=0 and N[d][m]==b:out.append(m);break
 return out
def choose(pos,legal):
 global B,S,NC,ND,BG
 ps=pos.split()
 B=[".bBwW".index(c)for c in ps[0]];S=0 if ps[1]=="b" else 1;NC=int(ps[2])
 ms=[]
 for ls in legal:
  pa=[sq(ls[i:i+2])for i in range(0,len(ls),2)]
  ms.append((ls,(pa,caps(pa))))
 if len(ms)==1:return ms[0][0]
 pc=32-B.count(0)
 BG=10000 if pc>13 else 17000 if pc>7 else 34000
 ND=0;sc=[(ls,mv,-I)for ls,mv in ms];best=ms[0][0]
 try:
  for dep in range(1,40):
   cu=[];al=-I
   for i,(ls,mv,_)in enumerate(sc):
    u=ap(mv)
    try:
     if i==0:v=-search(dep-1,-I,I)
     else:
      v=-search(dep-1,-al-1,-al)
      if v>al:v=-search(dep-1,-I,-al)
    finally:un(mv,u)
    cu.append((ls,mv,v))
    if v>al:al=v
   cu.sort(key=lambda t:-t[2]);sc=cu;best=cu[0][0]
 except TO:pass
 return best
def post(pa,bo):
 q=rq.Request(U+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with rq.urlopen(q) as r:return json.load(r)
 except er.HTTPError as e:sys.exit(e.code)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
