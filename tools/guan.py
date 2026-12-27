"""把五馆藏品并成一张表：年代、地方、门类、怎么来的、哪年入馆"""
import pandas as pd, numpy as np, re, json, glob, os, sys
B=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
R=B+'raw/'; os.makedirs(B+'work',exist_ok=True); os.chdir(B+'work')
REG=[ # 次序即优先级
('KR',r'korea|joseon|goryeo'),('CN',r'chin(a|ese)|tibet|mongol(?!.*mughal)|\bqing\b|\bming\b|hong kong|taiwan'),('JP',r'japan|okinawa|ryukyu|\bainu\b'),
('OC',r'papua|asmat|oceania|new guinea|maori|new zealand|hawai|polynesi|melanesi|micronesi|solomon isl|vanuatu|australia|fiji|marquesas|easter island|rapa nui|samoa|tonga|new ireland|new britain|abelam|iatmul|kiribati|cook isl|new caledonia|admiralty|sepik|\bsawos\b|trobriand|massim'),
('SE',r'indonesia|java|sumatra|bali(nese)?\b|thai|siam|cambodia|khmer|vietnam|burm|myanmar|philippin|malay|borneo|laos|\blao\b|singapore|batak|dayak|cham\b|timor|filipin'),
('SA',r'\bindia\b|indian(?!a|apolis)|(?<!american )\bindian\b|mughal|gandhara|pakistan|nepal|sri lanka|ceylon|bangladesh|kashmir|rajasthan|deccan|bengal|punjab|afghanistan|bhutan|himalaya|tamil'),
('EG0',r'coptic|byzantine egypt'),('BZ',r'byzant|constantinople'),
('EG',r'egypt|nubia|meroit|theban'),
('GR',r'greek|roman(?!ia|esque|y|ov)|etrusc|cypri|cyprus|minoan|mycen|cyclad|attic\b|helladic|corinthian|apulian|hellenist|villanov|south italian|campanian|lucanian|paestan|sicilian greek|east greek|laconian|boeotian|rhodian|greece|athens|euboean|chalcidian|italic|praenest'),
('WA',r'assyria|babylon|sumer|akkad|mesopotam|sasanian|parthian|achaemenid|elamite|hittite|hurrian|urart|phoenic|canaan|levant|anatolia|syro|luristan|south arabia|old assyrian|mitanni|phrygian|lydian|bactria|scythian|seleucid|amlash|iranian,? (iron|bronze)|palmyr|yemen|judaea|isin|neo-|proto-|caucas'),
('IR',r'iran|persia|qajar|safavid|timurid'),
('IS',r'islam|turk|ottoman|iraq|syria|arab|morocc|tunis|algeri|uzbek|turkmen|kazakh|azerbaijan|saudi|leban|palestin|israel|jordan|libya|fatimid|mamluk|abbasid|umayyad|seljuq|berber|kuwait|armeni|georgia[n]?\b(?!.*(savannah|atlanta|united))'),
('LA',r'mexic|peru|andean|\binca\b|moche|chim[uú]|nas?ca\b|nazca|paracas|wari\b|tiwanaku|chancay|colombia|ecuador|bolivia|brazil|argentin|chile|venezuela|cuba|puerto ric|guatemal|costa ric|panama|hondura|salvador|nicaragua|maya\b|aztec|mexica\b|olmec|veracruz|teotihuac|zapotec|mixtec|colima|jalisco|nayarit|dominican|haiti|jamaica|urugua|paragua|taino|huastec|vic[uú]s|cupisnique|chav[ií]n|calima|tairona|sin[uú]\b|lambayeque|south america|central america|latin|guerrero|mezcala|ica\b|salinar|tolita|cocl[eé]|diqu[ií]s|trinidad|barbad|guyan|bahama|carib'),
('AF',r'africa|nigeri|benin|congo|mali\b|mali(an)?\b|ivorian|ivory coast|c[oô]te d|cameroon|ghana|asante|akan|yoruba|edo\b|kongo|luba|dogon|bamana|baule|senufo|liberia|sierra leone|guinea|gabon|fang\b|angola|chokwe|kenya|tanzania|ethiopia|eritrea|uganda|zimbabwe|mozambi|zambia|senegal|togo|burkina|sudan|madagascar|malagasy|zulu|igbo|hausa|kuba\b|songye|hemba|lega|mende|dan\b|guro|bwa\b|mossi|rwanda|somali|malawi|botswana|namibia|ndebele|fon\b|ewe\b|fante|bamum|bamileke|kota\b|punu|pende|yaka|suku|mangbetu|beninese|congolese'),
('NA',r'america|united states|\busa\b|u\.s\.|canad|native|navajo|pueblo|hopi|zuni|lakota|sioux|cheyenne|apache|haida|tlingit|kwakwak|inuit|eskimo|yup.?ik|ojibw|iroquois|mississippian|new york|boston|philadelph|pennsylv|massachus|connecticut|california|chicago|ohio|puebloan|crow\b|cherokee|creek|seminole|pomo|hupa|washoe|tsimshian|minnesota|virginia|new england|minneapolis|shaker|delaware|menominee|dakota|anishinaabe|potawatomi|acoma|cochiti|santa clara|san ildefonso|nuu-chah|chilkat|plains|gullah'),
('UK',r'brit(ish|ain)|engl|scot|irish|ireland|wales|welsh|united kingdom|\buk\b|london|staffordshire|anglo|worcester|chelsea|wedgwood|celtic'),
('NL',r'dutch|netherl|flem|fland|belgi|holland|antwerp|brussels|amsterdam|haarlem|delft|bruges|ghent|utrecht|mosan|south netherl|luxemb|burgundian neth'),
('FR',r'fr[ae]nch|france|paris|s[eè]vres|limoges|lyon\b|frank(ish)?\b|merovingian|burgund|rouen|norman|gaul|proven[cç]|troyes|langued'),
('IT',r'ital|venet|venice|venetian|florent|florence|\brome\b|milan|siena|sienese|bologn|naples|neapol|genoa|genoese|tuscan|umbria|lombard|sicil|urbino|faenza|verona|padua|ferrar|langobard|deruta|gubbio|murano|piedmont|mantua|perugia|parma'),
('IB',r'spain|spanish|portug|catalan|castil|arag[oó]n|valencia|hispano|seville|barcelona|iberia|visigoth|toledo|madrid'),
('DE',r'german|austria|vienna|viennese|swiss|switz|bohemia|czech|meissen|prussia|bavaria|nuremberg|augsburg|hungar|silesia|saxon|cologne|dresden|berlin|munich|rhenish|rhine|moravia|slovak|swabia|tyrol|alsac|strasbourg|frankfurt|basel|zurich|alem|upper rhin|liechten|thuring|w[uü]rtt|franconia|hallstatt|solingen|passau'),
('EE',r'russia|poland|polish|ukrain|swed|norw|dan(ish)?\b|denmark|finn|finland|iceland|romania|bulgar|serb|croat|yugoslav|latvia|lithuan|eston|sloven|scandinav|norse|viking|belarus|soviet|bosnia|macedon|albania|balkan|ge?orgian|baltic|moldov|kosov|avar|ostrogoth|gepid|goth(ic)?\b'),
('EU',r'europe|western|medieval|gothic|romanesque|migration|barbar|celt|jewish'),
]
REGc=[(k,re.compile(p,re.I)) for k,p in REG]
_c={}
def reg1(s):
    if not isinstance(s,str) or not s.strip(' |()'): return ''
    if s in _c: return _c[s]
    t=re.sub(r'(possibly|probably|for (the )?\w+ market|or \w+$|born [\w ]+|export.*)','',s,flags=re.I)
    t=re.sub(r'american indian','native',t,flags=re.I)
    r=''
    head=re.split(r'[|;(]|, (?=\d)',t.strip(' |('))[0] if t.strip(' |(') else ''
    for part in (head,t):
        for k,p in REGc:
            if p.search(part): r=k;break
        if r: break
    _c[s]=r; return r
