"""给各页拍预览图。先在仓库根目录 python3 -m http.server 8123"""
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
J=[('index.html','preview',2500,''),('xiangkan.html#w=乌尔比诺的维纳斯','preview-xiangkan',2500,''),('kanfa.html#s=凡·高','preview-kanfa',3500,''),('shese.html','preview-shese',3000,''),('yufu.html#e=jin','preview-yufu',2500,''),('zuoci.html#p=董源','preview-zuoci',1800,''),('chifu.html','preview-chifu',2500,"document.querySelector('#bl').click()"),('dutu.html','preview-dutu',1500,'window.scrollTo(0,1040)')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        for u,o,w,js in J:
            g=await b.new_page(viewport={'width':1440,'height':900}); await g.goto('http://localhost:8123/'+u); await g.wait_for_timeout(w)
            if js: await g.evaluate(js); await g.wait_for_timeout(1800)
            Image.open(io.BytesIO(await g.screenshot())).convert('RGB').save(f'assets/{o}.jpg',quality=86,progressive=True); await g.close()
        await b.close()
asyncio.run(main())
