"""读图页里的全部数字"""
import pandas as pd,numpy as np,json,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=os.path.dirname(S)+'/work/'
D=pd.read_pickle(W+'quan.pkl'); H=pd.read_pickle(W+'hua2.pkl'); o={}
N={'NA':'北美','LA':'中南美','UK':'英伦','FR':'法兰西','NL':'低地','DE':'德奥','IB':'伊比利亚','IT':'意大利','EE':'东欧北欧','EU':'欧洲未分','GR':'希腊罗马','EG':'埃及','AF':'撒哈拉以南','WA':'古代西亚','IS':'伊斯兰','SA':'南亚','SE':'东南亚','CN':'中国','KR':'朝鲜半岛','JP':'日本','OC':'大洋洲','':'无籍'}
G=D[D.acq.notna()].copy(); G['age']=G.acq-(G.y0+G.y1)/2; G['de']=(G.acq//10*10).astype(int)
o['age']=[[int(k),round(float(v))] for k,v in G.groupby('de').age.median().items()]; o['age5']=float(G[G.acq>=2016].age.median())
r=[]
for k in N:
    a=G[G.reg==k].acq
    if k and k!='EU': r.append([N[k],int(a.quantile(.1)),int(a.median()),int(a.quantile(.9)),len(a)])
o['when']=sorted(r,key=lambda x:x[2])
T={'pt':'绘画','dr':'素描水彩','pr':'版画画片','ph':'照片','bk':'书与写本','sc':'雕塑','ce':'陶瓷','mt':'金石珠玉','tx':'织物衣饰','wd':'木器乐器','ar':'兵器','gl':'玻璃珐琅','ad':'建筑设计','vi':'影像装置','':'未分'}
v=D.typ.value_counts(); o['typ']=[[T[k],int(n)] for k,n in v.items()]; o['N']=len(D)
o['how']=[int((D.how==k).sum()) for k in 'gbpq']
import re
s=open(S+'/assets/d-jiangyu.js').read(9_000_000); J=json.loads(s[10:]); o['don']=sorted([[d[1],d[2]] for d in J['don']],key=lambda x:-x[1]); o['donsum']=sum(d[2] for d in J['don']); o['reg']=J['reg']
# 尺幅
bn=[(-9999,1400,'1400前'),(1400,1500,'15世纪'),(1500,1600,'16世纪'),(1600,1700,'17世纪'),(1700,1800,'18世纪'),(1800,1850,'1800'),(1850,1900,'1850'),(1900,1945,'1900'),(1945,1960,'1945'),(1960,1980,'1960'),(1980,2000,'1980'),(2000,2100,'2000')]
o['med']=[[n,round(float(H[(H.tt>=a)&(H.tt<b)].s.median()),3),int(((H.tt>=a)&(H.tt<b)).sum())] for a,b,n in bn]
q=np.sort(H.s.values)[::-1]; o['area']=float(q.sum()); o['top1']=float(q[:len(q)//100].sum()/q.sum()); o['top10']=float(q[:len(q)//10].sum()/q.sum()); o['half']=float((np.cumsum(q)<q.sum()/2).mean())
o['post45']=float(H[H.tt>=1945].s.sum()/H.s.sum()); o['post45n']=float((H.tt>=1945).mean())
# 比例：西方 1500–1950 的架上画
E=H[H.reg.isin(['NA','UK','FR','NL','DE','IB','IT','EE'])&H.tt.between(1500,1950)&(H.s>.02)].copy(); E['ra']=np.maximum(E.w,E.h)/np.minimum(E.w,E.h); e=E[E.ra<2.2]
h,b=np.histogram(e.ra,bins=np.arange(1,2.21,.02)); o['ratio']=[[round(float(x),2),int(y)] for x,y in zip(b,h)]; o['ration']=len(e); o['phi']=float(e.ra.between(1.618*.99,1.618*1.01).mean()); o['r125']=float(e.ra.between(1.25*.99,1.25*1.01).mean()); o['r133']=float(e.ra.between(4/3*.99,4/3*1.01).mean()); o['ramed']=float(e.ra.median()); o['land']=float((E.w>E.h*1.02).mean()); o['port']=float((E.h>E.w*1.02).mean())
A=H[H.reg.isin(['CN','JP','KR'])&(H.s>.02)]; o['eaP']=float((A.h>A.w*2).mean()); o['eaL']=float((A.w>A.h*2).mean()); o['weP']=float((E.h>E.w*2).mean()); o['weL']=float((E.w>E.h*2).mean()); o['ean']=len(A)
# 宣和
Y=json.loads(open(S+'/assets/d-yufu.js',encoding='utf8').read()[10:]); o['xh']=[[Y['m'][i],sum(p[2] for p in Y['p'] if p[1]==i)] for i in range(10)]; o['xhn']=sum(p[2] for p in Y['p'])
# 座次
Z=json.loads(open(S+'/assets/d-zuoci.js',encoding='utf8').read()[10:]); nm=[p[0] for p in Z['a']['p']]; o['zc']={n:[ [i for i,_ in g[2]].index(nm.index(n))+1 if nm.index(n) in [i for i,_ in g[2]] else None for g in Z['a']['g']] for n in ['张僧繇','李成','董源','黄公望','倪瓒']}; o['zcg']=[g[0] for g in Z['a']['g']]; o['nv']=Z['b']['w']
# 相看
X=json.loads(open(S+'/assets/d-xiangkan.js',encoding='utf8').read()[10:]); n=X['n']; d=[(n[a][1]-n[b][1],n[a][3]!=n[b][3],n[a][0],n[b][0]) for a,b,s1 in X['e'] if not s1]; o['gap']=float(np.median([x[0] for x in d])); o['cross']=sum(x[1] for x in d)/len(d); o['dn']=len(d); o['far']=sorted(d,reverse=True)[:6]; o['gh']=[int(sum(1 for x in d if a<=x[0]<b)) for a,b in [(0,25),(25,50),(50,100),(100,200),(200,400),(400,3000)]]
# 颜料
P=json.loads(open(S+'/assets/d-shese.js',encoding='utf8').read()[10:])['l']; ys=[-40000,-3000,-1000,0,500,1000,1300,1500,1600,1700,1750,1800,1825,1850,1875,1900,1925,1950,1975,2000,2026]; o['ylE']=[[y,sum(1 for p in P if p[2] and p[2][0]<=y<p[2][1])] for y in ys]; o['ylC']=[[y,sum(1 for p in P if p[3] and p[3][0]<=y<p[3][1])] for y in ys]
json.dump(o,open('/tmp/dt.json','w'),ensure_ascii=False); open(S+'/assets/d-dutu.js','w',encoding='utf8').write('window.DT='+json.dumps(o,ensure_ascii=False,separators=(',',':')))
for k,v in o.items():
    if k not in('ratio',): print(k,v)
print(sorted(o['ratio'],key=lambda x:-x[1])[:6],[x for x in o['ratio'] if 1.58<=x[0]<=1.66])
