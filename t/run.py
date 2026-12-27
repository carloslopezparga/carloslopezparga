import time, os, subprocess, sys
from selenium import webdriver
tag=sys.argv[1]; os.makedirs("shots",exist_ok=True)
d=webdriver.Safari(); d.set_script_timeout(60); d.set_window_rect(0,0,1240,900); d.get("http://localhost:8123/t/index.html"); time.sleep(5)
print("VIS", d.execute_script("return [innerWidth,innerHeight,document.visibilityState,navigator.userAgent.match(/Version.[0-9.]+/)[0]]"), flush=True)
draw="""var c0=document.createElement('canvas');c0.width=c0.height=10;var r=[];try{var x0=c0.getContext('2d');x0.fillStyle='#f00';x0.fillRect(0,0,10,10);r.push('EMPTY CANVAS red='+x0.getImageData(1,1,1,1).data[0])}catch(e){r.push('EMPTY CANVAS '+e)}
return r.concat([...document.images].map(i=>{var n=i.getAttribute('src')+' '+i.naturalWidth+'x'+i.naturalHeight;try{var c=document.createElement('canvas');c.width=80;c.height=33;var x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,80,33);var p=x.getImageData(0,0,80,33).data,s=0,a=0;for(var k=0;k<p.length;k+=4){s+=p[k]+p[k+1]+p[k+2];a+=p[k+3]}return n+' sum='+s+' alpha='+a}catch(e){return n+' ERR '+e}})).join('\\n')"""
for n in range(3): print("DRAW",n); print(d.execute_script(draw), flush=True); time.sleep(0.8)
for i in range(3):
    d.save_screenshot(f"shots/{tag}-s{i}.png"); subprocess.run(["screencapture","-x",f"shots/{tag}-c{i}.png"]); time.sleep(0.6)
d.quit()