def regs(*cols):
    out=pd.Series('',index=cols[0].index,dtype=object)
    for c in cols:
        u={x:reg1(x) for x in c.dropna().unique()}
        v=c.map(u).fillna(''); out=out.where(out!='',v)
    return out
TYP=[('ph',r'photo|negative|daguerreo|stereo|carte-de-visite|tintype|albumen|gelatin silver'),
('pt',r'painting|hanging scroll|handscroll|album leaf|oil on canvas|miniature|fresco|icon\b|tempera|paintings'),
('bk',r'book|codex|codices|manuscript|volume|periodical|notebook|portfolio|album|papyr|leaf|leaves|autograph|correspondence'),
('pr',r'print|poster|lithograph|etching|woodcut|engraving|woodblock|multiple|ephemera|baseball|wallpaper'),
('dr',r'drawing|work on paper|index of american design|calligraph|rubbing|collage|watercolo|sketch|ostrac'),
('vi',r'video|film|audio|media|performance|digital|installation|software'),
('tx',r'textile|lace|costume|garment|embroider|velvet|dress|ensemble|hat\b|shoe|bonnet|coat|robe|fan\b|fans\b|rug|carpet|tapestr|suit|gown|kimono|jacket|cape|shawl|waistcoat|gloves|purse|bag\b|quilt|sampler|weaving|apparel|parasol|stocking|boots|slippers|cap\b|apron|corset|petticoat|blouse|skirt|sweater|silk|cotton|wool|linen|piece$|trimming|clothing|accessories|basket'),
('ar',r'\barms\b|armor|sword|dagger|firearm|helmet|tsuba|kozuka|shafted|knife|arrow|pistol|gun\b|archery|equestrian|shield|spear|axe'),
('ce',r'ceramic|vase|terracotta|porcelain|pottery|faience|earthenware|stoneware|kylix|krater|amphora|lekythos|tile|stucco|clay|ostrakon|lamp|majolica|maiolica|skyphos|hydria|jug|bowl|dish|jar|plate$|teapot|tableware|oinochoe|cup$'),
('gl',r'glass|enamel|mosaic'),
('sc',r'sculpt|statue|statuette|bust|relief|stone|figure|figurine|bronzes?$|mask|head|plaster|funerary|stela|shabti|ushabti|bronze|capital|architectural element|installation'),
('mt',r'metal|silver|gold|jewel|coin|medal|brass|iron|pewter|copper|watch|clock|horolog|tin|seal|ornament|ring|bracelet|necklace|earring|amulet|scarab|bead|gem|jade|ivory|ivories|bone|lapidary|cameo|hardstone|cylinder|weight|mirror|key|spoon|snuff|buckle|pin$|netsuke|lapidary|button'),
('wd',r'furniture|wood|lacquer|chair|table|cabinet|frame|musical|instrument|chordo|aeroph|membran|idioph|inro|box|leather|horn|shell'),
('ad',r'architect|design|mies|frank lloyd|technical'),
]
TYPc=[(k,re.compile(p,re.I)) for k,p in TYP]; _t={}
def typ1(s):
    if not isinstance(s,str): return ''
    if s in _t: return _t[s]
    r=''
    for k,p in TYPc:
        if p.search(s): r=k;break
    _t[s]=r; return r
