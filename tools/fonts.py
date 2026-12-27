"""按页面实际用到的字裁剪字体。FONTS 指向放原字体的目录"""
import glob, os, subprocess, re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=os.environ.get('FONTS',os.path.dirname(R)+'/fonts')
rd=lambda ps:''.join(open(p,encoding='utf8').read() for p in ps)
s=rd(glob.glob(R+'/*.html')+glob.glob(R+'/assets/*.js')+glob.glob(R+'/assets/*.css'))
base=set(map(chr,range(32,127)))|set('·×−–—…、。，：；？！“”‘’（）《》〈〉「」％²³°÷→←↑↓éèêëàâäöüôîïçñáíóúÉÀÖÜŌōūāēī')
cs={c for c in s if ord(c)>31}|base
t='/tmp/yz.txt'; open(t,'w',encoding='utf8').write(''.join(sorted(cs)))
# 明体不收标点：它的标点居中，是繁体的规矩
t2='/tmp/yz2.txt'; open(t2,'w',encoding='utf8').write(''.join(sorted(cs-set('、。，：；？！…—“”‘’（）'))))
# 粗体只用在界面和展签上，御府的原文不用
ui=rd([p for p in glob.glob(R+'/*.html')+glob.glob(R+'/assets/*.js') if not p.endswith(('d-yufu.js','d-tu.js'))]); t3='/tmp/yz3.txt'; open(t3,'w',encoding='utf8').write(''.join(sorted({c for c in ui if ord(c)>31}|base)))
os.makedirs(R+'/assets/fonts',exist_ok=True)
for src,out,tt in [('cactus.ttf','ming',t2),('sans-Regular.otf','hei-400',t),('sans-Bold.otf','hei-700',t3)]:
    o=f'{R}/assets/fonts/{out}.woff2'
    subprocess.run(['pyftsubset',f'{F}/{src}',f'--text-file={tt}','--flavor=woff2','--layout-features=*',f'--output-file={o}'],check=True); print(out,os.path.getsize(o)//1024,'KB')
open(R+'/assets/fonts/fonts.css','w').write('''/* 明：Cactus Classical Serif 仿明体；黑：思源黑体。都是 SIL OFL 1.1，按用字裁剪 */
@font-face{font-family:Mingti;src:url(ming.woff2) format("woff2");font-display:swap}
@font-face{font-family:Heiti;font-weight:400;src:url(hei-400.woff2) format("woff2");font-display:swap}
@font-face{font-family:Heiti;font-weight:700;src:url(hei-700.woff2) format("woff2");font-display:swap}
''')
