"""从尺寸说明里读出每幅画的高和宽（厘米）"""
import pandas as pd, re, numpy as np, sys, os
B=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.chdir(B+'work')
D=pd.read_pickle('quan.pkl'); P=D[D.typ=='pt'].copy()
N=r'(\d+(?:[.,]\d+)?)'
R=[re.compile(N+r'\s*(?:cm)?\s*(?:x|×|by|X)\s*'+N+r'(?:\s*(?:x|×|X)\s*'+N+r')?\s*cm'), re.compile(N+r'\s*(m|cm)?\s*(?:x|×|X)\s*'+N+r'\s*m\b')]
PRE=['image','painting','unframed','painted surface','stretcher','canvas','support','each','panel','sheet','without frame','overall']
SKIP=['framed','frame','mounting','mounted','with knobs','with rollers','roller','case','with frame','box']
def one(s):
    if not isinstance(s,str): return None
    seg=[x for x in re.split(r'[\r\n;]+',s) if x.strip()]
    best=None
    for i,x in enumerate(seg):
        t=x.lower(); m=R[0].search(t); h=w=None
        if m: h,w=float(m[1].replace(',','.')),float(m[2].replace(',','.'))
        else:
            m=R[1].search(t)
            if m: h=float(m[1].replace(',','.'))*(1 if m[2]=='cm' else 100); w=float(m[3].replace(',','.'))*100
        if not h: continue
        sc=50+i
        for j,p in enumerate(PRE):
            if p in t: sc=j;break
        if any(k in t.replace('unframed','').replace('without frame','') for k in SKIP): sc+=100
        if best is None or sc<best[0]: best=(sc,h,w)
    return best[1:] if best else None
def moma(s):
    a=s.split('|'); 
    try: return float(a[0]),float(a[1])
    except Exception: return None
v=[moma(s) if g=='moma' and isinstance(s,str) else one(s) for g,s in zip(P.guan,P.dim)]
P['h']=[x[0] if x else np.nan for x in v]; P['w']=[x[1] if x else np.nan for x in v]
print(len(P),P.h.notna().groupby(P.guan).mean().to_dict()); print(P[P.h.isna()].groupby('guan').dim.apply(lambda s:list(s.dropna().unique()[:4])).to_dict())
P=P[P.h.between(1,1500)&P.w.between(1,6000)]; P['s']=P.h*P.w/1e4
# 只收画：Met 的亚洲画、欧美画、插图页
print(len(P),P.s.sum(),P.groupby('guan').s.agg(['size','sum','median'])); print(P.sort_values('s',ascending=False)[['guan','t','a','d','h','w','s']].head(40).to_string())
P.to_pickle('hua.pkl')
