"""座次页的数据：中国画史六个时代，现代艺术博物馆七个时段，各取前二十名"""
import json,math,os,csv,pandas as pd
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z=json.load(open(os.path.dirname(S)+'/work/zuoci.json'))
P=Z['p']; T=Z['t']; G=[('六朝隋唐',0,907),('五代北宋',908,1127),('南宋与元',1128,1368),('明',1369,1644),('清前期',1645,1745),('清后期',1746,1911)]
bad={'绘事备考'}
A=dict(g=[],p=[[n,e] for n,e,_ in P],t=[])
for t,a,y,L,r in T: A['t'].append([t,a,y,L,sum(r),[[i,v] for i,v in enumerate(r) if v]])
for g,a,b in G:
    sc=[0.]*len(P); w=0; bk=[]
    for t,_,y,L,r in T:
        s=sum(r)
        if a<=y<=b and s>=20:
            k=math.sqrt(min(s,2000)); w+=k; bk.append(t)
            for i,v in enumerate(r): sc[i]+=k*v/s
    o=sorted([i for i in range(len(P)) if sc[i]>0],key=lambda i:-sc[i]); A['g'].append([g,f'{len(bk)}部书',[[i,round(sc[i]/w*100,2)] for i in o]]); print(g,len(bk),[P[i][0] for i in o[:20]])
E=pd.read_csv(os.path.dirname(S)+'/raw/csv/moma-exh.csv',encoding='latin1',dtype=str); E=E[(E.ExhibitionRole=='Artist')&(E.ConstituentType=='Individual')].copy()
E['y']=pd.to_datetime(E.ExhibitionBeginDate,errors='coerce').dt.year; E=E.dropna(subset=['y']).drop_duplicates(['ExhibitionID','ConstituentID'])
ZH=dict(x.split('|') for x in '''Alberto Giacometti|贾科梅蒂
Alexander Calder|考尔德
Amedeo Modigliani|莫迪利亚尼
André Derain|德兰
André Dunoyer de Segonzac|塞贡扎克
André Masson|马松
Andy Warhol|沃霍尔
Ben Shahn|本·沙恩
Bruce Nauman|瑙曼
Charles Burchfield|伯奇菲尔德
Charles Demuth|德穆斯
Charles Eames|伊姆斯
Charles Sheeler|希勒
Claes Oldenburg|奥登堡
Claude Monet|莫奈
Constantin Brancusi|布朗库西
Cy Twombly|通布利
David Hockney|霍克尼
Diego Rivera|里维拉
Edward Hopper|霍珀
Ellsworth Kelly|凯利
Emil Nolde|诺尔德
Erich Heckel|黑克尔
Ernst Ludwig Kirchner|基希纳
Fernand Léger|莱热
Francesco Clemente|克莱门特
Frank Stella|斯特拉
Gaston Lachaise|拉谢兹
George Grosz|格罗斯
Georges Braque|布拉克
Georges Rouault|鲁奥
Georges-Pierre Seurat|修拉
Giorgio de Chirico|基里科
Helen Frankenthaler|弗兰肯塞勒
Henri Matisse|马蒂斯
Henri Rousseau|卢梭
Henri de Toulouse-Lautrec|劳特雷克
Henry Moore|亨利·摩尔
Hilaire-Germain-Edgar Degas|德加
Jackson Pollock|波洛克
Jacques Lipchitz|利普希茨
James Rosenquist|罗森奎斯特
Jasper Johns|约翰斯
Jean (Hans) Arp|阿尔普
Jean Dubuffet|杜布菲
Jim Dine|吉姆·戴恩
Joan Miró|米罗
Joseph Beuys|博伊斯
José Clemente Orozco|奥罗斯科
Juan Gris|格里斯
Jules Pascin|帕森
Lee Bontecou|邦特库
Leonard Baskin|巴斯金
László Moholy-Nagy|莫霍利-纳吉
Man Ray|曼·雷
Marc Chagall|夏加尔
Max Beckmann|贝克曼
Max Ernst|恩斯特
Max Weber|马克斯·韦伯
Odilon Redon|雷东
Otto Dix|迪克斯
Pablo Picasso|毕加索
Paul Cézanne|塞尚
Paul Gauguin|高更
Paul Klee|克利
Pierre Bonnard|勃纳尔
Piet Mondrian|蒙德里安
Raoul Dufy|杜菲
Reg Butler|巴特勒
René Magritte|马格里特
Richard Serra|塞拉
Robert Indiana|印第安纳
Robert Morris|莫里斯
Robert Motherwell|马瑟韦尔
Robert Rauschenberg|劳申伯格
Roy Lichtenstein|利希滕斯坦
Salvador Dalí|达利
Sol LeWitt|勒维特
Stuart Davis|戴维斯
Susan Rothenberg|罗滕伯格
Umberto Boccioni|波丘尼
Vasily Kandinsky|康定斯基
Vincent van Gogh|凡·高
Willem de Kooning|德库宁
William Gropper|格罗珀
William Zorach|佐拉赫
Édouard Vuillard|维亚尔
Aristide Maillol|马约尔
Auguste Rodin|罗丹
Pierre-Auguste Renoir|雷诺阿'''.split('\n'))
B=[1929,1937,1945,1953,1961,1969,1977,1990]; NA={}; M=dict(g=[],p=[],t=[])
bio=E.drop_duplicates('DisplayName').set_index('DisplayName')
def pid(n):
    if n not in NA:
        NA[n]=len(M['p']); b=bio.loc[n]; M['p'].append([ZH.get(n,n),n,str(b.Nationality or ''),int(b.ConstituentBeginDate) if str(b.ConstituentBeginDate).isdigit() else 0,(b.Gender or '')[:1].upper() if isinstance(b.Gender,str) else ''])
    return NA[n]
for a,b in zip(B,B[1:]):
    g=E[(E.y>=a)&(E.y<b)]; n=g.ExhibitionID.nunique(); c=g.DisplayName.value_counts(); c=c[c>=max(6,c.iloc[34])]; miss=[x for x in c.index[:20] if x not in ZH]; print(a,b,n,'缺译',miss)
    M['g'].append([f'{a}–{str(b-1)[2:]}',f'{n}场展览',[[pid(x),int(v)] for x,v in c.items()]])
yr=E[E.DisplayName.isin(NA)].groupby(['DisplayName','y']).size(); M['y']={NA[n]:[[int(y),int(v)] for y,v in yr[n].items()] for n in NA}
f=E.groupby((E.y//5*5).astype(int)).Gender.value_counts(normalize=False).unstack(fill_value=0); M['w']=[[int(y),int(r.get('Female',0)),int(r.get('Male',0)+r.get('male',0))] for y,r in f.iterrows()]; print(M['w'])
open(S+'/assets/d-zuoci.js','w',encoding='utf8').write('window.ZC='+json.dumps(dict(a=A,b=M),ensure_ascii=False,separators=(',',':')))
w=csv.writer(open(S+'/data/zuoci.csv','w',newline='',encoding='utf8')); w.writerow(['书','作者','成书约','全书字数']+[p[0] for p in P])
for t,a,y,L,r in T: w.writerow([t,a,y,L]+r)
