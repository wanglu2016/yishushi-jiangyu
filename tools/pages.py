"""八个页面的外壳"""
import os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U='https://wanglu2016.github.io/yishushi-jiangyu/'
P={
'index':('艺术史疆域图','五座美术馆的九十七万件藏品，一件一粒，从史前排到今天。拖动入馆年，看一百五十年里它们怎样被收进来。',['d-jiangyu','d-jywen','jiangyu'],''),
'xiangkan':('相看｜艺术史疆域图','三百多件名作，谁看过谁。点一件，看它的来路和去处。',['d-xiangkan','xiangkan'],'--wall:#6b1c1c;--deep:#4a1212;--acc:#f0c869;--link:#8c2a22'),
'kanfa':('看法｜艺术史疆域图','同一间屋子，用埃及人、拜占庭人、宋朝人、佛罗伦萨人和立体派的眼睛各看一遍。灭点、光、线、笔触，都可以拧。',['d-kanfa','kanfa'],'--wall:#dcdeda;--deep:#262826;--ink:#1d1f1d;--dim:rgba(29,31,29,.68);--hair:rgba(29,31,29,.3);--acc:#b3341f;--link:#8c2a18'),
'shese':('设色｜艺术史疆域图','给你那一年的颜料，重画一幅名画。七十多种颜料，从赭石到钇铟锰蓝，何时有，何时绝。',['d-shese','shese'],'--wall:#5b5e5e;--deep:#3b3e3e;--acc:#ffd65c;--link:#2b5c78'),
'yufu':('御府｜艺术史疆域图','《宣和画谱》记下的六千三百多轴画，一轴一格。1127年以后，还剩几轴。',['d-yufu','yufu'],'--wall:#1d1611;--deep:#110c08;--ink:#f0e6d2;--dim:rgba(240,230,210,.66);--hair:rgba(240,230,210,.24);--acc:#d9a441;--link:#7a4a12'),
'zuoci':('座次｜艺术史疆域图','一千四百年的画史里，画家的名次怎样升降；纽约那座美术馆的展厅里，又是谁先谁后。',['d-zuoci','zuoci'],'--wall:#233f5c;--deep:#172b40;--acc:#f1c75b;--link:#234f7d'),
'chifu':('尺幅｜艺术史疆域图','别的疆域图里，面积是比喻。这一页是真的平方米：两万七千幅画，按原大铺在一片地上。',['d-chifu','chifu'],'--wall:#46364c;--deep:#302536;--acc:#e9b872;--link:#6a3f78'),
'dutu':('读图｜艺术史疆域图','从前面几间展厅的数据里算出来的十几件事，和这些图读不出什么。',['d-dutu','dutu'],'--deep:#262826;--dim:rgba(238,240,234,.7);--link:#1f5a66'),
}
T='''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{U}assets/{img}">
<link rel="icon" href="assets/icon.svg">
<link rel="stylesheet" href="assets/fonts/fonts.css"><link rel="stylesheet" href="assets/site.css">{st}
</head>
<body data-p="{k}"{cls}>
{main}
<script src="assets/site.js"></script>
{js}
</body>
</html>
'''
for k,(t,d,js,v) in P.items():
    rd=k=='dutu'
    open(f'{S}/{k}.html','w',encoding='utf8').write(T.format(k=k,t=t,d=d,U=U,img='preview.jpg' if k=='index' else f'preview-{k}.jpg',st=f'\n<style>:root{{{v}}}</style>' if v else '',cls=' class="read"' if rd else '',main='<main><article id="art"></article></main>' if rd else '<main class="hall"><div class="stage" id="stage"></div><aside class="label" id="label" aria-label="展签"></aside></main>',js='\n'.join(f'<script src="assets/{x}.js"></script>' for x in js)))
