import sys, os, json, subprocess, time, imageio_ffmpeg
from playwright.sync_api import sync_playwright
from serve import start
start(8772)
FPS=30
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
    pg.goto('http://127.0.0.1:8772/video/present.html'); pg.wait_for_function('window.ready===true',timeout=60000)
    total=pg.evaluate('TL.total')
    if mode=='stills':
        for t in [float(x) for x in sys.argv[2].split(',')]:
            pg.evaluate(f'seek({t})'); pg.wait_for_timeout(50)
            pg.screenshot(path=f'{os.environ.get("STILLS","stills")}/t{t:06.1f}.jpg',type='jpeg',quality=80)
    else:
        out=sys.argv[2]
        ff=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-',
            '-i','narration.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),
            '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
        n=int(total*FPS); t0=time.time()
        for i in range(n):
            pg.evaluate(f'seek({i/FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
            if i%300==0: print(f'{i}/{n} {time.time()-t0:.0f}s',flush=True)
        ff.stdin.close(); ff.wait(); print('done',out)
    print('errors:',errs[:10])
    b.close()