def typs(*cols):
    out=pd.Series('',index=cols[0].index,dtype=object)
    for c in cols: out=out.where(out!='',c.map(typ1).fillna(''))
    return out
def how1(s):
    if not isinstance(s,str): return 'q'
    t=s.lower()
    if re.search(r'bequest|estate',t): return 'b'
    if re.search(r'gift|giv|donat|presented|anonymous|museum collection|corcoran|promised|in honor|in memory|courtesy',t) and not re.search(r'(purchase.*(gift|bequest)|gifts? fund|by exchange)',t): return 'g'
    if re.search(r'fund|purchase|excavat|exchange|acquired|committee|endowment|income|commission',t): return 'p'
    if re.search(r'collection',t): return 'g'
    return 'q'
num=lambda s: pd.to_numeric(s,errors='coerce')
def parse_date(s):
    """返回 (起,止)"""
    if not isinstance(s,str): return None
    t=s.lower().replace('–','-').replace('—','-').replace(' to ','-')
    bc=bool(re.search(r'b\.?\s?c',t)); 
    m=re.findall(r'(\d{1,2})(?:st|nd|rd|th)(?:\s*(?:-|/|or|and)\s*(\d{1,2})(?:st|nd|rd|th))?\s*(?:centur|c\.)',t)
    if m:
        a=int(m[0][0]); b=int(m[0][1] or m[-1][0] if len(m)>0 else a); b=int(b)
        if bc: return (-a*100,-(b-1)*100) if a>=b else (-a*100,(b)*100)
        lo,hi=(a-1)*100,b*100
        if a==b or not m[0][1]:
            if 'early' in t or 'first half' in t or '1st half' in t: hi=lo+50
            if 'late' in t or 'second half' in t or '2nd half' in t: lo=hi-50
            if re.search(r'\bmid',t): lo,hi=(a-1)*100+30,(a-1)*100+70
        return lo,hi
    m=re.findall(r'(\d{3,4})(?:s\b)?(?:\s*-\s*(\d{1,4}))?',t.replace(',',''))
    if m:
        a=int(m[0][0]); b=m[0][1]
        if b: b=int(b) if len(b)>2 or bc else a//100*100+int(b)
        else: b=int(m[-1][0]) if len(m)>1 else (a+9 if re.search(r'\d{3}0s',t) else a)
        if bc: return (-max(a,b),-min(a,b))
        return min(a,b),max(a,b)
    m=re.findall(r'(\d{1,3})\s*-\s*(\d{1,3})',t)
    if m and bc: return -int(m[0][0]),-int(m[0][1])
    return None
