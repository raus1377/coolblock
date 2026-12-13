import json, asyncio, subprocess, os, re, wave, imageio_ffmpeg
import edge_tts
FF=imageio_ffmpeg.get_ffmpeg_exe()
VOICE="en-US-AndrewNeural"
os.makedirs("audio",exist_ok=True)
scenes=json.load(open("scenes.json",encoding="utf-8"))
async def gen():
    for s in scenes:
        await edge_tts.Communicate(s["text"],VOICE,rate="+2%").save(f"audio/{s['id']}.mp3")
asyncio.run(gen())
SR=48000
def to_wav(src,dst):
    subprocess.run([FF,"-y","-loglevel","error","-i",src,"-ar",str(SR),"-ac","1",dst],check=True)
frames=b""; t=0.0; timeline=[]
LEAD,TAIL=0.7,0.8
for s in scenes:
    to_wav(f"audio/{s['id']}.mp3",f"audio/{s['id']}.wav")
    w=wave.open(f"audio/{s['id']}.wav"); data=w.readframes(w.getnframes()); dur=w.getnframes()/SR; w.close()
    lead=LEAD if s["id"]!="title" else 1.5
    tail=TAIL if s["id"]!="close" else 2.5
    total=lead+dur+tail
    frames+=b"\0\0"*int(lead*SR)+data+b"\0\0"*int(tail*SR)
    # keep sample count exactly aligned with timeline
    expected=int(round((t+total)*SR))*2
    frames=frames[:expected]+b"\0"*max(0,expected-len(frames))
    timeline.append({"id":s["id"],"start":round(t,3),"dur":round(total,3),"speechStart":lead,"speechDur":round(dur,3)})
    t+=total
w=wave.open("narration.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(frames); w.close()
json.dump({"total":round(t,3),"scenes":timeline},open("timeline.json","w"),indent=1)
print("total",round(t,1),"s"); [print(x["id"],x["dur"]) for x in timeline]
