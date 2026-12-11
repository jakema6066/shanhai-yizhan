import asyncio, sys
from playwright.async_api import async_playwright
R=sys.argv[1]
async def shot(p,w,h,name):
    errors=[]
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':w,'height':h})
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    await pg.goto('http://127.0.0.1:8765/index.html'); await pg.wait_for_timeout(2500)
    try:
        await pg.click('#btn-start',timeout=5000); await pg.wait_for_timeout(2500)
        await pg.click('#btn-dialogue-skip',timeout=5000); await pg.wait_for_timeout(800)
        await pg.keyboard.down('Shift'); await pg.wait_for_timeout(4000)
    except Exception as e:
        errors.append('flow:'+str(e)[:200])
    await pg.screenshot(path=f'/home/hatch/workspace/bounty-multi/ycma/game/screenshot-r{R}-{name}.png')
    spd=''
    try: spd=await pg.text_content('#speed-val')
    except Exception: pass
    await b.close()
    return errors,spd
async def main():
    async with async_playwright() as p:
        e1,s1=await shot(p,1280,720,'desktop')
        e2,s2=await shot(p,390,844,'mobile')
    print(f'R{R} desktop_errors={e1} speed={s1} mobile_errors={e2} speed={s2}')
    sys.exit(1 if (e1 or e2) else 0)
asyncio.run(main())