def fin(d,n):
    d['guan']=n; return d[['guan','id','t','a','d','y0','y1','reg','typ','how','acq','img','credit','dim','med','cls']]
def met():
    m=pd.read_pickle(R+'met.pkl'); d=pd.DataFrame(index=m.index)
    d['id']=m['Object ID']; d['t']=m['Title'].fillna(m['Object Name']); d['a']=m['Artist Display Name'].fillna('').str.split('|').str[0]; d['d']=m['Object Date']
    d['y0']=num(m['Object Begin Date']); d['y1']=num(m['Object End Date'])
    pic=m.Department.isin(['Drawings and Prints','Photographs','Modern and Contemporary Art','European Paintings','Robert Lehman Collection','The Libraries'])
    r=regs(m['Culture'],m['Country'],m['Artist Nationality']); r2=regs(m['Artist Nationality'],m['Culture'],m['Country'])
    r=r.where(~pic,r2)
    dep=m.Department
    r=r.where(dep!='Egyptian Art','EG'); r=r.where(~((dep=='Greek and Roman Art')&(~r.isin(['GR','BZ']))),'GR'); r=r.where(dep!='Ancient West Asian Art','WA')
    isl=dep=='Islamic Art'; r=r.where(~(isl&~r.isin(['SA'])),'IS')
    r=r.where(~((r=='')&(dep=='The American Wing')),'NA'); r=r.where(~((r=='')&dep.isin(['European Paintings','European Sculpture and Decorative Arts','Medieval Art','The Cloisters'])),'EU')
    d['reg']=r
    d['typ']=typs(m['Classification'],m['Object Name'],m['Medium']); d['cls']=m['Classification']
    d.loc[dep=='Costume Institute','typ']='tx'; d.loc[dep=='Arms and Armor','typ']='ar'; d.loc[dep=='Musical Instruments','typ']='wd'
    d.loc[(dep=='European Paintings'),'typ']='pt'; d.loc[(dep=='Photographs')&(d.typ!='bk'),'typ']='ph'
    d['how']=m['Credit Line'].map(how1); d['acq']=num(m['AccessionYear'].str[:4]); d['img']=''; d['credit']=m['Credit Line']; d['dim']=m['Dimensions']; d['med']=m['Medium']
    return fin(d,'met')
