import importlib.util, sys, threading, time
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
spec = importlib.util.spec_from_file_location("safari_test", Path(__file__).resolve().parents[1] / "scripts/safari/test.py")
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
s.OUT.mkdir(exist_ok=True); s.controls()
threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", s.PORT), partial(s.Quiet, directory=str(s.ROOT))).serve_forever, daemon=True).start()
names = ["gif control", "png control", "plain", "blend", "mask", "blend+mask", "abs", "abs+blend+mask", "late src", "late src, abs", "late src, abs+blend+mask", "late node", "late node, abs+blend+mask", "will-change", "wrapper", "blend in wrapper, abs"]
b = s.IPhone() if sys.argv[1] == "iphone" else s.Mac()
if sys.argv[1] == "iphone": b.open(f"http://localhost:{s.PORT}/prueba/variantes.html"); time.sleep(40)
got = s.motion(b, names, f"http://localhost:{s.PORT}/prueba/variantes.html", "variantes", 12)
out = [f"### {b.name}", "", "| Variante | Cambia | |", "| --- | --- | --- |"] + [f"| {n} | {v:.2%} | {'moves' if v > s.MOVES else 'still'} |" for n, v in got.items()]
live = "https://motionforge-gamma.vercel.app/workshop/coolevolve"
fr = s.shots(b, live, "vivo", 25, 6); out.append(f"| en vivo: {live} | {s.change([f.crop((0, round(f.height*.13), f.width, round(f.height*.46))) for f in fr]):.2%} | |")
if getattr(b, "d", None):
    js = """const i=document.querySelector('.mf-bench img'); const r=i.getBoundingClientRect(); return JSON.stringify({src:i.currentSrc,cls:i.className,done:i.complete,w:i.naturalWidth,op:getComputedStyle(i).opacity,blend:getComputedStyle(i).mixBlendMode,mode:document.querySelector('.mf-bench').dataset.mode,calm:matchMedia('(prefers-reduced-motion: reduce)').matches,box:[r.x,r.y,r.width,r.height],ua:navigator.userAgent})"""
    try: out.append("`" + b.d.execute_script(js) + "`")
    except Exception as e: out.append(repr(e)[:300])
    # the same picture without what it wears, one thing at a time
    for tag, do in (("sin mezcla", "i.style.mixBlendMode='normal'"), ("sin mezcla ni máscara", "i.style.maskImage='none';i.style.webkitMaskImage='none'"), ("sin transición", "i.style.transition='none'"), ("otra vez la dirección", "i.src=i.src+'?x=1'")):
        try:
            b.d.execute_script("const i=document.querySelector('.mf-bench img');" + do); time.sleep(3); fr = []
            for k in range(6):
                f = s.OUT / f"{tag.replace(' ', '-')}-{k}.png"; b.shot(f); fr.append(s.Image.open(f).convert("RGB")); time.sleep(.5)
            out.append(f"| en vivo, {tag} | {s.change([f.crop((0, round(f.height*.13), f.width, round(f.height*.46))) for f in fr]):.2%} | |")
        except Exception as e: out.append(repr(e)[:300])
print("\n".join(out)); (s.OUT / "report.md").write_text("\n".join(out) + "\n")
