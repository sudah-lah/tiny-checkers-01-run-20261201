import os,json,urllib.request as u
D=((-1,-1),(-1,1),(1,-1),(1,1));CB=[0,2,4,6,6,4,2,0];R=tuple(i//4 for i in range(32));F=tuple(2*(i%4)+(i//4&1)for i in range(32));N=[0];T={};H={};CAP=20000
def nm(i):return chr(97+F[i])+str(R[i]+1)
def jp(b,i,p,s,pa,cp,vl,out):
 r=R[i];f=F[i];k=abs(p)==2;fd=0
 for dr,df in D:
  if not k and dr!=s:continue
  r2=r+dr;f2=f+df;r3=r+2*dr;f3=f+2*df
  if 0<=r3<8 and 0<=f3<8:
   j=r2*4+f2//2;t=r3*4+f3//2
   if b[j]*s<0 and b[t]==0:
    fd=1;c=b[:];c[i]=0;c[j]=0;q=2 if p>0 else -2;cr=abs(p)==1 and r3 in(0,7);c[t]=q if cr else p
    if cr:out.append((''.join(nm(x)for x in pa+[t]),c,vl+abs(b[j]),1))
    else:jp(c,t,c[t],s,pa+[t],cp+[j],vl+abs(b[j]),out)
 if not fd and cp:out.append((''.join(nm(x)for x in pa),b,vl,0))
def cp(b,s):
 C=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,s,[i],[],0,C)
 return C
def gn(b,s):
 C=cp(b,s)
 if C:return C
 M=[]
 for i,p in enumerate(b):
  if p*s>0:
   r=R[i];f=F[i];k=abs(p)==2
   for dr,df in D:
    if not k and dr!=s:continue
    r2=r+dr;f2=f+df
    if 0<=r2<8 and 0<=f2<8:
     j=r2*4+f2//2
     if b[j]==0:
      c=b[:];c[i]=0;cr=abs(p)==1 and r2 in(0,7);c[j]=(2 if p>0 else -2) if cr else p;M.append((nm(i)+nm(j),c,0,1 if cr else 0))
 return M
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=R[i];f=F[i]
   if abs(p)==1:v=100+(r if p>0 else 7-r)*7+CB[f]+(10 if(p>0 and r==0)or(p<0 and r==7)else 0)
   else:v=175+CB[f]*2+(3-abs(r-3))*2
   t+=v if p>0 else -v
 return(t+t*(24-n)//96)*s
class E(Exception):pass
def qs(b,s,a,be,pl):
 N[0]+=1
 if N[0]>CAP:raise E
 st=ev(b,s)
 if st>=be:return st
 if st>a:a=st
 if pl>14:return a
 ms=cp(b,s)
 ms.sort(key=lambda m:-m[2])
 for m in ms:
  v=-qs(m[1],-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:break
 return a
def sr(b,s,d,a,be):
 N[0]+=1
 if N[0]>CAP:raise E
 k=(bytes(x+2 for x in b),s);e=T.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 if d<=0:return qs(b,s,a,be,0)
 ms=gn(b,s)
 if not ms:return -10000-d
 ms.sort(key=lambda m:(-m[2],-m[3],-H.get(m[0],0)))
 if bm:
  ms.sort(key=lambda m:m[0]!=bm)
 bs=-99999;oa=a
 for m in ms:
  v=-sr(m[1],-s,d-1,-be,-a)
  if v>bs:bs=v;bm=m[0]
  if bs>a:a=bs
  if a>=be:
   H[m[0]]=H.get(m[0],0)+d*d;break
 if len(T)<200000:T[k]=(d,bs,1 if bs>=be else(2 if bs<=oa else 0),bm)
 return bs
def ap(b,mv):
 sq=[mv[i:i+2]for i in range(0,len(mv),2)];c=b[:];f0=ord(sq[0][0])-97;r0=int(sq[0][1])-1;i0=r0*4+f0//2;p=c[i0];c[i0]=0
 for x,y in zip(sq,sq[1:]):
  fx=ord(x[0])-97;rx=int(x[1])-1;fy=ord(y[0])-97;ry=int(y[1])-1
  if abs(rx-ry)==2:c[(rx+ry)//2*4+(fx+fy)//2//2]=0
 f1=ord(sq[-1][0])-97;r1=int(sq[-1][1])-1;j1=r1*4+f1//2;c[j1]=(2 if p>0 else -2)if abs(p)==1 and r1 in(0,7)else p
 return c
def rt(b,s,ms):
 global CAP;ch=[(m,ap(b,m))for m in ms];best=ch[0][0];n=sum(1 for x in b if x);CAP=12000 if n>19 else 18000 if n>13 else 30000;N[0]=0
 for d in range(1,10):
  try:
   ch.sort(key=lambda x:x[0]!=best);bs=-99999;bb=best;a=-99999
   for m,c in ch:
    v=-sr(c,-s,d-1,-99999,-a)
    if v>bs:bs=v;bb=m
    if bs>a:a=bs
   best=bb
  except E:break
 return best
U=os.environ.get('MAKEFUN_ENV_URL','')
def ps(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'});return json.load(u.urlopen(q,timeout=9))
M={'b':1,'B':2,'w':-1,'W':-2,'.':0}
while True:
 g=ps('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  ms=g['legal_moves']
  if len(ms)==1:mv=ms[0]
  else:
   z=g['position'].split();b=[M[c]for c in z[0]];s=1 if z[1]=='b'else -1;mv=rt(b,s,ms)
  try:g=ps('/move',{'game':g['game'],'move':mv})
  except Exception:
   ok=0
   for m in ms:
    if m==mv:continue
    try:g=ps('/move',{'game':g['game'],'move':m});ok=1;break
    except Exception:pass
   if not ok:
    try:g=ps('/resign',{'game':g['game']})
    except Exception:pass
    break
