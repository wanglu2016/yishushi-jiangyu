"""离线包"""
import zipfile,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=S+'/download/yishushi-jiangyu-site.zip'; os.makedirs(S+'/download',exist_ok=True)
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for r,_,fs in os.walk(S):
        d=os.path.relpath(r,S)
        if d.split(os.sep)[0] in('.git','tools','data','download'): continue
        for f in sorted(fs):
            p=os.path.normpath(os.path.join(d,f))
            if p.endswith('.html') or p.startswith('assets') and not os.path.basename(p).startswith('preview') or p in('README.md','LICENSE'): z.write(os.path.join(r,f),'yishushi-jiangyu/'+p)
    for f in ['mingzuo.csv','xuanhe.csv','xuanhe-huapu.txt','zuoci.csv','chifu.csv','yanliao.txt']: z.write(f'{S}/data/{f}','yishushi-jiangyu/data/'+f)
    z.writestr('yishushi-jiangyu/使用说明.txt','双击 index.html，用浏览器打开就能看，不用联网，也不用安装。\r\n\r\n疆域、尺幅两间放大以后的图像要向博物馆的网站取，没有网时只显示颜色和题目。\r\n看法那一间要用较新的浏览器。\r\n\r\n在线版：https://wanglu2016.github.io/yishushi-jiangyu/\r\n')
print(os.path.getsize(O)//1024//1024,'MB')
