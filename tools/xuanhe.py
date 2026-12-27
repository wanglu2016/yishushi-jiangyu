"""从《宣和画谱》电子本逐轴取出：门、画家、时代、御府所藏件数、题目"""
import re,json,sys
S=open(sys.argv[1],encoding='utf8').read()
CN={c:i for i,c in enumerate('〇一二三四五六七八九')}; CN['两']=2
def num(s):
    s=s.replace('有','').replace('又','').replace('廿','二十').replace('卅','三十'); 
    t=0;u=0
    for c in s:
        if c in CN: u=CN[c]
        elif c=='十': t+=(u or 1)*10;u=0
        elif c=='百': t+=(u or 1)*100;u=0
        else: return None
    return t+u
men=None; out=[]; cur=None; juan=0
for l in S.split('\n'):
    l=l.strip('　 \r')
    if not l: continue
    m=re.match(r'^卷([一二三四五六七八九十]+)$',l)
    if m: juan=num(m.group(1)); continue
    if l[0]=='◎':
        t=l[1:]
        if '叙论' not in t: men=re.sub(r'[一二三四五六七八九十]+$','',t.split('（')[0]).strip(); men=men
        else: men0=t.replace('叙论','')
        cur=None; print('门',juan,t); continue
    if l[0]=='○':
        cur=dict(n=l[1:].strip(),m=men,j=juan,b='',c=None,l=[]); out.append(cur); continue
    if cur is None: continue
    m=re.search(r'(?:今|其)?御府所?藏(?:其画|其|画)?([一二三四五六七八九十百有又]+)[：:]?(.*)$',l)
    if m and cur['c'] is None:
        cur['b']+=l[:m.start()]; cur['c']=num(m.group(1)); cur['_raw']=m.group(2)
    elif cur['c'] is not None: cur['_raw']+=l
    else: cur['b']+=l
for p in out:
    raw=p.pop('_raw','') if p['c'] is not None else ''
    for x in re.split(r'[，。、；]',raw):
        x=x.strip()
        if not x: continue
        m=re.match(r'^(.*?)([一二三四五六七八九十百]+)$',x)
        k=num(m.group(2)) if m else None
        if m and k: p['l'].append([m.group(1),k])
        else: p['l'].append([x,1])
    p['s']=sum(k for _,k in p['l'])
print(len(out),'人', sum(p['c'] or 0 for p in out),'所记', sum(p['s'] for p in out),'题目合计')
for p in out:
    if p['c'] is None or p['c']!=p['s']: print(p['j'],p['m'],p['n'],p['c'],p['s'],'|',''.join(f'{a}{k}，' for a,k in p['l'])[-60:])
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
