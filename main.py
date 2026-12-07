import json as J,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
D=(9,7,-7,-9)
P=[[(i+d,i+2*d)for d in D if 0<=i+2*d<64 and abs((i+2*d)%8-i%8)==2]for i in range(64)]
V=[[i+d for d in D if 0<=i+d<64 and abs((i+d)%8-i%8)==1]for i in range(64)]
BU=[4000]
N=[0]
T={}
H={}
class X(Exception):pass
def nm(i):return F[i%8]+str(i//8+1)
def ps(p):
 b=[0]*64;s=p.split()[0]
 for k,c in enumerate(s):
  r=k//4;f=(k%4)*2+r%2
  b[r*8+f]=[1,2,-1,-2,0]["bBwW".find(c)]
 return b
def jp(b,i,p,ph,cp,ac):
 for m,n in P[i]:
  if(p==1 and n<i)or(p==-1 and n>i):continue
  if b[m]*p<0 and not b[n]:
   q=b[m];b[m]=0;b[i]=0;b[n]=p
   if(p==1 and n>55)or(p==-1 and n<8):ac.append((ph+(n,),cp+(m,)))
   else:
    k=len(ac);jp(b,n,p,ph+(n,),cp+(m,),ac)
    if len(ac)==k:ac.append((ph+(n,),cp+(m,)))
   b[m]=q;b[n]=0;b[i]=p
def gn(b,sd):
 c=[]
 for i,p in enumerate(b):
  if p*sd>0:jp(b,i,p,(i,),(),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*sd>0:
   for n in V[i]:
    if(p==1 and n<i)or(p==-1 and n>i):continue
    if not b[n]:m.append(((i,n),()))
 return m
def do(b,mv):
 ph,cp=mv;p=b[ph[0]];u=(ph[0],ph[-1],p,tuple((c,b[c])for c in cp));b[ph[0]]=0
 for c,_ in u[3]:b[c]=0
 q=2 if p==1 and ph[-1]>55 else -2 if p==-1 and ph[-1]<8 else p
 b[ph[-1]]=q
 return u
def un(b,u):
 a,z,p,cs=u;b[a]=p;b[z]=0
 for c,v in cs:b[c]=v
def ev(b,sd):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//8;f=i%8
   if p==1:s+=100+6*r+(6 if r==0 else 0)+(2 if 2<=f<=5 else 0)
   elif p==-1:s-=100+6*(7-r)+(6 if r==7 else 0)+(2 if 2<=f<=5 else 0)
   else:s+=(275+10-abs(f-3)-abs(r-3))*(1 if p==2 else-1)
 s+=s*(24-n)//48
 s+=5*sd
 return s*sd
def S(b,sd,d,a,be,pl):
 N[0]+=1
 if N[0]>BU[0]:raise X
 k=(tuple(b),sd);e=T.get(k);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return e[1]
   if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(b,sd)
 if not ms:return-99999+pl
 cp=abs(ms[0][0][0]//8-ms[0][0][1]//8)==2
 if d<=0 and not cp:return ev(b,sd)
 def ky(m):
  ph,cc=m
  if m==tm:return-99999
  v=-len(cc)*100
  if(b[ph[0]]==1 and ph[-1]>55)or(b[ph[0]]==-1 and ph[-1]<8):v-=50
  return v-H.get((ph[0],ph[-1]),0)
 ms.sort(key=ky)
 ao=a;bs=-999999;bm=ms[0]
 for m in ms:
  u=do(b,m);s=-S(b,-sd,d-1,-be,-a,pl+1);un(b,u)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:
   H[(m[0][0],m[0][-1])]=H.get((m[0][0],m[0][-1]),0)+d*d
   T[k]=(d,bs,1,bm)
   return bs
 T[k]=(d,bs,0 if bs>ao else 2,bm)
 return bs
def ch(b,sd,lg):
 ms=gn(b,sd)
 ss=[''.join(nm(i)for i in ph)for ph,_ in ms]
 if set(ss)!=set(lg):
  ms=[]
  for s in lg:
   ph=tuple((ord(s[i])-97)+(int(s[i+1])-1)*8 for i in range(0,len(s),2))
   cc=[]
   for j in range(len(ph)-1):
    if abs(ph[j]//8-ph[j+1]//8)==2:cc.append((ph[j]+ph[j+1])//2)
   ms.append((ph,tuple(cc)))
 if len(ms)==1:return ms[0]
 if len(T)>1e5:T.clear()
 BU[0]=11000-250*sum(map(bool,b))
 N[0]=0;bs=ms[0]
 for d in range(1,30):
  try:
   nb=None;bv=-999999
   for m in sorted(ms,key=lambda m:0 if m==bs else 1):
    u=do(b,m);s=-S(b,-sd,d-1,-999999,999999,1);un(b,u)
    if s>bv:bv=s;nb=m
   bs=nb
  except X:break
 return bs
def post(p,bo):
 q=U.Request(E+p,data=J.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return J.load(r)
 except U.HTTPError as e:return{"error":e.code}
 except Exception:return{"error":0}
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   b=ps(g["position"]);sd=1 if g["position"].split()[1]=="b" else-1
   mv=ch(b,sd,g["legal_moves"])
   ms=''.join(nm(i)for i in mv[0])
   h=post("/move",{"game":g["game"],"move":ms})
   if not h or h.get("error"):
    for s in g["legal_moves"]:
     h=post("/move",{"game":g["game"],"move":s})
     if h and not h.get("error"):break
    else:
     g=post("/resign",{"game":g["game"]})or{}
     break
   g=h
  print(g,file=sys.stderr)
