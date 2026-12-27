"""把两万七千幅画按原大铺在一片地上：一列一列按年代铺，每列小的在上，大的在下；宽过一列的长卷另铺在最下面"""
import pandas as pd,numpy as np,json,re,zlib,base64,os,csv
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W0=os.path.dirname(S)+'/work/'; P=pd.read_pickle(W0+'hua.pkl')
P.loc[(P.guan=='met')&(P.id=='40514'),'w']=538.0   # 馆方把 5.38 米写成了 53.8 米
c=P.cls.fillna(''); ok=c.str.contains('Paint|Portrait Miniature|Pastels|Works on Paper',regex=True)&~c.str.contains('Sculpture|Metalwork'); na=c.eq('')&P.med.fillna('').str.contains('oil|watercolor|tempera|acrylic|gouache|paint',case=False)
P=P[ok|na]; P=P[~((P.guan=='cma')&(P.id=='1919.1020'))&~((P.guan=='met')&(P.id=='4138'))].copy(); P['s']=P.h*P.w/1e4
REG=['NA','LA','UK','FR','NL','DE','IB','IT','EE','EU','GR','EG','AF','WA','IS','SA','SE','CN','KR','JP','OC','']; P['r']=P.reg.map({k:i for i,k in enumerate(REG)})
P=P.sort_values('tt').reset_index(drop=True); N=len(P); tot=P.s.sum(); print(N,'幅',round(tot),'平方米')
CW,HH,g=800.,12600.,4.; lng=P.w>CW-10; X=np.zeros(N);Y=np.zeros(N); A=P[~lng]; idx=A.index.values; h=P.h.values;w=P.w.values
def pack(ii):
    o=ii[np.argsort(-h[ii],kind='stable')]; y=0;x=0;rh=0;R=[]
    for i in o:
        if x+w[i]>CW: y+=rh+g; x=0;rh=0
        R.append((i,x,y)); x+=w[i]+g; rh=max(rh,h[i])
    return R,y+rh
k=0;col=0;cols=[]
while k<len(idx):
    lo,hi=1,min(len(idx)-k,4000)
    while lo<hi:
        m=(lo+hi+1)//2
        if pack(idx[k:k+m])[1]<=HH: lo=m
        else: hi=m-1
    R,H=pack(idx[k:k+lo]); 
    for i,x,y in R: X[i]=col*(CW+26)+x; Y[i]=HH-y-h[i]     # 大的在下
    cols.append([float(P.tt[idx[k]]),lo]); k+=lo; col+=1
WW=col*(CW+26); L=P[lng]; sky=np.zeros(int(WW//10)+800); st=np.array([c[0] for c in cols])
for i in L.index:
    cx=max(0,np.searchsorted(st,P.tt[i])-1)*(CW+26); x=max(0,min(cx,WW-w[i])); a,b=int(x//10),int((x+w[i])//10)+2; y=sky[a:b].max(); X[i]=x; Y[i]=HH+60+y; sky[a:b]=y+h[i]+14
HT=HH+60+sky.max(); print('列',col,'宽',WW/100,'高',HT/100,'长卷',len(L)); 
s=lambda v,n:'' if not isinstance(v,str) else re.sub(r'\s+',' ',v).strip()[:n]
b=lambda a:base64.b64encode(zlib.compress(a if isinstance(a,bytes) else a.tobytes(),9)).decode()
GU=['met','moma','nga','cma','mia']; tx=[[],[],[],[],[]]
for g1,i,t,a,d,m in zip(P.guan,P.id.astype(str),P.t,P.a,P.d,P.img):
    t=s(t,200); 
    if '|' in t: t=t.split('|')[-1] or t.split('|')[0]
    tx[0].append(t[:80]);tx[1].append(s(a,40));tx[2].append(s(d,30));tx[3].append(i);tx[4].append((m if g1=='nga' else 1 if g1=='mia' or (m.endswith('_web.jpg') and i in m) else m) if m else 0)
J=dict(n=N,W=round(WW),H=round(HT),HH=HH,CW=CW+26,area=round(float(tot)),col=[[round(a),b1] for a,b1 in cols],x=b(X.round().astype('<u2')),y=b(Y.round().astype('<u2')),w=b((w*10).round().clip(1,65535).astype('<u2')),h=b((h*10).round().clip(1,65535).astype('<u2')),r=b(P.r.values.astype(np.uint8)),g=b(P.guan.map({k:i for i,k in enumerate(GU)}).values.astype(np.uint8)),t=b(json.dumps(tx,ensure_ascii=False,separators=(',',':')).encode()),yr=b(P.tt.round().clip(-9000,2026).values.astype('<i2')))
# 名画
F=[]; dim={(a,i):(hh,ww) for a,i,hh,ww in zip(P.guan,P.id.astype(str),h,w)}
AT={'yunshan':('cma','1933.220'),'feast':('nga','1138'),'laocoon':('nga','33253'),'qingbian':('cma','1980.10'),'vermeer':('nga','1236'),'irises':('cma','1954.603'),'parasol':('nga','61379'),'vangogh':('nga','106382')}
for l in open(S+'/data/minghua.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    c1=l.rstrip('\n').split('|'); 
    if c1[4]=='@': hh,ww=dim[AT[c1[6]]]; print(c1[0],hh,ww)
    else: hh,ww=float(c1[4]),float(c1[5])
    F.append([c1[0],int(c1[1]),c1[2],REG.index(c1[3]),float(hh),float(ww),c1[6]])
J['f']=F; open(S+'/assets/d-chifu.js','w',encoding='utf8').write('window.CF='+json.dumps(J,ensure_ascii=False,separators=(',',':')))
# 统计
P['c']=pd.cut(P.tt,[-9999,1400,1500,1600,1700,1800,1850,1900,1920,1945,1960,1980,2000,2030]); print(P.groupby('c',observed=True).s.agg(['size','median','sum'])); print(P.groupby('guan').s.sum())
E=P[P.reg.isin(['CN','JP','KR'])]; print('东亚',len(E),E.s.median(),'其余 1400-1900',P[(P.tt.between(1400,1900))&~P.reg.isin(['CN','JP','KR'])].s.median())
P[['guan','id','t','a','d','reg','h','w','s']].rename(columns=dict(guan='馆',t='题目',a='作者',d='年代',reg='地',h='高厘米',w='宽厘米',s='平方米')).to_csv(S+'/data/chifu.csv',index=False)
P.to_pickle(W0+'hua2.pkl')
