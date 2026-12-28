import importlib.util, subprocess, sys, threading, time
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
spec = importlib.util.spec_from_file_location("safari_test", Path(__file__).resolve().parents[1] / "scripts/safari/test.py")
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
s.OUT.mkdir(exist_ok=True)
threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", s.PORT), partial(s.Quiet, directory=str(s.ROOT))).serve_forever, daemon=True).start()
def run(*c):
    r = subprocess.run(c, capture_output=True, text=True); return (r.stdout + r.stderr).strip()[:300]
out = []
def state(when):
    out.append(f"- {when}: reduceMotion = `{run('defaults', 'read', 'com.apple.universalaccess', 'reduceMotion')}`, com.apple.Accessibility ReduceMotionEnabled = `{run('defaults', 'read', 'com.apple.Accessibility', 'ReduceMotionEnabled')}`")
state("al llegar")
b = s.Mac(); live = "https://motionforge-gamma.vercel.app/workshop/coolevolve"
def look(tag):
    fr = s.shots(b, f"http://localhost:{s.PORT}/prueba/calma.html", tag + "-calma", 8, 1); w, h = fr[0].size; r, g, bl = fr[0].getpixel((w // 2, h // 2))
    fr = s.shots(b, live, tag + "-vivo", 25, 6); out.append(f"- {tag}: prefers-reduced-motion = {'reduce' if r > g else 'no-preference' if g > r else '?'} (rgb {r},{g},{bl}); la grabación en vivo cambia {s.change([f.crop((0, round(f.height*.13), f.width, round(f.height*.46))) for f in fr]):.2%}")
look("antes")
out.append("- quitarlo: " + (run("defaults", "write", "com.apple.universalaccess", "reduceMotion", "-bool", "false") or "ok") + " / " + (run("sudo", "defaults", "write", "com.apple.universalaccess", "reduceMotion", "-bool", "false") or "ok") + " / " + (run("defaults", "write", "com.apple.Accessibility", "ReduceMotionEnabled", "-bool", "false") or "ok"))
run("killall", "cfprefsd"); run("notifyutil", "-p", "com.apple.accessibility.api"); run("osascript", "-e", 'tell application "Safari" to quit'); time.sleep(5); run("killall", "Safari"); run("open", "-a", "Safari"); time.sleep(20)
state("después"); look("después")
print("\n".join(out)); (s.OUT / "report.md").write_text("\n".join(out) + "\n")