def moma():
    m=pd.read_pickle(R+'moma.pkl'); d=pd.DataFrame(index=m.index)
    d['id']=m['ObjectID']; d['t']=m.Title; d['a']=m.Artist; d['d']=m.Date
    p=m.Date.map(parse_date); d['y0']=p.map(lambda x:x[0] if x else np.nan); d['y1']=p.map(lambda x:x[1] if x else np.nan)
    b=num(m.BeginDate.str.extract(r'\((\d{4})\)')[0]); d['y0']=d.y0.fillna(b+25); d['y1']=d.y1.fillna(b+55)
    d['reg']=regs(m.Nationality); d['typ']=typs(m.Classification,m.Medium,m.Department); d['cls']=m.Classification
    d.loc[m.Classification.isin(['Mies van der Rohe Archive','Frank Lloyd Wright Archive','Architecture','Design']),'typ']='ad'
    d['how']=m.CreditLine.map(how1); d['acq']=num(m.DateAcquired.str[:4]); d['acq']=d.acq.fillna(num(m.AccessionNumber.str.extract(r'\.(19\d\d|20\d\d)')[0]))
    d['img']=''; d['credit']=m.CreditLine; d['dim']=m['Height (cm)'].fillna('')+'|'+m['Width (cm)'].fillna(''); d['med']=m.Medium
    return fin(d,'moma')
def nga():
    m=pd.read_pickle(R+'nga.pkl'); oc=pd.read_csv(R+'csv/nga-objects_constituents.csv',dtype=str,low_memory=False); co=pd.read_csv(R+'csv/nga-constituents.csv',dtype=str,low_memory=False)
    oc=oc[oc.roletype=='artist'].copy(); oc['o']=num(oc.displayorder); oc=oc.sort_values(['objectid','o']).drop_duplicates('objectid').merge(co[['constituentid','nationality','visualbrowsernationality']],on='constituentid',how='left').set_index('objectid')
    im=pd.read_csv(R+'csv/nga-published_images.csv',dtype=str,usecols=['uuid','viewtype','depictstmsobjectid','openaccess','width','height'],low_memory=False); im=im[im.viewtype=='primary'].drop_duplicates('depictstmsobjectid').set_index('depictstmsobjectid')
    d=pd.DataFrame(index=m.index); d['id']=m.objectid; d['t']=m.title; d['a']=m.attribution; d['d']=m.displaydate
    d['y0']=num(m.beginyear); d['y1']=num(m.endyear)
    d['reg']=regs(m.objectid.map(oc.nationality),m.objectid.map(oc.visualbrowsernationality)); d['typ']=typs(m.classification,m.medium); d['cls']=m.classification
    d.loc[m.classification=='Index of American Design','typ']='dr'
    d['how']=m.creditline.map(how1); d['acq']=num(m.accessionnum.str[:4]); d['img']=m.objectid.map(im.uuid).where(m.objectid.map(im.openaccess)=='1','').fillna(''); d['credit']=m.creditline; d['dim']=m.dimensions; d['med']=m.medium
    return fin(d,'nga')
