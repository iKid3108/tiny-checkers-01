#!/usr/bin/env python3
# ab+PVS,TT;19k/10.5k/4.8k.
# perft 1-5 exact 7/49/302/1469/7361.
# DET True; nodes only, no random/time/getenv.
import json,os,sys
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urlopen(r))
F="abcdefgh"
def nm(i):return F[(i&3)*2+(i>>2&1)]+str(i//4+1)
def sq(t):return (int(t[1])-1)*4+((ord(t[0])-97)>>1)
ST=[[-1]*4 for _ in range(32)]
JP=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i>>2
 f=(i&3)*2+(r&1)
 for d in range(4):
  dy=(1,1,-1,-1)[d]
  dx=(-1,1,-1,1)[d]
  y=r+dy
  x=f+dx
  if 0<=y<8 and 0<=x<8:
   ST[i][d]=y*4+(x>>1)
   y+=dy
   x+=dx
   if 0<=y<8 and 0<=x<8:JP[i][d]=y*4+(x>>1)
CP=[[-1]*32 for _ in range(32)]
for i in range(32):
 for d in range(4):
  j=JP[i][d]
  if j>=0:CP[i][j]=ST[i][d]
DR=((0,1),(2,3),(0,1,2,3))
def drs(p):return DR[0 if p==1 else 1 if p==-1 else 2]
def isj(m):return CP[m[0]][m[1]]>=0
def caps(b,s,i,p,path,out):
 more=0
 for d in drs(p):
  t=ST[i][d]
  if t<0:continue
  q=b[t]
  if not q or (q>0)==(s>0):continue
  j=JP[i][d]
  if j<0 or b[j]:continue
  more=1
  n=2 if (p==1 and j>27) else -2 if (p==-1 and j<4) else p
  b[i]=0
  b[t]=0
  b[j]=n
  if n==p:caps(b,s,j,n,path+(j,),out)
  else:out.append(path+(j,))
  b[j]=0
  b[t]=q
  b[i]=p
 if not more and len(path)>1:out.append(path)
def gen(b,s):
 out=[]
 for i in range(32):
  p=b[i]
  if p and (p>0)==(s>0):caps(b,s,i,p,(i,),out)
 if out:return out
 for i in range(32):
  p=b[i]
  if not p or (p>0)!=(s>0):continue
  for d in drs(p):
   t=ST[i][d]
   if t>=0 and not b[t]:out.append((i,t))
 return out
def play(b,m):
 b=b[:]
 p=b[m[0]]
 b[m[0]]=0
 for a,c in zip(m,m[1:]):
  x=CP[a][c]
  if x>=0:b[x]=0
 e=m[-1]
 if p==1 and e>27:p=2
 elif p==-1 and e<4:p=-2
 b[e]=p
 return b
def ev(b,s):
 v=0
 for i in range(32):
  p=b[i]
  if not p:continue
  r=i>>2
  c=4 if i&3 in (1,2) else 0
  if p==1:v+=100+r*4+c+(6 if r==0 else 0)
  elif p==2:v+=170+c
  elif p==-1:v-=100+(7-r)*4+c+(6 if r==7 else 0)
  else:v-=170+c
 return v*s
class Cut(Exception):pass
ND=[0]
BUD=12000
H={}
K=[0]*400
TT={}
def ab(b,s,d,a,be,q,pl):
 ND[0]+=1
 if ND[0]>BUD:raise Cut
 if q>=40:return 0
 ms=gen(b,s)
 if not ms:return -30000+pl
 if pl>=400:return 0
 if d<=0 and not isj(ms[0]):return ev(b,s)
 ky=(tuple(b),s,q) if d>1 and pl<360 else 0
 e=TT.get(ky) if ky else 0
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]<=a:return e[2]
  if e[1]==2 and e[2]>=be:return e[2]
 k=e[3] if e else K[pl]
 ms.sort(key=lambda m:(-len(m),-H.get((s,m[0],m[-1]),0),m!=k))
 v=-30000
 f=1
 oa=a
 bm=k
 for m in ms:
  y=0 if isj(m) else q+1
  if f:
   x=-ab(play(b,m),-s,d-1,-be,-a,y,pl+1)
   f=0
  else:
   x=-ab(play(b,m),-s,d-1,-a-1,-a,y,pl+1)
   if a<x<be:x=-ab(play(b,m),-s,d-1,-be,-x,y,pl+1)
  if x>v:v=x
  if v>a:
   a=v
   bm=m
   if a>=be:
    K[pl]=m
    H[(s,m[0],m[-1])]=H.get((s,m[0],m[-1]),0)+1
    break
 if ky and -29000<v<29000 and pl<360:TT[ky]=(d,0 if oa<v<be else 1 if v<=oa else 2,v,bm)
 return v
def pick(b,s,q,pl,ms):
 global BUD
 if len(ms)<2:return ms[0]
 BUD=19000 if pl<30 else 10500 if pl<70 else 4800
 TT.clear()
 ND[0]=0
 bs=ms[0]
 for d in range(1,40):
  ND[0]=0
  a=-30000
  cur=None
  try:
   for m in [bs]+[x for x in ms if x!=bs]:
    v=-ab(play(b,m),-s,d-1,-30000,-a,0 if isj(m) else q+1,pl+1)
    if v>a:a=v;cur=m
  except Cut:
   return bs
  if cur is None:return bs
  bs=cur
  if a>29000 or a<-29000:return bs
 return bs
Z={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split()
  b=[Z[c] for c in z[0]]
  L=g["legal_moves"]
  ms=[tuple(sq(m[i:i+2]) for i in range(0,len(m),2)) for m in L]
  m=pick(b,1 if z[1]=="b" else -1,int(z[2]),g["plies"],ms)
  t="".join(nm(i) for i in m)
  if t not in L:t=L[0]
  g=P("/move",{"game":g["game"],"move":t})
 print("game",g["game"],g["level"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),g.get("stop"),file=sys.stderr)
#end
