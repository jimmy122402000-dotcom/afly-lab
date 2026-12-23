from playwright.sync_api import sync_playwright
from pathlib import Path
import json, os, tempfile
root=Path(__file__).resolve().parent
outputs=Path(tempfile.mkdtemp(prefix='signal-switch-test-'))
result={}
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True, **({'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}))
    for device,opts in [('desktop',dict(viewport={'width':1280,'height':720})),('mobile',dict(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2))]:
        ctx=browser.new_context(**opts)
        pg=ctx.new_page(); errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
        pg.goto((root/'index.html').as_uri());pg.screenshot(path=str(outputs/f'{device}-ready.png'))
        assert pg.locator('#title').inner_text()=='Signal Switch'
        pg.locator('#lang').click();assert pg.locator('#title').inner_text()=='訊號切換'
        assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
        pg.locator('#start').click();
        def hit(selector):
            tgt=pg.locator(selector); assert tgt.count()==1
            if device=='mobile':tgt.tap()
            else:pg.keyboard.press(tgt.locator('small').inner_text())
        hit('.target');assert pg.locator('#score').inner_text()=='1';assert pg.locator('#best').inner_text()=='1'
        pg.screenshot(path=str(outputs/f'{device}-hit.png'))
        hit('.trap');assert pg.locator('#score').inner_text()=='0'
        for i in range(4):hit('.target')
        assert pg.locator('#score').inner_text()=='4';assert pg.locator('#best').inner_text()=='4'
        pg.wait_for_timeout(1600);assert pg.locator('#feedback').inner_text().startswith('錯過')
        hit('.target');assert pg.locator('#score').inner_text()=='5'
        pg.wait_for_function("document.querySelector('#start').textContent === '再玩一次'",timeout=20000)
        assert pg.locator('#start').inner_text()=='再玩一次';assert pg.locator('#feedback').inner_text()=='時間到！最後分數：5'
        pg.screenshot(path=str(outputs/f'{device}-end.png'))
        pg.locator('#start').click();assert pg.locator('#score').inner_text()=='0';assert pg.locator('#best').inner_text()=='0';assert pg.locator('.target').count()==1
        assert not errors
        result[device]={'passed':True,'score':5,'checks':['language','layout','start','hit','trap','streak','miss','timer','end','replay','no JS errors'],'errors':errors}
        ctx.close()
    browser.close()
print(json.dumps(result,ensure_ascii=False,indent=2));(outputs/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
