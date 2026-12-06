import json,os,urllib.request as U
NB=[];SQ=[];NM={}
for i in range(32):
 r,c=divmod(i,4);o=r&1
 NB+=[[i+3+o if r<7 and c>=1-o else-1,i+4+o if r<7 and c<4-o else-1,i-5+o if r and c>=1-o else-1,i-4+o if r and c<4-o else-1]]
 SQ+=[chr(97+2*c+o)+str(r+1)];NM[SQ[-1]]=i
def MD(a,c):
 for d in range(4):
  k=NB[a][d]
  if k>=0 and NB[k][d]==c:return k
 return-1
def GN(b,s):
 me,en,fd=('bB','wW',(0,1))if s=='b'else('wW','bB',(2,3));J=[];T=[]
 def RC(i,p,D,u,h):
  f=0
  for d in D:
   k=NB[i][d]
   if k<0 or b[k]not in en or k in u:continue
   l=NB[k][d]
   if l<0 or b[l]!='.':continue
   f=1;q=h+[l]
   if(p=='b'and l>27)or(p=='w'and l<4)or not RC(l,p,range(4)if p in'BW'else D,u|{k},q):J.append(q)
  return f
 for i in range(32):
  p=b[i]
  if p not in me:continue
  D=range(4)if p in'BW'else fd
  if not RC(i,p,D,set(),[i]):
   for d in D:
    k=NB[i][d]
    if k>=0 and b[k]=='.':T.append((i,k))
 return J or T
def AP(b,s,pc,m):
 b=list(b);x=b[m[0]];b[m[0]]='.';cap=0
 for a,c in zip(m,m[1:]):
  k=MD(a,c)
  if k>=0:b[k]='.';cap=1
 e=m[-1]
 if x=='b'and e>27:x='B'
 elif x=='w'and e<4:x='W'
 b[e]=x
 return''.join(b),'w'if s=='b'else'b',0 if cap else pc+1
AD=(0,2,5,9,14,20,28,28)
def EV(b,s):
 v=0;n=0
 for i in range(32):
  p=b[i]
  if p=='.':continue
  n+=1;r,c=divmod(i,4);g=1 if p in'bB'else-1
  if p in'BW':v+=g*(288+2*(3-abs(r-3))+2*(3-abs(2*c-3)))
  else:
   rr=r if g>0 else 7-r
   v+=g*(100+AD[rr]+(9 if rr==0 else 0)+(3 if 0<c<3 else 0))
  for d in(range(4)if p in'BW'else((0,1)if g>0 else(2,3))):
   k=NB[i][d]
   if k>=0 and b[k]=='.':v+=g*2
 if n<=10 and v:v+=(10-n)*5 if v>0 else-(10-n)*5
 return v if s=='b'else-v
TT={};HS={};nd=0;BUD=15000
def AB(b,s,pc,d,a,w,ply):
 global nd;nd+=1
 if pc>=40:return 0
 if nd>=BUD:return EV(b,s)
 ms=GN(b,s)
 if not ms:return ply-100000
 if d<=0 and MD(ms[0][0],ms[0][1])<0:return EV(b,s)
 if d<0:d=0
 key=(b,s,d);hit=TT.get(key);tm=None
 if hit:
  sc0,mv,fl=hit
  if fl==0 or(fl==1 and sc0>=w)or(fl==2 and sc0<=a):return sc0
  tm=mv
 def OK(m):
  z=1000000 if m==tm else 0
  for x,y in zip(m,m[1:]):
   k=MD(x,y)
   if k>=0:z+=300 if b[k]in'BW'else 100
  return-(z+HS.get((m[0],m[-1]),0))
 ms.sort(key=OK);a0=a;best=ms[0];bs=-999999999
 for m in ms:
  nb,ns,npc=AP(b,s,pc,m)
  sc=-AB(nb,ns,npc,d-1,-w,-a,ply+1)
  if sc>bs:bs,best=sc,m
  if sc>a:a=sc
  if a>=w:
   HS[m[0],m[-1]]=HS.get((m[0],m[-1]),0)+d*d;break
 if nd<BUD:TT[key]=(bs,best,1 if bs>=w else 2 if bs<=a0 else 0)
 return bs
def CH(pos,L):
 P=[tuple(NM[m[j:j+2]]for j in range(0,len(m),2))for m in L]
 if len(P)==1:return L[0]
 b,s,pc=pos.split();pc=int(pc)
 global nd;nd=0
 if len(TT)>120000:TT.clear();HS.clear()
 sc={m:0 for m in P};best=P[0]
 for d in range(1,25):
  if nd>=BUD:break
  cb=None;cs=-999999999
  for m in sorted(P,key=lambda m:-sc[m]):
   nb,ns,npc=AP(b,s,pc,m)
   v=-AB(nb,ns,npc,d-1,-999999999,999999999,1);sc[m]=v
   if v>cs:cs,cb=v,m
  if nd<BUD and cb:best=cb
 return''.join(SQ[i]for i in best)
if __name__=="__main__":
 EU=os.environ["MAKEFUN_ENV_URL"];O=U.build_opener()
 def post(p,o):
  return json.load(O.open(U.Request(EU+p,json.dumps(o).encode(),{"Content-Type":"application/json"})))
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   L=g["legal_moves"]
   try:m=CH(g["position"],L)
   except Exception:m=L[0]
   g=post("/move",{"game":g["game"],"move":m})
