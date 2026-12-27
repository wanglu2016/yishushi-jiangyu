"""把十七种看法各拍一张，给不支持 WebGL2 的浏览器用。先在仓库根目录 python3 -m http.server 8123"""
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        g=await b.new_page(viewport={'width':1624,'height':1052}); await g.emulate_media(reduced_motion='reduce'); await g.goto('http://localhost:8123/kanfa.html'); await g.wait_for_timeout(2000)
        await g.add_style_tag(content='.stage .title,.stage .ctl,.label{display:none!important}')
        n=await g.evaluate('KF.length'); box=await g.locator('#gl').bounding_box(); print(n,box)
        for i in range(n):
            await g.evaluate(f'__kf.to({i})'); await g.wait_for_timeout(2500)
            Image.open(io.BytesIO(await g.screenshot(clip=box))).convert('RGB').save(f'assets/kf/{i}.jpg',quality=84,progressive=True)
        await b.close()
asyncio.run(main())