def cma():
    m=pd.read_pickle(R+'cma.pkl'); d=pd.DataFrame(index=m.index); d['id']=m.accession_number; d['t']=m.title; d['a']=m.creators.fillna('').str.replace(r'\s*\(.*','',regex=True); d['d']=m.creation_date
    d['y0']=num(m.creation_date_earliest); d['y1']=num(m.creation_date_latest)
    d['reg']=regs(m.culture,m.creators); dep=m.department
    d.loc[(dep=='Islamic Art')&(d.reg!='SA'),'reg']='IS'; d.loc[(dep=='Greek and Roman Art'),'reg']='GR'
    d['typ']=typs(m.type,m.technique); d['cls']=m.type; d['how']=m.creditline.map(how1); d['acq']=num(m.accession_number.str.extract(r'^(\d{4})\.')[0]); d['img']=m.image_web.fillna('').where(m.share_license_status=='CC0',''); d['credit']=m.creditline; d['dim']=m.measurements; d['med']=m.technique
    return fin(d,'cma')
def mia():
    P=R+'mia.pkl'
    if not os.path.exists(P):
        L=[]
        for f in glob.glob(R+'mia/objects/*/*.json'):
            try: o=json.load(open(f,encoding='utf8'))
            except Exception: continue
            if not isinstance(o,dict) or 'title' not in o: continue
            L.append({k:o.get(k) for k in ['id','title','artist','dated','country','culture','nationality','classification','object_name','medium','accession_number','creditline','dimension','style','rights_type','image','department','continent']})
        pd.DataFrame(L).to_pickle(P)
    m=pd.read_pickle(P); d=pd.DataFrame(index=m.index); d['id']=m.id.astype(str).str.extract(r'(\d+)$')[0]; d['t']=m.title; d['a']=m.artist.fillna('').str.replace(r'^(artist|designer|photographer|maker|manufacturer|printmaker|architect|attributed to|author)[^:]*:\s*','',flags=re.I,regex=True).str.split(';').str[0]; d['d']=m.dated
    p=m.dated.map(parse_date); q=m['style'].map(parse_date); d['y0']=p.map(lambda x:x[0] if x else np.nan).fillna(q.map(lambda x:x[0] if x else np.nan)); d['y1']=p.map(lambda x:x[1] if x else np.nan).fillna(q.map(lambda x:x[1] if x else np.nan))
    s=lambda c:m[c].where(m[c].map(lambda x:isinstance(x,str)))
    d['reg']=regs(s('country'),s('culture'),s('nationality'),s('continent')); d['typ']=typs(s('classification'),s('object_name'),s('medium')); d['cls']=s('classification')
    d['how']=s('creditline').map(how1); ac=s('accession_number').fillna(''); y=num(ac.str.extract(r'^(?:L|MIN)?(\d{4})\.')[0]); y2=num(ac.str.extract(r'^(\d{2})\.')[0]); d['acq']=y.where(y.between(1900,2026)).fillna(y2.map(lambda v:1900+v if v>=10 else np.nan)); 
    d['img']=np.where((m.image=='valid')&(m.rights_type.astype(str).str.contains('Public Domain|No Copyright')),'1',''); d['credit']=s('creditline'); d['dim']=s('dimension'); d['med']=s('medium')
    return fin(d,'mia').drop_duplicates('id')
if __name__=='__main__':
    D=pd.concat([f() for f in (met,moma,nga,cma,mia)],ignore_index=True)
    sw=D.y0>D.y1; D.loc[sw,['y0','y1']]=D.loc[sw,['y1','y0']].values
    D.to_pickle('quan0.pkl'); print(len(D)); print(D.guan.value_counts())
    print('无年代',D.y0.isna().groupby(D.guan).sum().to_dict(),'无地方',(D.reg=='').groupby(D.guan).sum().to_dict(),'无门类',(D.typ=='').groupby(D.guan).sum().to_dict(),'无入馆年',D.acq.isna().groupby(D.guan).sum().to_dict())
    print(D.reg.value_counts().to_dict()); print(D.typ.value_counts().to_dict()); print(D.how.value_counts().to_dict())
