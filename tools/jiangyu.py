"""把排好的格子写成页面用的数据：每格的门类、国、来路、馆、入馆年、捐赠人，再把一百万条题目切成小块，放大到哪里取哪里"""
import numpy as np, pandas as pd, json, zlib, base64, os, re, shutil
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W0=os.path.dirname(S)+'/work/'
z=np.load(W0+'ge.npz'); G=z['G']; RG=z['RG']; cy=z['colyear']; D=pd.read_pickle(W0+'quan.pkl'); H,W=G.shape
DON=[('Burdick','伯迪克','Burdick'),('Rosenwald','罗森沃尔德','Rosenwald'),('Index','美国设计索引','Index of American Design'),('Mies','密斯','Mies van der Rohe'),('Bothmer','冯·博特默','Bothmer'),('Rogers','罗杰斯基金','Rogers Fund'),('Whit','惠特尔西基金','Whittelsey'),('Dick','迪克基金','Harris Brisbane Dick'),('Mellon','梅隆父女','Mellon'),('Stern','斯特恩','Louis E\\. Stern'),('Corc','柯克兰美术馆','Corcoran'),('Minn','明尼奇','Minnich'),('VDL','范德利普基金','Van Derlip'),('Brook','布鲁克林博物馆','Brooklyn Museum Costume'),('Rock','洛克菲勒','Rockefeller'),('Evans','沃克·埃文斯','Walker Evans Archive'),('Wade','韦德','Wade'),('Morgan','摩根','(?:J\\.|John|J) ?Pierpont Morgan'),('Fluxus','激浪派','Silverman'),('Cesnola','切斯诺拉','Cesnola'),('Ladd','拉德','Ladd Coll'),('Gilman','吉尔曼','Gilman'),('Havem','哈夫迈耶','Havemeyer'),('Atget','阿杰','Abbott-Levy'),('Frank','罗伯特·弗兰克','Robert Frank Coll'),('Crosby','克罗斯比·布朗','Crosby Brown'),('Stone','斯通','George C\\. Stone'),('Kress','克雷斯','Kress')]
c=D.credit.fillna(''); dn=np.zeros(len(D),np.uint8); cnt=[]
for i,(k,n,p) in enumerate(DON):
    m=c.str.contains(p,regex=True).values&(dn==0); dn[m]=i+1; d=D[m]; cnt.append([k,n,int(m.sum()),d.guan.mode()[0],int(d.acq.min()),int(d.acq.max())])
o=np.argwhere(G.T>=0); X,Y=o[:,0],o[:,1]; I=G[Y,X]     # 一列一列往下读
GU=['met','moma','nga','cma','mia']; HO=['g','b','p','q']
b64=lambda a: base64.b64encode(zlib.compress(a if isinstance(a,bytes) else a.tobytes(),9)).decode()
acq=D.acq.fillna(0).values; ay=np.where(acq>0,acq-1865,255).astype(np.uint8)
P=dict(k=D.k.values.astype(np.uint8),h=D.how.map({k:i for i,k in enumerate(HO)}).values.astype(np.uint8),g=D.guan.map({k:i for i,k in enumerate(GU)}).values.astype(np.uint8),y=ay,d=dn)
out={k:b64(v[I]) for k,v in P.items()}; out['m']=b64(RG.T.tobytes())
print({k:len(v)//1024 for k,v in out.items()},'KB')
hist=[int((acq==y).sum()) for y in range(1865,2027)]
reg=D.reg.values; TY=json.load(open(W0+'ge.json'))
lab=[]
for r in range(22):
    ys,xs=np.where(RG==r); lab.append(int((RG==r).sum()))
J=dict(W=W,H=H,N=int(len(I)),year=[round(float(v)) for v in cy],hist=hist,reg=lab,don=cnt,unk=int((ay==255).sum()),**out)
open(S+'/assets/d-jiangyu.js','w').write('window.JY='+json.dumps(J,ensure_ascii=False,separators=(',',':')))
# 题目
TW,TH=70,72; nx=-(-W//TW); ny=-(-H//TH); T=S+'/assets/cang'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T); tot=0
s=lambda v,n: '' if not isinstance(v,str) else (re.sub(r'\s+',' ',v).strip()[:n])
t=D.t.values;a=D.a.values;d=D.d.values;idn=D.id.values;im=D.img.values;cr=D.credit.values;gu=D.guan.values;y0=D.y0.values
for i in range(nx):
    for j in range(ny):
        g=G[j*TH:(j+1)*TH,i*TW:(i+1)*TW]; q=g.T[g.T>=0]
        if not len(q): continue
        A={};C={};rows=[]
        def ix(M,v):
            if v not in M: M[v]=len(M)
            return M[v]
        for k in q:
            g1=gu[k]; m=im[k]; key=0
            if m: key=m if g1=='nga' else (1 if m.endswith('_web.jpg') and idn[k] in m else m) if g1=='cma' else 1
            tt=s(t[k],90); 
            if g1=='met' and '|' in tt: tt=tt.split('|')[0] or tt.split('|')[-1]
            rows.append([tt,ix(A,s(a[k],44)),s(d[k],34),s(str(idn[k]),20),key,ix(C,s(cr[k],110))])
        # 按栏存放，压得更小
        cols=[list(x) for x in zip(*rows)]
        b=json.dumps([list(A),list(C)]+cols,ensure_ascii=False,separators=(',',':')).encode()
        f=f'{T}/{i}-{j}.js'; o='JYT(%d,%d,"%s")'%(i,j,b64(b)); open(f,'w').write(o); tot+=len(o)
print('题目块',len(os.listdir(T)),tot//1024//1024,'MB'); print(cnt)
