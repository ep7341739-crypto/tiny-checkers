import os,json,urllib.request as u
S=[-1]*128;N=['']*32;P=[0]*32;K=[0]*32;FD=((0,1),(2,3))
for s in range(32):
 r=s>>2;k=s&3;f=2*k+(r&1);c=2<=f<=5 and 2<=r<=5;N[s]=chr(97+f)+str(r+1);P[s]=r*3+6*(r==0)+3*c;K[s]=4*c
 for d,(q,w) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  n=r+q;o=f+w
  if 0<=n<8 and 0<=o<8:S[s*4+d]=n*4+((o-(n&1))//2)
def ev(a,b,c,e):
 s=0
 for q,v,t,w in ((a,100,P,0),(b,130,K,0),(c,-100,P,1),(e,-130,K,1)):
  while q:
   l=q&-q;i=l.bit_length()-1;q^=l;s+=v+t[31-i if w else i]
 return s
def gc(a,b,c,e,sd,o,pt,cu,kg,cp):
 g=0;z=a|b|c|e
 for d in ((0,1,2,3) if kg else FD[sd]):
  x=S[cu*4+d]
  if x<0:continue
  l=S[x*4+d]
  if l<0 or (z>>l)&1:continue
  if (c>>x)&1:v=100;w=1
  elif (e>>x)&1:v=130;w=2
  else:continue
  g=1;cr=(not kg) and l>>2==7-7*sd;p,q,r,s=a,b,c,e
  if w==1:r&=~(1<<x)
  else:s&=~(1<<x)
  if kg:q&=~(1<<cu);q|=1<<l
  else:
   p&=~(1<<cu)
   if cr:q|=1<<l
   else:p|=1<<l
  t=''.join(N[y] for y in pt+[l])
  if cr:o.append((cp+v,t,p,q,r,s) if sd==0 else (cp+v,t,r,s,p,q))
  else:gc(p,q,r,s,sd,o,pt+[l],l,kg,cp+v)
 if not g and len(pt)>1:
  t=''.join(N[y] for y in pt);o.append((cp,t,a,b,c,e) if sd==0 else (cp,t,c,e,a,b))
def cp(a,b,c,e,sd):
 o=[]
 if sd==0:u,v,w,x=a,b,c,e
 else:u,v,w,x=c,e,a,b
 for m,kg in ((u,0),(v,1)):
  q=m
  while q:
   l=q&-q;i=l.bit_length()-1;q^=l;gc(u,v,w,x,sd,o,[i],i,kg,0)
 return o
def qq(a,b,c,e,sd):
 o=[];z=a|b|c|e
 if sd==0:u,v,w,x=a,b,c,e
 else:u,v,w,x=c,e,a,b
 for m,kg,ds in ((u,0,FD[sd]),(v,1,(0,1,2,3))):
  q=m
  while q:
   l=q&-q;i=l.bit_length()-1;q^=l
   for d in ds:
    t=S[i*4+d]
    if t>=0 and not (z>>t)&1:
     p,r,s2,t2=u,v,w,x;nm=N[i]+N[t]
     if kg:r&=~(1<<i);r|=1<<t
     else:
      p&=~(1<<i)
      if t>>2==7-7*sd:r|=1<<t
      else:p|=1<<t
     o.append((0,nm,p,r,s2,t2) if sd==0 else (0,nm,s2,t2,p,r))
 return o
def gn(a,b,c,e,sd):
 m=cp(a,b,c,e,sd)
 return m if m else qq(a,b,c,e,sd)
IF=1e9;MT=99999;ND=30000;nn=0;TT={};KL=[None]*128;BV=0
class X(Exception):pass
def qs(a,b,c,e,sd,al,be,pl):
 global nn
 nn+=1
 if nn>=ND:raise X
 v=ev(a,b,c,e)
 if sd==1:v=-v
 if v>=be:return be
 if v>al:al=v
 m=cp(a,b,c,e,sd)
 if m:
  m.sort(key=lambda z:-z[0])
  for z in m:
   x=-qs(z[2],z[3],z[4],z[5],1-sd,-be,-al,pl+1)
   if x>al:al=x
   if al>=be:return be
  return al
 if not qq(a,b,c,e,sd):return -(MT-pl)
 return al
def sr(a,b,c,e,sd,dp,al,be,pl):
 global nn
 nn+=1
 if nn>=ND:raise X
 k=(a,b,c,e,sd);y=TT.get(k);tm=None
 if y:
  tm=y[2]
  if y[0]>=dp:return y[1]
 mv=gn(a,b,c,e,sd)
 if not mv:return -(MT-pl)
 if dp<=0:return qs(a,b,c,e,sd,al,be,pl)
 k1=KL[pl*2];k2=KL[pl*2+1]
 mv.sort(key=lambda z:(z[1]!=tm,z[1]!=k1 and z[1]!=k2,-z[0]))
 a0=al;bs=-IF;bv=None;bc=1
 for z in mv:
  x=-sr(z[2],z[3],z[4],z[5],1-sd,dp-1,-be,-al,pl+1)
  if x>bs:bs=x;bv=z[1];bc=z[0]
  if bs>al:al=bs
  if al>=be:break
 if bs>=be and bc==0 and bv!=k1:KL[pl*2+1]=k1;KL[pl*2]=bv
 if a0<bs<be and len(TT)<200000:TT[k]=(dp,bs,bv)
 return bs
def ch(a,b,c,e,sd,lg):
 global nn,BV
 mv=gn(a,b,c,e,sd)
 if not mv:return None
 if len(mv)==1:return mv[0][1]
 mv.sort(key=lambda z:-z[0]);nn=0;bs=None;d=1
 while d<=40:
  try:
   v=-IF;bv=None;al=-IF
   for z in mv:
    x=-sr(z[2],z[3],z[4],z[5],1-sd,d-1,-IF,-al,1)
    if x>v:v=x;bv=z[1]
    if v>al:al=v
   if bv:bs=bv;BV=v;mv.sort(key=lambda z:(z[1]!=bv,-z[0]))
   d+=1
  except X:break
 return bs if bs and bs in lg else lg[0]
def ps(p):
 a=p.split();w=[0]*4
 for i,c in enumerate(a[0]):
  if c!='.':w['bBwW'.index(c)]|=1<<i
 return w[0],w[1],w[2],w[3],a[1]=='w'
U=os.getenv('MAKEFUN_ENV_URL')
def po(p,o):
 try:
  with u.urlopen(U+p,json.dumps(o).encode()) as f:return json.load(f)
 except Exception:return {}
def mn():
 while 1:
  g=po('/game',{})
  s=g.get('status')
  if not s or s=='done':return
  if s!='your_move':continue
  n=g['game'];lg=g.get('legal_moves') or []
  if not lg:po('/resign',{'game':n});continue
  a,b,c,e,sd=ps(g['position'])
  mv=lg[0] if len(lg)==1 else ch(a,b,c,e,sd,lg)
  if mv is None:po('/resign',{'game':n});continue
  if len(lg)>1 and BV<-600:po('/resign',{'game':n});continue
  po('/move',{'game':n,'move':mv})
if __name__=='__main__':mn()
