import asyncio,sys
from playwright.async_api import async_playwright
R=sys.argv[1]
async def run(p,w,h,tag):
    errors=[]
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':w,'height':h})
    pg.on('pageerror',lambda e:errors.append(str(e)))
    await pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded',timeout=60000)
    await pg.wait_for_timeout(1800)
    await pg.evaluate("document.querySelector('#btn-start').focus();document.querySelector('#btn-start').click()")
    await pg.wait_for_function("document.querySelector('#dialogue-progress').textContent.trim()==='1 / 6'",timeout=30000)
    prog=await pg.evaluate("document.querySelector('#dialogue-progress').textContent")
    for _ in range(6):
        await pg.keyboard.press('Space'); await pg.wait_for_timeout(350)
    await pg.wait_for_timeout(1500)
    hud=await pg.evaluate("document.querySelector('#hud').className")
    spd=await pg.text_content('#speed-val')
    await b.close()
    ok=(prog=='1 / 6' and 'active' in hud and spd.strip() not in ('','0') and not errors)
    print(f'R{R} {tag} prog={prog} hud={hud} speed={spd} errors={errors} ok={ok}',flush=True)
    return ok
async def main():
    async with async_playwright() as p:
        a=await run(p,540,1090,'portrait')
        c=await run(p,1280,720,'desktop')
    sys.exit(0 if a and c else 1)
asyncio.run(main())
