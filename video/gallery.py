import json, base64, os
from playwright.sync_api import sync_playwright
from serve import start
start(8774)
SHOTS=[
 (8.0,  "CoolBlock: an urban heat island sandbox that runs in any browser"),
 (27.0, "Same block, same air: about 53 °C feels-like in the sun vs 46 °C under a tree"),
 (36.0, "A typical downtown block in New Delhi on a late-May heatwave day"),
 (52.0, "Real sun path and shadow ray-casting from every 5 m cell, every 15 minutes"),
 (77.0, "Feels-like temperature for pedestrians, with a hover readout for any cell"),
 (90.7, "Two-layer surface energy balance solved for every cell every 150 s"),
 (100.7,"Night heat: at 4 a.m. the road is still 3.5 °C above the air, while grass is below it"),
 (113.6,"Experiment 1: 8 trees in a parking lot cut heat stress there by about 9 %"),
 (123.9,"Experiment 2: cool pavement makes the surface about 9 °C cooler..."),
 (130.9,"...but raises pedestrian heat stress by about 8 % through reflected sunlight"),
 (149.1,"The optimizer spends $6,000 on 12 trees and cuts heat stress near them by about 6 %"),
 (158.9,"+2 °C of climate warming raises heat stress across the block by about 16 %"),
 (178.8,"One HTML file, no libraries, works offline, with honest limits and next steps"),
]
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('http://127.0.0.1:8774/video/present.html'); pg.wait_for_function('window.ready===true',timeout=60000)
    raws=[]
    for i,(t,cap) in enumerate(SHOTS):
        # step through the timeline so scene state builds up the same way as in the video
        pg.evaluate(f'seek({t})'); pg.wait_for_timeout(80)
        f=f'../gallery/raw/{i:02d}.png'; pg.screenshot(path=f); raws.append(f)
    # compose 3:2 cards: 1800x1200 = 1800x1013 frame + caption band
    cp=b.new_page(viewport={'width':1800,'height':1200})
    for i,(t,cap) in enumerate(SHOTS):
        data=base64.b64encode(open(raws[i],'rb').read()).decode()
        cp.set_content(f'''<html><body style="margin:0;width:1800px;height:1200px;background:#0c0f13;font-family:'Segoe UI',sans-serif;overflow:hidden">
<img src="data:image/png;base64,{data}" style="width:1800px;height:1013px;display:block">
<div style="height:187px;display:flex;align-items:center;gap:28px;padding:0 56px;border-top:6px solid #ff8a3d;box-sizing:border-box">
<div style="font-size:30px;font-weight:700;color:#ff8a3d;white-space:nowrap">{i+1:02d}</div>
<div style="font-size:40px;font-weight:600;color:#eef0f3;line-height:1.2">{cap}</div></div></body></html>''')
        cp.screenshot(path=f'../gallery/{i+1:02d}.jpg',type='jpeg',quality=88)
    b.close()
json.dump([c for _,c in SHOTS],open('../gallery/captions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
