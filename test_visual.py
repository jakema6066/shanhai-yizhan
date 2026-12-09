import asyncio
from playwright.async_api import async_playwright
async def main():
 errors=[]
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
  pg=await b.new_page(viewport={'width':960,'height':540})
  pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  await pg.goto('http://127.0.0.1:8765/index.html'); await pg.wait_for_timeout(3000)
  await pg.screenshot(path='/home/hatch/workspace/bounty-multi/ycma/game/screenshot-title.png')
  await pg.click('#btn-start'); await pg.wait_for_timeout(3500)
  await pg.screenshot(path='/home/hatch/workspace/bounty-multi/ycma/game/screenshot-dialogue.png')
  await pg.click('#btn-dialogue-skip'); await pg.wait_for_timeout(1000)
  await pg.keyboard.down('Shift'); await pg.wait_for_timeout(6000)
  await pg.screenshot(path='/home/hatch/workspace/bounty-multi/ycma/game/screenshot-play.png')
  print('errors',errors); print('speed',await pg.text_content('#speed-val'))
  await b.close()
asyncio.run(main())
