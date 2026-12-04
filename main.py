# 4KB checkers
import json,os,random,urllib.request as rq
U=os.environ["MAKEFUN_ENV_URL"]
R=random.Random(7)
Z=[[R.getrandbits(64)for _ in range(32)]for _ in range(4)]
ZS=R.getrandbits(64)
ST=[];JP=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;c,d=r+2*dr,f+2*df
  ST.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1)
  JP.append(c*4+(d>>1)if 0<=c<8 and 0<=d<8 else-1)
KV=165
def ps(s,k):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 if k:return 3*(min(f,7-f)+min(r,7-r))-6
 v=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7)else 0)
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 return v
MB=[100+ps(s,0)for s in range(32)]
MW=MB[::-1]
KB=[KV+ps(s,1)for s in range(32)]
KW=KB[::-1]
DS=((0,1),(2,3),(0,1,2,3),(0,1,2,3))
M=100000
def sq(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m^=l
def jp(a,s,kg,ds,oc,th,tk,sd,o,wp=0,ac=()):
 n=0
 for d in ds:
  md,ld=ST[s*4+d],JP[s*4+d]
  if ld<0 or oc>>ld&1 or not th>>md&1:continue
  n=1;t=tk|1<<md
  if not kg and(ld>>2)==(7 if sd==0 else 0):
   v=a|ld<<5|1<<10|t<<11
   o.append((v,ac+(ld,))if wp else v)
  else:jp(a,ld,kg,ds,oc&~(1<<md),th&~(1<<md),t,sd,o,wp,ac+(ld,))
 if not n and tk:
  v=a|s<<5|tk<<11
  o.append((v,ac)if wp else v)
def gn(B,W,K,sd,wp=0):
 us,th=(B,W)if sd==0 else(W,B)
 oc=B|W;o=[]
 for s in sq(us):
  kg=K>>s&1
  jp(s,s,kg,DS[kg*2+sd],oc&~(1<<s),th,0,sd,o,wp,(s,))
 if o:return o
 for s in sq(us):
  kg=K>>s&1
  for d in DS[kg*2+sd]:
   t=ST[s*4+d]
   if t>=0 and not oc>>t&1:
    v=s|t<<5|(0 if kg else(t>>2)==(7 if sd==0 else 0))<<10
    o.append((v,(s,t))if wp else v)
 return o
def mk(B,W,K,sd,v,h):
 a,b,cp=v&31,v>>5&31,v>>11
 bs=0 if sd==0 else 2;kg=K>>a&1
 h^=Z[bs+kg][a]^Z[bs+(1 if kg or v>>10&1 else 0)][b]^ZS
 for i in sq(cp):h^=Z[2-bs+(K>>i&1)][i]
 if sd==0:B,W=B&~(1<<a)|1<<b,W&~cp
 else:W,B=W&~(1<<a)|1<<b,B&~cp
 K&=~cp
 if K>>a&1:K=K&~(1<<a)|1<<b
 elif v>>10&1:K|=1<<b
 return B,W,K,h
def hs(B,W,K,sd):
 h=0
 for s in sq(B):h^=Z[K>>s&1][s]
 for s in sq(W):h^=Z[2+(K>>s&1)][s]
 return h^ZS if sd else h
def ev(B,W,K,sd):
 s=0
 for i in sq(B):s+=(KB if K>>i&1 else MB)[i]
 for i in sq(W):s-=(KW if K>>i&1 else MW)[i]
 return s if sd==0 else-s
class TO(Exception):pass
TT={};ND=0;BD=0
def od(mvs,K,tm):
 def ky(v):
  if v==tm:return 1<<30
  if v>>11:return(1<<26)+(v>>11).bit_count()*4096+(v>>10&1)
  if v>>10&1:return 1<<24
  return 0
 return sorted(mvs,key=ky,reverse=True)
def sr(B,W,K,sd,dp,al,be,q,h):
 global ND
 ND+=1
 if ND>BD:raise TO
 if q>=40:return 0
 en=TT.get(h);tm=None
 if en:
  tm=en[2]
  if en[0]>=dp:return en[1]
 mvs=gn(B,W,K,sd)
 if not mvs:return-M
 if dp<=0:
  if not mvs[0]>>11:return ev(B,W,K,sd)
  dp=0
 bst,bm,f=-M-1,0,1
 for v in od(mvs,K,tm):
  B2,W2,K2,h2=mk(B,W,K,sd,v,h)
  q2=0 if v>>11 else q+1
  if f:sc=-sr(B2,W2,K2,sd^1,dp-1,-be,-al,q2,h2);f=0
  else:
   sc=-sr(B2,W2,K2,sd^1,dp-1,-al-1,-al,q2,h2)
   if al<sc<be:sc=-sr(B2,W2,K2,sd^1,dp-1,-be,-al,q2,h2)
  if sc>bst:bst,bm=sc,v
  if sc>al:al=sc
  if al>=be:break
 TT[h]=(dp,bst,bm)
 return bst
def choose(g):
 t,sd,q=g["position"].split()
 B=W=K=0
 for i,ch in enumerate(t):
  if ch in"bB":B|=1<<i
  if ch in"wW":W|=1<<i
  if ch in"BW":K|=1<<i
 sd=0 if sd=="b"else 1;q=int(q);legal=g["legal_moves"]
 prs=gn(B,W,K,sd,1)
 tx={v:"".join(chr(97+((s&3)<<1|((s>>2)&1)))+str((s>>2)+1)for s in p)for v,p in prs}
 v=prs[0][0]
 if len(prs)>1:
  global ND,BD
  ND=0;BD=7000+450*(B.bit_count()+W.bit_count())
  if len(TT)>120000:TT.clear()
  h=hs(B,W,K,sd)
  for d in range(1,65):
   try:sc=sr(B,W,K,sd,d,-M-1,M+1,q,h)
   except TO:break
   v=TT[h][2]
 return tx[v]if tx[v]in legal else legal[0]
def post(p,b):
 for i in range(3):
  try:return json.loads(rq.urlopen(U+p,json.dumps(b).encode(),60).read())
  except:
   if i==2:raise
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=post("/move",{"game":g["game"],"move":choose(g)})
  except:
   g=post("/game",{})
   if g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
