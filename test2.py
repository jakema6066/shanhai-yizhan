import asyncio
from playwright.async_api import async_playwright
async def main():
 errors=[]
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
  pg=await b.new_page(viewport={'width':800,'height':450})
  pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  await pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded'); await pg.wait_for_timeout(2500)
  await pg.evaluate("document.getElementById('btn-start').click()"); await pg.wait_for_timeout(6000)
  await pg.evaluate("document.getElementById('btn-dialogue-skip').click()"); await pg.wait_for_timeout(800)
  await pg.keyboard.down('Shift'); await pg.wait_for_timeout(6000)
  await pg.screenshot(path='/home/hatch/workspace/bounty-multi/ycma/game/screenshot-play.png')
  print('errors',errors); print('speed',await pg.text_content('#speed-val'))
  await b.close()
asyncio.run(main())
