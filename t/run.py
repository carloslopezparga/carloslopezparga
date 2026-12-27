import time, os, subprocess
from selenium import webdriver
os.makedirs("shots",exist_ok=True)
d=webdriver.Safari(); d.set_script_timeout(60); d.set_window_rect(0,0,1240,900); d.get("http://localhost:8123/t/index.html"); time.sleep(5)
subprocess.run(["osascript","-e",'tell application "Safari" to activate']); time.sleep(1)
print("VIS", d.execute_script("return [innerWidth,innerHeight,document.visibilityState,document.hasFocus()]"), flush=True)
print(d.execute_script("return [...document.images].map(i=>i.getAttribute('src')+' complete='+i.complete+' '+i.naturalWidth+'x'+i.naturalHeight+' box='+Math.round(i.getBoundingClientRect().height)).join('\\n')"), flush=True)
draw="""return [...document.images].map(i=>{var c=document.createElement('canvas');c.width=80;c.height=33;var x=c.getContext('2d');try{x.drawImage(i,0,0,80,33)}catch(e){return i.getAttribute('src')+' draw='+e}var p=x.getImageData(0,0,80,33).data,s=0,a=0;for(var k=0;k<p.length;k+=4){s+=p[k]+p[k+1]+p[k+2];a+=p[k+3]}return i.getAttribute('src')+' sum='+s+' alpha='+a}).join('\\n')"""
for n in range(3): print("DRAW",n); print(d.execute_script(draw), flush=True); time.sleep(0.8)
for i in range(4):
    d.save_screenshot(f"shots/s{i}.png"); r=subprocess.run(["screencapture","-x",f"shots/c{i}.png"],capture_output=True,text=True); print("cap",r.returncode,r.stderr[:100],flush=True); time.sleep(0.5)
js="""var cb=arguments[arguments.length-1];var T=ms=>new Promise(r=>setTimeout(()=>r('timeout'),ms));Promise.all([...document.images].map(i=>Promise.race([i.decode().then(()=>'ok',e=>''+e),T(8000)]).then(r=>i.getAttribute('src')+' decode='+r))).then(v=>cb(v.join('\\n')))"""
try: print(d.execute_async_script(js))
except Exception as e: print("decode test failed",type(e).__name__)
d.quit()
