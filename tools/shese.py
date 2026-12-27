"""颜料表 -> 页面数据"""
import json,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=[]
for l in open(S+'/data/yanliao.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    c=l.rstrip('\n').split('|'); assert len(c)==9,l
    f=lambda a,b:None if c[a]=='0' else [int(c[a]),int(c[b]) if c[b] else 2027]
    L.append([c[0],'#'+c[1],f(2,3),f(4,5),c[6],1 if c[7] else 0,c[8]])
P=[['vermeer','持天平的女人',1664,'维米尔','E','桌布和外衣，底下都是天然群青。他欠着面包店的钱，还是用最贵的蓝。'],['feast','诸神之宴',1520,'贝利尼、提香','E','威尼斯是颜料进欧洲的码头，这幅画几乎用遍了码头上有的颜色。有人顶着、有人捧着的几只大碗，是中国来的青花。'],['parasol','撑阳伞的女人',1875,'莫奈','E','那时画家手里已经有锡管装的钴蓝、铬绿、锌白，可以走到草地上去画。'],['wave','神奈川冲浪里',1831,'葛饰北斋','C','浪的蓝是普鲁士蓝，几年前才大批进了日本。把年份拨到1700年以前，浪就要换一种蓝。'],['vangogh','自画像',1889,'凡·高','E','圣雷米疗养院里画的。凡·高用的红常常褪色，这片蓝底当年也许更偏紫。'],['wheat','奥维尔的绿麦田',1890,'凡·高','E','死前一两个月。没有翡翠绿和铬黄，这片田画不出来。'],['alba','阿尔巴圣母',1510,'拉斐尔','E','圣母的袍子，合同上通常写明要用哪一等的群青。'],['byzantine','宝座上的圣母子',1260,'拜占庭画家','E','金是真金，蓝是石头，红是水银。'],['laocoon','拉奥孔',1612,'格列柯','E','他一辈子只画过这一回希腊神话，背景却是托莱多。'],['irises','燕子花图屏风',1730,'渡边始兴','C','石青、石绿、金箔，三样东西。换到哪一年都差不多，因为它本来就只用石头。'],['tutinama','披着虎皮的驴',1560,'巴萨万','E','莫卧儿的画坊，印度的靛青和阿富汗的青金石都在手边。'],['qingbian','青弁图',1617,'董其昌','C','只用墨。把年份拨到史前，它也还是它。'],['yunshan','云山图',1130,'米友仁','C','墨，加一点点青和白。'],['ohashi','大桥骤雨',1857,'歌川广重','C','河水那一抹由深到浅的蓝，也是普鲁士蓝。']]
open(S+'/assets/d-shese.js','w',encoding='utf8').write('window.SS='+json.dumps(dict(l=L,p=P),ensure_ascii=False,separators=(',',':'))); print(len(L),len(P))
# 双击打开（file://）时浏览器不许读本地图片的像素，另备一份写在脚本里的图
import base64
open(S+'/assets/d-tu.js','w').write('window.SSI='+json.dumps({p[0]:'data:image/jpeg;base64,'+base64.b64encode(open(f'{S}/assets/tu/{p[0]}.jpg','rb').read()).decode() for p in P}))
