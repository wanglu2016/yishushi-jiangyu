"""把九十七万件东西排成一片地：横是年代（按件数拉伸），竖是地方（从西到东），一格一件"""
import pandas as pd, numpy as np, re, json, os
B=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.chdir(B+'work')
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(1550)
D=pd.read_pickle('quan0.pkl')
# 入馆年：明尼阿波利斯的旧号没有年份，从捐赠说明里找
y=pd.to_numeric(D.credit.astype(str).str.extract(r',?\s((?:18|19|20)\d\d)(?:[–-]\d+)?\s*$')[0],errors='coerce'); D['acq']=D.acq.where(D.acq.between(1865,2026)).fillna(y.where(y.between(1865,2026)))
bad=D.y0.isna()|((D.y0==0)&(D.y1==0)); print('年代不明，不上图',bad.sum()); D=D[~bad].reset_index(drop=True)
D['y1']=D.y1.fillna(D.y0).clip(upper=2026); D['y0']=D.y0.clip(upper=2026)
OLD=['NA','LA','UK','FR','NL','DE','IB','IT','EE','EU','GR','EG','AF','WA','IS','SA','SE','CN','KR','JP','OC','']
mp={'EG0':'EG','IR':'IS','BZ':'GR'}; D['reg']=D.reg.replace(mp); 
# 伊朗：伊斯兰以前归西亚
anc=(D.reg=='IS')&(D.y1<640); D.loc[anc,'reg']='WA'
TY=['pt','dr','pr','ph','bk','sc','ce','mt','tx','wd','ar','gl','ad','vi','']
D['r']=D.reg.map({k:i for i,k in enumerate(OLD)}).astype(int); D['k']=D.typ.map({k:i for i,k in enumerate(TY)}).astype(int)
N=len(D); y0,y1=D.y0.values.astype(float),D.y1.values.astype(float); 
big=(y1-y0)>1500; mid=(y0+y1)/2; u=rng.random(N); t=y0+(y1-y0)*u; t[big]=(mid+(u-.5)*800)[big]
s=np.select([t<0,t<1500,t<1800,t<1900],[40,14,5,2.2],1.0); t=np.minimum(t+rng.normal(0,1,N)*s,2026.99); t=np.maximum(t,-9000+u*300)
D['tt']=t
W=1400
xs=np.linspace(0,1,W); H=np.interp(xs,[0,.03,.1,.19,.27,.40,.55,.72,.88,.96,1],[170,330,560,690,610,690,775,800,745,640,470]); H=gaussian_filter1d(H,26,mode='nearest'); H*=N/H.sum()
cum=np.concatenate([[0],np.cumsum(H)])
o=np.argsort(t,kind='stable'); rank=np.empty(N,int); rank[o]=np.arange(N)
xc=np.searchsorted(cum,rank+.5,side='right')-1; D['x0']=np.clip(xc,0,W-1)
# 年代刻度：列 -> 年
ts=t[o]; colyear=[float(ts[min(int(c),N-1)]) for c in cum]
R=len(OLD); C=np.zeros((R,W)); np.add.at(C,(D.r.values,D.x0.values),1)
S=np.zeros_like(C)
for r in range(R):
    n=C[r].sum(); sg=9 if n>20000 else 13 if n>5000 else 20
    S[r]=gaussian_filter1d(C[r],sg,mode='reflect'); S[r]*=n/S[r].sum()
T=np.zeros((R,W),int)
for r in range(R):
    c=np.round(np.cumsum(S[r])).astype(int); T[r]=np.diff(np.concatenate([[0],c]))
print('高',T.sum(0).max(),T.sum(0).min()); 
gap=1; HT=T.sum(0)+gap*(R-1)
cen=gaussian_filter1d(np.cumsum(rng.normal(0,1,W)),40); cen-=np.linspace(cen[0],cen[-1],W); cen=cen/np.abs(cen).max()*26
top0=-T.sum(0)/2+cen
# 边界：累积厚度再各自轻轻平滑，国与国之间留一格河
pad=6; HH=int((T.sum(0)+gap*R).max()+2*30+pad*2)
top=np.round(HH/2+top0-gap*R/2).astype(int); mn=top.min(); top=top-mn+pad; HH=int((top+T.sum(0)+gap*R).max()+pad); print('格',W,HH)
G=np.full((HH,W),-1,np.int64); RG=np.full((HH,W),255,np.uint8)
D['s']=np.lexsort((D.acq.fillna(9999).values,D.credit.fillna('').values)).argsort()
D=D.sort_values(['r','tt'],kind='stable').reset_index(drop=True)
st=0; k=D.k.values; sv=D.s.values; off=top.copy()
for r in range(R):
    for x in range(W):
        n=T[r,x]
        if n:
            idx=np.arange(st,st+n); idx=idx[np.lexsort((sv[idx],k[idx]))]; G[off[x]:off[x]+n,x]=idx; RG[off[x]:off[x]+n,x]=r; st+=n; off[x]+=n+(gap if n>2 else 0)
print(st,N,(G>=0).sum())
np.savez('ge.npz',G=G,RG=RG,T=T,colyear=np.array(colyear)); D.to_pickle('quan.pkl')
json.dump(dict(W=W,H=HH,N=N,reg=OLD,typ=TY),open('ge.json','w'))
