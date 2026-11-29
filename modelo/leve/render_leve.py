import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,w,h in [('a_duelo',1080,1920),('b_feed',1080,1350),('c_foto',1080,1920),('d_pergunta',1080,1920),('e_entrega',1080,1920),('f_semana',1080,1920),('g_enquete',1080,1350),('n_musica',1080,1920),('n_sonho',1080,1920),('n_golf',1080,1920),('n_passeio',1080,1920),('n_serra',1080,1350),('c2_ceu',1080,1920),('j_pergunta',1080,1920),('j_resposta',1080,1920)]:
      pg=await b.new_page(viewport={'width':w,'height':h}); await pg.goto('file:///home/claude/leve/'+n+'.html'); await pg.wait_for_timeout(400)
      await pg.screenshot(path=n+'.png',clip={'x':0,'y':0,'width':w,'height':h}); await pg.close()
    await b.close()
asyncio.run(main())
