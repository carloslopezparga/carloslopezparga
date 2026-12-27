import time, os, subprocess
from selenium import webdriver
d=webdriver.Safari(); d.maximize_window(); d.get("http://localhost:8123/t/index.html"); time.sleep(6)
js="""var cb=arguments[arguments.length-1];Promise.all([...document.images].map(async i=>{let r=i.getAttribute('src')+' complete='+i.complete+' '+i.naturalWidth+'x'+i.naturalHeight+' box='+Math.round(i.getBoundingClientRect().height);
try{await i.decode();r+=' decode=ok'}catch(e){r+=' decode='+e}
var c=document.createElement('canvas');c.width=80;c.height=33;var x=c.getContext('2d');x.drawImage(i,0,0,80,33);var p=x.getImageData(0,0,80,33).data,s=0,a=0;for(var k=0;k<p.length;k+=4){s+=p[k]+p[k+1]+p[k+2];a+=p[k+3]}r+=' sum='+s+' alpha='+a;return r})).then(v=>cb(v.join('\\n')))"""
print(d.execute_async_script(js)); print(d.get_window_size(), d.execute_script("return [innerWidth,innerHeight,document.visibilityState]"))
os.makedirs("shots",exist_ok=True)
for i in range(4):
    d.save_screenshot(f"shots/s{i}.png"); subprocess.run(["screencapture","-x",f"shots/c{i}.png"]); time.sleep(0.5)
d.quit()
