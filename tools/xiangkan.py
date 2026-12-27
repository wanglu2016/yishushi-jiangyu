"""名作与“看过”的关系：校验、排版、配图"""
import json, os, re, numpy as np, pandas as pd, random
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W0=os.path.dirname(S)+'/work/'
W={}
for f in '12345':
    for l in open(f'{S}/data/zuopin/{f}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        c=l.split('|'); assert len(c)==8,l; assert c[0] not in W,c[0]; W[c[0]]=c
JJ=set(map(tuple,json.load(open(f'{S}/data/zuopin/jianjie.json'))))
K=sorted(W,key=lambda k:int(W[k][2])); ix={k:i for i,k in enumerate(K)}; E=[]
for k in K:
    for a in filter(None,W[k][6].split(',')):
        assert a in W,(k,a); assert int(W[a][2])<int(W[k][2]),(k,a); E.append([ix[k],ix[a],1 if (k,a) in JJ else 0])
# 图：本仓库已存的、五馆里有的。版画、照片、雕像存世不止一件，取其中一件
T={'神奈川冲浪里':'@wave','大桥骤雨':'@ohashi','青弁图':'@qingbian','亚当与夏娃（丢勒）':'nga 6609','忧郁一':'nga 6640','犀牛':'nga 47903','白色交响曲一号':'nga 12198','理性沉睡，心魔生焉':'nga 7502','龟户梅屋铺':'','移民母亲':'mia 4383','奔马':'nga 206147','写乐役者绘':'mia 2002','舞王湿婆':'cma 1930.331','汝窑天青釉':'cma 1957.40','干草垛':'mia 10436','思想者':'nga 1005','托莱多风景':'met 436575','第五封印':'met 436576','舞蹈课':'met 438817','X夫人像':'met 12127','玩牌者':'met 435868','红磨坊的拉古吕':'met 333990','睡莲':'moma 80298','白上之白':'moma 80385','波提纳里祭坛画':'','国王的朝会':''}
D=pd.read_pickle(W0+'quan.pkl'); im={(g,i):m for g,i,m in zip(D.guan,D.id.astype(str),D.img)}
M=D[(D.guan=='moma')]
def moma(t,a):
    x=M[(M.t==t)&M.a.fillna('').str.contains(a)]; return 'moma '+str(x.id.iloc[0]) if len(x) else ''
for k,t,a in [('亚维农的少女',"Les Demoiselles d'Avignon",'Picasso'),('星夜','The Starry Night','Gogh'),('红色画室','The Red Studio','Matisse'),('空间中连续的唯一形体','Unique Forms of Continuity in Space','Boccioni'),('记忆的永恒','The Persistence of Memory','Dal'),('百老汇爵士乐','Broadway Boogie Woogie','Mondrian'),('旗','Flag','Johns'),('金宝汤罐头',"Campbell's Soup Cans",'Warhol'),('沉睡的吉普赛人','The Sleeping Gypsy','Rousseau'),('第31号','One: Number 31, 1950','Pollock'),('一把和三把椅子','One and Three Chairs','Kosuth'),('空间之鸟','Bird in Space','Brancusi'),('白上之白','Suprematist Composition: White on White','Malevich'),('女人一号','Woman I','Kooning'),('基希纳的街景','Street, Berlin','Kirchner')]:
    r=moma(t,a); print(k,r or '没找到'); T[k]=r or T.get(k,'')
pic={}
for k,v in T.items():
    if not v: continue
    assert k in W,k
    if v[0]=='@': pic[k]=[v[1:]]
    else:
        g,i=v.split(' ',1); m=im.get((g,i),None)
        if m is None: print('缺',k,v); continue
        pic[k]=[g,i,(m if g=='nga' else 1) if m else 0]
# 排版：横看年代（一半按次序、一半按年数），竖看地方
LN=[['中国',['CN']],['朝鲜 日本',['KR','JP']],['南亚 东南亚',['SA','SE','OC']],['西亚 伊斯兰',['WA','IS']],['埃及 非洲',['EG','AF']],['希腊罗马',['GR']],['东欧北欧',['EE']],['意大利',['IT']],['伊比利亚',['IB']],['法兰西',['FR']],['低地',['NL']],['德奥',['DE']],['英伦',['UK']],['美洲',['NA','LA']]]
h=np.array([1.75,1.05,.85,.6,.75,1.1,.75,1.9,.95,2.2,1.25,.95,.85,1.25]); WW,HH=5200,3300; h=h/h.sum()*HH; c0=np.cumsum(h)-h/2; lane={r:i for i,(n,rs) in enumerate(LN) for r in rs}
Y=np.array([int(W[k][2]) for k in K],float); n=len(K)
def tw(y): return np.interp(y,[-35000,-14000,-3100,-1000,0,500,1000,1300,1500,1700,1850,1900,1950,2015],[0,.02,.045,.09,.15,.21,.285,.37,.50,.62,.72,.81,.90,1])
x=(.42*np.arange(n)/(n-1)+.58*tw(Y))*(WW-160)+80; x0=x.copy(); L=np.array([lane[W[k][4]] for k in K]); rng=random.Random(7)
y=c0[L]+np.array([rng.uniform(-.3,.3)*h[l] for l in L]); w=np.array([max(58,len(re.sub('（.*','',k))*13.5+14) for k in K]); hh=np.full(n,50.)
for it in range(2600):
    q=1-it/2600; x+=(x0-x)*.06; y+=(c0[L]-y)*.012*q
    for a,b,s in E: 
        d=y[b]-y[a]; y[a]+=d*.0009*q; y[b]-=d*.0009*q
    dx=x[:,None]-x[None]; dy=y[:,None]-y[None]; ox=(w[:,None]+w[None])/2+4-np.abs(dx); oy=(hh[:,None]+hh[None])/2+3-np.abs(dy); m=(ox>0)&(oy>0); np.fill_diagonal(m,False)
    if not m.any() and it>2000: break
    px=m&(ox*1.0<oy*1.5); sy=np.where(dy==0,np.sign(np.arange(n)[:,None]-np.arange(n)[None]),np.sign(dy)); x+=(np.where(px,np.sign(dx)*ox,0)).sum(1)*.22; y+=(np.where(m&~px,sy*oy,0)).sum(1)*.24
    y=np.clip(y,24,HH-24)
print('相叠',int(m.sum()/2),'横移最大',np.abs(x-x0).max(),x.min(),x.max())
ch=[[] for _ in K]; pa=[[] for _ in K]
for a,b,s in E: pa[a].append(b); ch[b].append(a)
def reach(i,G):
    s=set(); q=[i]
    while q:
        for j in G[q.pop()]:
            if j not in s: s.add(j); q.append(j)
    return len(s)
TH=[('躺下的维纳斯','克尼多斯的阿佛洛狄忒 美第奇的维纳斯 沉睡的维纳斯 乌尔比诺的维纳斯 镜前的维纳斯 裸体的玛哈 大宫女 奥林匹亚 森村泰昌的奥林匹亚','两千三百年，一个姿势。站着，躺下，闭眼，睁眼，翻身，最后换成一个男人。'),
('垂下来的胳膊','哀悼基督像 基督下葬 马拉之死 梅杜萨之筏 自由引导人民','米开朗基罗刻了一条没有力气的胳膊。此后三百年，画死人都用它。'),
('迈出的左脚','孟卡拉与王后 阿纳维索斯青年像 克里提俄斯少年 持矛者 奥古斯都像 大卫（米开朗基罗） 行走的人','从埃及迈出来，在希腊放松，在罗马穿上铠甲，在佛罗伦萨又脱掉，走到二十世纪，瘦得只剩骨头。'),
('佛的脸','观景殿的阿波罗 犍陀罗佛像 云冈大佛 鹿野苑说法佛 龙门卢舍那 婆罗浮屠 我们从哪里来 电视佛','佛像有五百年不敢画佛。等到画了，用的是阿波罗的脸。'),
('一座青卞山','潇湘图 鹊华秋色图 富春山居图 青卞隐居图 庐山高图 青弁图 搜尽奇峰打草稿','他们画山，多半是在画前人画的山。董源生前不算大名家，五百年后成了祖师。'),
('泼出来的墨','泼墨仙人 六柿图 破墨山水图 松林图 墨葡萄图 荷石水禽图 虾','这一路在中国被骂过“粗恶”，在日本成了国宝，绕一圈又回来。'),
('江户的雨','神奈川冲浪里 大桥骤雨 龟户梅屋铺 雨中大桥（仿广重） 开花的梅园（仿广重） 布道后的幻象 播种者（凡·高） 黑与金的夜曲 红磨坊的拉古吕 孩子洗澡','瓷器运到欧洲，拿旧画片塞箱子。拆箱的人看呆了。'),
('消失点的旅行','圣三位一体（马萨乔） 交钥匙 最后的晚餐 雅典学院 百骏图 神奈川冲浪里 星夜','佛罗伦萨墙上的一个钉子孔，一路走到北京和江户，再由江户回到法国南方。'),
('墙角的圣像','法尤姆木乃伊肖像 西奈的基督 弗拉基米尔圣母 圣三位一体（鲁布廖夫） 黑方块 白上之白 玛丽莲双联画','马列维奇把黑方块挂在供圣像的墙角。沃霍尔小时候每个礼拜天对着一墙圣像，长大了把玛丽莲印在金底上。'),
('镜子里还有人','阿尔诺芬尼夫妇像 宫娥 女神游乐厅的吧台 毕加索画宫娥','一面镜子，问的是同一句话：站在画外的那个人是谁？'),
('枪口','战争的恐怖 1808年5月3日 枪决马克西米连 格尔尼卡','枪手都没有脸。'),
('从苹果到格子','一篮苹果 圣维克多山 埃斯塔克的房子 藤椅静物 蒙德里安的格子 百老汇爵士乐','塞尚的桌子两边接不上，后面的人就顺着那条缝走了进去。'),
('一片蓝','元青花象耳瓶 代尔夫特蓝陶 神奈川冲浪里 雨中大桥（仿广重）','钴从波斯到景德镇，青花从景德镇到荷兰，普鲁士蓝从柏林到江户，再回到凡·高手里。')]
th=[]
for n0,l,t in TH:
    q=l.split(); [ix[i] for i in q]; th.append([n0,[ix[i] for i in q],t])
out=dict(W=WW+330,H=HH,L=[[n1,float(round(c)),float(round(b))] for (n1,_),c,b in zip(LN,c0,h)],n=[[k,int(W[k][2]),W[k][3],W[k][4],W[k][5],round(float(x[i]))+330,round(float(y[i])),W[k][7],W[k][1] if W[k][1]!='-' else '',reach(i,ch),reach(i,pa),pic.get(k,0)] for i,k in enumerate(K)],e=E,t=th)
open(S+'/assets/d-xiangkan.js','w',encoding='utf8').write('window.XK='+json.dumps(out,ensure_ascii=False,separators=(',',':')))
print(len(K),'件',len(E),'条','直接',sum(1-e[2] for e in E)); print(sorted([(o[9],o[0]) for o in out['n']])[-12:])
pd.DataFrame([[k,W[k][2],W[k][3],W[k][4],W[k][5],'；'.join(K[b]+('（同一路）' if s else '') for a,b,s in E if a==ix[k]),W[k][7]] for k in K],columns=['名称','年代','作者','地','类','看过','说明']).to_csv(S+'/data/mingzuo.csv',index=False)
