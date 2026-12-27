"""御府页的数据：逐轴的题目、画家小传（原文，转成简体）、今天还对得上的"""
import json,re,os,sys,collections,opencc
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.system(f'python3 {S}/tools/xuanhe.py {S}/data/xuanhe-huapu.txt /tmp/xh.json >/dev/null'); L=json.load(open('/tmp/xh.json')); C=opencc.OpenCC('t2s')
V=dict(zip('髙徳毎闗寳寛瓌挍栁晩槩畧顔絶荘昻陜浄乗録盖鴈歴疎穪碁滉苖骎逰歳犇蓺藂嵓廏鬬懐娯纎胷熈濵凖黙榖勲斲荅缾増蘂籹痩壊鬛舎廸冨墪飬効隲陁諌埀筭巻俛曽冦寜騘倐怳髪冝蠧聴蕚墖欵簮纒亷戞鳯様頥湥刋晳窻玅壻竢鼔僣覩黒厐莭飜厯靑暦袐揜牕鍜渔驝鵰賛桞逺嵒嵓囘賔凢','高德每关宝宽瑰校柳晚概略颜绝庄昂陕净乘录盖雁历疏称棋滉苗骎游岁奔艺丛岩厩斗怀娱纤胸熙滨准默谷勋斫答瓶增蕊妆瘦坏鬣舍迪富墩养效骘陀谏垂算卷俯曾寇宁骢倏恍发宜蠹听萼塔款簪缠廉戛凤样颐深刊皙窗妙婿俟鼓僭睹黑庞节翻历青历秘掩窗锻渔驼雕赞柳远岩岩回宾凡'))
FX=[('{氵束力鸟}','鶒'),('{氵鶒}','鶒'),('{卄拂}','拂'),('{竹聊}','聊'),('{马－灬中}','马'),('㶉','鸂')]
def z(s):
    for a,b in FX: s=s.replace(a,b)
    s=''.join(V.get(c,c) for c in s); s=C.convert(s.replace('寀','@@')).replace('@@','寀'); return s.replace('颕','颖').replace('迭嶂','叠嶂').replace('名益着','名益著').replace('袁，河南','袁嶬，河南')
NM={'关仝':'关仝','闗仝':'关仝','董元':'董源','僧贯休':'贯休','僧传古':'传古','僧梦休':'梦休','僧居宁':'居宁','赵嵓':'赵岩','赵岩':'赵岩','道士徐':'徐知常','刁光':'刁光胤','滕昌佑':'滕昌祐','胡瑰':'胡瓌','袁':'袁嶬','杜子瑰':'杜子瓌','滕王李元婴':'滕王李元婴'}
P=[]
for p in L:
    n=z(p['n']); 
    if n.startswith('卷'): continue
    m=p['m'] or ''
    if p['c'] is None:
        t=p['b']; k={'罗存':(2,'秋江归骑图一，雪霁归舟图一'),'刘永年':(36,'花鸭图四，家鹅图三，写生家鹅图一，双鹅图五，鹰兔图一，角鹰图一，鹰图一，芦雁图四，写生龟图一，水墨双鸽图一，群鸡图一，卧乌图二，松鹘图一，水墨獾图一，柳穿鱼图一，牧放驴图一，秋兔图二，墨竹图二，写木星像一，寿鹿图一，茄菜图一')}[n]
        p['c']=k[0]; NU='零一二三四五六七八九'; p['l']=[[x[:-1],NU.index(x[-1])] for x in k[1].split('，')]; p['b']=re.split(r'(今御|秋江归骑|花鸭图)',t)[0]
    if n=='李仲宣': p['l']=p['l'][:3]
    l=[[re.sub(r'^一$','',z(a)),k] for a,k in p['l'] if a.strip() and not re.match(r'^[巻卷]',a)]
    s=sum(k for _,k in l); 
    if s<p['c']: l.append(['（电子本脱漏）',p['c']-s])
    P.append(dict(n=NM.get(n,n),m=z(m),c=p['c'],b=z(p['b'].strip()),l=l,s=s))
# 王晓另成一段
raw=open(S+'/data/xuanhe-huapu.txt',encoding='utf8').read(); i=raw.index('◎王晓'); b=raw[i+3:raw.index('今御府所藏一',i)].strip()
j=[k for k,p in enumerate(P) if p['n']=='刘常'][0]; P.insert(j,dict(n='王晓',m='花鸟',c=1,b=z(b),l=[['噪雀图',1]],s=1))
for p in P:
    if p['m'] in('王晓',''): p['m']='花鸟'
ORD=['道释','人物','宫室','番族','龙鱼','山水','畜兽','花鸟','墨竹','蔬果']; print(collections.Counter(p['m'] for p in P)); assert all(p['m'] in ORD for p in P)
ix={p['n']:p for p in P}; E=[]
for l in open(S+'/data/xuanhe-cun.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    a=l.rstrip('\n').split('|'); p=ix.get(a[0]); 
    if not p: print('无此人',a[0],[x for x in ix if x[0]==a[0][0]]); continue
    k=[i for i,(t,*_) in enumerate(p['l']) if t==a[1] or t==z(a[1])]
    if not k: print('无此题',a[:2],[t for t,*_ in p['l'] if t[:1]==a[1][:1]]); continue
    p['l'][k[0]].append([a[2],a[3],a[4]]); E.append(a)
print(len(P),'人',sum(p['c'] for p in P),'轴；对得上',len(E))
# 题材
W=collections.Counter()
for p in P:
    for t,k,*_ in p['l']:
        for w in ['罗汉','菩萨','观音','天王','佛','真君','牡丹','芙蓉','海棠','竹','梅','荷','雪','寒林','秋','春','夏','冬','牛','马','鹤','鹰','鹭','雁','猿','猫','兔','鱼','龙','士女','渔','楼','钟馗','孔雀','鹅','鸡']:
            if w in t: W[w]+=k
print(W.most_common(40))
json.dump(dict(m=ORD,p=[[p['n'],ORD.index(p['m']),p['c'],p['b'],p['l'],p['s']] for p in sorted(P,key=lambda p:ORD.index(p['m']))]),open('/tmp/yf.json','w'),ensure_ascii=False,separators=(',',':'))
open(S+'/assets/d-yufu.js','w',encoding='utf8').write('window.YF='+open('/tmp/yf.json').read())
import csv
w=csv.writer(open(S+'/data/xuanhe.csv','w',newline='',encoding='utf8')); w.writerow(['门','画家','御府所藏','题目','轴数','今名','现藏','说明'])
for p in P:
    for t,k,*e in p['l']: w.writerow([p['m'],p['n'],p['c'],t,k]+(e[0] if e else ['','','']))
